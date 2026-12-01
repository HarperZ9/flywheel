# Defensive PQC Concrete-Security and Galactic Crossover Oracle

`harness/pqc_security_oracle/` is a pure-stdlib MIT verification lane for offline post-quantum cryptography concrete-security auditing and asymptotic-versus-practical galactic crossover checks. It operates strictly on open mathematical benchmarks with zero live targets and zero network egress.

## Checks Performed

The oracle evaluates open NIST FIPS 203 (`ML-KEM-512/768/1024`), FIPS 204 (`ML-DSA-44/65/87`), and FIPS 205 (`SLH-DSA-128s/256s`) parameter sets against Core-SVP BKZ sieving cost models (`0.292 * beta` classical, `0.265 * beta` quantum, `0.2075 * beta` conservative lower bound) and hash-based Grover floors. Every parameter set must clear its NIST category floor.

For algorithmic crossover claims, the oracle computes the exact `log2(n)` threshold where an asymptotic method overtakes a practical baseline and classifies thresholds above `2^64` as `GALACTIC` rather than `PRACTICAL_CROSSOVER`. Every input fails closed on:

- Any live target, host, URL, IP address, or port specification (`zero_live_targets` invariant)
- Non-finite (`NaN`, `Inf`), boolean, or non-positive numeric parameters
- Parameter sets falling below their NIST category concrete-security floor
- Misclassified galactic crossover claims

## Usage

```text
python -m harness.pqc_security_oracle.pqc_oracle --benchmark
python -m harness.pqc_security_oracle.pqc_oracle --verify manifest.json
```

The command prints a canonical JSON verdict with a `SHA-256` digest, exiting `0` on pass and `2` on fail-closed rejection.

## Scope Limits

This module checks published mathematical parameter bounds and asymptotic crossover arithmetic offline. It does not perform live network probing, side-channel power analysis, or formal constant-time binary verification.
