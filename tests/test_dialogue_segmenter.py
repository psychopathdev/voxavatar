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


def test_relaxed_mode_splits_on_comma_after_first() -> None:
    # first_strict=False lets even the first segment break on a comma.
    assert split_sentences("a, b, c", first_strict=False) == ["a,", "b,", "c"]


def test_flush_returns_trailing_text() -> None:
    seg = StreamSegmenter()
    assert seg.feed("no terminator yet") == []
    assert seg.flush() == ["no terminator yet"]

