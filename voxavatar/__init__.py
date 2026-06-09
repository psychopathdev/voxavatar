"""voxavatar — voice-LLM digital human orchestration.

Public API::

    from voxavatar import Pipeline, PipelineConfig, Session, text_to_visemes

See the README and ``docs/`` for a tour.
"""

from voxavatar._version import __version__
from voxavatar.dialogue.session import Session
from voxavatar.pipeline.config import PipelineConfig
from voxavatar.pipeline.pipeline import Pipeline

__all__ = [
    "Pipeline",
    "PipelineConfig",
    "Session",
    "__version__",
]
