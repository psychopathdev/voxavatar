"""Registry of named providers (ASR, LLM, TTS).

Backends register themselves with a string name; downstream code looks them
up via :func:`get`. The registry is global on purpose — providers are
process-wide singletons in practice.
"""

from __future__ import annotations

from collections.abc import Callable
from typing import Any, TypeVar

from voxavatar.exceptions import DuplicateProvider, ProviderNotFound

T = TypeVar("T")

_PROVIDERS: dict[str, Any] = {}


def register(name: str) -> Callable[[type[T]], type[T]]:
    """Class decorator: register an instance class under ``name``."""

    def decorator(cls: type[T]) -> type[T]:
        if name in _PROVIDERS:
            raise DuplicateProvider(f"provider {name!r} already registered")
        _PROVIDERS[name] = cls
        return cls

    return decorator


def get(name: str) -> Any:
    """Look up a previously-registered provider class."""
    try:
        return _PROVIDERS[name]
    except KeyError as exc:
        raise ProviderNotFound(name) from exc


def list_providers() -> list[str]:
    """Return the names of every registered provider, sorted alphabetically."""
    return sorted(_PROVIDERS)


# Friendlier public aliases re-exported from the package root.
register_provider = register
get_provider = get
