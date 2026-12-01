# SPDX-License-Identifier: MIT
"""Pure-stdlib durable-log RAW-RAG and cross-harness compaction-survival oracle (N76/N82)."""

from __future__ import annotations

from .log_store import (
    GENESIS_HASH,
    MAX_BLOCK_TOKENS,
    SCHEMA,
    VALID_HARNESSES,
    VALID_MODALITIES,
    DurableBlock,
    DurableLogStore,
    chunk_tokens,
    extract_ontology_terms,
    scrub_text,
)
from .survival_oracle import (
    CompactionSurvivalVerdict,
    main,
    run_compaction_survival_benchmark,
    verify_hash_chain,
)

__all__ = [
    "CompactionSurvivalVerdict",
    "DurableBlock",
    "DurableLogStore",
    "GENESIS_HASH",
    "MAX_BLOCK_TOKENS",
    "SCHEMA",
    "VALID_HARNESSES",
    "VALID_MODALITIES",
    "chunk_tokens",
    "extract_ontology_terms",
    "main",
    "run_compaction_survival_benchmark",
    "scrub_text",
    "verify_hash_chain",
]
