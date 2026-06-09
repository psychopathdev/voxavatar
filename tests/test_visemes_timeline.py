"""Tests for the viseme timeline."""

from __future__ import annotations

from voxavatar.phonemes.g2p import g2p
from voxavatar.visemes.timeline import Viseme, VisemeTimeline, build_from_phonemes


def test_sample_is_bounded() -> None:
    tl = build_from_phonemes(g2p("hello world"))
    for i in range(int(tl.duration_s * 100)):
        weights = tl.sample(i / 100.0)
        for w in weights.values():
            assert 0.0 <= w <= 1.0


def test_build_total_duration_matches_phonemes() -> None:
    phones = g2p("testing")
    tl = build_from_phonemes(phones)
    expected = sum(p.duration_s for p in phones)
    assert abs(tl.duration_s - expected) < 1e-6


def test_empty_timeline_samples_empty() -> None:
    assert VisemeTimeline().sample(0.0) == {}


def test_to_json_roundtrips_shape() -> None:
    import json

    tl = build_from_phonemes(g2p("hi"))
    data = json.loads(tl.to_json())
    assert "visemes" in data
    assert {"name", "start_s", "end_s", "intensity"} <= set(data["visemes"][0])


def test_merge_offsets_second_timeline() -> None:
    a = VisemeTimeline([Viseme("aa", 0.0, 1.0)])
    b = VisemeTimeline([Viseme("E", 0.0, 1.0)])
    merged = a.merge(b)
    assert merged.visemes[1].start_s == 1.0
    assert merged.duration_s == 2.0


def test_coarticulate_keeps_order() -> None:
    tl = build_from_phonemes(g2p("hello"))
    blended = tl.coarticulate(0.3)
    starts = [v.start_s for v in blended.visemes]
    assert starts == sorted(starts)
