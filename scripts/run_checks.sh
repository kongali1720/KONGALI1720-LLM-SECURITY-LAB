#!/usr/bin/env bash
set -Eeuo pipefail

python -m ruff check src tests
python -m pytest -q
python -m bandit -q -r src

echo "[SUCCESS] Local quality checks completed."
