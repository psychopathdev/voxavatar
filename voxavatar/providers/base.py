"""Protocol definitions for ASR, LLM, and TTS providers.

Providers are duck-typed Protocols — any object that quacks like the right
interface works. The registry (see ``voxavatar.providers.registry``) lets
callers look up implementations by name.
"""

from __future__ import annotations

from typing import Protocol

from voxavatar.types import AudioBuffer


class ASRProvider(Protocol):
    """Synchronous speech-recognition backend."""

    name: str

    def transcribe(self, audio: AudioBuffer) -> str:
        """Return the transcript for the supplied buffer."""
        ...
