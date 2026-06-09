# Design notes

Some decisions that aren't obvious from the code.

## Zero runtime dependencies

The core deliberately uses nothing outside the standard library — `array`,
`math`, `wave`, `csv`, `json`. The motivation:

- **CI is trivially green.** No native wheels to build across the Python
  version matrix, no `numpy` ABI churn, no flaky downloads.
- **It installs anywhere**, including locked-down or air-gapped environments
  where a digital-human kiosk might actually run.
- The heavy lifting (the actual ASR/LLM/TTS models) lives *behind the provider
  protocols*, where the dependency belongs — in the adapter, not the core.

The trade-off is that the bundled `sine_tts` sounds robotic and the rule-based
G2P is approximate. That's fine: they exist to make the pipeline runnable and
testable offline, not to ship production audio.

## Why OVR15 visemes as the default

We default to the 15-shape Oculus/Meta Lipsync viseme set rather than driving
ARKit blendshapes directly because:

- It is the smallest set that still captures the visually distinct mouth
  shapes (bilabial `PP`, labiodental `FF`, the rounded/spread vowel spread).
- Almost every off-the-shelf avatar — VRoid, Ready Player Me, game-engine
  heads — exposes these 15 shapes, so a timeline maps cleanly onto them.
- It keeps the phoneme→viseme table small enough to maintain by hand and
  reason about in tests (`every phoneme has a viseme`).

ARKit's 52 blendshapes are richer but rig-specific; we treat them as an
**export target** (`visemes/arkit.py`) computed *from* the OVR15 timeline, so
the OVR15 layer stays the single source of truth and the ARKit weights are a
deterministic function of it.

