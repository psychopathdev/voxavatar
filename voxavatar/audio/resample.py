"""Linear-interpolation resampler for mono PCM16 audio.

Not high quality, but adequate for VAD/feature extraction and small enough to
fit in pure stdlib. For high-fidelity TTS output, callers should resample with
a dedicated tool such as sox or libsamplerate.
"""

from __future__ import annotations

from voxavatar.types import AudioBuffer


def resample(buf: AudioBuffer, target_rate: int) -> AudioBuffer:
    """Linearly resample ``buf`` to ``target_rate``."""
    if target_rate <= 0:
        raise ValueError("target_rate must be positive")
    if target_rate == buf.sample_rate or not buf.samples:
        return buf  # nothing to do
    src = buf.samples
    n_out = int(len(src) * target_rate / buf.sample_rate)
    ratio = (len(src) - 1) / max(1, n_out - 1) if n_out > 1 else 0.0
    out: list[int] = []
    for i in range(n_out):
        x = i * ratio
        lo = int(x)
        hi = min(lo + 1, len(src) - 1)
        frac = x - lo
        out.append(int(src[lo] * (1.0 - frac) + src[hi] * frac))
    return AudioBuffer(samples=tuple(out), sample_rate=target_rate)
