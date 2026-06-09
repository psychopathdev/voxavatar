"""Tests for the phoneme -> viseme mapping."""

from __future__ import annotations

from voxavatar.phonemes.arpabet import ALL_PHONEMES
from voxavatar.visemes.mapping import phoneme_to_viseme, vowel_openness
from voxavatar.visemes.sets import OVR15


def test_every_phoneme_maps_to_a_valid_viseme() -> None:
    for ph in ALL_PHONEMES:
        assert phoneme_to_viseme(ph) in OVR15


def test_unknown_phoneme_is_silent() -> None:
    assert phoneme_to_viseme("ZZZ") == "sil"


def test_stress_is_stripped() -> None:
    assert phoneme_to_viseme("AA1") == phoneme_to_viseme("AA")


def test_vowel_openness_ordering() -> None:
    # 'AA' (father) is more open than 'IY' (eat).
    assert vowel_openness("AA") > vowel_openness("IY")


def test_consonant_has_zero_openness() -> None:
    assert vowel_openness("S") == 0.0


def test_stress_increases_openness() -> None:
    assert vowel_openness("AA1") >= vowel_openness("AA")
