"""Exceptions raised by voxavatar."""

from __future__ import annotations


class VoxavatarError(Exception):
    """Base class for all voxavatar errors."""


class ProviderNotFound(VoxavatarError, LookupError):
    """Raised when a requested provider name is not in the registry."""


class DuplicateProvider(VoxavatarError, ValueError):
    """Raised when a provider name collides with one already registered."""


class AudioFormatError(VoxavatarError, ValueError):
    """Raised when audio data does not match the expected format."""
