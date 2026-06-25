# python-template

A reusable Python project template with a built-in **agent instructions harness**: a structured `docs/` hierarchy of cascading standards, `AGENTS.md` folder indexes, CI, linting/formatting, test coverage, and supply-chain hardening — so any coding agent (or human) dropped into a new repo immediately knows the conventions.

## What you get

- **`uv`-managed** Python 3.15+ project with a locked dependency file (`uv.lock`).
- **Supply-chain hardening** baked into `pyproject.toml`:
  - `exclude-newer = "7 days"` — dependency cooldown gate.
  - `index-strategy = "first-index"` — dependency-confusion protection.
- **Ruff** (lint + format) with a curated rule set (pycodestyle, pyflakes, isort, pyupgrade, bugbear, simplify, bandit/security, type-checking, perflint).
- **pytest + coverage** enforced by default.
- **GitHub Actions CI**: `lint`, `test`, `audit` jobs, plus Dependabot.
- **Agent-instructions harness**:
  - Root [`AGENTS.md`](AGENTS.md) — "before/after you code" routing tables.
  - `docs/coding/standards/` — engineering, Python, security, workflow, commits, documentation, checklist.
  - `docs/coding/testing/` — testing standards.
  - `docs/architecture/{iteration,design,adr}/` — three-stage thinking → design → immutable ADRs.
  - `docs/product/research/` — domain knowledge.
  - Every `docs/` folder has its own `AGENTS.md` index.

## Use it

1. Clone or copy this repo into your new project.
2. **Rename the placeholder package.** Do a project-wide find-and-replace:
   - `App` → `YourProductName` (display/prose name)
   - `app` → `your_package_name` (package dir, import name, `pyproject.toml` `name`, `--cov`, `known-first-party`)
   - `src/app/` → `src/your_package_name/`
3. Fill in the `_<TODO …>_` in the root `AGENTS.md` Project Overview.
4. Add dependencies with `uv add <pkg>` (then commit `uv.lock`).
5. Start coding — or hand it to an agent and point it at `AGENTS.md`.

## Verify it works

```bash
uv sync --locked
uv run ruff check && uv run ruff format --check
uv run pytest
uv audit
```

## Notes

- `App` / `app` are **placeholder names** — not a real product. Rename them.
- The provenance headers at the top of each doc record who authored the standards; they transfer with the content, so leave them intact (see `docs/coding/standards/documentation.md`).
