# SPDX-License-Identifier: MIT
"""Fail-closed hash-chain verifier and compaction-survival benchmark oracle (N76/N82)."""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Sequence

from .log_store import (
    GENESIS_HASH,
    MAX_BLOCK_TOKENS,
    SCHEMA,
    VALID_HARNESSES,
    VALID_MODALITIES,
    DurableBlock,
    DurableLogStore,
    compute_block_hash,
)

PLANTED_ITEMS: tuple[tuple[str, str, str, str, str, str, str, bool], ...] = (
    (
        "screenshot", "codex", "artifact://screenshots/frame-01.png", "Frame Capture Audit",
        "Screenshot records PSNR 43.201 dB with rare marker N76-SCR-901 advancing N76 and N82.",
        "N76", "N76-SCR-901", False,
    ),
    (
        "video", "antigravity", "artifact://videos/replay-02.mp4", "Replay Latency Trace",
        "Keyframe 01:42 verifies local index query latency under 5 ms with tag N82-VID-404.",
        "N82", "N82-VID-404", True,
    ),
    (
        "youtube_transcript", "claude", "https://example.org/talks/auto-ontology", "Auto Ontology Talk",
        "Transcript compares deterministic graph indexing against lossy compaction ID YT-ONT-772.",
        "N76", "YT-ONT-772", False,
    ),
    (
        "blog", "flywheel", "https://example.org/posts/durable-log-rag", "Durable Log RAW-RAG Note",
        "Note explains why 256-token append-only blocks preserve exact recall ID BLOG-RAG-318.",
        "N76", "BLOG-RAG-318", True,
    ),
    (
        "code_diff", "codex", "git://flywheel/durable_log_rag.py", "Chain Verifier Diff",
        "Diff adds SHA-256 Merkle chain checks and fail-closed controls under DIFF-KRN-559.",
        "N76", "DIFF-KRN-559", True,
    ),
    (
        "cross_harness_session", "claude", "session://claude/handoff-01", "Compaction Handoff 01",
        "Cross-harness handoff records compaction checkpoint across four harnesses ID XH-CMP-884.",
        "N82", "XH-CMP-884", False,
    ),
    (
        "code_diff", "flywheel", "git://flywheel/pqc_oracle.py", "PQC Bounds Check",
        "Diff locks Core-SVP lattice security floor and rejects live targets under DIFF-PQC-217.",
        "N82", "DIFF-PQC-217", True,
    ),
    (
        "cross_harness_session", "antigravity", "session://antigravity/handoff-02", "Compaction Handoff 02",
        "Handoff binds verified ontology graph edges to chain root digest ID XH-ONT-613.",
        "N82", "XH-ONT-613", True,
    ),
)


@dataclass(frozen=True)
class CompactionSurvivalVerdict:
    """Deterministic verdict for N76/N82 durable-log RAW-RAG compaction survival."""

    schema: str
    passed: bool
    planted_items: int
    raw_rag_recall_at_1_pct: float
    lossy_baseline_recall_at_1_pct: float
    chain_verified: bool
    chain_root: str
    max_block_tokens: int
    tamper_control_code: int
    lossy_control_code: int
    oversize_control_code: int
    seq_gap_control_code: int
    ontology_nodes: int
    ontology_edges: int
    errors: tuple[str, ...]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def _as_block_dict(block: DurableBlock | dict[str, Any]) -> dict[str, Any]:
    return block.to_dict() if isinstance(block, DurableBlock) else dict(block)


def verify_hash_chain(blocks: Sequence[DurableBlock | dict[str, Any]]) -> dict[str, Any]:
    """Fail-closed verification of append-only 256-token RAW-RAG hash chain."""
    expected_prev = GENESIS_HASH
    for expected_seq, raw_blk in enumerate(blocks):
        if not isinstance(raw_blk, (DurableBlock, dict)):
            return {"ok": False, "code": -401, "reason": "invalid_block_type", "seq": expected_seq}
        blk = _as_block_dict(raw_blk)
        seq = blk.get("seq")
        if isinstance(seq, bool) or not isinstance(seq, int) or seq != expected_seq:
            return {"ok": False, "code": -404, "reason": "sequence_gap", "seq": expected_seq}
        if blk.get("modality") not in VALID_MODALITIES or blk.get("harness") not in VALID_HARNESSES:
            return {"ok": False, "code": -405, "reason": "invalid_modality_or_harness", "seq": seq}
        lossy = blk.get("is_lossy_summary")
        if isinstance(lossy, bool) or lossy != 0:
            return {"ok": False, "code": -402, "reason": "lossy_summary_forbidden", "seq": seq}
        tok_count = blk.get("token_count")
        if isinstance(tok_count, bool) or not isinstance(tok_count, int) or not (1 <= tok_count <= MAX_BLOCK_TOKENS):
            return {"ok": False, "code": -403, "reason": "block_token_limit_exceeded", "seq": seq}
        raw_text = blk.get("raw_text")
        if not isinstance(raw_text, str):
            return {"ok": False, "code": -401, "reason": "invalid_raw_text", "seq": seq}
        expected_payload = hashlib.sha256(raw_text.encode("utf-8")).hexdigest()
        if blk.get("payload_sha256") != expected_payload:
            return {"ok": False, "code": -401, "reason": "payload_sha256_mismatch", "seq": seq}
        if blk.get("prev_hash") != expected_prev:
            return {"ok": False, "code": -401, "reason": "prev_hash_mismatch", "seq": seq}
        expected_hash = compute_block_hash(
            expected_prev,
            seq,
            str(blk.get("item_id", "")),
            int(blk.get("chunk_index", -1)),
            str(blk.get("modality", "")),
            str(blk.get("harness", "")),
            expected_payload,
        )
        if blk.get("block_hash") != expected_hash:
            return {"ok": False, "code": -401, "reason": "block_hash_mismatch", "seq": seq}
        expected_prev = expected_hash
    return {
        "ok": True,
        "code": 0,
        "blocks_verified": len(blocks),
        "chain_root": expected_prev,
    }


