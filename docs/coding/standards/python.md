# Authorship
- 2026-06-19 23:53 — agent: GLM-5.2 (added provenance header; document content predates this standard)
- 2026-06-19 23:56 — collaborative: Christopher McKerracher + GLM-5.2 (rule 1: floor bumped to 3.15, permits beta/RC builds, notes uv beta-build lag)

# Python Standards

1. Use modern Python (3.15+) and `uv` for all package management. Beta/RC builds are acceptable for this project — pin the exact pre-release in `.python-version` (e.g. `3.15.0b1`), since `uv` may lag behind upstream beta builds.
2. Never use `pip install` — use `uv add` or `uv sync`.
3. Require type hints on all public functions and module boundaries.
4. Use dataclasses or Pydantic models for structured data instead of loose dicts.
5. Favor explicit dependency injection over hidden globals.
6. Validate external input strictly and fail with clear errors.
7. Do not use `typing.Any`.
8. Do not use raw JSON blob patterns like `dict[str, Any]`; model concrete shapes instead.
9. Prefer module-level helpers or private methods over nested helper functions that mutate closed-over state.
10. Use domain-specific helper names rather than generic `_do` / `_handle` patterns.

## Project Layout

- Source code lives under `src/app/` (src layout).
- Tests go in `tests/`, named `test_*.py`.
- Always run `uv lock` after changing dependencies in `pyproject.toml`.
- Always commit `uv.lock` — it's the reproducibility guarantee.
