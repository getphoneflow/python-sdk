#!/usr/bin/env bash
set -euo pipefail

uv run openapi-python-client generate \
  --url https://api.getphoneflow.com/v1/openapi.json \
  --config openapi-python-client.yaml \
  --custom-template-path templates \
  --output-path src/phoneflow/_client \
  --meta none \
  --overwrite
