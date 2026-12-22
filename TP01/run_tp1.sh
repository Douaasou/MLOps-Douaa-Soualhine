#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"

# MLflow emits Unicode characters when printing run links.
export PYTHONIOENCODING=utf-8

if [ -f .venv/Scripts/python.exe ]; then
    PYTHON_TP=".venv/Scripts/python.exe"
else
    PYTHON_TP=".venv/bin/python"
fi

"$PYTHON_TP" donnees.py
for p in '100 4' '200 8' '300 12' '500 16' '600 24'; do
    read -r arbres profondeur <<< "$p"
    "$PYTHON_TP" src/train.py "$arbres" "$profondeur"
done
echo 'TP1 termine - consultez http://127.0.0.1:5000'
