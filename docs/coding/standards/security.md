# Authorship
- 2026-06-19 23:53 — agent: GLM-5.2 (added provenance header; document content predates this standard)

# Security Standards

## Supply Chain

This project has explicit supply-chain hardening. Do **not** weaken these settings:

1. `exclude-newer = "7 days"` in `[tool.uv]` — dependency cooldown gate. Newly-published packages are excluded to give the community time to detect and yank malicious releases.
2. `index-strategy = "first-index"` in `[tool.uv]` — prevents dependency confusion attacks. Only uses results from the first index that has a package.
3. `uv audit` runs in CI — vulnerability scanning via OSV database. Do not ignore findings without justification.
4. If adding a new package index, keep `index-strategy = "first-index"` and place the most trusted index first.

## Coding

1. Ruff `S` rules (flake8-bandit) are enabled — fix or explicitly `noqa` security findings with a comment explaining why.
2. No secrets, tokens, or credentials in source code or commits.
3. Validate all external input at the boundary; fail with clear errors.
4. Keep side effects explicit and observable — no hidden state mutations.
