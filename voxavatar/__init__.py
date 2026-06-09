"""voxavatar — voice-LLM digital human orchestration.

Public API::

    from voxavatar import Pipeline, PipelineConfig, Session, text_to_visemes

See the README and ``docs/`` for a tour.
"""

from voxavatar._version import __version__
from voxavatar.dialogue.session import Session
from voxavatar.pipeline.config import PipelineConfig
from voxavatar.pipeline.pipeline import Pipeline
from voxavatar.providers.registry import get_provider, list_providers, register_provider
from voxavatar.visemes.timeline import VisemeTimeline, build_from_phonemes


def text_to_visemes(text: str) -> VisemeTimeline:
    """One-shot helper: phonemize ``text`` and return its viseme timeline."""
    from voxavatar.phonemes.g2p import g2p

    return build_from_phonemes(g2p(text))


__all__ = [
    "Pipeline",
    "PipelineConfig",
    "Session",
    "VisemeTimeline",
    "__version__",
    "get_provider",
    "list_providers",
    "register_provider",
    "text_to_visemes",
]
