"""Tests for the ARKit CSV exporter."""

from __future__ import annotations

import csv
import io

from voxavatar.phonemes.g2p import g2p
from voxavatar.visemes.arkit import to_arkit_frames, write_arkit_csv
from voxavatar.visemes.sets import ARKIT_MOUTH_BLENDSHAPES
from voxavatar.visemes.timeline import build_from_phonemes


def test_csv_columns_match_arkit_names() -> None:
    tl = build_from_phonemes(g2p("hello"))
    out = io.StringIO()
    write_arkit_csv(tl, out, fps=30)
    out.seek(0)
    header = next(csv.reader(out))
    assert header[:2] == ["frame", "time_s"]
    assert header[2:] == list(ARKIT_MOUTH_BLENDSHAPES)


def test_frames_count_matches_fps() -> None:
    tl = build_from_phonemes(g2p("hello world"))
    frames = to_arkit_frames(tl, fps=30)
    assert len(frames) == max(1, int(tl.duration_s * 30))


def test_weights_never_exceed_one() -> None:
    tl = build_from_phonemes(g2p("aa aa aa"))
    for frame in to_arkit_frames(tl, jaw_scale=3.0):
        for w in frame.values():
            assert w <= 1.0
