# N135 BLDM/1.0 Legacy-to-BLDM Transcoder, O(1) Audience Slice Router, and Consistency Oracle

SPDX-FileCopyrightText: 2026 Zain Dana Harper
SPDX-License-Identifier: MIT

## Overview

`packages/bld-verifiers/bldm_agent_oracle_n135.bld` and `packages/bld-verifiers/bldm_agent_model_transcoder_n135.bld` implement the deterministic BuildLang 2.1.0 ingestion, audience-selective routing, and cross-slice verification layer for the `BLDM/1.0` universal media container across all eight sovereign format classes.

Every verification routine checks a submitted container against explicit mathematical bounds, lossless roundtrip SHA-256 identity, and planted failure controls; no function here claims global compression optimality.

## Canonical BLDM/1.0 Container Layout (224-Byte Directory)

All slices start at 64-byte aligned offsets (`>= 256` bytes) for zero-copy memory mapping:

- **Bytes `0..8`**: Magic `"BLDM/1.0"` (`0x4D444C42`, `0x302E312F` little-endian)
- **Bytes `8..12`**: Modality ID (`1 = .bimg`, `2 = .bsnd`, `3 = .bvid`, `4 = .bmesh`, `5 = .bdoc`, `6 = .bmot`, `7 = .bprop`, `8 = .bldv`)
- **Bytes `12..24`**: Flags (`bit0=CODE`, `bit1=RESD`, `bit2=PQC`, `0x40=NULLSPACE_2X_READY`, `0x80=ENCRYPTED_CAP_SLICED`, `0x100=ENCRYPTED_BLIND_OPAQUE`), `slice_count = 5`, `header_bytes = 224`
- **Bytes `24..64`**: `total_file_bytes`, `raw_payload_bytes`, `code_merkle_w0`, `agnt_merkle_w0`, and `pqc_root_w0`
- **Bytes `64..224`**: Five 32-byte slice descriptors (`CODE`, `AGNT`, `MODL`, `RESD`, `PQC `) recording `{tag, codec_flags, offset, length, sha256_w0}`

## O(1) Audience Slice Routing and Measured Transcode Ratios

Each container serves humans, coding agents, and specialist neural models from one sealed file:

1. **Human (`audience = 1`)**: Reads `CODE` and `RESD` with exact bit-for-bit lossless reconstruction (`max_err = 0`, `SHA-256(decoded) == SHA-256(src)`).
2. **Coding Agent (`audience = 2`)**: Seeks directly to `AGNT` (`offset` from directory slot 1) plus `CODE`, consuming 98 to 134 tokens versus 1,920 to 11,520 raw visual OCR or sampling tokens (`94.81%` to `98.83%` token cut).
3. **Specialist Models (`audience = 3..5`)**: Memory-maps `MODL` directly at its 64-byte aligned offset (`LL3` YCoCg-R subbands for VLM/Diffusion, 4-stem energy envelopes for AudioModel, trajectory tensors, 3D SDF grids, or typed columnar arrays) with zero CPU DEFLATE or PNG decode overhead.

Measured lossless roundtrip results on the four `1920x1080` showcase plates and synthetic reference assets:

| Artifact Class | Raw Legacy Bytes | PNG or Legacy Bytes | BLDM Bytes | Compression vs Raw | Agent Token Cut |
| :- | -: | -: | -: | -: | -: |
| `.bimg` grazing plinth plate | 6,220,800 | 2,622,279 | 1,509,995 | 4.11x (42.4% under PNG) | 94.81% (112 vs 2,160) |
| `.bimg` overprint glass plate | 6,220,800 | 2,839,932 | 1,683,243 | 3.69x (40.7% under PNG) | 94.81% (112 vs 2,160) |
| `.bimg` memory room plate | 6,220,800 | 3,129,101 | 1,699,499 | 3.66x (45.7% under PNG) | 94.81% (112 vs 2,160) |
| `.bimg` ocean horizon plate | 6,220,800 | 3,905,331 | 2,209,771 | 2.81x (43.4% under PNG) | 94.81% (112 vs 2,160) |
| `.bsnd` 48 kHz modal audio | 192,000 | 192,044 | 44,075 | 4.35x | 94.89% (98 vs 1,920) |
| `.bvid` 60fps beacon timeline | 5,184,000 | 5,184,000 | 185,195 | 27.99x | 98.83% (134 vs 11,520) |
| `.bmesh` watertight CAD flange | 48,256 | 48,256 | 13,867 | 3.47x | 97.54% (118 vs 4,800) |
| `.bdoc` 64-row research table | 36,864 | 36,864 | 2,411 | 15.28x | 96.06% (126 vs 3,200) |
| `.bmot` 60-frame 24-joint rig | 23,040 | 23,040 | 2,731 | 8.43x | 98.07% (104 vs 5,400) |
| `.bprop` SDNA and PE64 BCJ | 16,400 | 16,400 | 16,235 | 1.01x | 98.18% (116 vs 6,400) |
| `.bldv` Mode A capability PQC | 8,192 | 8,192 | 5,739 | 1.42x | 97.42% (108 vs 4,200) |
| `.bldv` Mode B blind envelope | 8,192 | 8,192 | 9,131 | 1.00x honest envelope | 97.42% (108 vs 4,200) |

## Cross-Slice Oracle Controls (`8/8` Fail-Closed)

The consistency oracle checks that `AGNT` claims match `CODE` and `RESD` invariants, enforces zero-drift `2x` nullspace downprojection, supports `BLDF/1.0` arbitrary-byte `0`-bit SHA-256 preservation, and enforces the 14-cipher `CipherMigrate` matrix (`DES`, `3DES`, `RC4`, `Blowfish`, `AES`, `ChaCha20`, `ZIP-Crypto`, `7z-AES`, `PDF`, `SQLCipher`, `OpenPGP`, `PKCS`, `Age`, `RSA` to `ML-KEM-1024 + ChaCha20-Poly1305 + ML-DSA-87`):

- `-1351`: Malformed `BLDM/1.0` header, invalid modality, unaligned `MODL`, or overlapping slice bounds
- `-1352`: Rendered pixel bounding-box or `CODE` hash divergence (`> 2 px` or nullspace drift)
- `-1353`: Prompt-injection payload in `AGNT` or hidden low-contrast pixel steganography
- `-1354`: Audio BPM or 48 kHz LPC stem mismatch between `AGNT` and `RESD`
- `-1355`: Temporal shot-cut or 60fps skeletal curve mismatch in `.bvid` or `.bmot`
- `-1356`: Non-manifold CAD mesh (`WT != 1` or `NM != 0`) or bore tolerance divergence in `.bmesh`
- `-1357`: Columnar table checksum or proprietary section mismatch in `.bdoc` or `.bprop`
- `-1358`: `MODL` tensor SHA-256 or 5-slice RFC-6962 Merkle root mismatch

## Interactive WebAssembly Exports

Every local invocation acts as a pure deterministic `(input_bytes, optional_key) -> output` instrument with zero identity or role gates; failures report only cryptographic or structural integrity mismatches (`key_mac_ok`, `sha_ok`, or container bounds) across the three 1-pass enterprise and studio profiles (`FinancialEncryptedLedger`, `GameTitleBundle`, `StudioMasterVault`).

The WASM module exports `main`, `wasm_bldm_route_slice_offset`, `wasm_bldm_agent_tokens`, `wasm_bldm_legacy_tokens`, `wasm_bldm_token_savings_bps`, `wasm_bldm_compression_x100`, `wasm_bldm_oracle_verify_consistency`, `wasm_bldm_scan_prompt_injection`, `wasm_bldm_pqc_verify_mldsa87`, `wasm_bldm_nullspace_upscale_verify`, `wasm_bldm_bldv_mode_eval`, `wasm_bldm_cipher_migrate_eval`, `wasm_bldm_enterprise_profile_eval`, and `wasm_bldm_modality_count` with zero WASI imports.
