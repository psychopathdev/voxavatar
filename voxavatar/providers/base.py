"""Protocol definitions for ASR, LLM, and TTS providers.

Providers are duck-typed Protocols — any object that quacks like the right
interface works. The registry (see ``voxavatar.providers.registry``) lets
callers look up implementations by name.
"""

from __future__ import annotations

from collections.abc import Iterable, Iterator
from typing import Protocol, runtime_checkable

from voxavatar.types import AudioBuffer


@runtime_checkable
class ASRProvider(Protocol):
    """Synchronous speech-recognition backend."""

    name: str

    def transcribe(self, audio: AudioBuffer) -> str:
        """Return the transcript for the supplied buffer."""
        ...


@runtime_checkable
class LLMProvider(Protocol):
    """A chat-completion style language-model backend."""

    name: str

    def complete(self, prompt: str, history: Iterable[tuple[str, str]] = ()) -> Iterator[str]:
        """Yield token-by-token completion tokens for the prompt."""
        ...


@runtime_checkable
class TTSProvider(Protocol):
    """A text-to-speech synthesizer."""

    name: str

    def synthesize(self, text: str, sample_rate: int = 16_000) -> AudioBuffer:
        """Return synthesized audio for ``text``."""
        ...
