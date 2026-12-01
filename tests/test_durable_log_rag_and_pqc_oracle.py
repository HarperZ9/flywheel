# SPDX-License-Identifier: MIT
"""Unit and 400-trial adversarial fuzz tests for durable_log_rag (N76/N82) and pqc_security_oracle (N86)."""

from __future__ import annotations

import copy
import json
import math
import random
from pathlib import Path
from typing import Any

from harness.durable_log_rag import (
    MAX_BLOCK_TOKENS,
    DurableLogStore,
    chunk_tokens,
    main as rag_main,
    run_compaction_survival_benchmark,
    scrub_text,
    verify_hash_chain,
)
from harness.pqc_security_oracle import (
    OPEN_GALACTIC_CASES,
    OPEN_PQC_BENCHMARKS,
    GalacticCrossoverCase,
    PqcParameterSet,
    evaluate_galactic_crossover,
    evaluate_parameter_set,
    evaluate_pqc_suite,
    main as pqc_main,
    verify_benchmark_manifest,
)


def _dump(path: Path, payload: Any) -> Path:
    path.write_text(json.dumps(payload), encoding="utf-8")
    return path


def test_durable_log_benchmark_and_cli(tmp_path: Path) -> None:
    verdict = run_compaction_survival_benchmark()
    assert verdict.passed
    assert verdict.planted_items == 8
    assert verdict.raw_rag_recall_at_1_pct == 100.0
    assert verdict.lossy_baseline_recall_at_1_pct == 62.5
    assert verdict.chain_verified
    assert verdict.max_block_tokens == 256
    assert verdict.tamper_control_code == -401
    assert verdict.lossy_control_code == -402
    assert verdict.oversize_control_code == -403
    assert verdict.seq_gap_control_code == -404
    assert verdict.ontology_nodes >= 16
    assert verdict.ontology_edges >= 16

    assert rag_main(["--benchmark"]) == 0

    store = DurableLogStore()
    long_text = " ".join(f"tok{i}" for i in range(600)) + " N76-LONG-999"
    blocks = store.ingest(
        modality="code_diff",
        harness="flywheel",
        source_uri="git://flywheel/long.py",
        title="Long Diff",
        raw_text=long_text,
        goal="N76",
    )
    assert len(blocks) == 3
    assert all(1 <= b.token_count <= MAX_BLOCK_TOKENS for b in blocks)
    assert verify_hash_chain(store.blocks)["ok"]

    valid_path = _dump(tmp_path / "blocks.json", {"blocks": [b.to_dict() for b in store.blocks]})
    assert rag_main(["--verify", str(valid_path)]) == 0

    tampered = [b.to_dict() for b in store.blocks]
    tampered[1]["raw_text"] = "tampered content"
    bad_path = _dump(tmp_path / "bad_blocks.json", {"blocks": tampered})
    assert rag_main(["--verify", str(bad_path)]) == 2


def test_durable_log_secret_redaction_and_cross_harness_checkpoints() -> None:
    fake_sk = "sk-" + "A1b2C3d4E5f6G7h8I9j0"
    fake_gh = "ghp_" + "1234567890abcdefghijkl"
    scrubbed = scrub_text(f"token {fake_sk} and {fake_gh} \u2014 note")
    assert fake_sk not in scrubbed
    assert fake_gh not in scrubbed
    assert "\u2014" not in scrubbed
    assert scrubbed.count("[REDACTED_SECRET]") == 2

    chunks = chunk_tokens(" ".join(f"w{i}" for i in range(512)), MAX_BLOCK_TOKENS)
    assert len(chunks) == 2 and all(cnt == 256 for _, cnt in chunks)

    store = DurableLogStore()
    store.ingest(
        modality="screenshot",
        harness="antigravity",
        source_uri="artifact://img/01.png",
        title="Screen Check",
        raw_text="Verified marker N82-CHK-512 in cross-harness run.",
        goal="N82",
    )
    cp = store.record_checkpoint("codex")
    assert cp["harness"] == "codex"
    assert cp["chain_root"] == store.blocks[-1].block_hash
    hits = store.query("N82-CHK-512", top_k=1)
    assert hits and hits[0]["seq"] == 0


def test_pqc_security_oracle_happy_path_and_cli(tmp_path: Path) -> None:
    verdict = evaluate_pqc_suite()
    assert verdict.passed
    assert verdict.zero_live_targets
    assert verdict.parameter_sets_evaluated == len(OPEN_PQC_BENCHMARKS)
    assert verdict.galactic_cases_evaluated == len(OPEN_GALACTIC_CASES)
    assert verdict.all_floors_met
    assert verdict.all_crossovers_matched
    assert len(verdict.verdict_sha256) == 64

    assert pqc_main(["--benchmark"]) == 0

    manifest = {
        "parameter_sets": [p.to_dict() for p in OPEN_PQC_BENCHMARKS],
        "galactic_cases": [c.to_dict() for c in OPEN_GALACTIC_CASES],
        "live_targets_allowed": False,
    }
    ok_path = _dump(tmp_path / "pqc_ok.json", manifest)
    assert pqc_main(["--verify", str(ok_path)]) == 0

    bad_live = copy.deepcopy(manifest)
    bad_live["target_host"] = "192.0.2.10"
    bad_path = _dump(tmp_path / "pqc_live.json", bad_live)
    assert pqc_main(["--verify", str(bad_path)]) == 2


