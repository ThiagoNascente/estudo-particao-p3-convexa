#!/bin/sh
set -eu

cd -- "$(dirname -- "$0")"
if [ ! -x .venv/bin/python ]; then
    python3 -m venv .venv
fi
mkdir -p sandbox
.venv/bin/python -m pip install --disable-pip-version-check -r requirements.txt
exec .venv/bin/python -m laboratorio "$@"
