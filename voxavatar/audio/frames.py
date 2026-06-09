"""Frame/chunk helpers — slice audio into fixed-duration windows."""

from __future__ import annotations

import math
from collections.abc import Iterator, Sequence

from voxavatar.types import AudioBuffer


def iter_chunks(buf: AudioBuffer, frame_ms: int = 20, overlap_ms: int = 0) -> Iterator[AudioBuffer]:
    """Yield fixed-duration sub-buffers from ``buf``.

    The final chunk may be shorter than ``frame_ms`` if the buffer does not
    divide evenly. ``overlap_ms`` causes consecutive chunks to share samples,
    which is helpful for STFT-style analysis windows.
    """
    if frame_ms <= 0:
        raise ValueError("frame_ms must be positive")
    if not 0 <= overlap_ms < frame_ms:
        raise ValueError("overlap_ms must be in [0, frame_ms)")
    win = max(1, (buf.sample_rate * frame_ms) // 1000)
    hop = max(1, (buf.sample_rate * (frame_ms - overlap_ms)) // 1000)
    n = len(buf.samples)
    for start in range(0, n, hop):
        yield AudioBuffer(samples=buf.samples[start : start + win], sample_rate=buf.sample_rate)
        if start + win >= n:
            return


def rms(samples: Sequence[int]) -> float:
    """Root-mean-square of a sample window, normalized to [0, 1].

    Useful as a cheap proxy for "loudness" — see :mod:`voxavatar.audio.vad`.
    """
    if not samples:
        return 0.0
    s = sum(x * x for x in samples) / len(samples)
    return math.sqrt(s) / 32768.0
