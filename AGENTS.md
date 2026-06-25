# App — Agent Instructions

## Project Overview

App is a _<TODO: one-line description of what this project does>_. Python application managed with **uv** (v0.11+). Python 3.15+, hatchling build backend.

## Project Structure

```
src/app/         # Application source code
tests/           # pytest tests
docs/            # Documentation hierarchy (see below)
pyproject.toml   # Project config, tool settings, uv config
uv.lock          # Locked dependencies — always commit this
```

## Commands

```bash
uv run ruff check              # Lint
uv run ruff format             # Format
uv run pytest                  # Run tests (coverage enabled)
uv audit                       # Check dependencies for known vulnerabilities
uv add <package>               # Add a runtime dependency
uv add --dev <package>         # Add a dev dependency
uv lock                        # Update the lockfile
uv sync --locked               # Install from lockfile (CI-safe)
```

## Before You Code

**When in doubt, read the relevant standard before writing code.** These are short — scan them.

| About to… | Read this |
|-----------|-----------|
| Write or modify Python code | [python.md](docs/coding/standards/python.md) |
| Add a new module, split a file, or restructure packages | [engineering.md](docs/coding/standards/engineering.md) — Package Layout |
| Create a shared helper, utility, decorator, or base class | [engineering.md](docs/coding/standards/engineering.md) — Architecture Rules 6-9 |
| Extract code that's duplicated across two or more places | [engineering.md](docs/coding/standards/engineering.md) — Architecture Rules 6-9 |
| Choose a library, backing system, or introduce an abstraction layer | [engineering.md](docs/coding/standards/engineering.md) — Architecture Rules 4, 6, 10 |
| Decide between concrete types and abstract interfaces | [engineering.md](docs/coding/standards/engineering.md) — Architecture Rule 4 |
| Handle external input, auth, secrets, or add a new dependency | [security.md](docs/coding/standards/security.md) |
| Write or fix tests | [testing/standards.md](docs/coding/testing/standards.md) |
| A test failed and you're about to change code or test to make it pass | Don't — [testing/standards.md](docs/coding/testing/standards.md) — diagnose the real cause first |
| Name a module, function, or boundary model | [engineering.md](docs/coding/standards/engineering.md) — Code Quality 4, 6, 7 |
| Make an architectural choice that others will depend on | [docs/architecture/adr/AGENTS.md](docs/architecture/adr/AGENTS.md) — check for existing ADRs first |
| Start substantial new work (new feature, new subsystem) | [checklist.md](docs/coding/standards/checklist.md) + write a design doc in `docs/architecture/design/` first |
| Change behavior, contracts, or public interfaces | [documentation.md](docs/coding/standards/documentation.md) |
| Write or amend a commit message, decide commit authorship | [commits.md](docs/coding/standards/commits.md) |
| Wondering "is this the right place for this code?" | [engineering.md](docs/coding/standards/engineering.md) — Code Quality 1-3 |

…or any other situation of the same spirit: **about to make a structural or domain decision → read the relevant standard first.**

## After You Code

**Leave the codebase smarter than you found it.** When you learn something, capture it.

| Moment | Action |
|--------|--------|
| A sensor (ruff, pytest, audit) fires repeatedly on the same pattern | Strengthen the guide — update the relevant standard in `docs/coding/standards/` |
| The human corrects you on a convention or approach | Capture it — add or update a standard in `docs/coding/standards/` |
| You discovered a bug pattern that could recur | Add a regression test + note it in the relevant standard |
| You made an architectural choice others will depend on | Record it — create an ADR in `docs/architecture/adr/` |
| You chose a library, pattern, or approach with tradeoffs | Record the tradeoff in an ADR |
| You learned something about the problem domain | Capture it in `docs/product/research/` |
| Behavior, contracts, or public interfaces changed | Update the relevant docs |
| You found yourself copy-pasting code | Refactor into a shared helper per [engineering.md](docs/coding/standards/engineering.md) rules 6-9 |
| A file grew past ~200 lines or started mixing concerns | Split it per [engineering.md](docs/coding/standards/engineering.md) — Code Quality 1-2 |
| You created a new folder under `docs/` | Add an `AGENTS.md` explaining its purpose and contents |
| You created a new standard document | Link it from the parent folder's `AGENTS.md` index |

…or any other moment of the same spirit: **you learned something that would help you or the next agent avoid a mistake → capture it where the next agent will find it.**

## Documentation Index

| Path | Purpose |
|------|---------|
| `docs/architecture/` | [Architecture decisions, designs, and iteration notes](docs/architecture/AGENTS.md) |
| `docs/coding/` | [Coding standards and testing conventions](docs/coding/AGENTS.md) |
| `docs/product/` | [Product research and domain knowledge](docs/product/AGENTS.md) |
