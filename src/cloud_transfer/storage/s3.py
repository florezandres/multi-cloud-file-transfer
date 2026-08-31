"""CloudStorage implementation backed by AWS S3."""

import os
from typing import BinaryIO

import boto3

from .base import CloudStorage


class S3Storage(CloudStorage):
    """S3-backed storage, bound to a single bucket."""

    def __init__(self, bucket: str | None = None, client=None) -> None:
        self.bucket = bucket or os.environ["AWS_BUCKET_NAME"]
        # endpoint_url lets this point at Floci (local S3 emulator) instead of real AWS.
        self.client = client or boto3.client(
            "s3", endpoint_url=os.environ.get("AWS_ENDPOINT_URL")
        )

    def get(self, key: str) -> BinaryIO:
        return self.client.get_object(Bucket=self.bucket, Key=key)["Body"]

    def put(self, key: str, data: BinaryIO) -> None:
        self.client.upload_fileobj(data, self.bucket, key)

    def list(self, prefix: str = "") -> list[str]:
        keys: list[str] = []
        paginator = self.client.get_paginator("list_objects_v2")
        for page in paginator.paginate(Bucket=self.bucket, Prefix=prefix):
            keys.extend(obj["Key"] for obj in page.get("Contents", []))
        return keys

    def delete(self, key: str) -> None:
        self.client.delete_object(Bucket=self.bucket, Key=key)
