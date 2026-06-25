# Authorship
- 2026-06-19 23:53 — agent: GLM-5.2 (added provenance header; document content predates this standard)

# Testing Standards

1. Add unit tests for domain logic and boundary behavior.
2. Add regression tests for every production bug fix.
3. Keep tests deterministic where possible.
4. Diagnose the real cause of a failing test before changing code or tests.
5. Do not weaken contracts or mask failures just to get tests passing.
6. Keep test code to the same clarity and maintainability bar as production code.

## Coverage

- Coverage is enforced via `pytest-cov` (configured in `pyproject.toml`).
- Run `uv run pytest` — coverage is included by default.

## Test Organization

- Tests live in `tests/`, named `test_*.py`.
- Keep test artifacts (fixtures, data) separate from test logic.
