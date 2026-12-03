<!-- writing-profile: readme -->
# Domain Migration Guide and Peer-Comparison Benchmarks

Flywheel (`v2.3.0`, OSI-approved MIT License, `33` standalone packages) replaces unverified agent chains, lossy RAG chunkers, cloud proxy routers, and soft LLM-judge wrappers with local capability gates, primary-source authority checks, deterministic BuildLang and Rust byte witnesses, and offline-verifiable `engine-receipt/1` trails.

This guide provides five step-by-step domain migration playbooks followed by the full peer-comparison benchmark tables and their reproducible commands.

---

## Part 1: Step-by-Step Domain Migration Playbooks

### 1. From LangChain, LangGraph, and Unverified Agent Wrappers to `Flywheel v2.3.0`

**What changes:** Typical agent wrappers pass tool schemas directly to a chat model, execute shell or HTTP calls without AST inspection, and rely on prompt instructions for safety. Flywheel separates proposal from disposal: `accountable-surface` gates every action default-deny (`ALLOW`, `DENY`, or `NEEDS_HUMAN`), the shell AST capability parser inspects commands before execution, `Three-Plate Oracle` traps `sorry`, `admit`, `assert True`, and secret leaks (`115/115` recall), and every step seals to an `engine-receipt/1` hash chain.

| Legacy Pattern (LangChain or Custom Wrapper) | Flywheel `v2.3.0` Equivalent | Verification Gain |
| :-- | :-- | :-- |
| `AgentExecutor` / `create_react_agent` with raw `subprocess` | `flywheel code` or `packages/relay` + shell AST capability gate | Quoted strings pass; command substitutions and unapproved egress block with structured reason returned to model |
| Prompt-only "double check your math" self-critique | `flywheel check-output --contract <file> --lean <file> --verify-lean` | Independent authority lookup + optional Lean 4 kernel theorem (`HOLD` on mismatch, exit `1` or `3`) |
| Unstructured dict state across nodes | `packages/forum` + `packages/canon` + `stateful-provider-swap` (`10/10` pass) | Replayable multi-agent ledger that survives mid-session model and provider swaps |
| Custom Python middleware hooks | `packages/accountable-surface` (`operator_policy.py`) | Path containment, SHA-256 observation binding, and tamper-evident action journals |

**Migration recipe:**

1. Replace direct provider SDK base URLs with `http://127.0.0.1:8799/v1` (`flywheel up`) so every model call lands on a local fsync ledger immediately, with zero prompt rewrites.
2. Move post-generation regex or Pydantic checks into a declarative `check-output` contract (`docs/OUTPUT-VALIDATION.md`) naming the authoritative script, table, or tolerance for each output field.
3. Wrap filesystem and shell tools with `accountable_surface.operator_policy` grants so out-of-scope paths trigger `DENY` or `NEEDS_HUMAN` before execution.
4. Archive `gate_envelope.json` or the session receipt log in CI artifacts; any auditor can re-verify offline with Python's standard library alone (`21.5 us` per record).

---

### 2. From LlamaIndex / Lossy Summary RAG / Vector DB Silos to `durable_log_rag` + `Gather` + `Mneme`

**What changes:** Sliding-window chunkers and LLM conversation compactors rewrite source text into lossy summaries, erasing exact commit hashes, error codes, legal citations, and rare identifiers (`62.5%` Recall-at-1 on compaction survival). `harness/durable_log_rag` (`N76`/`N82`) stores append-only `256`-token RAW-RAG blocks sealed in a SHA-256 hash chain with deterministic entity, rare-identifier, and goal-graph indexing (`100.0%` Recall-at-1 across `8/8` multimodal items, `0` external runtime dependencies).

| Legacy RAG Component | Flywheel `v2.3.0` Component | Verification Gain |
| :-- | :-- | :-- |
| External vector DB container + embedding API key | `harness/durable_log_rag` + `packages/mneme` (pure Python stdlib, MIT) | `100.0%` Recall-at-1 on exact identifiers after context compaction; zero network egress |
| Unverified PDF/audio/video scrapers | `packages/gather` (`gather/deconstruct/`) | Deterministic local extraction of audio stems, LUFS, spectral metrics, video contact frames, and SHA-256 provenance |
| Heuristic ctags / regex code search | `packages/index` | Offline repository symbol and call-graph maps with exact file and line citations |
| Unchecked retrieved context chunks | `packages/emet` (`#![forbid(unsafe_code)]` Rust + 4-language verifiers) | Cryptographic byte-witness check proving retrieved spans match primary source bytes |

