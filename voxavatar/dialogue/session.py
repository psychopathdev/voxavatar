"""Conversation session — owns turn history, system prompt, barge-in state."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Turn:
    """A single user/assistant exchange."""

    user: str
    assistant: str = ""


@dataclass
class Session:
    """Holds the rolling history for one logical conversation."""

    system_prompt: str = ""
    turns: list[Turn] = field(default_factory=list)

    def add_user(self, text: str) -> None:
        self.turns.append(Turn(user=text))

    def set_assistant(self, text: str) -> None:
        if not self.turns:
            self.turns.append(Turn(user=""))
        self.turns[-1].assistant = text

    def history_pairs(self) -> list[tuple[str, str]]:
        """The history in (user, assistant) tuple form, useful for LLM context."""
        return [(t.user, t.assistant) for t in self.turns]
