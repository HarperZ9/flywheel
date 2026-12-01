# SPDX-License-Identifier: MIT
"""Defensive PQC concrete-security and galactic crossover oracle (N86, open math only)."""

from __future__ import annotations

from .pqc_models import (
    CORE_SVP_CLASSICAL_COEFF,
    CORE_SVP_LOWER_COEFF,
    CORE_SVP_QUANTUM_COEFF,
    GALACTIC_LOG2_THRESHOLD,
    OPEN_GALACTIC_CASES,
    OPEN_PQC_BENCHMARKS,
    SCHEMA,
    GalacticCrossoverCase,
    PqcParameterSet,
)
from .pqc_oracle import (
    PqcOracleVerdict,
    evaluate_galactic_crossover,
    evaluate_parameter_set,
    evaluate_pqc_suite,
    main,
    verify_benchmark_manifest,
)

__all__ = [
    "CORE_SVP_CLASSICAL_COEFF",
    "CORE_SVP_LOWER_COEFF",
    "CORE_SVP_QUANTUM_COEFF",
    "GALACTIC_LOG2_THRESHOLD",
    "GalacticCrossoverCase",
    "OPEN_GALACTIC_CASES",
    "OPEN_PQC_BENCHMARKS",
    "PqcOracleVerdict",
    "PqcParameterSet",
    "SCHEMA",
    "evaluate_galactic_crossover",
    "evaluate_parameter_set",
    "evaluate_pqc_suite",
    "main",
    "verify_benchmark_manifest",
]
