#!/usr/bin/env bash
set -euo pipefail

# Reuse the workshop environment on rebuild.
workshop_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
workshop_venv="/home/vscode/.venvs/webscraping-workshop"
cd "$workshop_root"

if [[ ! -x "$workshop_venv/bin/python" ]]; then
    mkdir -p "$(dirname "$workshop_venv")"
    python3 -m venv "$workshop_venv"
fi

"$workshop_venv/bin/python" -c 'import sys; assert sys.version_info[:2] == (3, 12), "Use Python 3.12."'
"$workshop_venv/bin/python" -m pip install --disable-pip-version-check -r requirements.txt
"$workshop_venv/bin/python" -m pip check
"$workshop_venv/bin/python" -m ipykernel install --user \
    --name webscraping-workshop \
    --display-name "Python (webscraping-workshop)"

if [[ ! -f .env ]]; then
    cp .env.example .env
fi
mkdir -p data/output

echo "Select the Python (webscraping-workshop) kernel."
