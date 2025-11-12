#!/usr/bin/env bash
set -e
# Carrega env se existir
if [ -f ".env" ]; then
  export $(grep -v '^#' .env | xargs)
fi
# Sobe a aplicação
exec flask --app app:create_app run --host=0.0.0.0 --port=5000
