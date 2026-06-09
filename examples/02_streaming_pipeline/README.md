# 02 — Streaming pipeline

Drives the whole pipeline end-to-end and prints each event as it is produced.

```bash
python main.py
```

The pipeline yields events lazily — the first `AudioEvent` is emitted as soon
as the first sentence of the response is complete, rather than after the entire
reply, which is what keeps a digital human feeling responsive.
