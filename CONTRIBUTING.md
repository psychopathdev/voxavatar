# Contributing

Thanks for your interest in voxavatar!

## Development setup

```bash
git clone https://github.com/psychopathdev/voxavatar
cd voxavatar
python -m venv .venv && source .venv/bin/activate
pip install -e .
pip install pytest pytest-cov ruff mypy pre-commit
pre-commit install
```

## Before you open a PR

- `ruff check .` and `ruff format .` — lint + format must be clean.
- `mypy voxavatar tests` — the project is `strict` and stays that way.
- `pytest -q` — all tests green; add tests for new behaviour.
- Keep the **core dependency-free**. New runtime dependencies belong behind a
  provider adapter or an optional extra, not in `voxavatar/`.

## Commit style

Small, focused commits with a clear subject line are appreciated.
Conventional-commit prefixes (`feat:`, `fix:`, `docs:` …) are nice but not
required.
