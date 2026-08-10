#!/usr/bin/env bash
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR/../.."

if [ ! -f .env ]; then
  echo "No .env found, creating one from .env.example..."
  cp .env.example .env
fi

echo "Loading environment..."
set -a
source .env
set +a

echo "Starting Floci..."
docker compose up -d

echo "Creating buckets..."
aws s3 mb s3://aws-bucket

echo "Azure container"
az storage container create --name azure-container --connection-string "$AZURE_STORAGE_CONNECTION_STRING"

echo "Uploading sample data..."
aws s3 cp sample-data/windows-vista.mp4 s3://aws-bucket/windows-vista.mp4
aws s3 ls s3://aws-bucket