def test_pqc_fail_closed_negative_controls() -> None:
    weak_kem = PqcParameterSet("ML-KEM-WEAK", "FIPS-203", "lattice", 1, 3329, 256, 2, 200.0)
    assert not evaluate_parameter_set(weak_kem)["passed"]

    nan_kem = PqcParameterSet("ML-KEM-NAN", "FIPS-203", "lattice", 1, 3329, 256, 2, math.nan)
    assert not evaluate_parameter_set(nan_kem)["passed"]

    inf_case = GalacticCrossoverCase("inf_case", 1.0, 2.0, math.inf, 1.5, 64.0, True)
    assert not evaluate_galactic_crossover(inf_case)["passed"]

    wrong_class = GalacticCrossoverCase("wrong_class", 7.0, 2.807355, 1e24, 2.371552, 64.0, False)
    assert not evaluate_galactic_crossover(wrong_class)["passed"]

    url_manifest = {
        "parameter_sets": [OPEN_PQC_BENCHMARKS[0].to_dict()],
        "galactic_cases": [OPEN_GALACTIC_CASES[0].to_dict()],
        "note": "https://live.example.invalid:443/probe",
    }
    res = verify_benchmark_manifest(url_manifest)
    assert not res.passed and not res.zero_live_targets


def _mutate_durable_blocks(blocks: list[dict[str, Any]], atk: int) -> None:
    if atk == 0:
        blocks[2]["block_hash"] = "0" * 64
    elif atk == 1:
        blocks[1]["prev_hash"] = "f" * 64
    elif atk == 2:
        blocks[0]["payload_sha256"] = "a" * 64
    elif atk == 3:
        blocks[2]["raw_text"] += " drift"
    elif atk == 4:
        blocks[1]["is_lossy_summary"] = 1
    elif atk == 5:
        blocks[0]["token_count"] = MAX_BLOCK_TOKENS + 1
    elif atk == 6:
        blocks[0]["token_count"] = 0
    elif atk == 7:
        blocks[2]["seq"] = 42
    elif atk == 8:
        blocks[1]["modality"] = "unknown_modality"
    else:
        blocks[1]["harness"] = "unknown_harness"


def _mutate_pqc_manifest(manifest: dict[str, Any], atk: int) -> None:
    if atk == 0:
        manifest["target_url"] = "https://example.invalid"
    elif atk == 1:
        manifest["live_targets_allowed"] = True
    elif atk == 2:
        manifest["parameter_sets"][0]["bkz_beta"] = 100.0
    elif atk == 3:
        manifest["parameter_sets"][0]["bkz_beta"] = -5.0
    elif atk == 4:
        manifest["parameter_sets"][0]["modulus_q"] = 0
    elif atk == 5:
        manifest["parameter_sets"][6]["hash_classical_bits"] = 64.0
    elif atk == 6:
        manifest["parameter_sets"][0]["nist_category"] = 99
    elif atk == 7:
        manifest["galactic_cases"][0]["expected_galactic"] = False
    elif atk == 8:
        manifest["galactic_cases"][0]["asymptotic_exponent"] = 3.5
    else:
        manifest["parameter_sets"][0]["name"] = "10.0.0.1:8080"


def test_adversarial_fuzz_400_trials() -> None:
    rng = random.Random(768286)
    store = DurableLogStore()
    for i in range(4):
        store.ingest(
            modality="code_diff",
            harness="flywheel",
            source_uri=f"git://flywheel/f{i}.py",
            title=f"Diff {i}",
            raw_text=f"Durable block {i} with marker N76-FZ-{100 + i}.",
            goal="N76",
        )
    base_blocks = [b.to_dict() for b in store.blocks]
    for trial in range(200):
        mutated = copy.deepcopy(base_blocks)
        _mutate_durable_blocks(mutated, rng.randrange(10))
        assert not verify_hash_chain(mutated)["ok"], f"durable_log bypass on trial {trial}"

    base_manifest = {
        "parameter_sets": [p.to_dict() for p in OPEN_PQC_BENCHMARKS],
        "galactic_cases": [c.to_dict() for c in OPEN_GALACTIC_CASES],
        "live_targets_allowed": False,
    }
    for trial in range(200):
        mutated = copy.deepcopy(base_manifest)
        _mutate_pqc_manifest(mutated, rng.randrange(10))
        assert not verify_benchmark_manifest(mutated).passed, f"pqc_oracle bypass on trial {trial}"
