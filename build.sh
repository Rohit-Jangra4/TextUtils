#!/usr/bin/env bash
set -o errexit

pip install -r textutils/requirements.txt

cd textutils

python manage.py collectstatic --no-input
python manage.py migrate