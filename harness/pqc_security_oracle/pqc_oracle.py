# SPDX-License-Identifier: MIT
"""Fail-closed defensive PQC concrete-security and galactic crossover oracle (N86)."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Sequence

from .pqc_models import (
    CORE_SVP_CLASSICAL_COEFF,
    CORE_SVP_LOWER_COEFF,
    CORE_SVP_QUANTUM_COEFF,
    GALACTIC_LOG2_THRESHOLD,
    HASH_CATEGORY_FLOORS,
    LATTICE_CATEGORY_FLOORS,
    OPEN_GALACTIC_CASES,
    OPEN_PQC_BENCHMARKS,
    SCHEMA,
    GalacticCrossoverCase,
    PqcParameterSet,
)

LIVE_TARGET_KEYS = frozenset({
    "target_host", "target_url", "target_ip", "endpoint", "remote_host", "live_target", "socket",
})
LIVE_TARGET_RE = re.compile(r"(?:https?://|wss?://|\b\d{1,3}(?:\.\d{1,3}){3}\b|:[0-9]{2,5}\b)")


@dataclass(frozen=True)
class PqcOracleVerdict:
    """Deterministic verdict for defensive PQC and galactic crossover evaluation."""

    schema: str
    passed: bool
    zero_live_targets: bool
    parameter_sets_evaluated: int
    galactic_cases_evaluated: int
    all_floors_met: bool
    all_crossovers_matched: bool
    parameter_results: tuple[dict[str, Any], ...]
    galactic_results: tuple[dict[str, Any], ...]
    errors: tuple[str, ...]
    verdict_sha256: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def _is_finite_number(val: Any) -> bool:
    return not isinstance(val, bool) and isinstance(val, (int, float)) and math.isfinite(val)


def _check_no_live_targets(obj: Any) -> list[str]:
    """Fail closed if any live network target, URL, or IP appears in benchmark input."""
    hits: list[str] = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            key_l = str(k).lower()
            if key_l in LIVE_TARGET_KEYS and v not in (None, "", False):
                hits.append(f"forbidden_live_target_key:{k}")
            hits.extend(_check_no_live_targets(v))
    elif isinstance(obj, (list, tuple)):
        for item in obj:
            hits.extend(_check_no_live_targets(item))
    elif isinstance(obj, str) and LIVE_TARGET_RE.search(obj):
        hits.append("forbidden_live_target_value")
    return hits


def evaluate_parameter_set(param: PqcParameterSet) -> dict[str, Any]:
    """Evaluate concrete classical and quantum security bits for one open PQC parameter set."""
    errors: list[str] = []
    if param.family not in ("lattice", "hash"):
        return {"name": param.name, "passed": False, "errors": ["unsupported_family"]}

    if param.family == "lattice":
        if param.nist_category not in LATTICE_CATEGORY_FLOORS:
            errors.append("invalid_nist_category")
        if not _is_finite_number(param.bkz_beta) or param.bkz_beta <= 0:
            errors.append("invalid_bkz_beta")
        if isinstance(param.modulus_q, bool) or param.modulus_q <= 0:
            errors.append("invalid_modulus_q")
        if isinstance(param.ring_degree_n, bool) or param.ring_degree_n <= 0:
            errors.append("invalid_ring_degree_n")
        if isinstance(param.module_rank_k, bool) or param.module_rank_k <= 0:
            errors.append("invalid_module_rank_k")
        if errors:
            return {"name": param.name, "passed": False, "errors": errors}
        classical_bits = round(CORE_SVP_CLASSICAL_COEFF * float(param.bkz_beta), 2)
        quantum_bits = round(CORE_SVP_QUANTUM_COEFF * float(param.bkz_beta), 2)
        conservative_bits = round(CORE_SVP_LOWER_COEFF * float(param.bkz_beta), 2)
        min_c, min_q = LATTICE_CATEGORY_FLOORS[param.nist_category]
    else:
        if param.nist_category not in HASH_CATEGORY_FLOORS:
            errors.append("invalid_nist_category")
        if not _is_finite_number(param.hash_classical_bits) or param.hash_classical_bits <= 0:
            errors.append("invalid_hash_classical_bits")
        if not _is_finite_number(param.hash_quantum_bits) or param.hash_quantum_bits <= 0:
            errors.append("invalid_hash_quantum_bits")
        if errors:
            return {"name": param.name, "passed": False, "errors": errors}
        classical_bits = round(float(param.hash_classical_bits), 2)
        quantum_bits = round(float(param.hash_quantum_bits), 2)
        conservative_bits = quantum_bits
        min_c, min_q = HASH_CATEGORY_FLOORS[param.nist_category]

    if classical_bits < min_c:
        errors.append(f"classical_bits_below_floor:{classical_bits}<{min_c}")
    if quantum_bits < min_q:
        errors.append(f"quantum_bits_below_floor:{quantum_bits}<{min_q}")
    return {
        "name": param.name,
        "standard": param.standard,
        "family": param.family,
        "nist_category": param.nist_category,
        "classical_bits": classical_bits,
        "quantum_bits": quantum_bits,
        "conservative_bits": conservative_bits,
        "floor_classical": min_c,
        "floor_quantum": min_q,
        "passed": len(errors) == 0,
        "errors": errors,
    }


def evaluate_galactic_crossover(case: GalacticCrossoverCase) -> dict[str, Any]:
    """Compute exact log2 crossover n where c_asym * n^e_asym == c_base * n^e_base."""
    nums = (
        case.baseline_coeff,
        case.baseline_exponent,
        case.asymptotic_coeff,
        case.asymptotic_exponent,
        case.practical_log2_budget,
    )
    if not all(_is_finite_number(v) for v in nums):
        return {"name": case.name, "passed": False, "errors": ["non_finite_parameter"]}
    if case.baseline_coeff <= 0 or case.asymptotic_coeff <= 0 or case.practical_log2_budget <= 0:
        return {"name": case.name, "passed": False, "errors": ["non_positive_parameter"]}
    exp_delta = float(case.baseline_exponent) - float(case.asymptotic_exponent)
    if exp_delta <= 0:
        return {"name": case.name, "passed": False, "errors": ["asymptotic_exponent_not_smaller"]}

    log2_n = math.log2(float(case.asymptotic_coeff) / float(case.baseline_coeff)) / exp_delta
    is_galactic = log2_n > float(case.practical_log2_budget)
    classification = "GALACTIC" if is_galactic else "PRACTICAL_CROSSOVER"
    errors: list[str] = []
    if is_galactic != bool(case.expected_galactic):
        errors.append(f"crossover_classification_mismatch:{classification}")
    return {
        "name": case.name,
        "log2_crossover_n": round(log2_n, 3),
        "practical_log2_budget": float(case.practical_log2_budget),
        "classification": classification,
        "is_galactic": is_galactic,
        "passed": len(errors) == 0,
        "errors": errors,
    }


def evaluate_pqc_suite(
    parameter_sets: Sequence[PqcParameterSet] = OPEN_PQC_BENCHMARKS,
    galactic_cases: Sequence[GalacticCrossoverCase] = OPEN_GALACTIC_CASES,
    raw_manifest: dict[str, Any] | None = None,
) -> PqcOracleVerdict:
    """Run defensive PQC concrete-security and galactic crossover oracle over open math."""
    errors: list[str] = []
    if raw_manifest is not None:
        errors.extend(_check_no_live_targets(raw_manifest))
    zero_live = len(errors) == 0

    param_rows = tuple(evaluate_parameter_set(p) for p in parameter_sets)
    gal_rows = tuple(evaluate_galactic_crossover(c) for c in galactic_cases)
    if not param_rows:
        errors.append("empty_parameter_sets")
    if not gal_rows:
        errors.append("empty_galactic_cases")
    for row in param_rows:
        if not row["passed"]:
            errors.append(f"param_fail:{row['name']}:{','.join(row['errors'])}")
    for row in gal_rows:
        if not row["passed"]:
            errors.append(f"galactic_fail:{row['name']}:{','.join(row['errors'])}")

    all_floors = bool(param_rows) and all(r["passed"] for r in param_rows)
    all_cross = bool(gal_rows) and all(r["passed"] for r in gal_rows)
    body = {
        "schema": SCHEMA,
        "zero_live_targets": zero_live,
        "parameter_results": list(param_rows),
        "galactic_results": list(gal_rows),
        "errors": errors,
    }
    digest = hashlib.sha256(
        json.dumps(body, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()
    return PqcOracleVerdict(
        schema=SCHEMA,
        passed=len(errors) == 0,
        zero_live_targets=zero_live,
        parameter_sets_evaluated=len(param_rows),
        galactic_cases_evaluated=len(gal_rows),
        all_floors_met=all_floors,
        all_crossovers_matched=all_cross,
        parameter_results=param_rows,
        galactic_results=gal_rows,
        errors=tuple(errors),
        verdict_sha256=digest,
    )


def verify_benchmark_manifest(manifest: dict[str, Any]) -> PqcOracleVerdict:
    """Parse and verify a JSON open-math PQC benchmark manifest fail-closed."""
    live_hits = _check_no_live_targets(manifest)
    if live_hits:
        return evaluate_pqc_suite((), (), raw_manifest=manifest)
    if manifest.get("live_targets_allowed") is True:
        return evaluate_pqc_suite((), (), raw_manifest={"live_target": True})
    try:
        params = [PqcParameterSet(**item) for item in manifest.get("parameter_sets", [])]
        cases = [GalacticCrossoverCase(**item) for item in manifest.get("galactic_cases", [])]
    except TypeError:
        return evaluate_pqc_suite((), (), raw_manifest=manifest)
    return evaluate_pqc_suite(params, cases, raw_manifest=manifest)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Flywheel defensive PQC concrete-security oracle (N86)")
    parser.add_argument("--verify", type=Path, default=None, help="Verify an open-math JSON benchmark manifest")
    parser.add_argument("--benchmark", action="store_true", help="Run built-in NIST PQC and galactic crossover suite")
    args = parser.parse_args(argv)

    if args.verify is not None:
        try:
            payload = json.loads(args.verify.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            print(json.dumps({"passed": False, "errors": [f"read_error:{exc}"]}, indent=2))
            return 2
        if not isinstance(payload, dict):
            print(json.dumps({"passed": False, "errors": ["manifest_not_object"]}, indent=2))
            return 2
        verdict = verify_benchmark_manifest(payload)
    else:
        verdict = evaluate_pqc_suite()

    print(json.dumps(verdict.to_dict(), indent=2))
    return 0 if verdict.passed else 2


if __name__ == "__main__":
    raise SystemExit(main())
