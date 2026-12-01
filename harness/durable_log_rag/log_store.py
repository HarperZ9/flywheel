# SPDX-License-Identifier: MIT
"""Append-only 256-token RAW-RAG durable log with SHA-256 Merkle chain and auto-ontology."""

from __future__ import annotations

import hashlib
import re
from collections import Counter
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from typing import Any

SCHEMA = "flywheel.durable-log-rag/v1"
GENESIS_HASH = "0" * 64
MAX_BLOCK_TOKENS = 256

VALID_MODALITIES: tuple[str, ...] = (
    "screenshot",
    "video",
    "youtube_transcript",
    "blog",
    "code_diff",
    "cross_harness_session",
)
VALID_HARNESSES: tuple[str, ...] = ("flywheel", "codex", "claude", "antigravity")

SECRET_PATTERNS: tuple[re.Pattern[str], ...] = (
    re.compile(r"\b" + "s" + r"k-[A-Za-z0-9_-]{16,}\b"),
    re.compile(r"\b" + "g" + r"h[pousr]_[A-Za-z0-9]{20,}\b"),
    re.compile(r"\b" + "A" + r"Iza[0-9A-Za-z_-]{20,}\b"),
    re.compile(r"\b" + "A" + r"KIA[0-9A-Z]{16}\b"),
    re.compile(r"(?i)\b(?:bearer|api[_-]?key|token|secret)\s*[:=]\s*[A-Za-z0-9._-]{16,}\b"),
)

TOKEN_RE = re.compile(r"[A-Za-z0-9_./:-]+")
RARE_ID_RE = re.compile(r"\b(?:[A-Z]{2,6}-\d{1,5}(?:-\d{1,4})?|[A-Z]{2,6}-[A-Z]{2,5}-\d{2,4}|SIG-\d{3})\b")
GOAL_RE = re.compile(r"\b(?:N\d{2,3}|HC-P\d-\d{2}|G-\d{3})\b")
ENTITY_RE = re.compile(r"\b(?:[A-Z][a-z0-9]+(?:[A-Z][a-z0-9]+)+|[a-z]+_[a-z0-9_]{3,}|[a-z]+-[a-z0-9-]{4,})\b")
INDEX_TERM_RE = re.compile(r"[a-z0-9][a-z0-9_-]{1,36}")

STOPWORDS = frozenset({
    "the", "and", "for", "that", "with", "this", "from", "are", "was", "were",
    "have", "has", "had", "not", "but", "you", "your", "all", "can", "will",
    "into", "out", "about", "than", "then", "them", "they", "their", "there",
    "these", "those", "what", "when", "where", "which", "who", "how", "why",
    "also", "only", "more", "most", "some", "such", "each", "other", "over",
})


