# Design notes

Some decisions that aren't obvious from the code.

## Zero runtime dependencies

The core deliberately uses nothing outside the standard library — `array`,
`math`, `wave`, `csv`, `json`. The motivation:

- **CI is trivially green.** No native wheels to build across the Python
  version matrix, no `numpy` ABI churn, no flaky downloads.
- **It installs anywhere**, including locked-down or air-gapped environments
  where a digital-human kiosk might actually run.
- The heavy lifting (the actual ASR/LLM/TTS models) lives *behind the provider
  protocols*, where the dependency belongs — in the adapter, not the core.

The trade-off is that the bundled `sine_tts` sounds robotic and the rule-based
G2P is approximate. That's fine: they exist to make the pipeline runnable and
testable offline, not to ship production audio.
