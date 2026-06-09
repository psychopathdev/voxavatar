"""Tests for the conversation session."""

from __future__ import annotations

from voxavatar.dialogue.session import Session


def test_turn_history_accumulates() -> None:
    s = Session()
    s.add_user("hi")
    s.set_assistant("hello")
    s.add_user("bye")
    s.set_assistant("goodbye")
    assert s.history_pairs() == [("hi", "hello"), ("bye", "goodbye")]


def test_max_history_truncates() -> None:
    s = Session(max_history=2)
    for i in range(5):
        s.add_user(f"u{i}")
    assert len(s.turns) == 2
    assert s.turns[0].user == "u3"


def test_context_pairs_limit() -> None:
    s = Session()
    for i in range(5):
        s.add_user(f"u{i}")
        s.set_assistant(f"a{i}")
    assert len(s.context_pairs(limit=2)) == 2


def test_barge_in_flag() -> None:
    s = Session()
    s.add_user("hi")
    assert s.is_cancelled() is False
    s.cancel_current_turn()
    assert s.is_cancelled() is True
    s.add_user("next")  # resets
    assert s.is_cancelled() is False


def test_transcript_includes_system_prompt() -> None:
    s = Session().with_system_prompt("be nice")
    s.add_user("hi")
    s.set_assistant("hello")
    text = s.transcript()
    assert "[system] be nice" in text
    assert "[assistant] hello" in text
