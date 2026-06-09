.PHONY: install lint format type test check build clean

install:
	pip install -e .
	pip install pytest pytest-cov ruff mypy build

lint:
	ruff check .

format:
	ruff format .

type:
	mypy voxavatar tests

test:
	pytest -q --cov=voxavatar --cov-report=term-missing

check: lint type test

build:
	python -m build

clean:
	rm -rf build dist *.egg-info .pytest_cache .mypy_cache .ruff_cache htmlcov .coverage
