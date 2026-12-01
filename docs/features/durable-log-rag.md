# Durable-Log RAW-RAG and Auto-Ontology Oracle

`harness/durable_log_rag/` is a pure-stdlib MIT verification lane for append-only `256`-token RAW-RAG memory logs, deterministic auto-ontology indexing, and cross-harness compaction-survival checks across `flywheel`, `codex`, `claude`, and `antigravity`.

## Checks Performed

Every ingested item is scrubbed for control characters and secret-prefix tokens, split into lossless blocks capped at `256` tokens, and sealed into a SHA-256 hash chain anchored at the 64-zero genesis hash. Deterministic extraction builds an entity, rare-identifier, and goal graph alongside an inverted term index so exact identifiers survive context compaction.

The built-in compaction-survival benchmark plants eight multimodal items across all six supported modalities (`screenshot`, `video`, `youtube_transcript`, `blog`, `code_diff`, `cross_harness_session`) and verifies `100.0%` Recall@1 (`8/8`) on the durable log against a `62.5%` (`5/8`) lossy-summary baseline. Four planted negative controls must fail closed:

- `-401`: tampered `block_hash`, `prev_hash`, or `payload_sha256`
- `-402`: lossy summary overwrite (`is_lossy_summary != 0`)
- `-403`: block exceeding the `256`-token limit
- `-404`: sequence gap or non-monotonic block index

## Usage

```text
python -m harness.durable_log_rag.survival_oracle --benchmark
python -m harness.durable_log_rag.survival_oracle --verify blocks.json
```

The command exits `0` on full verification and `2` whenever any hash-chain invariant or planted control fails.

## Scope Limits

This oracle verifies deterministic chunking, hash-chain integrity, secret-prefix scrubbing, and exact-identifier compaction survival on submitted or benchmark blocks. It does not evaluate semantic paraphrase quality or external vector database availability.
