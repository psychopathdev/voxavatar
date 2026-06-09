#!/usr/bin/env bash
# Run the full local quality gate: lint, format check, type-check, tests.
set -euo pipefail
cd "$(dirname "$0")/.."

echo "==> ruff check"
ruff check .

echo "==> ruff format --check"
ruff format --check .

echo "==> mypy"
mypy voxavatar tests

echo "==> pytest"
pytest -q --cov=voxavatar --cov-report=term-missing

echo "all green ✔"
