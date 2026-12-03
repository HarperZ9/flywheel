# Flywheel 2.3.0

Released 2026-12-02.

Flywheel 2.3.0 adds **BuildAegis (`N139`)**, a unified pure-BuildLang (`v2.1.0`) protective endpoint, zero-ReDoS web defense, and clean-room IP provenance engine (`packages/bld-verifiers/buildaegis_protective_web_ip_n139.bld` + `buildlang.superopt-cert/v1`), synchronizes `Formula/flywheel.rb` and `bucket/flywheel.json` onto PyPI `2.2.0`, and aligns `flywheel-verify` and `Flywheel Desktop` on `2.3.0` (`2.3.0+44`) while keeping 100% offline verification compatibility with all 1.x and 2.x sealed records.

## Highlights in 2.3.0

- **BuildAegis `N139` Unified Defensive Security Engine (100% Pure BuildLang):** Recomposes 11 owned security systems (`Phantom`, `WARDEN`, `Orca`, `Array`, `Seed`, `Aleph`, `BuildShield`, `Isomorph`, `Sofer`, `EMET`, `Secret-Redact-IO`) into three deterministic defensive pillars compiled both natively (`-O 3 --native-cpu --superopt`, `90` e-graph rewrites reducing MIR cost `141 -> 28`) and to zero-WASI WebAssembly (`99,400` bytes, `5` `env.print_*` imports only, bit-identical stdout).
  - **Pillar 1 (Endpoint & Privacy Defense):** `Phantom` Shannon fingerprint entropy quantification ($H = -\sum p_i \log_2 p_i$, reducing raw `46.000` bits to hardened `12.000` bits across cohort `>= 2048`), `W^X` memory-page verification, `Array`/`Orca` capability bounds, and `WARDEN` deterministic tick-stream auditing (`462.96M ticks/s` native, `140.79M ticks/s` WASM).
  - **Pillar 2 (Zero-ReDoS `O(N)` Web Shield & Policy Synthesis):** Bitmask-prefiltered direct-byte finite automaton detecting DOM-XSS, SQLi, SSRF bypasses (`127.0.0.1`, `169.254.169.254`, octal, hex, dword integer, `[::ffff:169.254.169.254]`, `[::1]`, `[fc00::/7]`, `@private` userinfo), prototype pollution, and permissive CORS/cookie configurations in `96.0 us` p50 at `49,153` bytes (`464.82 MB/s` native; `4.74x` faster mean than a 24-rule V8 regex baseline with zero backtracking risk), plus automated CSP Level 3, Trusted Types, SRI, and RFC 9421 `ML-DSA-87` policy generation.
  - **Pillar 3 (Clean-Room IP Provenance, Merkle Receipts & DLP):** `Isomorph` alpha-renamed AST + Winnowing (`k=5`, `w=4`) overlap detection (`4.8 us` native), `Sofer` FIPS 180-4 SHA-256 RFC-6962 Merkle + FIPS 204 `ML-DSA-87` verification (`31.9 us` native offline), `64`-sample spread-spectrum QIM ownership watermark recovery (`75%` crop tolerance), and `Secret-Redact-IO` Shannon-entropy + `O(1)`-space Luhn DLP redaction (`52.9 us` per `4 KB` native).
- **48-Vector Adversarial Suite & `10/10` Fail-Closed Controls:** Achieves `28/28` attack recall and `0/20` benign false positives (`851.2 us` native) plus `10/10` planted control enforcement (`-1391..-1400`).
- **Package Manager & Monorepo Version Alignment:** Updated `Formula/flywheel.rb` and `bucket/flywheel.json` to PyPI `flywheel-verify 2.2.0`, bumped `pyproject.toml`, `desktop/pubspec.yaml` (`2.3.0+44`), `desktop/lib/version.dart`, `CITATION.cff`, `codemeta.json`, `llms.txt`, `STATUS.md`, `ROADMAP.md`, and `CHANGELOG.md` to `2.3.0`.

## Integrity and Licensing

- Shipped rule-pack SHA-256 digest: `a76b7e8995c91861e92ce2198cd62d722deede9fb8307463c68b8aa5d5cdf8c4`.
- BuildAegis specification: [docs/BUILDAEGIS_PROTECTIVE_WEB_IP_SPEC.md](docs/BUILDAEGIS_PROTECTIVE_WEB_IP_SPEC.md).
- Licensing terms for the engine, desktop app, and bundled harnesses live in [docs/LICENSING.md](docs/LICENSING.md).
