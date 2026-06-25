"""Self-test — runs with `python -m pytest`."""

# ruff: noqa: S101  # assert is fine in tests


def test_import() -> None:
    import app

    assert app.__version__ == "0.1.0"
