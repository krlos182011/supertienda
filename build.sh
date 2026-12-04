#!/usr/bin/env bash
set -o errexit

pip install -r requirements.txt

python manage.py collectstatic --no-input --settings=supertienda.settings.prod
python manage.py migrate --settings=supertienda.settings.prod
python manage.py createsuperuser --noinput --settings=supertienda.settings.prod || true