# Architecture

voxavatar is organised as a set of small, independent subpackages. Each one is
useful on its own; the `pipeline` package is what wires them together.

```
voxavatar/
├── types.py        # AudioBuffer, SpeechEvent, TextEvent, shared aliases
├── exceptions.py   # VoxavatarError hierarchy
├── audio/          # wav I/O, framing, RMS, energy VAD, resampling
├── phonemes/       # ARPABET inventory + rule-based grapheme→phoneme
├── visemes/        # phoneme→viseme mapping, timelines, ARKit export
├── providers/      # ASR/LLM/TTS protocols, registry, reference backends
├── dialogue/       # streaming sentence segmenter, conversation session
└── pipeline/       # the orchestrator and its event types
```

## Why protocols, not base classes

Every backend is a `typing.Protocol`. A class is an `ASRProvider` if it has a
`name` and a `transcribe(AudioBuffer) -> str` method — no inheritance required.
This is what lets you wrap an arbitrary third-party SDK without importing
anything from voxavatar into your adapter, and it keeps the dependency graph
one-directional.

## The four stages

1. **ASR** turns microphone audio into a transcript.
2. **LLM** turns the transcript (plus history) into a streamed response.
3. The **segmenter** chops that stream into sentences so TTS can start early.
4. **TTS + visemes** turn each sentence into audio and a mouth-shape timeline.
