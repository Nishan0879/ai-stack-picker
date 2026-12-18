#!/usr/bin/env bash
# Installs the starter in a fresh virtual env and runs its offline tests.
# Usage: bash scripts/check.sh <project-folder>
set -euo pipefail
DIR="${1:-.}"
cd "$DIR"
python3 -m venv .venv
. .venv/bin/activate
pip install -q -r requirements.txt
PYDANTIC_AI_NO_BANNER=1 PYDANTIC_AI_NO_VERSION_CHECK=1 python -m pytest -q
