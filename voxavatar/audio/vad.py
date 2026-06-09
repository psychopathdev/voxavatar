"""Energy-based voice activity detection.

A small frame-based VAD: split the input into 20ms frames, compute RMS energy,
and flag any frame above ``threshold`` as speech. A "hangover" keeps adjacent
voiced frames joined into a single segment so that brief consonant gaps don't
shatter an utterance.

The threshold defaults to 0.02 (≈ -34 dBFS) which works well for typical
microphone input with a small amount of background noise. Pass a higher value
for noisier environments.
"""

from __future__ import annotations

from voxavatar.audio.frames import chunk, rms
from voxavatar.types import AudioBuffer

_DEFAULT_FRAME_MS = 20
_DEFAULT_THRESHOLD = 0.02
_DEFAULT_HANGOVER_FRAMES = 5  # 100ms at 20ms frames


def is_speech(buf: AudioBuffer, threshold: float = _DEFAULT_THRESHOLD) -> bool:
    """Return True if any 20ms frame in ``buf`` is louder than ``threshold``."""
    for frame in chunk(buf, frame_ms=_DEFAULT_FRAME_MS):
        if rms(frame.samples) >= threshold:
            return True
    return False
