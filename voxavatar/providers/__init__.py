"""Provider registry and built-in deterministic backends.

Importing this module registers the default ``mock_asr``, ``echo_llm``, and
``sine_tts`` backends. Custom providers register themselves via the
:func:`~voxavatar.providers.registry.register` decorator.
"""

from __future__ import annotations

# Importing the modules below registers them with the global registry.
from voxavatar.providers import echo_llm as _echo_llm  # noqa: F401
from voxavatar.providers import mock_asr as _mock_asr  # noqa: F401
from voxavatar.providers import sine_tts as _sine_tts  # noqa: F401
from voxavatar.providers.base import ASRProvider, LLMProvider, TTSProvider
from voxavatar.providers.registry import get, list_providers, register

__all__ = [
    "ASRProvider",
    "LLMProvider",
    "TTSProvider",
    "get",
    "list_providers",
    "register",
]
