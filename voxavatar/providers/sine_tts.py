"""``SineTTS`` — a phoneme-aware sine-wave synthesizer.

Not pleasant to listen to, but deterministic and dependency-free. The point
is to produce *something* with realistic timing and formant-like structure
so the rest of the pipeline can be exercised offline.
"""

from __future__ import annotations

import math

from voxavatar.phonemes.g2p import g2p
from voxavatar.providers.registry import register
from voxavatar.types import AudioBuffer


@register("sine_tts")
class SineTTS:
    name = "sine_tts"

    def __init__(self, base_freq: float = 180.0) -> None:
        self.base_freq = base_freq

    def synthesize(self, text: str, sample_rate: int = 16_000) -> AudioBuffer:
        phonemes = g2p(text)
        samples: list[int] = []
        phase = 0.0
        for ph in phonemes:
            freq = self.base_freq if ph.symbol != "SIL" else 0.0
            n = int(ph.duration_s * sample_rate)
            for _ in range(n):
                if freq > 0:
                    samples.append(int(8000 * math.sin(phase)))
                    phase += 2 * math.pi * freq / sample_rate
                else:
                    samples.append(0)
        return AudioBuffer(samples=tuple(samples), sample_rate=sample_rate)
