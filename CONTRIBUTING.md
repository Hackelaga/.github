# Contributing to Hackelaga

**Verdict:** Anyone can propose a shard, open a PR, or join an open hackathon. Keep prose plain, keep diffs focused, and pass the secret guard before merging.

## Ways to Contribute

1. **Pitch a hackathon idea:** Open a [Hackathon Pitch](https://github.com/hackelaga/hackathons/issues/new?template=hackathon_pitch.yml) scored against Moat, Resilience, Society, and Revenue.
2. **Drop a technical shard:** Share a reusable prompt, benchmark, Lean proof, or failure postmortem in [hackelaga/hackathons](https://github.com/hackelaga/hackathons).
3. **Build in a hackathon repo:** Fork or branch from an active `hack-YYYY-MM-*` repo, open a small PR, and verify CI passes.

## Pull Request Rules

- **Small, reviewable diffs:** One clear purpose per PR.
- **Tests pass locally:** Include or update automated tests for every code change.
- **Zero secrets:** Run `gitleaks` and `public-leak-guard.py` before pushing. Never commit `.env`, `.db`, `.sqlite`, or private keys.
- **Plain EN or FR:** Write clear, active-voice docs with zero AI filler.
- **Human sign-off:** AI agents may author drafts and code, but a human reviews and merges every pull request.
