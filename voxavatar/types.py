"""Common dataclasses and type aliases used across voxavatar."""

from __future__ import annotations

from dataclasses import dataclass
from typing import TypeAlias

#: A single PCM sample (signed 16-bit).
Sample: TypeAlias = int
#: A monotonic timestamp in seconds since the start of an utterance.
Seconds: TypeAlias = float
#: A floating-point weight in [0, 1].
Weight: TypeAlias = float


@dataclass(frozen=True)
class AudioBuffer:
    """A buffer of mono 16-bit PCM samples.

    ``samples`` is a tuple of signed-16-bit ints in the range [-32768, 32767].
    ``sample_rate`` is in Hz.
    """

    samples: tuple[Sample, ...]
    sample_rate: int

    @property
    def duration_s(self) -> Seconds:
        return len(self.samples) / float(self.sample_rate) if self.sample_rate else 0.0


@dataclass(frozen=True)
class SpeechEvent:
    """A detected speech segment, in time relative to its source buffer."""

    start_s: Seconds
    end_s: Seconds

    @property
    def duration_s(self) -> Seconds:
        return self.end_s - self.start_s


@dataclass(frozen=True)
class TextEvent:
    """A piece of text emitted by an ASR or LLM stage."""

    text: str
    is_final: bool = True
