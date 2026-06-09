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

## Event flow

`Pipeline.run(audio)` is a generator. For one utterance it emits, in order:

```
AudioBuffer
   │  ASRProvider.transcribe
   ▼
TranscriptEvent ──► Session.add_user
   │  LLMProvider.complete  (token stream)
   ▼
StreamSegmenter.feed ──► one sentence at a time
   │
   ├─► ResponseChunkEvent(text, index)
   ├─► AudioEvent(audio, index)        # TTSProvider.synthesize
   └─► VisemeEvent(timeline, index)    # build_from_phonemes(g2p(sentence))
```

Because the segmenter releases the first sentence as soon as it terminates,
`AudioEvent #0` is emitted long before the LLM finishes — that early
first-audio is what keeps the avatar feeling responsive. Per-chunk TTS/viseme
failures are isolated as `ErrorEvent`s and do not abort the utterance.

