"""Copies objects between two CloudStorage backends, key by key."""

from .storage.base import CloudStorage


def transfer(src: CloudStorage, dest: CloudStorage, key: str) -> None:
    """Copy a single object from `src` to `dest`, streaming directly so the
    whole file never has to sit in memory at once."""
    dest.put(key, src.get(key))


def transfer_prefix(src: CloudStorage, dest: CloudStorage, prefix: str = "") -> list[str]:
    """Copy every object under `prefix` from `src` to `dest`.

    Returns the keys that were transferred.
    """
    keys = src.list(prefix)
    for key in keys:
        transfer(src, dest, key)
    return keys
