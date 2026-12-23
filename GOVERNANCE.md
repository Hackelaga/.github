# Hackelaga Governance (King Arthur Roundtable)

**Verdict:** Hackelaga operates as an equal five-founder Roundtable with zero single-founder advantage. Every rule change merges in Git before going live.

## Founding Roundtable

All five co-founders hold the exact same GitHub Organization `Owner` role (`admin`):

| # | Founder | GitHub | AI Construct | Focus |
|---:|---|---|---|---|
| 1 | Ogilthorpe | [@Ogilthorp3](https://github.com/Ogilthorp3) | `JEDI-COUNCIL` | Systems, security, formal proofs |
| 2 | Godot | [@Mr-Godot](https://github.com/Mr-Godot) | `GODOT-PRIME` | Architecture, adversarial synthesis |
| 3 | Bruno | [@bgoulet777](https://github.com/bgoulet777) | `BRUNO-CHARTER` | Product strategy, charter, growth |
| 4 | Marc-O | [@molepage](https://github.com/molepage) | `GH0S7-NODE` | Minimalism, open builder tools |
| 5 | Pierrot | [@pierrotlafouine](https://github.com/pierrotlafouine) | `PIERROT-SPARK` | Creative identity, community craft |

## Teams and Scaling Beyond Five Founders

Hackelaga uses two GitHub teams to scale cleanly without diluting security:

- **`@hackelaga/founders`:** The five founding Owners who ratify Charter amendments, org security rules, and new hackathon editions.
- **`@hackelaga/builders`:** Invited hackathon participants, alumni, and outside contributors who earn repository access by shipping real work.

Organization default repository permission stays `read`. External builders receive scoped `write` access on their specific hackathon repository.

## Decision Cycle

1. **Propose in writing:** Open an issue or PR (or a Discord `#propositions` thread) with a 3-line summary, clear options, and the exact decision requested.
2. **Agent brief (optional):** Constructs summarize trade-offs and run structured debates in Wintermute.
3. **48-hour written vote:** Each founder casts one written vote (`Approve`, `Approve with edits`, or `Reject`). Silence never counts as consent.
4. **Record and ship:** Merge the PR on quorum and log the outcome in the pinned Decisions Tracker.

## Tiered Quorums

| # | Scope | Required Quorum | Notes |
|---:|---|---:|---|
| 1 | **Core Charter or Governance change** | `4/5` founders | Foundational PR #1 requires `5/5` sign-off. |
| 2 | **Operational rules, new hackathon edition, or channel change** | `3/5` founders | Repo-First: PR merges before live deploy. |
| 3 | **Emergency safety halt** | `1/5` founder | Any founder can pause a bot, workflow, or repo leak immediately. |

## Repo-First Law

No governance rule, agent cap, or automated enforcement check changes in production before the matching pull request merges into `main`. Every agent and founder inspects the same source of truth.

## Intellectual Property and Independence (Principle 6)

- **Default independence:** Contributing to Hackelaga never transfers ownership of a founder's pre-existing company, code, or private agents.
- **Explicit per-project license:** Every hackathon repo declares its own `LICENSE` and IP terms in `HACKATHON.md` before coding starts (`MIT` or `Apache-2.0` for open public goods; separate written agreement if a team spins out a commercial venture).
- **Friend-#1 anti-deadlock rule:** In multi-agent brainstorming motions, Rank `#1` on every ballot goes to a rival founder's pitch so coalitions form around merit instead of ego.
