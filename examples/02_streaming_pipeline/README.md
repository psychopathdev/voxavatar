# 02 — Streaming pipeline

Drives the whole pipeline end-to-end and prints each event as it is produced.

```bash
python main.py
```

The pipeline yields events lazily — the first `AudioEvent` is emitted as soon
as the first sentence of the response is complete, rather than after the entire
reply, which is what keeps a digital human feeling responsive.

## Expected output

```
[asr]      tell me about the weather today
[llm  #0] you said: tell me about the weather today
[tts  #0] 3.20s of audio
[viseme #0] 38 mouth shapes
```

## No dependencies

This example — like the whole library — runs on a clean Python install with
nothing but the standard library. There is no `pip install numpy`, no model
download, no network call. That is the point of the reference providers: you
can build and CI the entire pipeline offline, then swap in real backends for
production.


