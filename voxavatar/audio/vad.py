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

from collections.abc import Iterator
from dataclasses import dataclass

from voxavatar.audio.frames import iter_chunks, rms
from voxavatar.types import AudioBuffer, SpeechEvent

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
    for frame in iter_chunks(buf, frame_ms=cfg.frame_ms):
        if rms(frame.samples) >= cfg.threshold:
            voiced_ms += cfg.frame_ms
            if voiced_ms >= cfg.min_speech_ms:
                return True
        else:
            voiced_ms = 0
    return False


def iter_segments(buf: AudioBuffer, cfg: VADConfig | None = None) -> Iterator[SpeechEvent]:
    """Yield contiguous speech segments from ``buf``.

    Voiced frames separated by ≤ ``hangover_frames`` of silence are joined.
    Segments shorter than ``min_speech_ms`` are dropped.
    """
    cfg = cfg or VADConfig()
    frame_s = cfg.frame_ms / 1000.0
    in_speech = False
    seg_start = 0.0
    silence = 0
    frame_idx = 0
    for frame in iter_chunks(buf, frame_ms=cfg.frame_ms):
        loud = rms(frame.samples) >= cfg.threshold
        t = frame_idx * frame_s
        if loud:
            if not in_speech:
                in_speech = True
                seg_start = t
            silence = 0
        elif in_speech:
            silence += 1
            if silence > cfg.hangover_frames:
                end = (frame_idx - silence + 1) * frame_s
                if (end - seg_start) * 1000 >= cfg.min_speech_ms:
                    yield SpeechEvent(start_s=seg_start, end_s=end)
                in_speech = False
                silence = 0
        frame_idx += 1
    if in_speech:
        end = frame_idx * frame_s
        if (end - seg_start) * 1000 >= cfg.min_speech_ms:
            yield SpeechEvent(start_s=seg_start, end_s=end)


def record_speech(buf: AudioBuffer, cfg: VADConfig | None = None) -> AudioBuffer:
    """Return the audio between the first and last detected speech segments.

    A convenience around :func:`iter_segments` for the common "trim the
    silence around an utterance" case. Returns an empty buffer if no speech
    is found.
    """
    segments = list(iter_segments(buf, cfg))
    if not segments:
        return AudioBuffer(samples=(), sample_rate=buf.sample_rate)
    start = int(segments[0].start_s * buf.sample_rate)
    end = int(segments[-1].end_s * buf.sample_rate)
    return AudioBuffer(samples=buf.samples[start:end], sample_rate=buf.sample_rate)
