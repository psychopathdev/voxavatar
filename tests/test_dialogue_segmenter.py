"""Tests for the sentence segmenter."""

from __future__ import annotations

from voxavatar.dialogue.segmenter import StreamSegmenter, split_sentences


def test_split_on_terminators() -> None:
    assert split_sentences("Hi. Bye!") == ["Hi.", "Bye!"]


def test_first_segment_is_strict() -> None:
    # With first_strict, an early comma does NOT split the first segment.
    out = split_sentences("one, two. three", first_strict=True)
    assert out[0] == "one, two."


def test_decimal_not_split() -> None:
    assert split_sentences("pi is 3.14 today.") == ["pi is 3.14 today."]


def test_stream_emits_complete_sentences() -> None:
    seg = StreamSegmenter()
    emitted: list[str] = []
    for tok in ["Hello ", "there. ", "How ", "are ", "you?"]:
        emitted.extend(seg.feed(tok))
    emitted.extend(seg.flush())
    assert emitted == ["Hello there.", "How are you?"]