**Migration recipe:**

```sh
# Benchmark and verify append-only 256-token RAW-RAG blocks offline
python -m harness.durable_log_rag.survival_oracle --benchmark
python -m harness.durable_log_rag.survival_oracle --verify blocks.json
```

Planted negative controls enforce four invariants fail-closed: `-401` tampered `block_hash`/`prev_hash`/`payload_sha256`, `-402` lossy summary overwrite (`is_lossy_summary != 0`), `-403` block over `256` tokens, and `-404` non-monotonic sequence gap.

---

### 3. From Hosted Routers (OpenRouter / LiteLLM Proxy) to the Local `Flywheel` Gateway

**What changes:** Hosted proxy routers require sending prompts through a third-party cloud hop and trusting remote usage logs. Heavy proxy containers pull dozens of transitive dependencies. Flywheel runs a zero-dependency stdlib gateway on `127.0.0.1:8799` speaking OpenAI Chat Completions (`/v1/chat/completions`), OpenAI Responses (`/v1/responses`), and Anthropic Messages (`/v1/messages`) simultaneously.

**Migration recipe:**

```sh
# 1. Store provider keys in your OS credential store (never written to plaintext files)
flywheel setup --provider anthropic
flywheel setup --provider openai

# 2. Start the local gateway
flywheel app --port 8799

# 3. Point existing OpenAI or Anthropic clients to localhost
export OPENAI_BASE_URL="http://127.0.0.1:8799/v1"
export OPENAI_API_KEY="$(cat ~/.flywheel/gateway.token)"
export ANTHROPIC_BASE_URL="http://127.0.0.1:8799"
export ANTHROPIC_AUTH_TOKEN="$(cat ~/.flywheel/gateway.token)"
```

Measured on 100 warm requests (`scripts/bench_gateway_overhead.py`), plain `/v1/messages` and `/v1/responses` calls add `5.81 ms` median latency (`3.36 ms` to `3.63 ms` time-to-first-byte on streams), including two durable disk `fsync` ledger commits (`started` before upstream send, `end` with virtual-key budget debit before caller return).

---

### 4. From Ad-Hoc Regex / Unsealed Dataset Scripts to `Data Forge` (`harness/data_forge`)

**What changes:** Hand-rolled dataset scripts often leak credentials or workstation paths, contaminate evaluation holdouts, and ship unsealed JSONL files with no lineage proof. `harness/data_forge` (`#575`) runs a 6-stage fail-closed corpus synthesis and sealing pipeline at `283.7k` rows/s.

- **Stage 1 (Provenance & License Firewall):** Admits approved open licenses (`MIT`, `Apache-2.0`, `BSD`, `CC-BY-4.0`, `CC0`) and blocks disallowed collection modes or restricted clinical ZIP-3 identifiers (`MedicalHipaaSafeHarborAdapter`) and dimensional mismatches (`ScientificPhysicsSensorAdapter`).
- **Stage 2 (`SIG-058` Privacy & Secret Scanner):** Native BuildLang-backed scanning runs `> 150x` faster than Python regex baselines, rejecting tokens, private keys, emails, and local filesystem paths fail-closed.
- **Stage 3 (3-Tier Deduplication):** Combines exact canonical byte hashes, normalized AST hashes, `SimHash-64`, and `MinHash-8` bands.
- **Stage 4 (Holdout Decontamination):** Enforces zero benchmark or patient-split bleed (`verify_zero_patient_bleed`).
- **Stage 5 (Oracle Execution):** Verifies executable code, math, and schema rows before admission.
- **Stage 6 (Merkle Sealing):** Emits RFC-canonical Merkle roots and dataset cards (`SCHEMA_MERKLE`, `SCHEMA_CARD`).

---

### 5. From Soft LLM-as-a-Judge Graders to `Crucible` + `Three-Plate Oracle` + `Plexus` Forge

**What changes:** LLM-as-a-judge graders share blind spots with the generator and reward confident formatting over factual accuracy. Flywheel replaces soft grading with deterministic execution oracles:

