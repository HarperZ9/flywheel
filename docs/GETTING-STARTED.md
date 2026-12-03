<!-- writing-profile: readme -->
# Getting Started with Flywheel (Users and Developers)

**Models Propose, Oracles Dispose.** Flywheel (`v2.3.0`, OSI-approved MIT License) is a local verification engine, OpenAI- and Anthropic-compatible AI gateway, permission-checked coding agent, and 33-package companion suite. Nothing self-warrants: every model output, tool invocation, and corpus row passes an independent check outside the actor that produced it and receives an offline-verifiable `MATCH`, `DRIFT`, or `UNVERIFIABLE` verdict.

This walkthrough starts with plain-spoken setup for everyday users, operators, and writers, then moves into developer architecture, SDK wiring, custom authority contracts, Lean 4 proof emission, `durable_log_rag`, `Data Forge`, and local GPU model evaluation.

---

## Part 1: User and Operator Walkthrough

### 1. Install in One Command

Flywheel runs on Python 3.11 or newer using the Python standard library alone (`0` third-party runtime dependencies).

**Option A: Fail-closed `SHA256SUMS` release installer (recommended)**

```powershell
# Windows (PowerShell 5.1+)
irm https://raw.githubusercontent.com/HarperZ9/flywheel/main/install.ps1 | iex
```

```sh
# Linux and macOS
curl -fsSL https://raw.githubusercontent.com/HarperZ9/flywheel/main/install.sh | sh
```

**Option B: PyPI, Homebrew, or Scoop**

```sh
python -m pip install flywheel-verify
```

```sh
# macOS / Linux (Homebrew)
brew tap HarperZ9/flywheel https://github.com/HarperZ9/flywheel
brew install flywheel
```

```powershell
# Windows (Scoop)
scoop bucket add flywheel https://github.com/HarperZ9/flywheel
scoop install flywheel
```

> `flywheel-verify` is the PyPI distribution name; the installed CLI command is `flywheel`.

**Option C: Bundled Windows Desktop App (Rowan)**

