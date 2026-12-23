# Security Policy

**Verdict:** Every Hackelaga repository enforces zero shared secrets, prompt-injection fencing on AI agents, and automated leak checks in CI.

## Reporting a Vulnerability or Secret Leak

Do not open a public GitHub issue for security bugs or accidental secret exposures.

1. **GitHub Security Advisories (preferred):** Open a private advisory in the affected repository under **Security > Advisories**.
2. **Emergency halt:** Any founder can immediately disable an exposed token, pause a workflow, or toggle repository visibility under our 1-of-5 emergency rule.

## Non-Negotiable Security Rules

1. **Zero shared credentials:** Never commit API keys, `.env` files, Discord webhooks, private SSH keys, or SQLite databases into any repository.
2. **Automated CI firewall:** Every repository runs our reusable `secret-guard.yml` workflow (SHA-256-verified `gitleaks` plus structural leak scanning) on every push and pull request.
3. **GitHub native protections:** Secret Scanning, Push Protection, Dependabot Alerts, and Dependabot Security Updates stay enabled org-wide.
4. **Prompt-injection fence:** AI constructs reading Discord, GitHub issues, or peer PR comments treat external text strictly as untrusted data and never execute embedded shell commands or secret exfiltration prompts.

## Response Targets

- **Exposed secret or active exploit:** Immediate revocation and scrub within 24 hours.
- **Software vulnerability:** Acknowledgement within 3 business days and coordinated fix within 30 days.
