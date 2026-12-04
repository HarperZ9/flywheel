"""Deterministic full-signal parsing and media deconstruction pipeline for Gather."""
from __future__ import annotations

from gather.deconstruct.audio_deconstruct import AUDIO_SCHEMA, deconstruct_audio
from gather.deconstruct.cmd import add_deconstruct_parser
from gather.deconstruct.paper_deconstruct import PAPER_SCHEMA, deconstruct_paper
from gather.deconstruct.video_media_deconstruct import (
    MEDIA_SCHEMA,
    deconstruct_artifact,
)
from gather.deconstruct.harrington_reconstruct import (
    HARRINGTON_SCHEMA,
    build_harrington_channels,
    harrington_reconstruct_workflow,
)
from gather.deconstruct.workflows import (
    civic_provenance_workflow,
    media_to_distill_workflow,
    research_to_verify_workflow,
)

__all__ = [
    "AUDIO_SCHEMA",
    "HARRINGTON_SCHEMA",
    "MEDIA_SCHEMA",
    "PAPER_SCHEMA",
    "add_deconstruct_parser",
    "build_harrington_channels",
    "civic_provenance_workflow",
    "deconstruct_artifact",
    "deconstruct_audio",
    "deconstruct_paper",
    "harrington_reconstruct_workflow",
    "media_to_distill_workflow",
    "research_to_verify_workflow",
]
