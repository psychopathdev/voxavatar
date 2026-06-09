"""ARKit blendshape exporter.

Walks a :class:`VisemeTimeline` and produces per-frame ARKit blendshape
weights — the same 52-name dictionary you'd see coming out of
``ARFaceAnchor`` on iOS. The output is mouth/jaw only; the upper-face
shapes (eye blink, brows, cheeks) are left at zero so a downstream
animator can drive them separately.
"""

from __future__ import annotations

import csv
from typing import TextIO

from voxavatar.visemes.sets import ARKIT_MOUTH_BLENDSHAPES
from voxavatar.visemes.timeline import VisemeTimeline

#: How each OVR15 viseme drives the ARKit mouth blendshapes.
#: Only non-zero contributions are listed.
_OVR15_TO_ARKIT: dict[str, dict[str, float]] = {
    "sil": {},
    "PP":  {"mouthClose": 1.00, "mouthPressLeft": 0.30, "mouthPressRight": 0.30},
    "FF":  {"mouthRollLower": 0.60, "mouthRollUpper": 0.20, "mouthFunnel": 0.20},
    "TH":  {"jawOpen": 0.20, "mouthRollLower": 0.10},
    "DD":  {"jawOpen": 0.20, "mouthStretchLeft": 0.10, "mouthStretchRight": 0.10},
    "kk":  {"jawOpen": 0.25, "mouthDimpleLeft": 0.10, "mouthDimpleRight": 0.10},
    "CH":  {"mouthFunnel": 0.50, "mouthPucker": 0.30, "jawOpen": 0.15},
    "SS":  {"mouthStretchLeft": 0.50, "mouthStretchRight": 0.50, "jawOpen": 0.10},
    "nn":  {"jawOpen": 0.20, "mouthShrugUpper": 0.10},
    "RR":  {"mouthPucker": 0.40, "mouthFunnel": 0.30, "jawOpen": 0.20},
    "aa":  {"jawOpen": 0.80, "mouthLowerDownLeft": 0.30, "mouthLowerDownRight": 0.30},
    "E":   {"jawOpen": 0.40, "mouthStretchLeft": 0.30, "mouthStretchRight": 0.30},
    "I":   {"mouthStretchLeft": 0.50, "mouthStretchRight": 0.50, "jawOpen": 0.20},
    "O":   {"mouthFunnel": 0.70, "mouthPucker": 0.40, "jawOpen": 0.50},
    "U":   {"mouthPucker": 0.80, "mouthFunnel": 0.40, "jawOpen": 0.20},
}


def to_arkit_frames(timeline: VisemeTimeline, fps: int = 60) -> list[dict[str, float]]:
def to_arkit_frames(
    timeline: VisemeTimeline, fps: int = 60, jaw_scale: float = 1.0
) -> list[dict[str, float]]:
    """Sample ``timeline`` at ``fps`` and return per-frame ARKit weights.

    ``jaw_scale`` amplifies the ``jawOpen`` channel — open vowels already carry
    a higher sampled weight (see ``vowel_openness``), and a scale > 1 lets rigs
    with a conservative jaw range still read as fully open on ``aa`` / ``O``.
    """
    if fps <= 0:
        raise ValueError("fps must be positive")
    n_frames = max(1, int(timeline.duration_s * fps))
    frames: list[dict[str, float]] = []
    for i in range(n_frames):
        t = i / float(fps)
        weights: dict[str, float] = {}
        for name, w in timeline.sample(t).items():
            contrib = _OVR15_TO_ARKIT.get(name, {})
            for bs, base in contrib.items():
                scale = jaw_scale if bs == "jawOpen" else 1.0
                weights[bs] = min(1.0, weights.get(bs, 0.0) + base * w * scale)
        frames.append(weights)
    return frames


def write_arkit_csv(timeline: VisemeTimeline, fp: TextIO, fps: int = 60) -> None:
    """Write a per-frame ARKit CSV ready for Unity / Unreal import.

    Columns: ``frame, time_s, <blendshape>...`` — one row per frame.
    Unused blendshapes are written as 0.0 so the column count is stable.
    """
    cols = ["frame", "time_s", *ARKIT_MOUTH_BLENDSHAPES]
    w = csv.writer(fp)
    w.writerow(cols)
    for i, frame in enumerate(to_arkit_frames(timeline, fps=fps)):
        row: list[float | int] = [i, i / float(fps)]
        row.extend(round(frame.get(bs, 0.0), 4) for bs in ARKIT_MOUTH_BLENDSHAPES)
        w.writerow(row)
