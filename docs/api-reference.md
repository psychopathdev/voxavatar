# API reference

A quick map of the public surface. Import everything top-level objects from
`voxavatar`; everything else from its subpackage.

## Top level

| name | what |
|------|------|
| `Pipeline` | orchestrates ASR → LLM → TTS → visemes |
| `PipelineConfig` | provider names + runtime knobs |
| `Session` | conversation history + barge-in |
| `text_to_visemes(text)` | one-shot text → `VisemeTimeline` |
| `register_provider` / `get_provider` / `list_providers` | registry helpers |

## Providers (`voxavatar.providers`)

Three `Protocol`s define what a backend must implement:

```python
class ASRProvider(Protocol):
    name: str
    def transcribe(self, audio: AudioBuffer) -> str: ...

class LLMProvider(Protocol):
    name: str
    def complete(self, prompt: str, history=()) -> Iterator[str]: ...

class TTSProvider(Protocol):
    name: str
    def synthesize(self, text: str, sample_rate: int = 16000) -> AudioBuffer: ...
```

All three are `@runtime_checkable`, so `isinstance(obj, ASRProvider)` works.

Reference implementations: `MockASR`, `EchoLLM`, `SineTTS` — registered as
`"mock_asr"`, `"echo_llm"`, `"sine_tts"`. Look them up with
`get_provider(name)`; lookup is case-insensitive.

