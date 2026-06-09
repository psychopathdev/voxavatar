"""``EchoLLM`` — a tiny offline LLM stand-in that echoes the prompt back.

Useful for tests and for examples that need a streaming token source but no
network. Real LLMs plug in by implementing :class:`LLMProvider`.
"""

from __future__ import annotations

from collections.abc import Iterable, Iterator

from voxavatar.providers.registry import register


@register("echo_llm")
class EchoLLM:
    name = "echo_llm"

    def __init__(self, prefix: str = "you said: ") -> None:
        self.prefix = prefix

    def complete(self, prompt: str, history: Iterable[tuple[str, str]] = ()) -> Iterator[str]:
        del history  # unused
        # Stream token-by-token so callers exercise the streaming path.
        for token in (self.prefix + prompt).split(" "):
            yield token + " "
