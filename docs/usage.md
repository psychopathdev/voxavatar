# Usage

## Generate a viseme timeline from text

```python
from voxavatar import text_to_visemes

tl = text_to_visemes("hello world")
for v in tl.visemes:
    print(v.name, round(v.start_s, 3), round(v.end_s, 3), v.intensity)
```

`VisemeTimeline.sample(t)` returns the active mouth shape (with an
attack/release envelope) at any time `t`, which is what you call from a render
loop. `to_json()` serialises the whole track for a browser or game engine.

## Export ARKit blendshapes

```python
from voxavatar import text_to_visemes
from voxavatar.visemes.arkit import write_arkit_csv

with open("frames.csv", "w", newline="") as fp:
    write_arkit_csv(text_to_visemes("welcome"), fp, fps=60)
```

## Voice activity detection

```python
from voxavatar.audio import read_wav, iter_segments, record_speech

audio = read_wav("clip.wav")
for seg in iter_segments(audio):
    print(f"speech from {seg.start_s:.2f}s to {seg.end_s:.2f}s")

trimmed = record_speech(audio)   # drop leading/trailing silence
```

## Swapping in a real backend

Wrap your model in a class that satisfies the relevant protocol, register it,
then name it in the config:

```python
from collections.abc import Iterable, Iterator
from voxavatar import Pipeline, PipelineConfig
from voxavatar.providers.registry import register


@register("my_llm")
class MyLLM:
    name = "my_llm"

    def complete(self, prompt: str, history: Iterable[tuple[str, str]] = ()) -> Iterator[str]:
        # call your real model here and yield tokens as they arrive
        yield from my_model.stream(prompt)


pipe = Pipeline(PipelineConfig(llm="my_llm"))
```

Nothing else in the pipeline changes — the registry resolves `"my_llm"` to your
class at construction time. The same pattern works for `ASRProvider` and
`TTSProvider`.
