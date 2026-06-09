"""Register a custom LLM provider and use it through the registry.

Run with:  python main.py
"""

from __future__ import annotations

from collections.abc import Iterable, Iterator

from voxavatar.providers.registry import get, register


@register("shouty_llm")
class ShoutyLLM:
    """A toy provider that upper-cases and exclaims everything."""

    name = "shouty_llm"

    def complete(self, prompt: str, history: Iterable[tuple[str, str]] = ()) -> Iterator[str]:
        del history
        yield prompt.upper() + "!"


def main() -> None:
    llm = get("shouty_llm")()
    print("".join(llm.complete("are you excited")))


if __name__ == "__main__":
    main()
