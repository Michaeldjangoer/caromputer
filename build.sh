#!/usr/bin/env bash
# Render build script for the Caromputer Django web service.
set -euo pipefail

python -m pip install -r requirements.txt
python manage.py collectstatic --no-input
python manage.py migrate --noinput
