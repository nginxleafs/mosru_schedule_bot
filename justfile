venv := ".venv"
python := venv + "/bin/python"
pip := venv + "/bin/pip"

default:
    @just --list

ensure-venv:
    @if [ ! -x "{{python}}" ]; then \
        echo "Creating virtual environment {{venv}}..."; \
        python3 -m venv "{{venv}}"; \
    fi

install: ensure-venv
    {{python}} -m pip install --upgrade pip
    {{pip}} install -r requirements.txt

run: ensure-venv
    {{python}} src/main.py