def _lossy_compaction_summary(text: str, rare_id: str, kept_by_summary: bool) -> str:
    """Simulate a lossy rolling summary that drops rare tokens on unkept items."""
    if kept_by_summary:
        return text
    return text.replace(rare_id, "[COMPACTED_DETAIL]")


def run_compaction_survival_benchmark() -> CompactionSurvivalVerdict:
    """Run deterministic 8-item compaction-survival benchmark and planted controls."""
    store = DurableLogStore()
    lossy_summaries: list[str] = []
    for mod, har, uri, title, body, goal, rare_id, kept in PLANTED_ITEMS:
        store.ingest(modality=mod, harness=har, source_uri=uri, title=title, raw_text=body, goal=goal)
        lossy_summaries.append(_lossy_compaction_summary(body, rare_id, kept))
    for har in VALID_HARNESSES:
        store.record_checkpoint(har)

    chain_res = verify_hash_chain(store.blocks)
    raw_hits = 0
    lossy_hits = 0
    for idx, (_, _, _, _, _, _, rare_id, _) in enumerate(PLANTED_ITEMS):
        hits = store.query(rare_id, top_k=1)
        if hits and hits[0]["seq"] == idx:
            raw_hits += 1
        if rare_id.lower() in lossy_summaries[idx].lower():
            lossy_hits += 1

    raw_recall = round(100.0 * raw_hits / len(PLANTED_ITEMS), 2)
    lossy_recall = round(100.0 * lossy_hits / len(PLANTED_ITEMS), 2)

    raw_dicts = [b.to_dict() for b in store.blocks]
    tamper_blocks = copy.deepcopy(raw_dicts)
    tamper_blocks[2]["block_hash"] = "deadbeef" * 8
    tamper_code = verify_hash_chain(tamper_blocks)["code"]

    lossy_blocks = copy.deepcopy(raw_dicts)
    lossy_blocks[1]["is_lossy_summary"] = 1
    lossy_code = verify_hash_chain(lossy_blocks)["code"]

    oversize_blocks = copy.deepcopy(raw_dicts)
    oversize_blocks[0]["token_count"] = MAX_BLOCK_TOKENS + 1
    oversize_code = verify_hash_chain(oversize_blocks)["code"]

    gap_blocks = copy.deepcopy(raw_dicts)
    gap_blocks[3]["seq"] = 99
    gap_code = verify_hash_chain(gap_blocks)["code"]

    errors: list[str] = []
    if not chain_res["ok"]:
        errors.append("chain_verification_failed")
    if raw_recall != 100.0:
        errors.append(f"raw_rag_recall_below_100:{raw_recall}")
    if lossy_recall != 62.5:
        errors.append(f"lossy_baseline_mismatch:{lossy_recall}")
    if tamper_code != -401:
        errors.append(f"tamper_control_missed:{tamper_code}")
    if lossy_code != -402:
        errors.append(f"lossy_control_missed:{lossy_code}")
    if oversize_code != -403:
        errors.append(f"oversize_control_missed:{oversize_code}")
    if gap_code != -404:
        errors.append(f"seq_gap_control_missed:{gap_code}")

    return CompactionSurvivalVerdict(
        schema=SCHEMA,
        passed=len(errors) == 0,
        planted_items=len(PLANTED_ITEMS),
        raw_rag_recall_at_1_pct=raw_recall,
        lossy_baseline_recall_at_1_pct=lossy_recall,
        chain_verified=bool(chain_res["ok"]),
        chain_root=str(chain_res.get("chain_root", "")),
        max_block_tokens=MAX_BLOCK_TOKENS,
        tamper_control_code=tamper_code,
        lossy_control_code=lossy_code,
        oversize_control_code=oversize_code,
        seq_gap_control_code=gap_code,
        ontology_nodes=len(store.nodes),
        ontology_edges=len(store.edges),
        errors=tuple(errors),
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Flywheel durable-log RAW-RAG compaction-survival oracle (N76/N82)")
    parser.add_argument("--verify", type=Path, default=None, help="Verify a JSON file containing a list of durable blocks")
    parser.add_argument("--benchmark", action="store_true", help="Run the deterministic compaction-survival benchmark")
    args = parser.parse_args(argv)

    if args.verify is not None:
        try:
            payload = json.loads(args.verify.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            print(json.dumps({"ok": False, "code": -401, "reason": f"read_error:{exc}"}, indent=2))
            return 2
        blocks = payload.get("blocks", payload) if isinstance(payload, dict) else payload
        if not isinstance(blocks, list):
            print(json.dumps({"ok": False, "code": -401, "reason": "blocks_not_list"}, indent=2))
            return 2
        res = verify_hash_chain(blocks)
        print(json.dumps(res, indent=2))
        return 0 if res["ok"] else 2

    verdict = run_compaction_survival_benchmark()
    print(json.dumps(verdict.to_dict(), indent=2))
    return 0 if verdict.passed else 2


if __name__ == "__main__":
    raise SystemExit(main())