- **`harness/three_plate_oracle.py`:** `115/115` recall across Plate A (proposer status and crash/TODO traps), Plate B (stub `return True`, `@pytest.mark.skip`, Lean `sorry`/`admit`, AB520 `VITE_`/`NEXT_PUBLIC_` secret-prefix bundler leaks, zero em-dash gate), and Plate C (IEEE-754 formula re-execution and echo-chamber detection).
- **`packages/crucible`:** Re-executes falsifiable claims against recorded inputs and stamps `MATCH`, `DRIFT`, or `UNVERIFIABLE`.
- **`packages/plexus/src/plexus/jfc3p_forge/`:** Runs monotonic Arm C deterministic tool-loop evaluation (`rtx4090_armc_eval.py`) and `JFC3P-Oracle-v2` Reverse-KL / `FRESCO` / `MoLT` / `Plato-Key` RLVR training on a single consumer RTX 4090 or Colab GPU.

---

## Part 2: Verified Peer-Comparison and Offline Benchmarks

### 1. Seven Offline Accountability & Cost Suites (`0` Network, `0` Model Endpoint)

Reproduce all seven suites on any machine with Python 3.11+:

```sh
python scripts/run_offline_benchmarks.py
```

| Suite | Question Tested | Verified Result |
| :-- | :-- | :-- |
| `accountability` | Does an unreceipted system fail the benchmark? | `8` dimensions; Flywheel `1.00` (`100%`) vs unreceipted strawman `0.01` (`1%`); separation `0.99` |
| `governed-agent` | Does a workflow refuse actions above its authority tier? | `6/6` scenarios passed (`100%`), `0` failed |
| `agent-recovery` | Does an injected fault recover with zero silent failures? | `6/6` scenarios; recovery `1.00`, receipt completeness `1.00`, silent failure rate `0.00` |
| `stateful-provider-swap` | Does session and ledger state survive a mid-run provider swap? | `10/10` checks passed (`100%`) |
| `source-mined` | Do 170 mined dataset assertions hold under re-execution? | `26/26` cases passed (`100%`), `170` metrics asserted, `0` failed |
| `paired-replication` | Did continued pretraining improve general code completion? | **Published empirical null:** `-3.05` percentage points across `164` tasks (`9` gains, `14` regressions, exact `p = 0.4049`) |
| `receipting-cost` | What does durable witnessing and offline recheck cost? | `8.79 ms` per witnessed action (`87.42%` disk fsync share), `788.3 B`/action, `21.5 us` offline recheck (`MATCH`) |

> **Empirical Null Preservation:** Flywheel publishes negative and null capability findings openly alongside architectural wins. `paired-replication` (`-3.05` percentage points, `p = 0.4049`) stays in the automated suite permanently. Separately, the historical `m7` arms benchmark (`9/10` verified vs `8/10` single-shot, difference `+0.100`, 95% CI `[-0.236, +0.420]` spanning zero) remains retired since 2026-07-26 because both arms shared their first generation call (`docs/BENCHMARKS.md`).

---

### 2. Cross-Category Speed, Recall, and Capability Comparison

