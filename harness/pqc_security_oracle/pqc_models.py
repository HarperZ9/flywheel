# SPDX-License-Identifier: MIT
"""Open mathematical NIST PQC parameter benchmarks and galactic crossover cases (N86)."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any

SCHEMA = "flywheel.pqc-security-oracle/v1"

# Standard Core-SVP BKZ sieving cost constants (bits per blocksize beta).
CORE_SVP_CLASSICAL_COEFF = 0.292
CORE_SVP_QUANTUM_COEFF = 0.265
CORE_SVP_LOWER_COEFF = 0.2075

# Practical gate/memory crossover ceiling: log2(n) > 64 is strictly galactic.
GALACTIC_LOG2_THRESHOLD = 64.0

# Minimum Core-SVP classical/quantum floors per NIST security category.
LATTICE_CATEGORY_FLOORS: dict[int, tuple[float, float]] = {
    1: (118.0, 107.0),
    2: (125.0, 114.0),
    3: (180.0, 164.0),
    5: (250.0, 229.0),
}

HASH_CATEGORY_FLOORS: dict[int, tuple[float, float]] = {
    1: (128.0, 64.0),
    3: (192.0, 96.0),
    5: (256.0, 128.0),
}


@dataclass(frozen=True)
class PqcParameterSet:
    """Open mathematical parameter set for defensive PQC concrete-security auditing."""

    name: str
    standard: str
    family: str  # "lattice" | "hash"
    nist_category: int
    modulus_q: int
    ring_degree_n: int
    module_rank_k: int
    bkz_beta: float
    hash_classical_bits: float = 0.0
    hash_quantum_bits: float = 0.0

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class GalacticCrossoverCase:
    """Open mathematical comparison between a practical algorithm and an asymptotic one."""

    name: str
    baseline_coeff: float
    baseline_exponent: float
    asymptotic_coeff: float
    asymptotic_exponent: float
    practical_log2_budget: float
    expected_galactic: bool

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


OPEN_PQC_BENCHMARKS: tuple[PqcParameterSet, ...] = (
    PqcParameterSet("ML-KEM-512", "FIPS-203", "lattice", 1, 3329, 256, 2, 406.0),
    PqcParameterSet("ML-KEM-768", "FIPS-203", "lattice", 3, 3329, 256, 3, 625.0),
    PqcParameterSet("ML-KEM-1024", "FIPS-203", "lattice", 5, 3329, 256, 4, 874.0),
    PqcParameterSet("ML-DSA-44", "FIPS-204", "lattice", 2, 8380417, 256, 4, 432.0),
    PqcParameterSet("ML-DSA-65", "FIPS-204", "lattice", 3, 8380417, 256, 6, 640.0),
    PqcParameterSet("ML-DSA-87", "FIPS-204", "lattice", 5, 8380417, 256, 8, 895.0),
    PqcParameterSet("SLH-DSA-128s", "FIPS-205", "hash", 1, 0, 0, 0, 0.0, 128.0, 64.0),
    PqcParameterSet("SLH-DSA-256s", "FIPS-205", "hash", 5, 0, 0, 0, 0.0, 256.0, 128.0),
)

OPEN_GALACTIC_CASES: tuple[GalacticCrossoverCase, ...] = (
    GalacticCrossoverCase(
        name="cw_vs_strassen_matmul",
        baseline_coeff=7.0,
        baseline_exponent=2.807355,
        asymptotic_coeff=1e24,
        asymptotic_exponent=2.371552,
        practical_log2_budget=GALACTIC_LOG2_THRESHOLD,
        expected_galactic=True,
    ),
    GalacticCrossoverCase(
        name="asymptotic_sieve_vs_enum_mlkem1024",
        baseline_coeff=1.0,
        baseline_exponent=0.292,
        asymptotic_coeff=2.0**48,
        asymptotic_exponent=0.2075,
        practical_log2_budget=GALACTIC_LOG2_THRESHOLD,
        expected_galactic=True,
    ),
    GalacticCrossoverCase(
        name="karatsuba_vs_schoolbook_poly",
        baseline_coeff=1.0,
        baseline_exponent=2.0,
        asymptotic_coeff=4.0,
        asymptotic_exponent=1.584963,
        practical_log2_budget=GALACTIC_LOG2_THRESHOLD,
        expected_galactic=False,
    ),
)
