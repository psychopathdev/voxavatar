"""Minimal session: feed user turns to the EchoLLM and print replies.

Run with:  python main.py
"""

from __future__ import annotations

from voxavatar.dialogue.session import Session
from voxavatar.providers.registry import get


def main() -> None:
    session = Session(system_prompt="You are a friendly demo bot.")
    llm = get("echo_llm")()

    for utterance in ["hello there", "how are you", "goodbye"]:
        session.add_user(utterance)
        reply = "".join(llm.complete(utterance, session.history_pairs()))
        session.set_assistant(reply)
        print(f"user> {utterance}")
        print(f"bot > {reply}\n")

    print("--- full transcript ---")
    print(session.transcript())


if __name__ == "__main__":
    main()
