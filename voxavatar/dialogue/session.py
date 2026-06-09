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
    max_history: int | None = None
    _cancelled: bool = False

    def with_system_prompt(self, prompt: str) -> Session:
        """Set the system prompt and return ``self`` for chaining."""
        self.system_prompt = prompt
        return self

    def add_user(self, text: str) -> None:
        self._cancelled = False
        self.turns.append(Turn(user=text))
        self._truncate()

    def set_assistant(self, text: str) -> None:
        if not self.turns:
            self.turns.append(Turn(user=""))
        self.turns[-1].assistant = text

    def _truncate(self) -> None:
        """Drop the oldest turns once history exceeds ``max_history``."""
        if self.max_history is not None and len(self.turns) > self.max_history:
            self.turns = self.turns[-self.max_history :]

    def history_pairs(self) -> list[tuple[str, str]]:
        """The history in (user, assistant) tuple form, useful for LLM context."""
        return [(t.user, t.assistant) for t in self.turns]

    def context_pairs(self, limit: int | None = None) -> list[tuple[str, str]]:
        """Like :meth:`history_pairs` but capped to the most recent ``limit`` turns.

        Falls back to ``max_history`` when ``limit`` is not given. This is what
        you usually feed an LLM so the prompt stays within its context window.
        """
        pairs = self.history_pairs()
        cap = limit if limit is not None else self.max_history
        return pairs[-cap:] if cap is not None else pairs

    # ── Barge-in ────────────────────────────────────────────────────────────
    def cancel_current_turn(self) -> None:
        """Mark the in-flight turn as cancelled.

        Producers (LLM streams, TTS workers) should poll :meth:`is_cancelled`
        and exit early when it's true. The session can be re-used for a fresh
        turn afterwards.
        """
        self._cancelled = True

    def is_cancelled(self) -> bool:
        return self._cancelled

    def transcript(self) -> str:
        """Render the conversation as a plain-text transcript."""
        lines: list[str] = []
        if self.system_prompt:
            lines.append(f"[system] {self.system_prompt}")
        for t in self.turns:
            if t.user:
                lines.append(f"[user] {t.user}")
            if t.assistant:
                lines.append(f"[assistant] {t.assistant}")
        return "\n".join(lines)
