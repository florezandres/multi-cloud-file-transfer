# Multi-Cloud File Transfer

A multi-cloud project to move files and objects between providers (currently AWS S3 and Azure Blob Storage) through a single, provider-agnostic interface, with a local infrastructure stack to develop and test against.

## Status

This is a work in progress.

## Why this project

Companies that rely on a single cloud provider for storage take several risks: vendor lock-in, exposure to a single provider's outages or sudden pricing changes, and difficulty meeting data residency or disaster-recovery requirements that call for keeping copies in more than one place. Migrating between providers, or replicating data across them, is a common need but usually means writing one-off scripts tied to a specific SDK.

This project addresses that by defining one storage interface that AWS S3 and Azure Blob Storage both implement, so the same transfer logic works regardless of where the data starts or ends up. The goal is a foundation that could support cloud-to-cloud migrations, cross-cloud backups, or multi-cloud redundancy without rewriting transfer logic per each provider.

## What's there so far

- `CloudStorage`: an abstract base class (`src/cloud_transfer/storage/base.py`) defining a minimal interface (`get`, `put`, `list`, `delete`) that any storage backend implements.
- `S3Storage`: an implementation backed by AWS S3 / boto3 (`src/cloud_transfer/storage/s3.py`). Supports a custom endpoint URL so it can point at a local S3-compatible emulator instead of real AWS.
- `AzureBlobStorage`: an implementation backed by Azure Blob Storage (`src/cloud_transfer/storage/azure_blob.py`).
- `transfer` and `transfer_prefix` (`src/cloud_transfer/transfer.py`): copy a single object, or every object under a prefix, from one `CloudStorage` backend to another, streaming the data directly.
- A local infrastructure stack, defined in `docker-compose.yml`, that runs Floci (an S3-compatible emulator) and Floci-az (an Azure Blob emulator), so the full transfer flow can be developed and tested without touching real cloud accounts.
- `src/scripts/init_env.sh`: an environment setup script that loads `.env`, brings up the local infrastructure with Docker Compose, creates a test bucket in AWS and a container in Azure, and uploads sample data through the AWS and Azure CLIs so there is data ready to transfer.
- IAM policy examples for both clouds under `infra/policies/`, showing the minimum permissions needed to read, write, delete, and list objects in the transfer bucket/container. These document what a real deployment would need to grant, beyond the open access used locally.

## What's missing

- Automated tests.
- A dedicated CLI entry point for running transfers (right now transfers are driven from Python, calling `transfer` / `transfer_prefix` directly).
- Retry logic and error handling around network/API failures.
- Packaging/publishing setup beyond the bare `pyproject.toml`.
- Support for large files (the current Azure download path buffers the whole object in memory).
- Documentation of the required environment variables beyond `.env.example`.

## Project layout

```
src/cloud_transfer/
  storage/
    base.py        # CloudStorage interface
    s3.py           # AWS S3 backend
    azure_blob.py   # Azure Blob backend
  transfer.py       # copy operations between two backends
src/scripts/
  init_env.sh       # local infrastructure and environment setup
infra/policies/
  aws/              # example IAM policy
  azure/            # example custom role
docker-compose.yml  # local Floci (AWS) and Floci-az (Azure) emulators
.env.example        # required environment variables
```

## Local development

1. Copy `.env.example` to `.env` and adjust values if needed.
2. Run `src/scripts/init_env.sh`. This starts the local Floci/Floci-az stack with Docker Compose, creates a test bucket and container, and uploads sample data using the AWS and Azure CLIs.
3. From Python, use `S3Storage` and `AzureBlobStorage` directly, or call `transfer` / `transfer_prefix` to copy objects between them, pointing at the bucket and container created above.

## Requirements

- Python 3.10+
- Docker (for the local Floci/Floci-az infrastructure)
- AWS CLI and Azure CLI (used by `init_env.sh`)