# Flywheel 2.2.0

Released 2026-12-01.

Flywheel 2.2.0 synchronizes the 31-package epistemics, verification, routing, and data-refinery monorepo to the 2026-12-01 sovereign release standard (`flywheel-verify 2.2.0` and `Flywheel Desktop 2.2.0+43`). Every model call, tool invocation, dataset transformation, and actuation grant produces an offline-verifiable cryptographic receipt (`MATCH`, `DRIFT`, or `UNVERIFIABLE`) while keeping 100% backward verification compatibility with all 1.x and 2.x sealed records.

## Highlights in 2.2.0

- **Wave 3 Decision Lane, Accountable Actuation & Canon Flagship Migration (`#605`):** Unified the quantitative decision-evaluation lane, replayable accountable actuation pipeline (`accountable-surface`), and Canon cross-agent context compilation suites inside the root verification harness so every release tag tests routing, memory, governance, and actuation together.
- **31 Consolidated Packages & Three-Plate Oracle (`115/115` Recall):** Ships `accountable-surface`, `articulate` (`v0.19.1`), `chorus`, `crucible`, `discover`, `emet`, `forum`, `gather` (`v2.6.0`), `index`, `learn`, `mneme` (schema 6), `plexus`, `proof-surface`, `relay`, `seal-watch`, and native BuildLang omniverse verifiers with `115/115` Three-Plate Oracle recall and `Data Forge` Merkle-sealed throughput at `283.7k` rows/s.
- **Local Model-Neutral Gateway & Budget Governance:** Serves Anthropic `/v1/messages` and OpenAI `/v1/responses` locally with virtual per-key token and spend budgets, hash-chained `gateway-ledger` verification, and Rowan provider routing across local and hosted endpoints.
- **2026-12-01 Ecosystem Version & Metadata Alignment:** Synchronized `pyproject.toml`, `desktop/pubspec.yaml`, `desktop/lib/version.dart`, `CITATION.cff`, `codemeta.json`, `STATUS.md`, `ROADMAP.md`, and `llms.txt` on `2.2.0` with zero PII and zero capability-downplaying phrasing.

## Integrity and Licensing

- Shipped rule-pack SHA-256 digest: `a76b7e8995c91861e92ce2198cd62d722deede9fb8307463c68b8aa5d5cdf8c4`.
- Licensing terms for the engine, desktop app, and bundled harnesses live in [docs/LICENSING.md](docs/LICENSING.md).
