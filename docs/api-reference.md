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
