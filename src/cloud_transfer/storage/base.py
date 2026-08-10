from abc import ABC, abstractmethod
from typing import BinaryIO


class CloudStorage(ABC):
    """Provider-agnostic storage interface. A bucket/container is bound at
    construction time; every method below operates on a single object key
    within it, so callers never need to know which cloud they're talking to.
    """

    @abstractmethod
    def get(self, key: str) -> BinaryIO:
        """Return a readable binary stream for the object at `key`."""

    @abstractmethod
    def put(self, key: str, data: BinaryIO) -> None:
        """Write `data`, read as a binary stream, to the object at `key`."""

    @abstractmethod
    def list(self, prefix: str = "") -> list[str]:
        """Return keys matching `prefix`."""

    @abstractmethod
    def delete(self, key: str) -> None:
        """Delete the object at `key`."""
