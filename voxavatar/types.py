"""Common dataclasses and type aliases used across voxavatar."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class AudioBuffer:
    """A buffer of mono 16-bit PCM samples.

    ``samples`` is a tuple of signed-16-bit ints in the range [-32768, 32767].
    ``sample_rate`` is in Hz.
    """

    samples: tuple[int, ...]
    sample_rate: int

    @property
    def duration_s(self) -> float:
        return len(self.samples) / float(self.sample_rate) if self.sample_rate else 0.0
