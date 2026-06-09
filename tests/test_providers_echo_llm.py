"""Tests for the EchoLLM reference provider."""

from __future__ import annotations

from voxavatar.providers.echo_llm import EchoLLM


def test_yields_tokens_in_order() -> None:
    llm = EchoLLM(prefix="")
    tokens = list(llm.complete("one two three"))
    joined = "".join(tokens).strip()
    assert joined == "one two three"


def test_prefix_is_applied() -> None:
    llm = EchoLLM(prefix="echo: ")
    assert "".join(llm.complete("hi")).startswith("echo:")


def test_streams_more_than_one_token() -> None:
    llm = EchoLLM()
    assert len(list(llm.complete("a b c d"))) > 1
