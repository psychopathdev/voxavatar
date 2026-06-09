"""Energy-based voice activity detection.

Real implementation lands in the audio phase.
"""

from __future__ import annotations


def is_speech(_samples: tuple[int, ...], _sample_rate: int) -> bool:  # pragma: no cover
    raise NotImplementedError
