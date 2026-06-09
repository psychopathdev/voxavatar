# 05 — Custom provider

Any class that implements the right `Protocol` can be registered under a name
and looked up just like the built-ins. Here we register a `ShoutyLLM` and call
it through the registry.

```bash
python main.py
```

In a real project you'd wrap an actual model (OpenAI, a local llama.cpp server,
Anthropic, …) behind the `LLMProvider` protocol, register it once at import
time, and select it with `PipelineConfig(llm="my_backend")`.