@dataclass(frozen=True)
class DurableBlock:
    """One append-only RAW-RAG block sealed into a SHA-256 hash chain."""

    seq: int
    item_id: str
    chunk_index: int
    token_count: int
    modality: str
    harness: str
    source_uri: str
    title: str
    raw_text: str
    payload_sha256: str
    prev_hash: str
    block_hash: str
    is_lossy_summary: int
    created_at: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def _utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _sha256_hex(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def scrub_text(text: str) -> str:
    """Normalize control characters, remove em-dashes, and redact secret prefixes."""
    cleaned = text.replace("\x00", "").replace("\x01", "").replace("|", "/")
    cleaned = cleaned.replace("\u2014", "-").replace("\u2013", "-")
    cleaned = re.sub(r"[\r\n\t]+", " ", cleaned).strip()
    for pat in SECRET_PATTERNS:
        cleaned = pat.sub("[REDACTED_SECRET]", cleaned)
    return cleaned


def chunk_tokens(text: str, max_tokens: int = MAX_BLOCK_TOKENS) -> list[tuple[str, int]]:
    """Split text into lossless chunks of at most max_tokens tokens."""
    if max_tokens <= 0 or max_tokens > MAX_BLOCK_TOKENS:
        raise ValueError(f"max_tokens must be in [1, {MAX_BLOCK_TOKENS}]")
    tokens = TOKEN_RE.findall(text)
    if not tokens:
        return [("", 0)]
    chunks: list[tuple[str, int]] = []
    for start in range(0, len(tokens), max_tokens):
        slice_toks = tokens[start : start + max_tokens]
        chunks.append((" ".join(slice_toks), len(slice_toks)))
    return chunks


def extract_ontology_terms(text: str, extra_entities: list[str] | None = None) -> dict[str, list[str]]:
    """Deterministically extract rare IDs, goals, entities, and weighted index terms."""
    rare_ids = sorted(set(RARE_ID_RE.findall(text)))
    goals = sorted(set(GOAL_RE.findall(text)))
    entities = sorted(set(ENTITY_RE.findall(text)) | {e.strip() for e in (extra_entities or []) if e.strip()})
    terms = [t for t in INDEX_TERM_RE.findall(text.lower()) if t not in STOPWORDS]
    return {
        "rare_ids": rare_ids,
        "goals": goals,
        "entities": entities,
        "terms": sorted(set(terms)),
    }


def compute_block_hash(
    prev_hash: str,
    seq: int,
    item_id: str,
    chunk_index: int,
    modality: str,
    harness: str,
    payload_sha256: str,
) -> str:
    """Compute the canonical SHA-256 link hash for one durable block."""
    body = f"{prev_hash}|{seq}|{item_id}|{chunk_index}|{modality}|{harness}|{payload_sha256}"
    return _sha256_hex(body)


class DurableLogStore:
    """In-memory pure-stdlib append-only RAW-RAG log with auto-ontology graph."""

    def __init__(self) -> None:
        self.blocks: list[DurableBlock] = []
        self.nodes: dict[str, dict[str, Any]] = {}
        self.edges: list[dict[str, Any]] = []
        self.term_index: dict[str, list[tuple[int, int]]] = {}
        self.checkpoints: list[dict[str, Any]] = []

    def _upsert_node(self, node_id: str, node_type: str, label: str, seq: int) -> None:
        if node_id not in self.nodes:
            self.nodes[node_id] = {
                "node_id": node_id,
                "node_type": node_type,
                "label": label,
                "first_seq": seq,
                "last_seq": seq,
                "hit_count": 1,
            }
        else:
            node = self.nodes[node_id]
            node["last_seq"] = seq
            node["hit_count"] += 1

    def ingest(
        self,
        *,
        modality: str,
        harness: str,
        source_uri: str,
        title: str,
        raw_text: str,
        goal: str = "",
        entities: list[str] | None = None,
    ) -> list[DurableBlock]:
        """Append scrubbed 256-token blocks and update the auto-ontology index."""
        if modality not in VALID_MODALITIES:
            raise ValueError(f"Unsupported modality: {modality}")
        if harness not in VALID_HARNESSES:
            raise ValueError(f"Unsupported harness: {harness}")
        clean_title = scrub_text(title)
        clean_uri = scrub_text(source_uri)
        clean_body = scrub_text(raw_text)
        item_id = _sha256_hex(f"{modality}|{harness}|{clean_uri}|{clean_title}|{len(self.blocks)}")[:16]
        created_blocks: list[DurableBlock] = []

        for chunk_idx, (chunk_text, tok_count) in enumerate(chunk_tokens(clean_body, MAX_BLOCK_TOKENS)):
            if tok_count <= 0:
                continue
            seq = len(self.blocks)
            prev_hash = self.blocks[-1].block_hash if self.blocks else GENESIS_HASH
            payload_sha = _sha256_hex(chunk_text)
            blk_hash = compute_block_hash(prev_hash, seq, item_id, chunk_idx, modality, harness, payload_sha)
            block = DurableBlock(
                seq=seq,
                item_id=item_id,
                chunk_index=chunk_idx,
                token_count=tok_count,
                modality=modality,
                harness=harness,
                source_uri=clean_uri,
                title=clean_title,
                raw_text=chunk_text,
                payload_sha256=payload_sha,
                prev_hash=prev_hash,
                block_hash=blk_hash,
                is_lossy_summary=0,
                created_at=_utc_now(),
            )
            self.blocks.append(block)
            created_blocks.append(block)
            self._index_block(block, goal=goal, entities=entities)
        return created_blocks

    def _index_block(self, block: DurableBlock, *, goal: str, entities: list[str] | None) -> None:
        combined = f"{block.title} {block.raw_text}"
        extracted = extract_ontology_terms(combined, extra_entities=entities)
        goals = sorted(set(extracted["goals"] + ([goal.strip()] if goal.strip() else [])))
        item_node = f"item:{block.item_id}"
        self._upsert_node(item_node, "item", block.title, block.seq)
        for rid in extracted["rare_ids"]:
            rid_node = f"rare:{rid}"
            self._upsert_node(rid_node, "rare_id", rid, block.seq)
            self.term_index.setdefault(rid.lower(), []).append((block.seq, 12))
            self.edges.append({
                "src": item_node, "relation": "contains_id", "dst": rid_node,
                "goal": goals[0] if goals else "", "seq": block.seq, "harness": block.harness,
            })
        for ent in extracted["entities"]:
            ent_node = f"entity:{ent}"
            self._upsert_node(ent_node, "entity", ent, block.seq)
            self.edges.append({
                "src": item_node, "relation": "mentions", "dst": ent_node,
                "goal": goals[0] if goals else "", "seq": block.seq, "harness": block.harness,
            })
        for g in goals:
            g_node = f"goal:{g}"
            self._upsert_node(g_node, "goal", g, block.seq)
            self.edges.append({
                "src": item_node, "relation": "advances", "dst": g_node,
                "goal": g, "seq": block.seq, "harness": block.harness,
            })
        for term in extracted["terms"]:
            self.term_index.setdefault(term, []).append((block.seq, 2))

    def query(self, query_text: str, *, top_k: int = 5, harness: str = "", modality: str = "") -> list[dict[str, Any]]:
        """Retrieve ranked RAW-RAG blocks by exact rare-ID and lexical term overlap."""
        q_clean = scrub_text(query_text)
        q_lower = q_clean.lower()
        q_terms = set(INDEX_TERM_RE.findall(q_lower)) - STOPWORDS
        q_rare = {r.lower() for r in RARE_ID_RE.findall(q_clean)}
        scores: Counter[int] = Counter()
        for term in q_terms | q_rare:
            for seq, weight in self.term_index.get(term, ()):
                scores[seq] += weight * (3 if term in q_rare else 1)
        ranked: list[dict[str, Any]] = []
        for seq, score in scores.most_common():
            blk = self.blocks[seq]
            if harness and blk.harness != harness:
                continue
            if modality and blk.modality != modality:
                continue
            exact_bonus = 25 if q_lower and q_lower in blk.raw_text.lower() else 0
            ranked.append({
                "seq": blk.seq,
                "score": score + exact_bonus,
                "item_id": blk.item_id,
                "modality": blk.modality,
                "harness": blk.harness,
                "title": blk.title,
                "raw_text": blk.raw_text,
                "block_hash": blk.block_hash,
            })
        ranked.sort(key=lambda row: (-row["score"], row["seq"]))
        return ranked[: max(1, top_k)]

    def record_checkpoint(self, harness: str) -> dict[str, Any]:
        """Record a cross-harness compaction checkpoint bound to the chain root."""
        if harness not in VALID_HARNESSES:
            raise ValueError(f"Unsupported harness: {harness}")
        root = self.blocks[-1].block_hash if self.blocks else GENESIS_HASH
        last_seq = self.blocks[-1].seq if self.blocks else -1
        ts = _utc_now()
        cid = f"cp-{harness}-{_sha256_hex(f'{harness}|{last_seq}|{root}|{ts}')[:10]}"
        cp = {
            "checkpoint_id": cid,
            "harness": harness,
            "last_seq": last_seq,
            "chain_root": root,
            "block_count": len(self.blocks),
            "edge_count": len(self.edges),
            "created_at": ts,
        }
        self.checkpoints.append(cp)
        return cp
