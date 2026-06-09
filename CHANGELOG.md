# Changelog

All notable changes to this project are documented here. The format is based on
[Keep a Changelog](https://keepachangelog.com/), and this project adheres to
[Semantic Versioning](https://semver.org/).

## [Unreleased]

Nothing yet — open a PR!

## [0.1.0] - 2026-06-09

### Added

- Provider protocols (`ASRProvider`, `LLMProvider`, `TTSProvider`) and a
  case-insensitive registry.
- Deterministic reference backends: `MockASR`, `EchoLLM`, `SineTTS`.
- Energy-based VAD with hangover and endpointing; WAV I/O, framing, resampling.
- Rule-based grapheme→phoneme G2P (digraphs, silent-e, contractions).
- Phoneme→OVR15 viseme mapping and a `VisemeTimeline` with attack/release
  envelope, co-articulation, and JSON serialisation.
- ARKit 52-blendshape exporter (`to_arkit_frames`, `write_arkit_csv`).
- Streaming `Pipeline` with sentence segmentation, per-stage error isolation,
  an `on_event` hook, and metrics counters.
- `Session` with turn history, max-history truncation, and barge-in.
- `voxavatar` CLI (`say`, `providers`).

[0.1.0]: https://github.com/psychopathdev/voxavatar/releases/tag/v0.1.0
