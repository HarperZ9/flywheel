<!-- writing-profile: readme -->
# BuildAegis N139: Defensive Endpoint, Zero-ReDoS Web & Clean-Room IP Security

`packages/bld-verifiers/buildaegis_protective_web_ip_n139.bld` (compiled natively with BuildLang `v2.1.0` `--superopt -O 3 --native-cpu` and to zero-WASI WebAssembly via `--target wasm -O 2`) unifies 11 protective security engines (`Phantom`, `WARDEN`, `Orca`, `Array`, `Seed`, `Aleph`, `BuildShield`, `Isomorph`, `Sofer`, `EMET`, and `Secret-Redact-IO`) behind a single strictly linear-time defensive boundary.

All functionality in BuildAegis N139 is protective and defensive: privacy-budget hardening, memory/capability invariant checks, injection and SSRF blocking, least-privilege security header synthesis, clean-room AST IP provenance, cryptographic receipt verification, and secret redaction. No keyless decryption, cipher cracking, DRM bypass, classifier evasion, or offensive exploit primitives exist in any module.

## Three Defensive Pillars

### 1. Protective Endpoint & Privacy Exposure Defense (`Phantom` + `WARDEN` + `Orca` + `Array` + `Seed`)

- Quantifies browser and hardware fingerprint exposure entropy in Shannon bits ($H = -\sum p_i \log_2 p_i$) across GPU renderer, audio, canvas, SMBIOS, MAC, and TPM surfaces (`46.000` raw bits reduced to `12.000` hardened bits with minimum cohort size `>= 2048`).
- Enforces `W^X` page invariants (rejecting `WRITE | EXEC` mappings with `-1391`) and monotonic `Orca`/`Array` capability bounds (`-1392`).
- Verifies deterministic telemetry/syscall tick streams (`462.96M ticks/s` native over `50,000,000` ticks; `140.79M ticks/s` in zero-WASI WebAssembly over `20,000,000` ticks).

### 2. Zero-ReDoS Strictly `O(N)` Web Security Shield & Policy Synthesizer (`Aleph` + `BuildShield` + `Relay`)

- Scans raw request payloads directly over byte slices with a two-word `u64` ASCII bitmask pre-filter and bounded normalization (percent-encoding and `\xHH`), guaranteeing `O(N)` worst-case runtime with zero dynamic allocation on clean traffic and zero catastrophic backtracking.
- Detects DOM-XSS (`<script`, `%3cscript`, `<svg`, `<iframe`, `<img ... onerror`, `javascript:`, `vbscript:`, `data:text/html`, `eval(`, DOM sinks), SQLi (`UNION/**/ALL/**/SELECT`, tautomeries, stacked DDL/EXEC, `SLEEP`/`WAITFOR`/`PG_SLEEP`), prototype pollution (`__proto__`, `constructor.prototype`, `Object.prototype`), and SSRF host bypasses (`127.0.0.0/8`, `169.254.169.254`, `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`, `100.64.0.0/10`, octal `0177.0.0.1`, hex `0x7f000001`, dword integers `2130706433` and `2852039166`, IPv6 `[::1]`, `[::ffff:169.254.169.254]`, `[fc00::/7]`, `[fe80::]`, metadata hostnames, and `@` userinfo redirection).
- Audits CORS + credentials (`-1395`) and requires `__Host-` prefix, `Path=/`, `Secure`, `HttpOnly`, and `SameSite=Strict` on `Set-Cookie`.
- Generates minimal-privilege CSP Level 3 (`default-src 'none'`, SHA-256 nonces/hashes, `'strict-dynamic'`, `require-trusted-types-for 'script'`, `frame-ancestors 'none'`) and RFC 9421 `ML-DSA-87` signature bases.

### 3. Enterprise IP Provenance, Merkle Receipts & DLP (`Isomorph` + `Sofer` + `Secret-Redact-IO` + `EMET` + `CMMNS`)

- **Clean-Room AST & Winnowing (`Isomorph`):** Normalizes comments, literals, and alpha-renames identifiers into canonical positional IDs before `k=5`, `w=4` Winnowing fingerprinting, flagging renamed code clones (`10000` bps overlap on renamed variants vs `0` bps on independent clean-room structure).
- **Tamper-Evident Receipts (`Sofer` + `EMET`):** Pure FIPS 180-4 SHA-256 RFC-6962 Merkle tree verification paired with FIPS 204 `ML-DSA-87` lattice primitive-root (`1753^256 mod 8380417 == 8380416`) and infinity-norm/hint bounds (`31.9 us` native offline).
- **Ownership Watermarking (QIM):** 64-sample spread-spectrum Quantization Index Modulation recovering 16-bit payloads cleanly at `75%` crop retention under `+/-2` LSB jitter while rejecting stripped watermarks fail-closed (`-1398`).
- **Zero-Egress DLP (`Secret-Redact-IO`):** Streaming `O(N)` secret/key/PII scanner with Shannon entropy gating (`H >= 2.4` bits/char) and constant-space parity Luhn checking (`[REDACTED:api_token]`, `[REDACTED:pem_key]`, `[REDACTED:jwt]`, `[REDACTED:secret_field]`, `[REDACTED:us_ssn]`, `[REDACTED:pan_card]`).

## Fail-Closed Controls (`-1391..-1400`)

