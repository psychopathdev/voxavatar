"""Viseme set constants.

We support two viseme inventories:

- **OVR15** (the default) — the 15 mouth shapes used by the Oculus Lipsync
  SDK and most off-the-shelf game engine avatars.
- **ARKit** — the 52 blendshapes from Apple's ARKit ``ARFaceAnchor``.
  Only the mouth/jaw shapes are driven; the rest are zero.
"""

from __future__ import annotations

#: 15 mouth shapes used by the Oculus / Meta Lipsync SDK.
#: Order is canonical — many runtimes index visemes by position.
OVR15: tuple[str, ...] = (
    "sil",  # 0  closed / silence
    "PP",   # 1  /p/, /b/, /m/ — lips closed
    "FF",   # 2  /f/, /v/ — lip-to-teeth
    "TH",   # 3  /θ/, /ð/ — tongue between teeth
    "DD",   # 4  /t/, /d/, /n/ — tongue ridge
    "kk",   # 5  /k/, /g/ — back of tongue
    "CH",   # 6  /ʧ/, /ʤ/, /ʃ/ — palatal
    "SS",   # 7  /s/, /z/ — sibilant
    "nn",   # 8  /ŋ/, /l/ — alveolar
    "RR",   # 9  /r/ — rhotic
    "aa",   # 10 open vowel
    "E",    # 11 mid-front vowel
    "I",    # 12 high-front vowel
    "O",    # 13 mid-back rounded
    "U",    # 14 high-back rounded
)


#: ARKit 52-blendshape names that affect the mouth & jaw region.
ARKIT_MOUTH_BLENDSHAPES: tuple[str, ...] = (
    "jawOpen",
    "jawForward",
    "jawLeft",
    "jawRight",
    "mouthClose",
    "mouthFunnel",
    "mouthPucker",
    "mouthLeft",
    "mouthRight",
    "mouthSmileLeft",
    "mouthSmileRight",
    "mouthFrownLeft",
    "mouthFrownRight",
    "mouthDimpleLeft",
    "mouthDimpleRight",
    "mouthStretchLeft",
    "mouthStretchRight",
    "mouthRollLower",
    "mouthRollUpper",
    "mouthShrugLower",
    "mouthShrugUpper",
    "mouthPressLeft",
    "mouthPressRight",
    "mouthLowerDownLeft",
    "mouthLowerDownRight",
    "mouthUpperUpLeft",
    "mouthUpperUpRight",
)


#: The classic Preston Blair 10-shape set used by traditional 2D animators.
#: Offered as an alternative to OVR15 for cartoon-style rigs.
PRESTON_BLAIR: tuple[str, ...] = (
    "rest",  # closed mouth
    "AI",    # open vowels (a, i)
    "E",     # spread
    "O",     # rounded
    "U",     # tight rounded (also "WQ")
    "MBP",   # lips together
    "FV",    # lip to teeth
    "L",     # tongue tip
    "etc",   # generic consonant (s, t, d, …)
    "CDGKNRSThYZ",  # catch-all hard consonants
)

#: Map OVR15 → the nearest Preston Blair shape, for rigs authored the old way.
OVR15_TO_PRESTON_BLAIR: dict[str, str] = {
    "sil": "rest",
    "PP": "MBP",
    "FF": "FV",
    "TH": "etc",
    "DD": "etc",
    "kk": "CDGKNRSThYZ",
    "CH": "etc",
    "SS": "etc",
    "nn": "L",
    "RR": "CDGKNRSThYZ",
    "aa": "AI",
    "E": "E",
    "I": "AI",
    "O": "O",
    "U": "U",
}
