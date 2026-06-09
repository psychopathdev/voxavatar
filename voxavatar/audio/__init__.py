"""Audio utilities — VAD, framing, resampling, WAV I/O."""

from __future__ import annotations

from voxavatar.audio.frames import chunk, rms
from voxavatar.audio.resample import resample
from voxavatar.audio.vad import VADConfig, is_speech, iter_segments, record_speech
from voxavatar.audio.wav import read_wav, write_wav

__all__ = [
    "VADConfig",
    "chunk",
    "is_speech",
    "iter_segments",
    "read_wav",
    "record_speech",
    "resample",
    "rms",
    "write_wav",
]
