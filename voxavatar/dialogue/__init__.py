"""Dialogue: sentence segmentation and conversation sessions."""

from __future__ import annotations

from voxavatar.dialogue.segmenter import StreamSegmenter, split_sentences
from voxavatar.dialogue.session import Session, Turn

__all__ = ["Session", "StreamSegmenter", "Turn", "split_sentences"]
