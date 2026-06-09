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

from dataclasses import dataclass

from voxavatar.audio.frames import chunk, rms
from voxavatar.types import AudioBuffer

_DEFAULT_FRAME_MS = 20
_DEFAULT_THRESHOLD = 0.02
_DEFAULT_HANGOVER_FRAMES = 5  # 100ms at 20ms frames
_DEFAULT_MIN_SPEECH_MS = 100


@dataclass(frozen=True)
class VADConfig:
    """Knobs for :func:`is_speech` and :func:`iter_segments`."""

    frame_ms: int = _DEFAULT_FRAME_MS
    threshold: float = _DEFAULT_THRESHOLD
    hangover_frames: int = _DEFAULT_HANGOVER_FRAMES
    min_speech_ms: int = _DEFAULT_MIN_SPEECH_MS


def is_speech(buf: AudioBuffer, cfg: VADConfig | None = None) -> bool:
    """Return True if any frame in ``buf`` is louder than the threshold."""
    cfg = cfg or VADConfig()
    voiced_ms = 0
    for frame in chunk(buf, frame_ms=cfg.frame_ms):
        if rms(frame.samples) >= cfg.threshold:
            voiced_ms += cfg.frame_ms
            if voiced_ms >= cfg.min_speech_ms:
                return True
        else:
            voiced_ms = 0
    return False