Download `Flywheel-Setup-<version>-x64.exe` from the [latest release](https://github.com/HarperZ9/flywheel/releases/latest) and verify its SHA-256 checksum against `SHA256SUMS.txt`. The desktop installer bundles the engine and needs no separate Python installation.

### 2. Run Your First Offline Verification (`flywheel gate`)

Test your installation immediately without a model key or network connection:

```text
$ flywheel gate
  verify: verdict=PASS, output_hash=93e4b6c6b7a05c82, attribution=CANDIDATE
  seal: envelope_hash=1993af18b980c95d, claim_hash=23450831b0b42121, path=gate_envelope.json
  rewitness: result=MATCH
verdict=PASS rewitness=MATCH
```

`flywheel gate` executes a built-in verification task, seals the result into `artifacts/gate/gate_envelope.json` (`engine-receipt/1`), and re-runs the witness check offline to confirm `MATCH`. Run `flywheel doctor` at any time to inspect environment readiness.

### 3. Connect Local or Hosted Models

Flywheel never writes raw API keys to plaintext config files. Keys live in your operating system credential store (Windows Credential Manager, macOS Keychain, or Linux Secret Service).

```sh
# Check connected endpoints
flywheel setup

# Store and test a provider API key (input stays hidden)
flywheel setup --provider anthropic
flywheel setup --provider openai --account work

# Switch or inspect active accounts
flywheel auth list
flywheel auth use openai work

# Sign in via documented provider flows
flywheel auth status
flywheel auth login openrouter
flywheel auth login anthropic
```

Using local models requires zero API keys: start [Ollama](https://ollama.com/) or any local OpenAI-compatible server (`vLLM`, `llama.cpp`) on localhost and Flywheel detects it automatically. Optional local serving and receipt-signing extras install separately when needed:

```sh
pip install "flywheel-verify[signing]"   # Ed25519 receipt sidecar signing (verification stays stdlib)
pip install "flywheel-verify[monitor]"   # outbound network egress monitor
pip install "flywheel-verify[local]"     # local Hugging Face serving and RLVR training stack
```

### 4. Check an Answer Against Its Deciding Authority

Suppose an AI assistant drafts a tax return, medical dosage summary, or legal filing deadline. `flywheel check-output` compares every field in the answer against the primary authority that governs it before the answer ships:

```text
$ flywheel check-output \
    --contract examples/output-validation/form-1040.contract.json \
    --answer examples/output-validation/answer-as-filed.json \
    --allow-commands
FAIL  1 of 2 fields confirmed
HOLD  blocked by: tax
  FAIL          tax: the value disagrees with irs-2025-tax-table-single
  PASS          taxable_income: the answer cites the return
```

Exit codes map directly to CI and workflow gates:
- `0`: every required field confirmed (`RELEASE` or `RELEASE_WITH_CAVEAT`)
- `1`: at least one field disagrees with its authority (`HOLD`)
- `3`: required evidence missing or unverifiable (`HOLD`)

Answers can enter as JSON, Markdown, LaTeX, or PDF, and reports export to `.txt`, `.md`, `.tex`, `.pdf` (byte-identical across runs), or `.json`:

```sh
flywheel check-output --contract contract.json --answer memo.md --report review.pdf
flywheel packs medicine
flywheel packs finance
flywheel packs law
```

### 5. Start the Local Gateway, Terminal Agent, or Rowan Desktop

```sh
# Launch the localhost gateway + browser UI on http://127.0.0.1:8799
flywheel up

# Start a permission-checked coding session in the current directory
flywheel code
```

Inside `flywheel code`, every shell command passes through a shell AST capability parser before execution. Commands attempting network egress or unapproved mutations return a structured refusal to the model and log the refusal reason in the hash-chained ledger. In the Windows desktop app, open **Chat** to talk with **Rowan**, which translates plain-language requests into receipted tasks across Work, Chat, Code, and Evidence views.

### 6. Lint Prose Locally with Articulate

The consolidated `articulate` package checks drafts locally for em dashes, marketing buzzwords, stacked hedges, and structural tells without calling any model or external API:

```sh
python -m pip install articulate-writing
articulate check README.md --profile readme --gate
```

---

## Part 2: Developer Architecture and Integration Walkthrough

### 1. Repository Layout and the 33-Package Monorepo

| Path | Role in the Stack |
| :-- | :-- |
| `harness/` | Zero-dependency Python 3.11+ engine: localhost `/v1/chat/completions`, `/v1/responses`, and `/v1/messages` gateway, shell AST capability gate, `three_plate_oracle.py` (`115/115` recall), `durable_log_rag/` (`100.0%` Recall-at-1), `data_forge/` (`283.7k` rows/s Merkle-sealed corpus pipeline), `pqc_security_oracle/` (`N86`), and `engine-receipt/1` sealing. |
| `packages/` | 33 standalone companion tools and MCP servers, including `gather v2.6.0` (multimodal deconstruction and intake), `crucible` (claim re-execution), `emet` (4-language byte-witness verifier with `#![forbid(unsafe_code)]` Rust core), `accountable-surface` (default-deny `ALLOW`, `DENY`, or `NEEDS_HUMAN` operator policy), `plexus` (tool router and RTX 4090 or Colab `jfc3p_forge` Arm C RLVR evaluator), `mneme` (verified memory), `canon` (cross-model persona and memory record), `forum` (multi-agent ledger), `index` (symbol and file graph), `relay` (coding agent), `articulate v0.19.1` (`17`-tool prose linter), `chorus`, `learn`, `library`, `bulletin`, `coherence-membrane`, `proof-surface`, `model-provenance-validator`, `repo-proof-index`, `bld-verifiers`, and `flywheel-bld-oracle` (BuildLang-native WASM oracle core). |
| `desktop/` | Native Windows x64 Flutter desktop client hosting Rowan over `127.0.0.1:8799` (`152/152` gateway route coverage). |
| `site/` | Zero-build browser interface served locally for development, headless Linux hosts, and CI. |
| `scripts/` | Reproducible offline benchmark runners (`run_offline_benchmarks.py`, `bench_gateway_overhead.py`), `check_writing.py`, and `publish_metadata_gate.py`. |

Inspect and probe all configured MCP companion lanes from the terminal:

```sh
flywheel lanes
flywheel lanes --probe
```

### 2. Wire OpenAI SDK, Anthropic SDK, Claude Code, or Curl to the Local Gateway

Start the gateway (`flywheel app --port 8799`). Read the local bearer token from `~/.flywheel/gateway.token` (or `$FLYWHEEL_HOME/gateway.token`).

**Curl (`/v1/models` and `/v1/chat/completions`):**

```sh
TOKEN="$(cat ~/.flywheel/gateway.token)"
curl -s http://127.0.0.1:8799/v1/models \
  -H "Authorization: Bearer $TOKEN"
```

**Python OpenAI SDK (`/v1/chat/completions` and `/v1/responses`):**

```python
from pathlib import Path
from openai import OpenAI

token = (Path.home() / ".flywheel" / "gateway.token").read_text().strip()
client = OpenAI(base_url="http://127.0.0.1:8799/v1", api_key=token)

resp = client.chat.completions.create(
    model="auto",
    messages=[{"role": "user", "content": "Summarize the failing test in one sentence."}],
)
print(resp.choices[0].message.content)
```

**Anthropic SDK and Claude Code (`/v1/messages`):**

```sh
export ANTHROPIC_BASE_URL="http://127.0.0.1:8799"
export ANTHROPIC_AUTH_TOKEN="$(cat ~/.flywheel/gateway.token)"
```

Every call through `/v1/messages` or `/v1/responses` commits two durable fsync ledger entries (`started` before upstream dispatch and `end` before returning to the caller) at a median plain overhead of `5.81 ms`.

### 3. Author a Custom Authority Contract and Emit a Lean 4 Theorem

Create `invoice.contract.json` to verify arithmetic and authority bounds on model-extracted structured JSON:

```json
{
  "contract_id": "invoice-check-v1",
  "fields": {
    "subtotal_cents": { "type": "integer", "min": 0 },
    "tax_cents": { "type": "integer", "min": 0 },
    "total_cents": {
      "type": "integer",
      "equals_sum": ["subtotal_cents", "tax_cents"],
      "authority": "contract-arithmetic-v1"
    }
  }
}
```

Validate a candidate answer and emit a machine-checkable Lean 4 proof file:

```sh
flywheel check-output \
  --contract invoice.contract.json \
  --answer candidate-invoice.json \
  --lean InvoiceProof.lean \
  --verify-lean
```

Arithmetic checked inside the contract compiles into Lean 4 theorems, external authority lookups appear as explicit named axioms under `#print axioms`, and any kernel rejection returns a non-zero exit code.

### 4. Run Durable-Log RAW-RAG, PQC Security Oracle, and Proof-Carrying Data Forge

All three verification pipelines run offline with zero external packages:

```sh
# 1. Verify append-only 256-token RAW-RAG compaction survival (100.0% Recall@1 vs 62.5% lossy summary)
python -m harness.durable_log_rag.survival_oracle --benchmark

# 2. Audit NIST FIPS 203/204/205 Core-SVP floors and 2^64 galactic crossovers (zero live targets)
python -m harness.pqc_security_oracle.pqc_oracle --benchmark

# 3. Run the 6-stage Proof-Carrying Data Forge (283.7k rows/s Merkle-sealed corpus synthesis)
python -m harness.data_forge --help
```

### 5. Run the Three-Plate Verification Oracle in Python

`harness/three_plate_oracle.py` applies Whitworth three-plate flatness metrology (`Plate A` proposer status and crash markers, `Plate B` stub/bypass traps, AB520 frontend bundler secret guard, and SHA-256 provenance, `Plate C` IEEE-754 formula re-execution and echo-chamber checks):

```python
from harness.three_plate_oracle import evaluate_three_plate

verdict = evaluate_three_plate(
    claim_id="sensor-power-check",
    proposer_output="Computed thermal noise floor: 4.00e-21 J at 290 K.",
    formula_fn=lambda env: 1.380649e-23 * env["temp_k"],
    formula_inputs={"temp_k": 290.0},
    reported_value=4.0038821e-21,
    rel_tol=1e-2,
)
print(verdict.verdict, verdict.plate_a_ok, verdict.plate_b_ok, verdict.plate_c_ok)
```

### 6. Develop from Source and Run All Offline Gates

```sh
git clone https://github.com/HarperZ9/flywheel.git
cd flywheel
python -m pip install -e .

# Run the 7 deterministic offline benchmark suites (8.79 ms/action receipting, 21.5 us recheck)
python scripts/run_offline_benchmarks.py

# Run writing and publish-metadata CI gates
python scripts/check_writing.py --gate README.md docs/GETTING-STARTED.md docs/MIGRATION-AND-BENCHMARKS.md
python scripts/publish_metadata_gate.py . --baseline .github/publish-metadata-baseline.json
```

Next step: read [docs/MIGRATION-AND-BENCHMARKS.md](MIGRATION-AND-BENCHMARKS.md) to migrate existing LangChain, LlamaIndex, LiteLLM/OpenRouter, or LLM-judge pipelines into Flywheel.
