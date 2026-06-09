"""Events emitted by the streaming pipeline.

The pipeline is an async generator of these events. Consumers (a websocket
server, a CLI, a test) pattern-match on the type they care about.
"""

from __future__ import annotations

from dataclasses import dataclass

from voxavatar.types import AudioBuffer
from voxavatar.visemes.timeline import VisemeTimeline


@dataclass(frozen=True)
class PipelineEvent:
    """Base class for all pipeline events."""


@dataclass(frozen=True)
class TranscriptEvent(PipelineEvent):
    """ASR produced a transcript for the user's audio."""

    text: str


@dataclass(frozen=True)
class ResponseChunkEvent(PipelineEvent):
    """One sentence-sized chunk of the assistant's response."""

    text: str
    index: int


@dataclass(frozen=True)
class AudioEvent(PipelineEvent):
    """Synthesized audio for a response chunk."""

    audio: AudioBuffer
    index: int

    def __repr__(self) -> str:  # pragma: no cover - debugging aid
        return f"AudioEvent(index={self.index}, samples={len(self.audio.samples)})"


@dataclass(frozen=True)
class VisemeEvent(PipelineEvent):
    """Viseme timeline aligned with an :class:`AudioEvent` of the same index."""

    timeline: VisemeTimeline
    index: int


@dataclass(frozen=True)
class ErrorEvent(PipelineEvent):
    """A recoverable error in one stage; the pipeline keeps going."""

    stage: str
    message: str
    index: int = -1
