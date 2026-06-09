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

#: Rough first-formant (F1) frequencies for the OVR15 vowel visemes.
#: Real formant values vary by speaker, but these give each vowel a
#: distinguishable timbre so the output is at least informative.
_VOWEL_F1: dict[str, float] = {
    "aa": 730.0,
    "E": 530.0,
    "I": 270.0,
    "O": 570.0,
    "U": 300.0,
}


@register("sine_tts")
class SineTTS:
    name = "sine_tts"

    def __init__(self, base_freq: float = 180.0) -> None:
        self.base_freq = base_freq

    def synthesize(self, text: str, sample_rate: int = 16_000) -> AudioBuffer:
        from voxavatar.visemes.mapping import phoneme_to_viseme

        phonemes = g2p(text)
        samples: list[int] = []
        phase = 0.0
        for ph in phonemes:
            viseme = phoneme_to_viseme(ph.symbol)
            # Vowel formant; SIL is silent; consonants get the carrier.
            if viseme in _VOWEL_F1:
                freq = _VOWEL_F1[viseme]
            elif ph.symbol == "SIL":
                freq = 0.0
            else:
                freq = self.base_freq
            n = int(ph.duration_s * sample_rate)
            for _ in range(n):
                if freq > 0:
                    samples.append(int(8000 * math.sin(phase)))
                    phase += 2 * math.pi * freq / sample_rate
                else:
                    samples.append(0)
        return AudioBuffer(samples=tuple(samples), sample_rate=sample_rate)
