"""Tests for the rule-based G2P."""

from __future__ import annotations

from voxavatar.phonemes.g2p import g2p, g2p_word


def test_known_word_hello() -> None:
    assert g2p_word("hello") == ["HH", "EH", "L", "OW"]


def test_digraph_sh() -> None:
    # "ship" -> SH IH P (digraph collapses to one phoneme).
    phones = g2p_word("ship")
    assert phones[0] == "SH"
    assert "S" not in phones[1:]


def test_silent_e() -> None:
    # "bake" drops the trailing silent e.
    assert g2p_word("bake")[-1] != "EH"


def test_unknown_word_still_phonemized() -> None:
    assert g2p_word("xyzzy")  # non-empty


def test_g2p_inserts_sil_between_words() -> None:
    syms = [p.symbol for p in g2p("hi there")]
    assert "SIL" in syms


def test_contraction_expanded() -> None:
    syms = [p.symbol for p in g2p("don't")]
    # "do not" -> includes the N from "not".
    assert "N" in syms
