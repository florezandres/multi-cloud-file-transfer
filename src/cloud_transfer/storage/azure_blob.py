"""CloudStorage implementation backed by Azure Blob Storage."""

import io
import os
from typing import BinaryIO

from azure.storage.blob import ContainerClient

from .base import CloudStorage


class AzureBlobStorage(CloudStorage):
    """Azure Blob-backed storage, bound to a single container."""

    def __init__(self, container: str | None = None, client: ContainerClient | None = None) -> None:
        self.container = container or os.environ["AZURE_CONTAINER_NAME"]
        # The connection string already targets Azurite/Floci-az when running locally.
        self.client = client or ContainerClient.from_connection_string(
            os.environ["AZURE_STORAGE_CONNECTION_STRING"], self.container
        )

    def get(self, key: str) -> BinaryIO:
        # Return a BinaryIO object
        return io.BytesIO(self.client.download_blob(key).readall())

    def put(self, key: str, data: BinaryIO) -> None:
        self.client.upload_blob(key, data, overwrite=True)

    def list(self, prefix: str = "") -> list[str]:
        return [blob.name for blob in self.client.list_blobs(name_starts_prefix=prefix)]

    def delete(self, key: str) -> None:
        self.client.delete_blob(key)