| Benchmark Domain | Flywheel `v2.3.0` and BuildLang `v2.1.0` Stack | Competitor Baseline | Speedup or Accuracy Margin |
| :-- | :-- | :-- | :-- |
| **BuildAegis Security Shield** (`N139`, Native + WASM) | `49,153 B` Web scan in `96.0 us` p50 (`464.82 MB/s` native, `1.240 ms` WASM), `28/28` recall, `0/20` FP, `462.96M` WARDEN ticks/s, `31.9 us` offline Merkle + `ML-DSA-87` | 24-rule V8 RegExp WAF (`501.6 us` mean, `7.60 ms` p99); backtracking `^(?:a+)+$` stalls `447-1457 ms` at `24-26` chars | **`4.74x` faster mean / `37.5x` lower p99** + zero ReDoS (`docs/BUILDAEGIS_PROTECTIVE_WEB_IP_SPEC.md`) |
| **Compaction-Survival Memory** (`durable_log_rag`) | `100.0%` Recall-at-1 (`8/8` across 6 modalities), `0` deps | Lossy LLM-summary RAG (`62.5%` Recall-at-1, `5/8`) | **`+37.5` pp Recall-at-1** + `4/4` tamper traps |
| **Corpus Privacy and Secret Scan** (`Data Forge` `SIG-058`) | `283.7k` rows/s 6-stage Merkle-sealed pipeline | Multi-pass Python regex corpus scrubbers | **`> 150x` faster scan** + RFC Merkle proof |
| **Three-Plate Verification Oracle** (`three_plate_oracle.py`) | `115/115` (`100%`) fault, secret-prefix, and formula recall | Single-pass LLM-as-a-judge and unchecked agent wrappers | **`100%` deterministic catch** on planted traps |
| **Offline Receipt Recheck** (`receipting-cost`) | `21.5 us` per record (`~46,500` records/s, stdlib Python) | Full container replay or cloud trace query | **Sub-25 microsecond** zero-network verification |
| **Local Gateway Overhead** (`bench_gateway_overhead.py`) | `5.81 ms` median plain (`/v1/messages` and `/v1/responses`, 2 fsyncs) | Hosted cloud routers (OpenRouter and remote proxy hops) | **Zero external network hops**; keys stay in OS store |
| **Agent Harness Audit** (`docs/BENCHMARKS.md`) | `48/48` capabilities witnessed in-repo (`0` absent) | `codex`, `cursor`, `claude code`, `hermes`, `omp` | **`10` starred capabilities** no audited peer declares |
| **Rust Byte-Witness Core** (`packages/emet`) | `#![forbid(unsafe_code)]` Rust plus 4-language verifiers | Unchecked prompt-context string concatenation | **Cryptographic byte-identity** from source to prompt |
| **Backed Compiler and Numeric Spine** (`BuildLang v2.1.0`) | `N98` and `N104` `HyperSym-SDM` `1.799` BPB CPU-only (`45.2s`, `0 MB` VRAM); `N97` Ozaki-II `8.29x` RTX 4090 FP64; `N105` `BuildDB` `15.44x` vs SQLite | `3.28M`-param RTX 4090 Transformer (`3.014` BPB); native CUDA FP64; SQLite and Python (`155.6x` slower) | **`1.215` BPB better on CPU**, **`8.29x` GPU FP64**, **`15.44x-155.6x` stdlib** |

---

### 3. The 10 Starred Capabilities None of the 5 Audited Peers Declares

In `docs/BENCHMARKS.md` (`python scripts/build_benchmark_page.py`), 48 capabilities are audited against `codex`, `cursor`, `claude code`, `hermes`, and `omp` (dated public-doc and public-source readings). Every row in Flywheel is witnessed automatically in-tree; the 10 capabilities below were read across all 5 peers and declared by none:

1. `receipt-on-every-answer`: content-addressed `engine-receipt/1` envelope sealed per answer and recheckable offline.
2. `integrity-guard`: tamper-evident hash chain marking post-corruption records `UNVERIFIABLE`.
3. `verifier-ensembling`: independent multi-plate / multi-oracle disposal before release.
4. `projected-world-hash`: deterministic workspace and state projection hashing across steps.
5. `loop-closure-audit`: automated check that every proposed claim closes against an oracle or explicit `HOLD`.
6. `dap-run-record`: Debug Adapter Protocol sessions recorded onto the same tamper-evident run ledger.
7. `isolation-probe`: active verification probe testing sandbox confinement boundaries before task execution.
8. `two-authority-kill-switch`: independent operator + fail-safe authority halt (`fsp` Stage L/F).
9. `signed-receipt-external-anchor`: Ed25519 sidecar signatures and external Merkle anchoring for sealed receipts.
10. `formal-proof-oracle`: `--lean --verify-lean` kernel theorem verification over structured outputs.

### 4. Reproduce Every Gate Locally

```sh
python scripts/run_offline_benchmarks.py
python scripts/bench_gateway_overhead.py
python -m harness.durable_log_rag.survival_oracle --benchmark
python -m harness.pqc_security_oracle.pqc_oracle --benchmark
python scripts/check_writing.py --gate README.md docs/GETTING-STARTED.md docs/MIGRATION-AND-BENCHMARKS.md
python scripts/publish_metadata_gate.py . --baseline .github/publish-metadata-baseline.json
```
