# Multi Cloud File Transfer
cloud-transfer/
├── src/
│   └── cloud_transfer/
│       ├── __init__.py
│       ├── storage/
│       │   ├── __init__.py
│       │   ├── base.py          # CloudStorage protocol/ABC
│       │   ├── s3.py            # S3Storage implementation
│       │   └── azure_blob.py    # AzureBlobStorage implementation
│       ├── transfer.py          # Transfer class: copy_once(), later sync()
│       └── cli.py               # CLI entrypoint (argparse/click/typer)
├── tests/
│   ├── test_s3_storage.py
│   ├── test_azure_storage.py
│   └── test_transfer.py
├── docker-compose.yml           # Floci services (aws + azure) for local dev
├── .env.example                 # placeholder vars for both providers, no secrets
├── .env.local                   # gitignored — real values for local Floci run
├── pyproject.toml               # or requirements.txt, your call
├── .gitignore
└── README.md