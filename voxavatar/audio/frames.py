"""Frame/chunk helpers — slice audio into fixed-duration windows."""

from __future__ import annotations

from collections.abc import Iterator

from voxavatar.types import AudioBuffer


def chunk(buf: AudioBuffer, frame_ms: int = 20) -> Iterator[AudioBuffer]:
    """Yield fixed-duration sub-buffers from ``buf``.

    The final chunk may be shorter than ``frame_ms`` if the buffer does not
    divide evenly.
    """
    if frame_ms <= 0:
        raise ValueError("frame_ms must be positive")
    step = max(1, (buf.sample_rate * frame_ms) // 1000)
    for start in range(0, len(buf.samples), step):
        yield AudioBuffer(
            samples=buf.samples[start : start + step],
            sample_rate=buf.sample_rate,
        )