| Code | Domain | Trigger Verified |
| :--- | :--- | :--- |
| `-1391` | Endpoint `W^X` | Mutable + executable memory permission (`WRITE \| EXEC`) |
| `-1392` | `Array` / `Orca` Caps | Out-of-bounds span, missing mask grant, or monotonicity violation |
| `-1393` | Web Injection | DOM-XSS, SQLi, or prototype pollution payload |
| `-1394` | Web SSRF | Private CIDR, IMDS, octal/hex/dword IP, or IPv6 bypass URL |
| `-1395` | HTTP Headers | Wildcard/null CORS with credentials or weak `Set-Cookie` attributes |
| `-1396` | `Isomorph` IP Guard | Alpha-renamed structural clone exceeding overlap threshold |
| `-1397` | `Sofer` Provenance | 1-bit Merkle leaf tamper or invalid `ML-DSA-87` root/norm |
| `-1398` | QIM Watermark | Stripped watermark or excessive crop loss below recovery floor |
| `-1399` | `Secret-Redact-IO` DLP | Unredacted API token, private key, or PII egress |
| `-1400` | `Phantom` Privacy | Fingerprint exposure above configured Shannon bit budget |

## Measured Local Benchmarks (2026-12-02)

All numbers below were measured on the same Windows workstation without mocking or skipping any of the `48` suite vectors (`28/28` attack recall, `0/20` benign false positives) or `10/10` negative controls:

| Workload | Native BuildLang (`-O 3 --native-cpu --superopt`) | Zero-WASI WASM (`--target wasm -O 2`, Node V8) | Local Baseline Comparison |
| :--- | :--- | :--- | :--- |
| `49,153 B` Pathological Web Scan | `96.0 us` p50 (`464.82 MB/s`) | `1.240 ms` p50 (`38.11 MB/s`) | `js_24rule_regex_waf`: `146.6 us` p50 / `501.6 us` mean (`98.0 MB/s`, `4.74x` slower mean); backtracking `^(?:a+)+$` stalls exponentially (`447.4 ms` Python / `456.2 ms` V8 at just `24` chars, `1457.3 ms` V8 at `26` chars) |
| `1,024 B` Web Payload Scan | `2.00 us` p50 (`491.62 MB/s`) | `32.10 us` p50 (`27.45 MB/s`) | Strictly proportional `O(N)` scaling (`8,192 B`: `16.1 us` native / `250.5 us` WASM) |
| `3,960 B` DLP Scan (36 tokens) | `52.9 us` p50 (`61.77 MB/s`) | `626.2 us` p50 (`5.95 MB/s`) | Includes full per-token Shannon entropy gating, `O(1)` Luhn checking, and span bounds; `js_6rule_regex` pattern-only check without entropy/Luhn runs in `7.6 us` p50 (`138.8 MB/s`) |
| `WARDEN` Tick Stream Verification | `462.96M ticks/s` (`50M` in `0.108 s`) | `140.79M ticks/s` (`20M` in `0.142 s`) | Single-pass arithmetic + FNV-1a verification loop |
| `Sofer` Merkle + `ML-DSA-87` Check | `31.9 us` p50 | `139.4 us` p50 | Fully offline (no OIDC or remote transparency log network roundtrip) |
| `Isomorph` AST + Winnowing | `4.8 us` p50 | `35.6 us` p50 | Alpha-canonicalized positional AST k-grams (`k=5`, `w=4`) |
| `QIM` Watermark (75% crop) | `0.60 us` p50 | `3.70 us` p50 | Recovers 16-bit payload under `+/-2` LSB noise |
| End-to-End `buildc bench` (`10` runs) | `11.682 ms` p50 (`10.053 ms` min) | Bit-identical `stdout` vs native | `buildlang.superopt-cert/v1`: `90` rewrites, cost `141 -> 28`, 3-run C emission hash identical |

## Zero-WASI WebAssembly Export ABI

Exported by `buildaegis_n139.wasm` (`99,400` bytes, importing only `env.{print_i64, print_u64, print_f64, print_bool, print_str}`):

- `wasm_buildaegis_tool_count() -> i64`
- `wasm_buildaegis_phantom_entropy_x1000(gpu_b, aud_b, cvs_b, smb_b, mac_b, tpm_b) -> i64`
- `wasm_buildaegis_phantom_audit_policy(hardened, wx_perm, cap_off, cap_len, cap_max) -> i64`
- `wasm_buildaegis_warden_ticks(n_ticks) -> i64`
- `wasm_buildaegis_scan_web_payload(payload: str) -> i64`
- `wasm_buildaegis_scan_web_threat_mask(payload: str) -> i64`
- `wasm_buildaegis_audit_http_headers(cors_origin: str, allow_creds: i64, set_cookie: str) -> i64`
- `wasm_buildaegis_synth_csp_header(allow_wasm: i64, script_sha256_b64: str) -> str`
- `wasm_buildaegis_synth_rfc9421_base(method: str, target_uri: str, keyid: str, digest_b64: str) -> str`
- `wasm_buildaegis_isomorph_similarity_bps(src_a: str, src_b: str) -> i64`
- `wasm_buildaegis_dlp_scan_count(txt: str) -> i64`
- `wasm_buildaegis_dlp_redact(txt: str) -> str`
- `wasm_buildaegis_qim_watermark_roundtrip(payload16, crop_pct, noise_lsb) -> i64`
- `wasm_buildaegis_verify_merkle_mldsa(tamper_bit, z_inf, hints) -> i64`
- `wasm_buildaegis_redos_50kb_scan_checksum() -> i64`
- `wasm_buildaegis_run_48_vector_suite() -> i64`

## Reproducing Locally

```sh
buildc check --strict-ownership packages/bld-verifiers/buildaegis_protective_web_ip_n139.bld
buildc lint packages/bld-verifiers/buildaegis_protective_web_ip_n139.bld
buildc verify-cert packages/bld-verifiers/buildaegis_protective_web_ip_n139.superopt.cert.json
buildc run --release --superopt packages/bld-verifiers/buildaegis_protective_web_ip_n139.bld
```
