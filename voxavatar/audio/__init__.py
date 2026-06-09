"""Audio utilities — VAD, framing, resampling, WAV I/O."""

from __future__ import annotations

from voxavatar.audio.frames import iter_chunks, rms
from voxavatar.audio.resample import resample
from voxavatar.audio.vad import VADConfig, is_speech, iter_segments, record_speech
from voxavatar.audio.wav import read_wav, write_wav

__all__ = [
    "VADConfig",
    "is_speech",
    "iter_chunks",
    "iter_segments",
    "read_wav",
    "record_speech",
    "resample",
    "rms",
    "write_wav",
]
