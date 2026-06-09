"""Tests for the provider registry."""

from __future__ import annotations

import pytest

from voxavatar.exceptions import DuplicateProvider, ProviderNotFound
from voxavatar.providers import registry


def test_default_providers_registered() -> None:
    names = registry.list_providers()
    assert {"echo_llm", "mock_asr", "sine_tts"} <= set(names)


def test_register_and_get() -> None:
    @registry.register("unit_test_provider")
    class _Dummy:
        name = "unit_test_provider"

    assert registry.get("unit_test_provider") is _Dummy


def test_get_unknown_raises() -> None:
    with pytest.raises(ProviderNotFound):
        registry.get("does_not_exist")


def test_duplicate_registration_raises() -> None:
    @registry.register("dup_provider")
    class _A:
        pass

    with pytest.raises(DuplicateProvider):

        @registry.register("dup_provider")
        class _B:
            pass


def test_list_is_sorted() -> None:
    names = registry.list_providers()
    assert names == sorted(names)


def test_lookup_is_case_insensitive() -> None:
    assert registry.get("ECHO_LLM") is registry.get("echo_llm")
