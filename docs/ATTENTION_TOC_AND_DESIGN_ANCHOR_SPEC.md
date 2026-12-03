# N132 Goldratt Attention Firewall & Source-Material Design-Anchor Verifier

SPDX-FileCopyrightText: 2026 Zain Dana Harper
SPDX-License-Identifier: MIT

## Overview

`packages/bld-verifiers/attention_toc_and_design_anchor_n132.bld` implements two deterministic, zero-dependency verification engines compiled identically from one BuildLang 2.1.0 source file to native x86-64 (`-O 3 --superopt --emit-cert --strict-ownership`) and WebAssembly 1.0 (`--target wasm`):

1. **Engine 1 (`GoldrattAttentionFirewall`)**: Applies Eli Goldratt's Theory of Constraints to agentic software factories when compute and token throughput cease to be the bottleneck and human attention becomes the single non-elastic constraint.
2. **Engine 2 (`SourceMaterialDesignAnchor`)**: Measures quantitative fidelity between user-supplied reference art and layout anchors and candidate UI/CSS/HTML outputs, rejecting generic AI-prior reversions fail-closed.

All checks verify a submitted object against explicit thresholds and planted failure controls; no function here claims global optimality.

## Engine 1: Goldratt Theory-of-Constraints Attention Firewall

- **Reversibility and Blast-Radius Gate (`classify_and_batch_beads`)**: Local DevOps, health-check, and credential-rotation beads with `reversibility == 1`, `blast_bps <= 150`, `is_prod == 0`, and `oracle_verified == 1` resolve automatically via deterministic receipts. Remaining human taste decisions and signed production releases cluster by `cluster_id` into bounded daily attention batches (`batches <= B_max`). Across the `240`-bead reference slate, `212` DevOps beads auto-resolve and `28` human beads group into `7` batches (`97.08%` load reduction, `attn_cut_bps = 9708`).
- **Accountability Gate (`-1324`)**: Any irreversible change or production deployment lacking `human_signoff == 1` rejects fail-closed (`rc = -1324`).
- **False-Accept Oracle Gate (`-1327`)**: Any unverified or planted false-accept oracle claim rejects fail-closed (`rc = -1327`).
- **Outbound Agent-Entourage Circuit Breaker (`-1323`)**: Bounds outbound agent messages per hour (`out_msgs <= max_msgs_hr`) and cumulative dollar spend (`out_msgs * unit_cents <= budget_cap_cents`), tripping before runaway accountant or peer email floods occur.
- **Drum-Buffer-Rope Release Valve (`-1325`)**: Paces player-facing feature drops by `min(demand_features, absorption_cap, buffer_cap - active_wip)` and blocks unbuffered feature floods (`demand_features > absorption_cap * 4`).

## Engine 2: Source-Material Design-Anchor Anti-Prior Verifier

Audits UI/CSS/HTML descriptors against five source-art anchors in fixed-point `Q10` OKLab coordinates (Measured Drafting Sheet `#F6F3EC`, Open Ocean Night `#0B1926`, Amber-Brass `#8A4405`, Prussian Cerulean `#1D4E73`, and Beer-Lambert Overprint Vermilion `#D94126`):

1. **OKLab Palette Earth-Mover Distance (`oklab_emd_q10`)**: Weighted L2 OKLab ground distance to the nearest source anchor (`<= 130` in `Q10`, rejecting generic neon drift with `-1326`).
2. **Calm Ground / Negative-Space Ratio (`neg_space_bps`)**: Requires `>= 4800` bps (`48%`) quiet figure-ground breathing room (`6400` bps on Measured Drafting Sheet).
3. **Modular Scale Harmony (`scale_err_bps`)**: Compares `h1 / body` pixel scale ratio against `2.25x` within `<= 800` bps tolerance.
4. **Tactile Contour Ratio (`tactile_bps`)**: Requires `>= 5500` bps drafting hairline and optical depth fidelity with `glow_px <= 4`.
5. **AI-Prior Reversion Scanner (`scan_css_text_single_pass`, `-1321` and `-1322`)**: Flags generic neon glows (`box-shadow` cyan/magenta halos, `#00ffff`, `#ff00ff`, `bento-grid`, `cyber-gradient`) with `-1321` and flags separated uppercase `A / B / C` label strips and UTF-8 em/en dashes with `-1322`.

## Fail-Closed Planted Controls (`8/8`)

| Control Code | Invariant Enforced | Planted Attack Trigger |
| :- | :- | :- |
| `-1321` | AI-prior glow suppression | `box-shadow: 0 0 24px rgba(0, 255, 255, 0.7)` and `#00ffff` |
| `-1322` | Label-strip and dash hygiene | Uppercase slash-separated metadata label strip or em/en dash |
| `-1323` | Outbound entourage cost cap | `420` outbound emails at `$0.30` (`$126.00 > $25.00` cap) |
| `-1324` | Irreversible prod human gate | Production deploy bead without `human_signoff == 1` |
| `-1325` | DBR player absorption cap | `100` features/day vs `3`/day absorption capacity |
| `-1326` | OKLab source palette anchor | Neon cyan/magenta palette drifting beyond `130` `Q10` EMD |
| `-1327` | Independent oracle gate | Planted `false_accept == 1` unverified oracle bead |
| `-1328` | Tamper-evident receipt seal | 1-bit flip on `master_seal` rejected by `verify_receipt_seal` |

## WebAssembly Interactive Exports

The WebAssembly twin exports `main`, `audit_css_text_wasm(src)`, `audit_design_anchor_wasm(...)`, `compute_oklab_dist_q10(...)`, and `goldratt_firewall_eval_wasm(...)` alongside standard `memory`, `__alloc`, and `__str_new` using only the five `env.print_*` stdout imports.
