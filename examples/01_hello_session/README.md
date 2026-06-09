# 01 — Hello session

The smallest possible example: build a `Session`, run a few user turns through
the built-in `echo_llm`, and print the transcript.

```bash
python main.py
```

No network, no API keys — `echo_llm` just replays what you said.

## How `echo_llm` works

`echo_llm` is one of the three deterministic reference providers shipped with
voxavatar. Its `complete()` method yields the prompt back one whitespace-split
token at a time, so it exercises the same *streaming* code path a real LLM
would — handy for tests and for wiring up the pipeline before you have a model.
Swap it for a real backend by registering your own `LLMProvider` (see
example 05).

