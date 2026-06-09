"""ARPABET phoneme → OVR15 viseme mapping.

Derived by hand from the Oculus Lipsync documentation and cross-checked with
the typical CMU Sphinx mappings. Where a phoneme has multiple credible
visemes (e.g. "L" sometimes maps to "nn" and sometimes to its own shape) we
pick the more visually distinctive one.
"""

from __future__ import annotations

from voxavatar.phonemes.arpabet import SIL, is_stressed, strip_stress

#: Returned for any phoneme not present in the mapping table.
UNKNOWN_VISEME: str = "sil"

#: Phoneme → OVR15 viseme name.
ARPABET_TO_OVR15: dict[str, str] = {
    # Vowels — chosen by mouth openness and lip rounding.
    "AA": "aa",  # odd      — wide open
    "AE": "aa",  # at       — open, spread
    "AH": "aa",  # hut      — neutral open
    "AO": "O",   # ought    — rounded
    "AW": "aa",  # cow      — diphthong starts open
    "AY": "aa",  # hide     — diphthong starts open
    "EH": "E",   # ed       — mid-front
    "ER": "E",   # hurt
    "EY": "E",   # ate
    "IH": "I",   # it       — high-front
    "IY": "I",   # eat
    "OW": "O",   # oat
    "OY": "O",
    "UH": "U",   # hood     — rounded
    "UW": "U",   # two
    # Consonants
    "B":  "PP",
    "P":  "PP",
    "M":  "PP",
    "F":  "FF",
    "V":  "FF",
    "TH": "TH",
    "DH": "TH",
    "T":  "DD",
    "D":  "DD",
    "N":  "DD",
    "K":  "kk",
    "G":  "kk",
    "HH": "kk",
    "CH": "CH",
    "JH": "CH",
    "SH": "CH",
    "ZH": "CH",
    "S":  "SS",
    "Z":  "SS",
    "NG": "nn",
    "L":  "nn",
    "R":  "RR",
    "Y":  "I",
    "W":  "U",
    SIL:  "sil",
}


def phoneme_to_viseme(phoneme: str) -> str:
    """Return the OVR15 viseme for an ARPABET phoneme.

    Stress markers (``AA1``, ``IH2``…) are stripped automatically.
    Unknown phonemes map to ``"sil"``.
    """
    return ARPABET_TO_OVR15.get(strip_stress(phoneme), UNKNOWN_VISEME)


def vowel_openness(phoneme: str) -> float:
    """Return how "open" a vowel is, in [0, 1].

    Stressed vowels open the mouth wider — primary/secondary stress bumps the
    intensity up by 20%. Useful as a weight when driving the OVR15 ``aa`` /
    ARKit ``jawOpen`` blendshape.
    """
    bare = strip_stress(phoneme)
    base = {
        "AA": 1.00,
        "AE": 0.90,
        "AH": 0.55,
        "AO": 0.85,
        "AW": 0.95,
        "AY": 0.85,
        "EH": 0.65,
        "ER": 0.50,
        "EY": 0.60,
        "IH": 0.45,
        "IY": 0.35,
        "OW": 0.70,
        "OY": 0.80,
        "UH": 0.45,
        "UW": 0.50,
    }.get(bare, 0.0)
    if is_stressed(phoneme):
        base = min(1.0, base * 1.2)
    return base
