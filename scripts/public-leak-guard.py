#!/usr/bin/env python3
"""public-leak-guard.py: Zero-PII structural scanner for Hackelaga repositories.

Contains zero personal names or private identifiers so it is safe to run in
public GitHub Actions across every Hackelaga repository.

Exit codes:
  0  Clean (0 findings)
  1  Blocked (1+ forbidden artifact, secret pattern, or local host path found)
"""
from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path

FORBIDDEN_EXTENSIONS = frozenset({
    ".db",
    ".sqlite",
    ".sqlite3",
    ".db-wal",
    ".db-shm",
    ".sqlite-wal",
    ".sqlite-shm",
    ".pem",
    ".key",
    ".p12",
    ".pfx",
    ".age",
    ".kdbx",
})

FORBIDDEN_FILENAMES = frozenset({
    ".env",
    ".env.local",
    ".env.production",
    "id_rsa",
    "id_ed25519",
    "secrets.yaml",
    "secrets.yml",
})

SKIP_DIRS = frozenset({
    ".git",
    ".venv",
    ".venv-test",
    "venv",
    "node_modules",
    "dist",
    "target",
    "__pycache__",
    ".pytest_cache",
    ".mypy_cache",
    ".ruff_cache",
})

TAILSCALE_IP_RE = re.compile(
    r"\b100\.(6[4-9]|[7-9]\d|1[01]\d|12[0-7])\.\d{1,3}\.\d{1,3}\b"
)
TAILSCALE_CIDR_OK_RE = re.compile(r"\b100\.64\.0\.0/10\b")
TAILSCALE_DNS_RE = re.compile(r"\b[a-z0-9-]*tail[0-9a-z]{6,}\.ts\.net\b", re.IGNORECASE)

MAC_RE = re.compile(r"\b(?:[0-9a-fA-F]{2}:){5}[0-9a-fA-F]{2}\b")
ALLOWED_MAC_PREFIXES = (
    "FA:CE:DE:CA:CA:",
    "02:00:00:",
    "AA:BB:CC:DD:EE:",
    "DE:AD:BE:EF:",
    "00:00:00:00:00:",
    "FF:FF:FF:FF:FF:",
)

USER_PATH_RE = re.compile(
    r"/Users/(?!(?:neo|Shared|example|runner|user|alice|bob|builder)(?![A-Za-z0-9._-]))[A-Za-z][A-Za-z0-9._-]{1,31}/"
)

PHONE_RE = re.compile(r"\+1[\s-]?(?!555[\s-]?555)\d{3}[\s-]?\d{3}[\s-]?\d{4}\b")

SECRET_PATTERNS = [
    (re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |PGP )?PRIVATE KEY-----"), "private-key-header"),
    (re.compile(r"\bgh[pousr]_[A-Za-z0-9_]{30,}\b"), "github-token"),
    (re.compile(r"\bsk-ant-[A-Za-z0-9_-]{20,}\b"), "anthropic-api-key"),
    (re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{15,}\b"), "slack-token"),
    (re.compile(r"\bAGE-SECRET-KEY-1[A-Z0-9]{20,}\b"), "age-secret-key"),
    (re.compile(r"https://discord(?:app)?\.com/api/webhooks/\d+/[A-Za-z0-9_-]{20,}"), "discord-webhook-url"),
    (re.compile(r"\bwm_[A-Za-z0-9_-]{24,}\b"), "wintermute-bearer-token"),
]


def is_binary_bytes(chunk: bytes) -> bool:
    return b"\x00" in chunk[:8192]


def scan_directory(root: Path, *, allow_self_test_marker: bool = False) -> list[str]:
    findings: list[str] = []
    root = root.resolve()

    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS)
        for fname in sorted(filenames):
            fpath = Path(dirpath) / fname
            rel = fpath.relative_to(root).as_posix()
            lower_name = fname.lower()

            if lower_name in FORBIDDEN_FILENAMES or any(
                lower_name.endswith(ext) for ext in FORBIDDEN_EXTENSIONS
            ):
                findings.append(f"{rel}: forbidden file artifact ({fname})")
                continue

            try:
                raw = fpath.read_bytes()
            except OSError as exc:
                findings.append(f"{rel}: unreadable file ({exc})")
                continue

            if is_binary_bytes(raw):
                continue

            text = raw.decode("utf-8", errors="replace")
            for lineno, line in enumerate(text.splitlines(), start=1):
                if allow_self_test_marker and "leak-guard:allow" in line:
                    continue

                if TAILSCALE_DNS_RE.search(line):
                    findings.append(f"{rel}:{lineno}: tailnet MagicDNS hostname")

                for m in TAILSCALE_IP_RE.finditer(line):
                    if m.group(0).endswith(".0.0") and TAILSCALE_CIDR_OK_RE.search(line):
                        continue
                    findings.append(f"{rel}:{lineno}: tailnet CGNAT IP ({m.group(0)})")

                for m in MAC_RE.finditer(line):
                    mac_up = m.group(0).upper()
                    if not any(mac_up.startswith(pref) for pref in ALLOWED_MAC_PREFIXES):
                        findings.append(f"{rel}:{lineno}: non-synthetic MAC address ({mac_up})")

                for m in USER_PATH_RE.finditer(line):
                    findings.append(f"{rel}:{lineno}: real macOS user path ({m.group(0)})")

                if PHONE_RE.search(line):
                    findings.append(f"{rel}:{lineno}: non-fictional phone number")

                for pat, label in SECRET_PATTERNS:
                    if pat.search(line):
                        findings.append(f"{rel}:{lineno}: credential pattern ({label})")

    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", nargs="?", default=".", help="Directory to scan")
    args = parser.parse_args()
    root = Path(args.target)
    if not root.exists():
        print(f"ERROR: target path does not exist: {root}", file=sys.stderr)
        return 2
    findings = scan_directory(root)
    if findings:
        print(f"FAIL: public-leak-guard found {len(findings)} violation(s):", file=sys.stderr)
        for item in findings[:100]:
            print(f"  - {item}", file=sys.stderr)
        if len(findings) > 100:
            print(f"  ... and {len(findings) - 100} more", file=sys.stderr)
        return 1
    print(f"PASS: public-leak-guard clean ({root.resolve()})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
