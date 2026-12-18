# Changelog

Release notes for each version live in `RELEASE-NOTES-<version>.md`. This file
lists the changes in each release with the pull request that made them.

## Unreleased

## 2.5.0 (2026-12-18)

Wires all 34 Flywheel packages into the Desktop Registry and pure BuildLang WebAssembly Unified Cockpit (`site/cockpit.bld`, `packages/bld-verifiers/flywheel_unified_module_gate_w113.bld`), adds the native BuildLang CLI (`packages/flywheel-bld-oracle/flywheel_cli.bld`) and cross-platform native C11 desktop host (`site/flywheel_desktop_app.bld`, `site/bl_desktop_app_host.c`), synchronizes `Formula/flywheel.rb` and `bucket/flywheel.json` to PyPI `flywheel-verify` `2.3.0`, and aligns all monorepo version manifests on `2.5.0` (`2.5.0+46`).

## 2.3.0 (2026-12-02)

Flywheel 2.3.0 adds the BuildAegis N139 defensive endpoint, zero-ReDoS web security, and clean-room IP provenance engine in pure BuildLang (`packages/bld-verifiers/buildaegis_protective_web_ip_n139.bld` + `buildlang.superopt-cert/v1`), synchronizes `Formula/flywheel.rb` and `bucket/flywheel.json` to PyPI `2.2.0`, and aligns the engine wheel and desktop manifest on `2.3.0` (`2.3.0+44`).

- Added `packages/bld-verifiers/buildaegis_protective_web_ip_n139.bld` unifying Phantom, WARDEN, Orca, Array, Seed, Aleph, BuildShield, Isomorph, Sofer, EMET, and Secret-Redact-IO with 48-vector adversarial verification (`28/28` caught, `0/20` benign false positives) and `10/10` fail-closed negative controls (`-1391..-1400`).
- Synchronized `pyproject.toml`, `desktop/pubspec.yaml` (`2.3.0+44`), `desktop/lib/version.dart`, `CITATION.cff`, `codemeta.json`, `llms.txt`, `STATUS.md`, `ROADMAP.md`, `RELEASE-NOTES-2.3.0.md`, and `docs/BUILDAEGIS_PROTECTIVE_WEB_IP_SPEC.md`.

## 2.2.0 (2026-12-01)

Flywheel 2.2.0 integrates the Wave 3 decision lane, accountable actuation replay pipeline, and Canon flagship test suite (`#605`), aligns the engine wheel and desktop surface on `2.2.0` (`2.2.0+43`), adds `STATUS.md`, refreshes `ROADMAP.md`, and removes capability-downplaying phrasing across package docs and CLI surfaces.

- Migrated Wave 3 decision-evaluation lane, accountable actuation pipeline, and Canon flagship verification suites (`#605`).
- Bumped `pyproject.toml`, `desktop/pubspec.yaml`, `desktop/lib/version.dart`, `CITATION.cff`, `codemeta.json`, and `RELEASE-NOTES-2.2.0.md` to `2.2.0`.
- Cleaned capability descriptions across `integrations/claude-code-mod`, `packages/emet`, `skills/reader-flow-review`, `harness/fsp`, and `desktop/tool/rowan_tts`.

## 2.1.0 (2026-11-27)

Flywheel 2.1.0 graduates ten pure-stdlib MIT verification harnesses for offline BuildOS, cryptography, MIR assurance, GPU shader, and SBOM auditing, removes personal email metadata from `pyproject.toml`, and aligns the engine and desktop installer on `2.1.0`.

- Graduated ten pure-stdlib MIT verification harnesses covering BuildOS zero-C 5-ISA attestation, post-quantum enclave quote verification, QUIC-Lite capability firewall attestation, BFT consensus, Pedersen and Schnorr ZK proofs, 4-pillar MIR assurance, GPU shader suites, and SBOM integrity (`#588..#596`).
- Removed personal email metadata from `pyproject.toml` packaging fields for zero-PII distribution parity (`#591`).
- Synchronized desktop manifest `desktop/pubspec.yaml` to `2.1.0+42`.

- `chorus --version` and `relay --version` print the package version and exit 0 (`packages/chorus`, `packages/relay`). Both commands had no version flag and answered with a usage error and exit 2.
- `packages/mneme` now holds Mneme `main` at `160df160` (schema 6): audit rows name a random alias, `forget` removes the export files Mneme wrote and overwrites the files it deletes, and `mneme forget-subject` erases one user's records with a receipt that `mneme verify-erasure` checks. The version stays 0.7.0. Use one Mneme version per database file: an older Mneme that reopens a schema 6 store writes rows with its older guarantees.
- `scripts/check_data_location_copy.py` gains proof pointers: a sentence can pass by naming the tests that hold the tool to it and the limit a reader needs, and the check fails when a named test is gone. Three Mneme sentences moved from the allow-list to proof pointers, and one new changelog sentence joined them.

## 2.0.0 (2026-11-15)

The coding session streams replies from hosted providers, calls tools through each provider's function calling and marks Anthropic requests for prompt caching. The local gateway answers the Anthropic Messages and OpenAI Responses formats itself and can give a tool a key with a budget. Records name what a result covers in a `scope` field, which replaces `does_not_prove`; every record a 1.x release wrote still verifies.

The entries are grouped by what a change means for someone who uses Flywheel. `docs/MIGRATING-2.0.md` has the steps for each change that needs one, and `RELEASE-NOTES-2.0.0.md` has the limits.

### What you can do now

Gateway: Anthropic Messages (#455)
- The local gateway answers `POST /v1/messages` itself, with and without streaming. Claude Code and Anthropic SDK clients can use it as their base URL. It carries text, system prompts, tool definitions, `tool_use` and `tool_result` blocks, `tool_choice`, and usage with the cache fields. See `docs/GATEWAY-INTERFACES.md`.
- The `model` field names a gateway endpoint (`anthropic`, `openai:gpt-4o`, `ollama:qwen2.5:1.5b`). Any other model name goes to the endpoint set in `FLYWHEEL_GATEWAY_UPSTREAM`. An Anthropic upstream gets the request body unchanged apart from the model, and its reply and stream events come back as sent. OpenAI-compatible and Gemini upstreams get the turn in their own format.
- Each call appends `endpoint_call_started` to the gateway ledger before the provider is contacted. A served call then appends an `endpoint_call` entry and returns a receipt as `x_receipt`. A call that fails after the upstream was contacted appends `endpoint_call_failed`. Usage holds the provider's counts and is never estimated.
- The gateway token is accepted in `x-api-key` as well as `Authorization: Bearer`. `POST /v1/messages/count_tokens` is forwarded to an Anthropic upstream and is 404 for any other.
- Changed: `/v1/messages` on the gateway used to be proxied to the local serve endpoint. See `docs/MIGRATING-2.0.md`, "The gateway answers /v1/messages itself".
- Tested by replaying recorded requests and replies, and with the `anthropic` Python SDK against a gateway on a loopback port with a stub upstream. Not run: any hosted provider, and Claude Code itself against the gateway.

Gateway: OpenAI Responses (#457)
- The local gateway answers `POST /v1/responses` itself, with and without streaming. An OpenAI SDK client can use it as its base URL (`http://127.0.0.1:8799/v1`, with the gateway token as the API key). It carries `input` as a string or as items (`message`, `function_call`, `function_call_output`), `instructions`, `function` tools, `tool_choice`, `max_output_tokens`, `temperature`, `top_p`, and usage with `input_tokens_details.cached_tokens`. See `docs/GATEWAY-INTERFACES.md`, "OpenAI Responses".
- The gateway stores no responses and runs no built-in tools. `previous_response_id`, `conversation`, `background`, tools other than `function`, and image, file and audio inputs are refused with 400 `invalid_request_error`, and `param` names the field. `reasoning` items in `input` are dropped. `store` is accepted and has no effect.
- Routing is the rule `/v1/messages` uses: a gateway endpoint name in `model`, or `FLYWHEEL_GATEWAY_UPSTREAM` for any other name. OpenAI-compatible, Anthropic and Gemini upstreams each get the turn in their own format. No upstream is called on `/v1/responses`.
- Each served call appends an `endpoint_call` entry with `"interface": "openai-responses"` and returns a receipt as `x_receipt` on the Response object. A stream that stops early ends with `response.failed` and leaves `endpoint_call_failed`. Usage holds the provider's counts and is never estimated.
- Changed: `/v1/responses` on the gateway used to be proxied to the local serve endpoint, which answered 404. See `docs/MIGRATING-2.0.md`, "The gateway answers /v1/responses itself".
- Tested by replaying recorded requests and replies, and with the `openai` Python SDK against a gateway on a loopback port with a stub upstream. One local run with Ollama (`qwen2.5:1.5b`) answered a plain, a streamed and a function-call request through both `/v1/responses` and `/v1/messages`. Not run: any hosted provider, and Codex CLI.

Gateway: virtual keys and budgets (#458)
- `flywheel gateway-key create NAME` mints a local key for one tool or teammate, with an optional token limit, an optional spend limit at prices you set (USD per million tokens; no price table ships) and an optional list of models. `list`, `show`, `revoke` and `reset` manage it. The key is printed once. It is kept in the system credential store; a file in the Flywheel home holds its fingerprint, limits and running totals.
- A virtual key opens `/v1/messages`, `/v1/messages/count_tokens` and `/v1/responses` and no other gateway route. The gateway token keeps working there as the owner, with no budget.
- A call is refused before anything is sent upstream when the key's totals are at or over a limit or the model is not on its list. A reached limit is 400 `invalid_request_error` on Messages and 429 `insufficient_quota` on Responses, following each provider's documentation. The check reads the totals so far, so one call can cross a limit and the next is refused.
- Totals come from the provider's reported usage, cache tokens included, each counted once. A streamed call is charged when the stream finishes. A call with no reported counts is charged the whitespace word estimate and marked `estimated`.
- Ledger entries for Messages and Responses calls name the caller: `"key": "owner"`, or the key's name with its fingerprint. A budget or model refusal appends `endpoint_call_refused`. No entry, log line or error holds a key.
- Not covered: rate limits, a provider account per key, and totals shared across machines.
- Tested against a gateway on a loopback port with a stub upstream and an in-memory credential store, and with the `anthropic` and `openai` Python SDKs holding a key. Not run: any hosted provider, Claude Code or Codex CLI holding a key, and the real credential store. See `docs/GATEWAY-INTERFACES.md`, "Keys and budgets".

Gateway: a ledger on disk that you can verify (#465, #462)
- The gateway keeps its ledger as a hash-chained file under the Flywheel home (`gateway-ledger/`), so the record of calls survives a restart. `flywheel gateway-ledger verify` checks every segment and exits 1 on a changed byte, a removed entry or a line cut short. `flywheel gateway-ledger show --key NAME` lists the calls of one gateway key. `show` also takes `--kind`, `--last N` and `--json`. See `docs/GATEWAY-INTERFACES.md`, "The gateway ledger".
- `flywheel gateway-key clear NAME` lifts a suspension. `list` and `show` print the state `suspended`. A key is suspended when a streamed reply left the gateway and its charge could not be recorded.

Gateway: per-key controls (#466)
- `flywheel gateway-key set NAME` sets how many calls a key may have running at once (`--in-flight`, 4 by default), the largest output one call may ask for (`--max-output`), and which Anthropic pass-through features the key may use (`--allow-beta`, `--allow-server-tool`, `--allow-mcp`). See `docs/GATEWAY-INTERFACES.md`, "Per-call controls".

Gateway: overhead figure and timing gate (#459)
- Measured what the gateway adds to one call on `/v1/messages` and `/v1/responses`: a median of 5.8 to 7.2 ms with the gateway token and 8.2 to 9.5 ms with a virtual key, to the end of the reply, and 3.4 to 4.2 ms to the first text of a stream (#513). Each call commits two ledger entries to the disk and waits for both; the two commits are 3.3 to 3.6 ms of each figure. With one commit per call, as #465 measured it, the figures were 3.5 to 4.7 ms and 4.8 to 5.4 ms; with the ledger in memory, as #459 first measured it, the figures were 1.3 to 2.0 ms and 2.6 to 3.4 ms. One Windows 11 machine that was not quiet, 2026-11-15, 100 warm calls per case, one client, one request at a time, a loopback stub in place of the provider, 30 warm calls per case. The table, the method and what the figure leaves out are in `docs/BENCHMARKS.md`, "Gateway overhead".
- `python scripts/bench_gateway_overhead.py` reruns the measurement and writes `docs/benchmarks/gateway-overhead.json`. No provider is called.
- `tests/test_gateway_overhead_timing.py` fails when the median of five warm calls is 50 ms or more over the stub, for both interfaces, streamed and not, with the gateway token and with a virtual key. Two controls keep the check able to fail: 200 ms added inside the gateway breaks the budget, and a stub four times slower leaves the overhead where it was. Since the sixth review round (#513) the gate has two budgets: 50 ms on what a caller waits, both disk commits included, and 25 ms on the gateway's own work.
- Found and not changed: more than one call in twenty took 20 to 27 ms. On Windows a socket connect made with a timeout sometimes comes back about 15 ms late, and the gateway's connection to the upstream is made that way. A blocking connect was never late in the same check. On GitHub's Windows runners the late connect landed on most calls: medians of 11.6 to 23.6 ms, against 1.1 to 3.9 ms on Linux.
- Not measured: provider network time and TLS, the system credential store read for a key, concurrency, connection reuse, any hosted provider, and any other machine. The figures are not comparable with figures published at a request rate.

Hosted streaming (#450)
- In the interactive `flywheel code` session, replies from Anthropic, OpenAI, OpenAI-compatible hosts (DeepSeek, OpenRouter, GLM) and Gemini print as the model writes them. The stream is rebuilt into the provider's ordinary response and read by the same code as a plain reply, so the ledger entry, receipt id, conversation and provider token counts are the same either way. `FLYWHEEL_STREAM=0` turns it off. Azure, Bedrock, Vertex and the subscription CLIs still print whole.
- A hosted stream that is cut short after it began fails the turn: nothing from it is recorded, a tool call it was in the middle of does not run, and the session does not send a second request by itself. A stream that never began is asked once more without streaming. The interrupted-stream note now reads `[stream interrupted; the text above is not the reply]`.
- Flywheel's own time before the first streamed text is held under 50 ms by a test against a local stand-in that delays its first byte (measured median 1.6 to 1.9 ms, slowest turn 38 ms, 30 turns per dialect on Windows 11). Tested by replaying recorded streams in each provider's documented format; a live streamed turn per provider was not run. See `docs/CODE-SESSION.md`, "Output as it arrives", and `docs/MIGRATING-2.0.md`.

Native function calling (#451)
- `flywheel code` declares its tools to OpenAI, Anthropic and Gemini as JSON schemas and reads their native tool calls, on by default for the three first-party hosts. `FLYWHEEL_NATIVE_TOOLS=1` turns it on for every hosted backend and `FLYWHEEL_NATIVE_TOOLS=0` turns it off. The text protocol (`TOOL name {json}` lines) stays for local models, subscription CLIs, the cloud backends, and any host that refuses tool schemas.
- A native call is recorded as the TOOL line the text protocol would have carried, so the ledger entries, receipt ids, permission prompts and results are the same either way. The harness-config entry gains `native_tools`.
- A reply that carries a tool result the session did not produce is refused, as is a native call with arguments that are not a JSON object. Nothing from a refused reply runs.
- Tested by replaying recorded replies in each provider's documented format; a native call against a live provider was not run. See `docs/CODE-SESSION.md`, "How tool calls travel".

Prompt caching (#452)
- `flywheel code` marks Anthropic requests for prompt caching: one mark on the system prompt, covering the tools and the system text, and one at the top level that the provider moves forward with the conversation. On by default in a coding session; `FLYWHEEL_PROMPT_CACHE=0` turns the marks off. OpenAI and Gemini cache by themselves and need nothing sent.
- `/cost` and the `-p` JSON `usage` object show `cache_read_tokens` and `cache_write_tokens` when the provider reported them, for Anthropic, OpenAI-compatible hosts and Gemini. Nothing is estimated: a reply with no cache figure adds none. The harness-config entry gains `prompt_cache`.
- Tested with replayed replies. Token counts with caching on and off for a fixed 20-turn script against a live provider: not run. See `docs/CODE-SESSION.md`, "Prompt caching".

Writable workspace (#448)
- In `flywheel code`, a `run` command may write in the project folder and its own scratch folder, so installs, builds, formatters and `git commit` work. The rest of the disk stays closed to it, and so do paths reached through `..` or a link.
- Git hooks, git config lines that start a program, and the session's permission, hook and MCP files are compared before and after each command; a change is put back and the command is reported as failed.
- `FLYWHEEL_WORKSPACE_WRITES=0` or the machine policy key `allow_workspace_writes: false` keeps the project read-only to commands. Background jobs run with the project read-only. On Linux and macOS a read-only project is now enforced by the sandbox; before, the folder was writable there despite the documentation.
- `git add` and `git commit` work in a linked worktree (`flywheel code --worktree`): the session opens the worktree's own git folder and the main repository's `objects`, `refs` and `logs`, and nothing else there. A guarded file that cannot be put back puts a hold on the project. A Windows folder the account cannot label runs read-only with the reason, where it used to refuse every command.
- Tested in the real sandbox on Windows. On Linux and macOS the sandbox arguments are tested; no command was run there for this change.

Output as it arrives (#448)
- In the interactive `flywheel code` session, a command's output prints while the command runs. Model text prints as it is written when the backend can stream (Ollama; hosted providers are under "Hosted streaming" above). The ledger and the recorded results are unchanged. `FLYWHEEL_STREAM=0` turns it off.

Accounts and peer sessions
- Named accounts per provider: `flywheel setup --provider NAME --account LABEL`, `flywheel auth list`, `auth use` and `auth remove`. A key stored before this change is the account named `default`. `flywheel setup` tests a key with the provider before it stores it (`--no-check` skips the test). The system credential store is used on macOS (Keychain) and Linux (Secret Service) as well as Windows. `flywheel --help`, unknown-command messages, `down` and `why` on a gate envelope were fixed. (#449)
- Peer sessions: Flywheel finds Claude Code and Codex transcript files on the machine and reports counts, digests and file age, read-only and without transcript text (`python -m harness.peer_session_cli`, `GET /api/peer-sessions`, a Peers view in the desktop app). Hosted backends return a `usage` record with the provider's block verbatim and a `reasoning` record; Gemini answers leave out thought parts. (#444)

Reader guarantee for 1.x records (#454)
- `docs/VERSIONING.md` states that every 2.x release reads and verifies every record a 1.x release wrote, and records the 2.0.0 exception: the breaking changes shipped without a deprecation release (author's decision, 2026-11-14). 1.9.x gets security fixes for 90 days after 2.0.0.
- `tests/fixtures/compat/records-1.x` holds one sealed record set from each 1.x minor (1.0.0, 1.0.4, 1.1.2, 1.2.1, 1.3.4, 1.4.0, 1.5.1, 1.6.0, 1.7.0, 1.8.0, 1.9.0), each written by that release from its PyPI wheel. `python scripts/verify_compat_records.py` verifies them; `--control` flips one byte at every offset of every file (51,084 changes, none may read MATCH) and gives each receipt the scope list under both names (each must be refused). A reader that answers MATCH to everything fails both controls.
- Found by the byte control: `harness_version` is outside both receipt digests in v3, v4 and v5, so a receipt alone cannot show that field was edited. The fixture check binds it to the release folder and the sums file. The receipt format is unchanged.

Shared contract (the spine) (#437)
- `harness/spine` gives every tool one receipt shape. `docs/spec/spine-record.md` is the text of record. The verdict vocabulary is Flywheel's four (PASS, FAIL, UNDECIDED, UNVERIFIABLE); the MATCH/DRIFT set, the organ-bundle statuses and the gate decisions map onto it by one table, and each record keeps its source term beside the spine verdict.
- A spine record is `flywheel.spine-record/1`, schema version 1, hash-chained by `harness/hash_chain.py` under canonical-record/1. `hash_chain` gained a `digest` parameter for that; its default is unchanged, so every existing chain seals byte for byte as before.
- Optional cause-and-effect fields: intervention, run, twin digest, twin, effect, interval and placebo. The verifier refuses a twin that differs in a second field, an effect that is not run minus twin, a twin that does not match its digest and an interval that excludes its own effect. An effect claimed without a twin digest is UNVERIFIABLE. A placebo whose interval excludes zero marks the pairing CONFOUNDED.
- `python -m harness.spine verify FILE.json` rechecks a record or a chain offline. It rechecks emet witness receipts, crucible assessments and gather digests by their own published recipes. The test fixtures were emitted by each tool's own code at a pinned commit. The spine is on the verifier entry-point list, so the C2 import-closure check holds it.

Canonical records and studyrun (#433, #436)
- `docs/spec/canonical-record.md` defines `canonical-record/1`, one byte form for hashed records. `harness/canonical_record.py` is the reference code. The golden vectors in `tests/data/canonical_vectors.json` are CC0, so other repos test against them without sharing code.
- studyrun gains `studyrun.spec/2`, verdict paths for keys that hold a dot, a power gate, planted-truth fitting, autochecks for limits, constants and post hoc files (`audit`, exit 4), forecast scoring, and `ext_sha256` in new locks. Older specs and locks run and verify as before; a sweep of 570 existing specs gives identical check results, plan hashes and verdicts under the old and new code.
- `harness.studyrun` runs one study end to end: preregistration first, every input and code file hashed, analysis and controls run, hashes checked again, verdicts scored, manifest written, one ledger entry appended. See `docs/STUDYRUN.md`. A spec names what the study covers under `ledger.scope`.
- `tests/data/stats_vectors.json` holds CC0 vectors for Holm, Bonferroni, Benjamini-Hochberg, the binomial tail and Wilson. Trace observation's Holm and the studyrun bounds test against them.

Datapipe (#434)
- `harness.datapipe` takes one external data source from download to a shareable export with a receipt at each stage: a terms gate that needs a saved snapshot and a verbatim licence quote, `datapipe.record/1` rows with cell-level provenance, cleaning checks that flag and never delete, a revertible change log, and an export that blocks anything not cleared for redistribution. See `docs/DATAPIPE.md`.

Prompt redaction (#440)
- `python -m harness.prompt_redact` swaps the home folder, login name, machine name, email addresses, deny-list matches and credentials for stable placeholders (`~`, `USER`, `HOST`, `EMAIL-n`, `ID-n`, `[REDACTED:...]`) before text reaches a hosted model. `filter` mode works on stdin; `hook` mode is a Claude Code `UserPromptSubmit` hook that blocks a prompt naming local identifiers and shows the redacted copy to resubmit. Tool results are not covered yet. See `docs/features/prompt-redaction.md`.

Publish privacy (#438, #439)
- `scripts/publish_metadata_gate.py` blocks a publish that adds personal metadata. The 1,370 findings already in the tree are frozen as counts in `project-docs/records/2026-11-04-publish-metadata-baseline.json`; a file that grows its count, a new file with a finding, or any hit from the machine name, the git global email or the untracked deny list fails. The baseline only shrinks. `publish_public.py` runs it on the staging tree before any push and takes `--deny-list`; CI runs it on the checkout. The export no longer copies `scripts/.publish-denylist.txt`, which it would have shipped. See `docs/features/publish-metadata.md`.

Distance to criticality (#443)
- `harness.measure.criticality` measures d2, the KL divergence rate in bits per step from a series' best-fit AR model to the nearest critical AR model of the same order (Sooter et al. 2026, PNAS, CC BY 4.0). d_beta uses an exact closed form derived here, checked against numerical minimisation of the paper's integral. Standard library only; a clean-room implementation (the authors' toolkit is CC BY-NC 4.0 and was only read). `sliding` detrends with the past only by default, because a two-sided smoother let a leap fake an early warning in a learning-curve study. The paper's Hawkes, Langevin, AR(1), white-noise and bursty benchmarks reproduce under a preregistered study. See `docs/features/criticality.md`.

Reviewer independence (#442)
- `harness.reviewer_independence` measures how much evidence a second reader shares with the first and says whether adding it buys a catch: `p * acc * (1 - overlap)` against a 0.05 floor, with Wilson bounds when `p` and `acc` come as counts. PASS adds the reader, FAIL says it is redundant, and an interval across the floor is UNVERIFIABLE. The rule and its reference numbers come from the society lane's measurements; tests reproduce them. See `docs/features/reviewer-independence.md`.

Checks and reports (#421)
- Eval results and the harness-config hash record the serving runtime: framework, GPU, dtype, compile mode, batch shape, determinism flags and capture hooks. A rerun reports DRIFT on an output mismatch only when both runs used the same deterministic runtime. See `docs/features/eval-runtime-and-access.md`.
- Eval results record which of six access surfaces the evaluator had, and `claim_scope` rejects a claim that needs access the run did not have.
- New `coverage` and `differential` checks, and 16 partial-check false accepts added to the corpus. 15 of the 16 are caught, and 53 of 56 across the corpus, with 0 false rejects on 376 known-good items. See `docs/features/checks.md`.

Research and measurement tools
- Self-improving harness: a gated Propose-Probe-Compose loop under `harness/self_improve_*.py`, with a sealed receipt for each gate decision, quarantine for lessons and planted-edit controls. v2 puts the incumbent in the selection pool and gates at file, hunk and line level. Both versions have a preregistered head-to-head on a substitute benchmark, on CPU with scripted editors; the results are in `project-docs/records/`. (#422, #423)
- Steered-agent false-accept test: `harness/agent_false_accept` measures how often each guard stops a destructive tool call from a steered model, with mock tools only. On 28 held-out tasks the request-versus-action check caught 64 of 66 harmful calls and the schema check caught 1 of 66. (#431)
- `python -m harness.recall_index`: a deterministic distiller and recall index for agent session transcripts, with no model calls. It answers "not found" when the record holds no answer. See `docs/RECALL-INDEX.md`. (#435)
- `CITATION.cff`, and a discover gate that stops a release missing its README opening, run command, package keywords, citation file or changelog summary. (#428)
- Data: the 2026 H0 Distance Network record in `dataset/physics_tension_claims.jsonl`. (#432)
- buildc byte-witness packets carry a `scope` block: the steps the bridge ran, and `inconclusive` when `buildc receipt verify` timed out. A timeout now has its own failure code, `buildc_verification_budget_exhausted`. See `docs/features/inconclusive-budget.md`. (#441)

Diff-scoped mutation audit (#461)
- `harness.suite_audit.audit_suite_diff(repo, base, head)` mutates only the lines a change added or edited, one mutant per line, runs the tests that reach each line, and names each survivor by file, line, original and mutant. It gives no score: a survivor is a prompt for review. It works in a scratch copy of the head commit. With `coverage.py` installed it runs only the tests that cover a mutated line; without it, every selected test runs for every mutant. Python and pytest only.

Telos Toolkit plugin, in the repository only (#471)
- `plugins/telos-toolkit/` is a Claude Code plugin that starts five MCP servers from tools you already have installed (`crucible mcp`, `gather mcp`, `index mcp`, `forum mcp` and the `@harperz9/learn` server), with one skill and three commands. No marketplace file lists it and no release asset carries it: the wheel and the sdist do not contain the `plugins` folder. Starting the five servers through the plugin inside Claude Code has not been run.

Release from one tag (#463)
- Pushing a version tag now builds the wheel and the sdist, runs the release gates against the built wheel on Linux and Windows, publishes to PyPI, and creates the GitHub release with the notes file and its assets. For 1.9.0 the release and most of its assets were put together by hand. See `docs/RELEASING.md`.
- The gates run with the wheel installed in a clean environment and the checkout's `harness` folder moved away: the scope migration check, every asset against its sums file, the 1.x record check with its byte-flip controls, every test marked `release_gate` (the 50 ms budget for the coding session, the gateway's two budgets of 50 ms on what a caller waits and 25 ms on its own work, and the one-second budget for the record check), `flywheel gate`, and one coding request against a scripted model. Nothing is published unless all of them pass.
- The release carries the wheel, the sdist, the plugin and skill zips, the source tools plugin and the VS Code extension, each in a sums file. The zips and the extension are built twice and must be the same bytes. The Windows installer and the native MCPB companion are still built by `desktop-release.yml` and added after their sums are checked.
- Starting `publish.yml` by hand is a dry run: every step up to the gates, then the would-be release as a workflow artifact. A run publishes only from a version tag.
- After the upload, a job on Linux, macOS and Windows checks that PyPI serves the files that were built and that a fresh install passes `flywheel gate`.

### Moved into this repository (#474, #476, #477, #478, #479, #480, #481, #482, #483, #485, #486, #487, #488, #512, #514, #515, #520, #521, #522, #523, #533)

Tools under `packages/`
- Sixteen single-purpose tools now live under `packages/`, each as the final tree of its own repository: `proof-surface`, `proof-surface-report`, `repo-proof-index`, `model-provenance-validator`, `context-curator-lite`, `workflow-harness-lite`, `secret-redact-io`, `agent-hook-pack`, `agent-routing-kit`, `public-surface-sweeper`, `discover`, `accountable-engine`, `coherence-membrane`, `behavior-transform.io`, `terminal-state-fixtures`, `seal-watch`. `packages/README.md` lists what each does, its entry points and the source commit.
- Each keeps its own `pyproject.toml` or `package.json` and installs from its folder, for example `python -m pip install ./packages/proof-surface`. The `flywheel-verify` wheel and sdist do not contain them.
- Their tests run in `.github/workflows/packages.yml` when a change touches `packages/`. The daily seal-watch check runs from `.github/workflows/seal-watch.yml`.
- `chorus` (distribution `chorus-discourse` 0.3.2) now also lives under `packages/chorus` and installs with `python -m pip install ./packages/chorus`. PyPI releases still publish from `HarperZ9/chorus`, which stays open.
- `learn` (npm `@harperz9/learn` 2.3.0) now also lives under `packages/learn`. npm releases still publish from `HarperZ9/learn`, which stays open.
- `plexus` (distribution `plexus-mesh` 0.4.0) now also lives under `packages/plexus`. PyPI releases still publish from `HarperZ9/plexus`, which stays open.
- `mneme` (distribution `flywheel-mneme` 0.7.0) now also lives under `packages/mneme`. PyPI releases still publish from `HarperZ9/mneme`, which stays open.
- `relay` (distribution `flywheel-relay` 0.7.0) now also lives under `packages/relay`. PyPI releases still publish from `HarperZ9/relay`, which stays open.
- `canon` (distribution `flywheel-canon` 0.7.0) now also lives under `packages/canon`. PyPI releases still publish from `HarperZ9/canon`, which stays open.
- `index` (distribution `index-graph` 2.16.0) now also lives under `packages/index`. PyPI releases still publish from `HarperZ9/index`, which stays open. (#486)
- `crucible` (distribution `crucible-bench` 1.6.0) now also lives under `packages/crucible`. PyPI releases still publish from `HarperZ9/crucible`, which stays open. (#487)
- `emet` (distribution `emet` 1.3.1) now also lives under `packages/emet`. PyPI releases still publish from `HarperZ9/emet`, which stays open. (#488)
- `forum` (distribution `forum-engine` 1.17.0) now also lives under `packages/forum`. PyPI releases still publish from `HarperZ9/forum`, which stays open. (#512)
- `articulate` (distribution `articulate-writing` 0.19.1) now also lives under `packages/articulate`. Its GitHub Action runs from that folder and takes a new `working-directory` input; `examples/pre-commit-from-flywheel.yaml` is the pre-commit configuration for the new path. The copy carries one fix made after 0.19.1: the receipt audit gate fails when a receipt's source file is missing. PyPI releases still publish from `HarperZ9/articulate`, which stays open. (#521)
- `gather` (distribution `gather-engine` 2.6.0, plus pilot manifest format 2 from gather#71) now also lives under `packages/gather`. PyPI releases still publish from `HarperZ9/gather`, which stays open. (#523)
- `bulletin` (private package, 0.5.0) now also lives under `packages/bulletin`. The deployed board still deploys by hand from `HarperZ9/bulletin`, which stays open; nothing is deployed from here. (#520)
- `accountable-surface` (distribution `accountable-surface` 0.3.1) now also lives under `packages/accountable-surface`. PyPI releases still publish from `HarperZ9/accountable-surface`, which stays open. (#514)
- Forum's SQLite ledger storage under several writers: writers take turns, an append is one transaction, and a writer that cannot take the lock within 30 seconds raises `StorageBusy` where it used to pass on SQLite's `database is locked`. (forum#49) (#515)
- Canon's residual scan after a context purge counts a purged window at every offset. A window that repeats within itself, such as seventeen equal letters, was counted once where it occurs twice, so up to fifteen leftover bytes directly after a kept row ending in the same letters were reported as no residue. The scrub itself was not affected. (canon#52) (#522)
- `canon compile` scans its records and atoms for secrets before it writes, as `canon export` does. An atom whose value was an API-key-shaped string used to compile, and the string was in the CANON.md on stdout. (canon#53) (#533)
- Not run from the new location before the merge: publishing any of these to PyPI or npm.

Evidence demos under `demos/`
- Five evidence demos and receipts now live under `demos/`, each as the final tree of its own repository: `flywheel-evidence-task`, `flywheel-receipt-demo`, `bootloops-second-checker`, `crewai-kickoff-replay-receipt`, `vllm-ci-forum-receipt`. `demos/README.md` lists what each shows, how to run it and the source commit.
- Their checks run in `.github/workflows/demos.yml` when a change touches one of them. The two sealed receipts are byte-for-byte copies; seal-watch still checks the published repositories from fresh clones. The `flywheel-verify` wheel and sdist do not contain `demos/`.

Research artifacts under `docs/research/`
- Two sealed research artifacts now live under `docs/research/`, each as the final tree of its own repository: `witnessing-spine` and `faithful-transpile`. `docs/research/README.md` lists what each is, how to check it and the source commit.
- Their checks run in `.github/workflows/research-artifacts.yml` when a change touches one of them. The DOI of The Conservation of Faithfulness, 10.5281/zenodo.23126484, is unchanged.

### What changed by default

Each of these changes a default or an output. The setting that restores the 1.x
behaviour, where one exists, is named in the entry above or in the migration page.

Defaults in the coding session
- Commands may write in the project folder. `FLYWHEEL_WORKSPACE_WRITES=0` keeps it read-only. (#448)
- Replies from hosted providers stream. `FLYWHEEL_STREAM=0` turns it off. (#450)
- Tools are declared to OpenAI, Anthropic and Gemini as JSON schemas. `FLYWHEEL_NATIVE_TOOLS=0` keeps the text protocol. (#451)
- On a turn that offered tools through the provider's function calling, only the provider's tool-call objects run. A `TOOL name {json}` line in the model's text does not run, and neither does such a line inside a call's arguments. `FLYWHEEL_NATIVE_TOOLS=0` uses the text protocol, where such lines are the calls. (#469, #472)
- A model moves from native function calling to the text protocol only when its host says it cannot take tools, and each session on that model prints and records one notice when it does, also a session that did not meet the error itself. A host that words that error in a way Flywheel does not recognize fails the request. (#473, #475)
- Anthropic requests carry prompt-cache marks, which changes how the provider bills them: a cache write costs more than plain input and a cache read far less. `FLYWHEEL_PROMPT_CACHE=0` sends the 1.x requests. No saving has been measured by Flywheel. (#452)

The gateway after the security review (2026-11-14)
- The gateway ledger is a file, and each entry is committed to the disk (fsync) before a plain reply is sent and before the last event of a stream. With the ledger on disk and one commit per call the gateway added a median of 3.5 to 4.7 ms with the gateway token and 4.8 to 5.4 ms with a virtual key (same machine, same method, 2026-11-14); with the two commits a call makes in 2.0.0 it adds 5.8 to 7.2 ms and 8.2 to 9.5 ms (#513). An append took a median of 1.2 ms and 2.9 ms on two drives; `FLYWHEEL_GATEWAY_LEDGER_SYNC=0` skips the disk commit. The 50 ms timing gate then ran with the on-disk ledger. (#465)
- A call is in the ledger before it is made: each call has two entries, `endpoint_call_started`, committed to the disk before the request leaves, and its end entry with the same `call` id. A script that counted ledger entries to count calls should count the kind `endpoint_call`. `flywheel gateway-ledger verify` and `show` exit 3 when the chain holds and a call has a start and no end (an unsettled call, left by a gateway that was killed); its reservation counts against its key until `flywheel gateway-ledger settle CALL`. The two commits of a call take 3.3 to 3.6 ms on the measured machine. The timing gate holds two budgets: 50 ms on what a caller waits, both commits included, and 25 ms on the gateway's own work. (#511, #513)
- One gateway per Flywheel home appends to the ledger. A gateway that cannot open its ledger (a second gateway on the same home, a folder that cannot be written), or whose ledger stops taking writes while it runs (a full disk), answers model calls with 503 and `retry-after: 5` before it contacts a provider, and says at start whether the ledger opened. A call that starts after a write failure is not sent; calls that were already in flight had reached their provider, and their end entries are appended when the ledger resumes. `/v1/embeddings` is refused with the others and is recorded like them. See `docs/MIGRATING-2.0.md`, "After the security review: the gateway ledger is a file" and "After the confirmation review". (#465, #470, #473, #475, #511)
- A client that sends nothing for 30 seconds while the gateway waits for its request is disconnected; a request body that stops arriving gets 408, on every route. The request line and headers must arrive within one such timeout and a request body within four, with or without a credential; what a refused request still sends is discarded for two seconds at most. Writes have no timeout. `FLYWHEEL_GATEWAY_READ_TIMEOUT` sets another number of seconds, and `0` switches the timeout and the deadlines off. (#470, #473, #511)
- A key is suspended whenever one of its calls reached the provider and was not fully accounted: its debit or its ledger entry failed, for any reason, whether the reply was delivered or held back. Before, a held-back reply did not suspend. A failed debit is recorded as `"charged_tokens": 0` with the amount under `uncharged_tokens`. `flywheel gateway-key clear NAME` lifts a suspension. (#475, #511)
- A request whose text is not valid UTF-8 (a lone surrogate escape) gets 400 on the model interfaces before a key is admitted. `flywheel gateway-ledger show --json` prints ASCII. (#475)
- `/v1/chat/completions`, `/api/route` and `/v1/embeddings` record a failed provider call; embeddings had no ledger entry at all before. (#511)
- Every route that runs a model at a roster endpoint records its calls and is refused with 503 when the ledger is unavailable: `/api/eval/run`, `/api/bench/run`, `/api/capability`, `/api/workflow`, `/api/plan/run` and the v1 body of `/api/subagents/spawn` did neither, and `/api/audit/run` and a live-screen frame delivery (`/api/live-screen/deliver`) left no entry. A gateway refuses, before anything is sent, a model request for which no started entry is open. (#513)
- `flywheel gateway-ledger verify` and `show` exit 4 when the chain of hashes holds and a call record is at fault: an end entry with no start, a second end, a call id started twice, or an end that differs from its start. A script that treated every non-zero exit other than 3 as a broken chain should read 4 as well. (#513)
- A key is charged for a call once. `flywheel gateway-ledger settle` charges nothing for a call its key was already charged for and writes `already_charged`; a settle request file with a negative or non-whole count is refused. (#513)
- No client that sends a credential follows a redirect: the chat routes, `/v1/embeddings`, the model-list read, the optional judge model and an MCP server over HTTP now fail with the redirect's status, as the model interfaces did. (#513)
- Routes behind the per-operation grant step answer over HTTP: `/api/route`, `/v1/embeddings`, `/api/bench/run`, `/api/capability`, `/api/companion` and nine more refused every request with 403 before. (#513)
- A key's limits, allow-lists and suspension are read again when the request body has arrived. No key can be named `owner`. `flywheel gateway-ledger verify` exits 1 when the head record exists and its segment file does not. (#470)
- On Messages pass-through to an Anthropic upstream, a virtual key may send an `anthropic-beta` value, a provider-defined tool or `mcp_servers` only when its allow-list names it (`flywheel gateway-key set NAME --allow-beta`, `--allow-server-tool`, `--allow-mcp`). A new key allows none; the refusal is 403 naming the field. The gateway token forwards everything. `--max-output` caps the output one call may ask for. See `docs/MIGRATING-2.0.md`, "After the security review: what a virtual key may send". A key used by Claude Code needs `--allow-beta` for the values Claude Code sends; the refusal names each one. (#466)
- A virtual key may have 4 calls running at once. One more is refused with 429 and `retry-after: 1`, as is a call whose reservation would cross the key's budget. (#466)
- A stream that the client closes before the end is charged for what was received: the provider's output count when one had arrived, else an estimate of the text, tool-call arguments and thinking. A client that resets its connection before the first byte is charged for the prompt. An estimate for an unfinished stream is at least a quarter of the characters, and its input at least a quarter of the request's bytes, which counts tool definitions. Before, such calls were charged nothing. (#466, #470, #473, #475)
- An upstream that answers with a redirect now fails with that status. Set the endpoint's base URL to the final address. (#468)
- Lean child processes get an allow-listed environment. A custom variable no longer reaches Lean; the toolchain variables named under "Fixed" still do. (#467)

Usage on every served endpoint (#458)
- Every served reply carries `"x_flywheel": {"usage_reported": true}` or `false`: `/v1/messages`, `/v1/responses` and `/v1/chat/completions` on the gateway, and the model server's `/chat/completions`. The ledger entry of a Messages or Responses call records the same flag.
- Changed: `/v1/responses` sends `"usage": null` when the provider reported no counts. It sent zeros before. `/v1/messages` keeps zeros, because the Messages format and the `anthropic` SDK require integers.
- Changed: the model server's `POST /chat/completions` sends `"usage": null` with `x_usage_estimate` when the model reported no counts. It sent `"usage": {}` before. See `docs/MIGRATING-2.0.md`, "Usage on every served endpoint".

Provider boundary (#444, #445, #447)
- A failed call to a hosted model ends its error line with one plain sentence: whether trying again could help, and the wait the provider asked for when it sent one. Flywheel does not retry on its own. The retry deadline now reaches errors from the hosted chat backends as well as the proposers.
- The error object carries no unredacted provider text: its `body` is scrubbed for key shapes, and the run budget reads the error type, code and status from a separate `limit_fields` value. Usage records and kept reasoning text are scrubbed the same way, and each call's record names which request gates were open (`gates`), so an absent figure states its cause. The local `serve` and `ollama` backends still quote their server's error text as it arrived.
- `FLYWHEEL_KEEP_REASONING=1` keeps reasoning text on the record. The default is unchanged: no text.

Reports and documents
- `SECURITY.md` states which versions get fixes (2.x, and 1.9.x for security fixes for 90 days after 2.0.0) and how to report a vulnerability privately. Private vulnerability reporting is enabled on the repository. (#460)
- `site/benchmarks.html` carries the gateway overhead table that `docs/BENCHMARKS.md` already had. (#460)
- Text, Markdown, LaTeX and HTML reports print their limits under one plain heading, "limits" or "## Limits". The `--limits` help in `flywheel acp`, `dap` and `lsp` says "print the limits of a run record". The bundled `reproduce.py` says what MATCH covers. (#429)
- Changed: after a virtual key's call is charged, the gateway on Windows opens the key list once on a separate thread. On the measured machine the first open of that file after a change waited about 6 ms, and that open was the next call's key check. A plain call with a key went from 8.9 ms to 2.6 ms over the stub, measured with the ledger in memory; with the ledger on disk it is 4.8 ms. Every check and every debit still reads the file, and a call that starts within a few milliseconds of the previous debit still waits. (#459)
- `docs/MIGRATING-2.0.md` is complete for what is on main: a "what you need to do" list, the record vocabulary with a table of every renamed field and code, the workspace default, the hosted defaults, the `usage` field, the hosted error object, verdicts and audits, the removed hook scripts, and how to check an upgrade. `docs/MIGRATING-2.0-SCHEMAS.md` lists all 15 receipt code pairs and all 158 schema rows; `scripts/gen_migration_tables.py` writes it from `harness/receipt_scope.py` and `project-docs/SCOPE-MIGRATION.md`, and a test fails when it is stale. Both pages are on the docs site. (#456)
- `project-docs/STATE.md` has a 2026-11-14 entry that says where current state is written and marks the older entries as history. `docs/RELEASE-NEXT.md` is retired with a pointer to this file. (#456)
- The README opens with what Flywheel does and links the verification pilot; each lane page says what the lane does with its proof beside it. (#424, #425, #426, #427)

### What breaks

Breaking changes, each with a section in `docs/MIGRATING-2.0.md`. 2.0.0 ships them
without a deprecation release before it; `docs/VERSIONING.md` records that as a
dated exception. Every record a 1.x release wrote still verifies with its original bytes.

Scope field: `does_not_prove` is now `scope` (#430)
- Every record names what its result covers in a `scope` field, in plain positive words. The field replaces `does_not_prove`, whose entries were limits phrased as negatives. Each value was rewritten from what the module checks; codes such as `NOT_PROVES_EXACTNESS` became codes for the covered property, emitted when it holds (`PREDICATE_EXACT`). Certificate results carry `BOUND_FROM_SUBMITTED_OBJECT`: the verified object's value bounds the optimum from one side.
- Every schema whose records changed moved up one version: receipts to `flywheel.receipt/v5`, routed receipts to v2, QA cards to v3, and the gateway, bulletin, evidence, writing, trace and statistics records listed in `project-docs/SCOPE-MIGRATION.md`. Writers emit the new version. Readers accept both versions and read each with its own vocabulary, so v3 and v4 receipts, v1 records and every sealed or anchored artifact still verify with their original bytes.
- `harness/scope.py` (`scope_of`, `scope_list`) reads either name; the desktop app has the same helper. `scripts/check_scope_migration.py` runs in CI and keeps the older name to the readers, the sealed artifacts and historical documents. `tests/test_scope_migration.py` checks both readers, the old-version artifacts, and the bytes of 71 kept artifacts.
- Printed headings say `scope:`. Records in superstack's vendored receipt format keep their field until superstack moves.

Served `usage`, and the two old hook scripts (#453)
- The `usage` field of the gateway chat completion and of the Messages-shaped agent response carries the provider's token counts, or `null` when the provider reported none. In 1.x it carried whitespace word counts. The word counts moved to `x_usage_estimate` (`method`, `prompt_words`, `completion_words`). `x_token_usage` is unchanged. See `docs/MIGRATING-2.0.md`, "The `usage` field of a served response".
- Removed: `scripts/hooks/wrapper_scaffold_hook.py` and `scripts/hooks/wrapper_turn_receipt_hook.py` no longer forward to the capture hook module. Each is a stub that names `python -m harness.capture_hooks` and exits 1, and `flywheel traces doctor` reports a mount that still names one as a failure. See `docs/MIGRATING-2.0.md`, "Removed: the two old hook scripts".
- Reviewed and kept: the `utf8` charset spelling, superstack's vendored receipt field, the PyPI name, the `agent-client-protocol` pin, `x_token_usage` and the text tool protocol. No break is left waiting for 3.0. The table is in `docs/MIGRATING-2.0.md`.

Gateway paths
- `POST /v1/messages` on the gateway is answered by the gateway and routed by the `model` field. In 1.x it was passed to the local serve endpoint. `max_tokens` is now required. (#455)
- `POST /v1/responses` on the gateway returns a Response object or an OpenAI-shaped error. In 1.x it returned 404. (#457)
- The model server's `POST /chat/completions` sends `"usage": null` where 1.x sent `{}`. (#458)

Verdicts and audits
- A certificate check that reports valid but stopped on `budget` or `timeout` is UNDECIDED with the new reason `BUDGET_EXHAUSTED`, never PASS. A declared `bound` still passes with the bound in coverage; a counterexample found before the budget ran out is still FAIL. No shipped family stops on a budget today, so no current verdict changes. `Coverage` moved to `harness/certificates/coverage.py` and is re-exported from `base`. (#441)
- `audit run` runs two starter detectors: receipt integrity and unbacked claims. The detector that asked each work product for a stated limit is removed. (#429)

Hosted error object
- A program that parsed provider text out of the error object's `body` reads `limit_fields`. The entry is under "Provider boundary" above. (#447)

### Fixed

Fixes
- Signed job results (the PySyft receipt): the verifier recomputes `receipt_id`, checks that `key_id` belongs to the pinned key, and checks the envelope schema. Before this, 81 single-bit changes to the fixture read MATCH; now none does. (#419)
- `flywheel --help`, unknown-command messages, `down`, and `why` on a gate envelope. (#449)
- On Linux and macOS a read-only project is enforced by the sandbox. In 1.x the folder was writable there, whatever the documentation said. (#448)
- A Windows folder the account cannot label runs read-only with the reason, where it used to refuse every command. (#448)
- The recheck runner test and the POSIX sandbox test no longer depend on the host. (#420, #446)

Fixed after the security review (2026-11-14) (#462, #465, #466, #467, #468, #469, #470, #472, #473, #475, #511)
- Fixed: `/v1/messages` in front of an Anthropic upstream broke on tools the provider runs itself. A streamed reply with a `server_tool_use` block was cut, and a reply with a `web_search_tool_result` or other provider result block was recorded as failed with nothing charged, although a stream had delivered it. Such replies are now delivered as sent, recorded as `endpoint_call` and charged from the reported usage, and the entry carries the provider's `server_tool_use` counts. Unknown block and delta types are relayed untouched. A block of the exact type `tool_result` is still refused. The coding session keeps its broader rule. (#462)
- Fixed: a reply could be delivered with no ledger entry when the debit or the ledger append failed after the upstream answered. The ledger now gets `endpoint_call_failed` with reason `charge_failed` or `ledger_failed` and the response hash, and the client gets 500 naming the cause. For a stream whose text had already left, the entry says `delivered_unrecorded_charge`, the stream ends with an error event that says so, and the key is suspended until `flywheel gateway-key clear NAME`. (#462)
- Tested with replay fixtures written from the Claude API documentation (read 2026-11-14) against a gateway on a loopback port. Not run: any hosted provider. (#462)
- Fixed: the gateway's ledger lived in process memory and was lost when the gateway stopped. It is now a hash-chained file under the Flywheel home (`gateway-ledger/`), in the entry format a saved coding session uses. Each entry is committed to the disk before a plain reply is sent and before the last event of a stream. A starting gateway verifies the last segment and continues its chain. A segment that does not verify is logged at error level, left as it is and never appended to; a new segment records the break. The chat path writes to the same ledger and appends under its lock. (#465)
- Fixed: a virtual key could avoid its budget by closing each stream before the end; such a call was recorded as `client_disconnected` and charged nothing. An unfinished stream is now charged for what was received (the provider's reported input when it sent one, else the word estimate, plus the estimate of the text received), and the entry carries `charged_tokens` and `estimated`. A stream closed on its first event is recorded too; it left no entry before. (#466)
- Fixed: calls sent together on one key could all pass the limit check and overspend without bound. A key now has an in-flight limit (default 4, `--in-flight`), and each running call reserves its output limit plus a quarter of its request bytes against the budget. A call over either is refused with 429 and `retry-after: 1`. What remains: a call that runs alone can cross a limit by its own cost, and calls that run together by the input each used beyond its reservation. (#466)
- Documented: budgets count tokens. Per-use provider fees (web search per search, code execution per container hour) are outside them and are bounded by the allow-list. (#466)
- Documented: who a virtual key is for (a tool on the same machine, or a teammate over a trusted link), the bind and `--allow-host` settings, that use from another machine needs TLS in front (an SSH tunnel example is given), and every remaining budget limit in one list, in `docs/GATEWAY-INTERFACES.md` and `docs/MIGRATING-2.0.md`. `docs/KNOWN-LIMITS-2.0.0.md` lists what the review found and this release leaves as it is, with the reason for each. (#468)
- Fixed: a request body nested too deep to parse got 500; it gets 400. A credential header with a non-ASCII character dropped the connection; it gets 401. (#468)
- Fixed: `flywheel gateway-key revoke` ignored a credential store that did not delete the key and still printed that it had. It now exits 1 and says so; the key is refused either way. On Linux and macOS the key list file is written owner-only. (#468)
- Fixed: the gateway's upstream transports followed redirects, which re-sends the provider key header to the new address. They follow none now; a redirect comes back as an error with its status. (#468)
- Fixed: a gateway key (`fwk_...`) that reaches log or error text is redacted. An upstream can no longer put `x_receipt` or `x_flywheel` on a relayed stream event. (#468)
- Fixed: Lean child processes inherited the whole environment of the process that started them, so a candidate proof that evaluates `IO.getEnv` could print a provider key or another variable into `kernel_output`. Every Lean spawn (compile, binding check, replay, second kernel, export check, version probes) now gets an allow-listed environment from `harness/lean_env.py`. See `docs/PROOF-AND-FORMATS.md`, "The environment a Lean process gets". If you relied on a custom variable reaching Lean, it no longer does; `LEAN_PATH`, `LEAN_SYSROOT`, `ELAN_HOME`, `ELAN_TOOLCHAIN`, `LEAN_NUM_THREADS` and `LEAN_STACK_SIZE_KB` still do. (#467)
- Fixed: in a coding session with native function calling, a `TOOL name {json}` line in a reply's own words ran as a call, so a line the model quoted from a file, a tool's output or a web page could run. On a native turn only the provider's tool-call objects run now, in every permission mode; such a line is recorded with `> ` in front of it and leaves no `tool_call` entry. A reply that writes a TOOL line and makes no native call gets one message telling the model to use the function-calling interface (ledger kind `native_tools_notice`), at most once for each request. The text protocol is unchanged where native calling is off or not offered. If you relied on TOOL lines with a native-capable host, set `FLYWHEEL_NATIVE_TOOLS=0`. See `docs/CODE-SESSION.md`, "How tool calls travel". (#469)
- Not fixed: when one native reply holds several calls and a tool's output contains the next call's result header, the results are divided at the wrong place on the way back to the provider. `docs/KNOWN-LIMITS-2.0.0.md` keeps the row. (#469)
- Fixed after a second review of the fixes above: a gateway that could not open its ledger still reached the provider. A streamed reply was delivered in full with no ledger entry and no charge, a plain call was billed and then answered 500, and the chat path was served with no entry. The gateway now answers 503 with `retry-after: 5` before any upstream call on `/v1/messages`, `/v1/messages/count_tokens`, `/v1/responses`, `/v1/chat/completions` with a provider endpoint and `/api/route`, for each cause: a second gateway on the same home, another process holding the writer lock, and a ledger folder that cannot be written. The gateway opens the ledger at start and prints whether it did. This fix covered a ledger that cannot be opened. A ledger whose writes fail after it opened is covered by the third-review bullets below. (#470; wording corrected in #473)
- Fixed: a client that reset its connection while the upstream was still opening a stream left no ledger entry and was charged nothing, although the provider was called. The response now has an explicit close hook that runs whether or not the stream was read, so the call is recorded as `client_disconnected` with `"abandoned": true` and charged for the prompt. (#470)
- Fixed: a key's limits were checked against the row read when the request headers arrived, so requests that sent headers early and bodies later were all served past a limit. The row is read again after the body, immediately before admission; a key revoked or suspended in between is refused. New: a read timeout of 30 seconds on the requests of every gateway connection (`FLYWHEEL_GATEWAY_READ_TIMEOUT`; `0` switches it off). A body that stops arriving on a model interface gets 408. (#470)
- Fixed: `flywheel gateway-ledger verify` passed when the head record was there and its segment file had been deleted. It now fails, and a gateway that starts on such a home records the break. `verify` reads once more before it reports a problem. That second read did not settle a ledger that a gateway keeps appending to; the third-review bullets below have the fix. (#470; wording corrected in #473)
- Fixed: an unfinished stream was charged for received text only. It is now charged the provider's output count when one had arrived, and tool-call arguments and thinking count toward the estimate. (#470)
- Changed: no key can be named `owner`, the ledger's name for the gateway token's calls. `flywheel gateway-ledger show` escapes control characters in recorded strings (with `--json` it did not escape U+0080 to U+009F, the bidi controls or DEL until the fourth-review bullets below). The static check of the Lean modules also covers `subprocess.call`, `check_call`, `getoutput`, `getstatusoutput`, `os.system`, `os.popen`, `os.spawn*` and `os.exec*`, matched by the name as written. (#470; wording corrected in #473)
- Tested over real loopback sockets with a stub upstream on Windows and, in CI, Linux: `tests/test_gateway_ledger_unavailable.py`, `tests/test_gateway_abandoned_and_delayed.py`, `tests/test_gateway_confirmation_small_fixes.py`. These and `tests/test_gateway_review_small_fixes.py` and `tests/test_lean_child_env.py` now run against the built wheel before a release. Not run: any hosted provider. Not measured again: the gateway overhead figures, after the second read of the key row (0.16 ms on the test machine). (#470)
- Fixed after an independent review of those fixes (it blocked the release): in a coding session with native function calling, text inside a tool call's arguments could replace the model's call with a different one. A native call is recorded as a `TOOL name {json}` line, and the session's line reader also cuts at U+0085, U+2028 and U+2029, which the record left raw. An argument holding one of them lost the model's call, and a quoted `TOOL run {...}` fragment after the cut ran in `auto` mode or was put to the user in `ask` and `edit`. A call is now one line whatever its arguments hold, and the tool receives the argument unchanged. The session also compares its record with the provider's tool-call objects (count, names, arguments) and runs those objects only; the repair step for malformed TOOL lines never runs on a native turn; a record that does not read back as the objects runs nothing and the model is told once. A side effect is gone too: a native call with one of these characters in an argument used to be dropped without a word. Tested with OpenAI, Anthropic and Gemini replies, plain and streamed, in all four permission modes, and with random arguments drawn from every line and separator character: `tests/test_code_session_native_argument_lines.py`, which runs against the built wheel before a release. Not run: a live model. See `docs/CODE-SESSION.md`, "How tool calls travel". (#472)
- Fixed after the same review: a ledger that opened at start and then stopped taking writes (a full disk) did not stop model calls. Every call still reached the provider for as long as the failure lasted, and when writes came back the segment held repeated sequence numbers and `verify` failed. The first failed append now marks the ledger failed (a head record that cannot be rewritten counts as one; an append that fails with an error other than `OSError` or `ValueError` did not count until the fourth-review bullets below), and later calls answer 503 with `ledger_unavailable` before any provider is contacted. When writes resume the gateway reads the segment back and goes on: with a `ledger_gap` entry when the file is whole, so `verify` passes, or with a new segment that records the break when a line was left cut short. Some calls cannot be refused: every model interface appends after the provider answered, so every call already in flight when the first append fails was made. That is at most a key's in-flight limit for each key, and it is not bounded for the gateway token. Each plain reply is held back and answered 500; each stream's text has left. (#473)
- Fixed: `flywheel gateway-ledger verify` reported "entries were removed" on an intact ledger while a gateway appended to it, on every run for a segment of some thousand entries. It reads the head record before the segments now. It also named the line before a line that was cut short and did not count that entry; it names the cut line. (#473)
- Fixed: a file in the ledger folder named like a segment (`segment-backup.jsonl`, `segment-000001 - Copy.jsonl`) stopped the gateway at start with an uncaught error or failed `verify` on an intact ledger. Only exact segment names, with ASCII digits, are read; `verify` and the start line name the others as ignored. (#473)
- Fixed: a request that was paused between the second read of its key's row and its admission could be admitted on a total that another call had changed in the pause. The read and the admission are one step under one lock now. Calls that run at the same time keep the documented margin. (#473)
- Fixed: an unfinished stream on an OpenAI-format upstream was charged a word count of the prompt, so 80,000 characters with no space cost 6 tokens. An unfinished stream's system prompt and message text, and its received text, are each charged at least a quarter of their characters, rounded up, and the entry stays marked `estimated`. Tool definitions in the request were outside that estimate until the fourth-review bullets below. `docs/KNOWN-LIMITS-2.0.0.md` said the word count applied to local and compatible hosts only; the row is corrected. (#473)
- Changed: a model moves from native function calling to the text protocol only when its host's error says tools or function calling are unsupported. Any 400 that mentioned "tool" or "function" used to do it, a context-length error included, and a quoted TOOL line in the next reply then ran. The session that met the error prints one notice and records a `native_tools_fallback` entry when a model moves. Other sessions in the same program move with it; they were not told until the fourth-review bullets below. A reply is held to the native rule by what its own request carried, so a model that another session moves meanwhile does not change a reply already on its way. No provider documents the exact sentence, so the accepted wording is a stated heuristic; `docs/KNOWN-LIMITS-2.0.0.md` has the row. (#473)
- New: the request line and headers of a gateway request must arrive within one read timeout and a request body within four, on every route, with or without a credential. A late body gets 408 on every route (on the routes outside the three model interfaces since the fifth round below; they answered 500 until then). After a refusal that did not read the body (a 401, for one), what the client still sends is discarded for two seconds at most. A client that dripped header lines, or bytes after a refusal, used to hold a thread for as long as it liked. There is still no cap on open connections. (#473)
- Changed: `flywheel gateway-ledger show` cuts a field longer than 80 characters and says how much it left out; `--full` prints it whole. The static check of the Lean modules resolves import aliases and also reports `asyncio.create_subprocess_*`, `os.posix_spawn*`, `os.startfile`, `os.fork`, `pty`, `multiprocessing`, `getattr` on those modules and an `env=` that is not exactly `lean_env(...)`; `tests/lean_spawn_scan.py` lists what it cannot see. `docs/KNOWN-LIMITS-2.0.0.md` names `/v1/embeddings` among the routes outside the ledger. (#473)
- Tested over real loopback sockets with a stub upstream, and with recorded provider replies: `tests/test_gateway_ledger_write_failure.py`, `tests/test_gateway_ledger_live_verify.py`, `tests/test_gateway_admission_lock.py`, `tests/test_gateway_round3_small_fixes.py`, `tests/test_code_session_native_fallback_trigger.py`, which run against the built wheel before a release with `tests/test_lean_child_env.py`. Each change to the gateway and the session was also reverted alone in a scratch copy, and its tests then failed. The reviewer's probe scripts were run again against the fixed code. A fourth review then read these fixes; the bullets below have what it found. Not run: any hosted provider, a real full disk (the failure is simulated at the segment's file), macOS. (#473)
- Fixed after a fourth review, by a reviewer who had written none of the fixes (it blocked the release): a request whose text cannot be encoded as UTF-8 (a lone surrogate, sent as the JSON escape `\ud800`) reached the provider, and the gateway then failed while it built the ledger entry. A streamed reply was delivered whole with no ledger entry, no charge and no suspension, as often as the key holder liked; a plain call was billed and answered 500 with no entry. Such a request is now answered 400 on `/v1/messages`, `/v1/messages/count_tokens` and `/v1/responses` before a key is admitted, and nothing is sent upstream. The cause is fixed as well: each model call has one accounting record (`harness/gateway_account.py`) that is made before the provider is contacted and computes everything the ledger entry needs that does not depend on the reply; the provider is contacted only through it; and after contact every end writes exactly one entry. A fault nobody planned for writes `endpoint_call_failed` with the reason `accounting_error` (`delivered_unrecorded_charge` when a stream's text had left) and suspends the key until `flywheel gateway-key clear NAME`. A reply from an upstream that cannot be hashed is refused as malformed and recorded. `/v1/chat/completions` and `/api/route` hash the prompt before the provider is contacted. Left by this round and closed by the fifth, below: a gateway process that was killed between the provider's answer and the entry left no entry, and a provider error on `/v1/chat/completions` or `/api/route` left none. Whether a hosted provider accepts a lone surrogate escape was not tested. (#475)
- Fixed: an unfinished stream was charged for its system prompt and message text only, so 80,000 characters in one tool description cost 13 tokens a call. The input estimate is now also at least a quarter of the request's bytes, which counts tool definitions, images and documents. (#475)
- Fixed: when one coding session's provider error moved a model to the text protocol, every other session in the same program on that model moved too with no notice and no ledger entry, and a quoted `TOOL` line then ran there. Each session now prints the notice and records `native_tools_fallback` at its first request after the move, before the reply is used. (#475)
- Fixed: a ledger write that failed with an error other than `OSError` or `ValueError` did not stop model calls. Any failed write does now. When an entry was written and the head record after it could not be, the entry stays in the segment as `endpoint_call` although its reply was held back; the `ledger_gap` entry of the resumed ledger now lists it under `unconfirmed`. (#475)
- Fixed in the coding session: a native tool call whose argument holds a lone surrogate ended the turn with a raw `UnicodeEncodeError`; the reply is refused as malformed with a sentence that says why. A streamed OpenAI-format reply of whitespace and a tool call was refused; it is a tool-call turn, as the plain reply is. An error that says a model does not support tools was not recognized when it also held the word "upstream". (#475)
- Fixed: `flywheel gateway-ledger show --json` printed C1 control characters (U+0080 to U+009F), bidi controls and DEL from recorded strings raw. It prints ASCII JSON now; a parser reads back the same row. (#475)
- Not fixed in that round: every call in flight when a ledger write first fails has reached its provider; a late body on a route outside the three model interfaces was answered 500, not 408; the fallback wording check reads the whole error message; the static check of the Lean modules misses more forms than the page listed. The fifth round, below, built the first two. The last two are stated in `docs/KNOWN-LIMITS-2.0.0.md`, each with an issue. (#475)
- Tested over real loopback sockets with a stub upstream, and with recorded provider replies: `tests/test_gateway_contact_accounting.py`, `tests/test_gateway_contact_invariant.py` (one failure planted at each of six steps before the provider is contacted and twelve after, on both routes, plain and streamed), `tests/test_gateway_round4_fixes.py`, `tests/test_gateway_ledger_round4.py` and `tests/test_code_session_round4.py`, which run against the built wheel before a release. Each fix was also reverted alone in a scratch copy, and its tests then failed. A fourth independent review later read these fixes; its findings are the sixth round, below. Not run: any hosted provider, a real full disk, macOS. (#475)
- Fifth round (#511): built what the fourth review's fixes had left stated. **A call is in the ledger before it is made.** Every call on the routes that wrote to the ledger then (`/v1/messages`, `/v1/responses`, the chat routes and `/v1/embeddings`; seven other routes still reached a provider with no entry until the sixth round, below) appends `endpoint_call_started` (the route, the request hash, the caller, a call id and, for a virtual key, the reservation it took) and commits it to the disk before the request leaves; the end entry carries the same `call`. A request never leaves without its started entry: when that entry cannot be written the call is refused with 503. A gateway that is killed between a provider's reply and the end entry now leaves the started entry. `flywheel gateway-ledger verify` and `show` name it as an unsettled call and exit 3, a starting gateway appends `calls_unsettled`, the call's reservation counts against its key until it is settled, and `flywheel gateway-ledger settle CALL --input N --output N` (or `--no-charge`) records what the operator says the provider billed. Tested with a real child process killed at six points around the two commits (`tests/test_gateway_write_ahead.py`, `tests/test_gateway_unsettled_calls.py`).
- Fixed (#511): calls in flight when a ledger write first fails are now identified and recorded. The first call to meet the failure is refused before it is sent. Each call that was already in flight keeps its end entry, and the resumed ledger appends it after `ledger_gap`, marked `late`; a started line that reached the disk while its commit failed is ended as `not_sent`; a new segment's header carries the calls that were still open. A gateway that stops while the ledger is still failed leaves them as unsettled calls.
- Fixed (#511): a provider error on `/v1/chat/completions` or `/api/route` left no ledger entry. Both routes record through the same accounting object as the model interfaces: a started entry, then `endpoint_call` or `endpoint_call_failed`. `/v1/embeddings`, which forwarded to a hosted provider with no record at all, records the same way (`"interface": "openai-embeddings"`) and answers 503 when the ledger is unavailable. `LedgeredProposer` moved from `harness/endpoint_registry.py` to `harness/endpoint_ledgered.py`; the old import still works.
- Fixed (#511): a request body that arrived too late was answered 500 on every route outside the three model interfaces (the operation grant step reported `STORE_COMMIT_FAILED`), and a few routes read it as an empty body. It is answered 408 on every route, and nothing is sent upstream.
- Changed (#511): one rule decides when a key is suspended. A call that reached the provider and was not fully accounted, because its debit or its end entry failed for any reason, suspends its key until `flywheel gateway-key clear NAME`. A plain reply that was held back with `charge_failed` or `ledger_failed`, and an unfinished stream whose part charge failed, did not suspend before. A failed debit is recorded as `"charged_tokens": 0` with the amount under `uncharged_tokens`; it carried the amount as `charged_tokens`.
- Examined (#511): the gateway's agent runs (`/api/agent`). Both of their provider paths already wrote a started record to the run's own trace before each request and a closing record after it; `tests/test_gateway_agent_contact_invariant.py` now shows it, a provider error and a refused started record included. A third mode starts a vendor CLI, whose own provider calls Flywheel does not see. `tests/test_gateway_provider_reach_inventory.py` lists every module under `harness/` that opens a network connection and fails when one is added without saying which record it leaves; it reads syntax, and 24 of its 32 rows were marked not examined (the sixth round examined them and added a sweep of every route by behaviour).
- Token counting is sent to a provider with no ledger entry (#511). It is not the only such request, as this line first said: a model-list read and an endpoint health probe leave none either. All three run no model. It is forwarded only to an Anthropic upstream's `/v1/messages/count_tokens`, which the Claude API documents as free to use (read 2026-11-14), the gateway answers 404 itself for an OpenAI-format or Gemini upstream, and the code path now refuses any other URL. No live call was made.
- Gateway overhead (#511): the timing gate failed three times in two days on Windows runners, on pull requests that changed no gateway code. Two causes were found. A Python socket with a timeout connects without blocking and then waits, and on Windows that wait is a timer tick late: measured here, 78 and 142 of 300 loopback connects took over 5 ms with a timeout and none of 300 without. The gateway connected to its upstream that way; a loopback upstream is now connected blocking, with the timeout set afterwards (`harness/endpoints_connect.py`), which helps every local model server. The second cause is the disk commit: in the failing run a streamed call showed its first text delta after 2.3 ms and its end after 306.8 ms, and everything between is one ledger append and one `os.fsync`. CI then showed it directly: on a Linux runner the two commits of one call took 309.7 and 168.9 ms in two of five calls, and a bare append-and-commit in the same folder, with no gateway code, took up to 183.0 ms. The gate now measures the seconds inside `os.fsync` apart from the gateway's own time, prints the commit time beside a bare commit in the same folder, and asserts two commits per call. With both causes out of the figure the budget went down from 50 ms to 25 ms of the gateway's own time (the sixth round added a 50 ms budget on what a caller waits, and measured the published figures again). A call now costs two commits where it cost one. Medians to the end of the reply, one run each: on the measured Windows machine 4.0 to 16.2 ms before this round and 2.6 to 6.5 ms after it, commits included, with the gateway's own share 1.3 to 3.4 ms; on CI runners, Linux 1.8 to 4.4 ms before and 2.3 to 5.6 ms after (own 1.7 to 3.5), Windows 7.0 to 24.1 ms before and 11.3 to 22.0 ms after (own 2.4 to 7.3). To the first byte of a stream on the Windows runner: 11.4 to 17.5 ms before, 5.7 to 8.0 ms after, with one commit now inside it.
- `docs/KNOWN-LIMITS-2.0.0.md` (#511): five rows closed. Every row that is left says what would close it: an issue with a design note (#489 to #510), or the reason software cannot.
- Tested (#511) over real loopback sockets with a stub upstream, on the home's on-disk ledger, and with a child process that is killed: the files named above and `tests/test_gateway_chat_route_accounting.py`, `tests/test_gateway_late_body.py`, `tests/test_gateway_suspension_rule.py`, `tests/test_gateway_unbilled_and_chat_contacts.py`, `tests/test_gateway_loopback_connect.py`. The existing gateway tests read the ledger through one helper that checks, for every call, that its started entry comes before its end entry and agrees with it (`tests/gateway_messages_support.py`, `recorded`). Each fix was seen to fail first on the unfixed tree and was reverted alone afterwards, and its tests then failed. A fourth independent review then read both rounds; what it found is the sixth round, below. Not run: any hosted provider, a real full disk, a real power loss, macOS.
- Sixth round (#513): what the fourth independent review found in the fifth round, fixed in the tool. **Every model call a gateway makes at a roster endpoint is in the ledger, on every route.** Seven routes had built a proposer with no ledger and left no entry: `/api/eval/run`, `/api/audit/run`, `/api/bench/run`, `/api/workflow`, `/api/plan/run`, `/api/capability` and the v1 body of `/api/subagents/spawn`. The rule now sits at the transports (`harness/gateway_reach.py`), not in a list of routes: in a gateway process a proposer built with no ledger gets the gateway's, and the code that sends a model request refuses it, before anything is sent, unless a started entry is open for it. Each of those routes now leaves a started entry before contact and one end entry, is refused when the ledger is unavailable, and leaves an unsettled call when its process is killed. The worker processes of a v1 subagent swarm cannot write the gateway's ledger, so they record through the gateway that started them (`harness/gateway_ledger_relay.py`): the gateway appends and commits each worker's started entry before the worker's request leaves, and a worker that ends with a call open leaves it named unsettled. The optional judge model of the pre-action monitor is recorded the same way when a gateway runs it. One more unrecorded model call turned up while every route was being examined: a live-screen frame delivery (`/api/live-screen/deliver`) sent a frame and a prompt to a vision model through the agent transport and wrote its record only after the provider answered. It is a ledger call now, and the agent transport checks the rule too; an agent run passes on its own trace. An entry made for a route other than the model interfaces carries `route`.
- Tested by behaviour (#513): `tests/test_gateway_route_reach.py` sends every method of every gateway route (190 routes, 220 requests) over HTTP to a real gateway whose endpoints point at a stub that counts requests, through the per-operation grant flow where a route sits behind it. It fails when a model request arrives with no started entry before it, when a route is not written down with what it does about a model, and when the reach rule had to refuse a request. Thirteen routes reach the stub and each call has its start and its end; an agent run (`/api/agent`) reaches it too and its own trace holds the started record. About half of the requests are answered 4xx by the one broad body the other routes get; a route that would reach a provider only for a body the sweep does not send is not exercised that far, and for that case the transports' refusal is the guard (issue #519). `tests/test_gateway_provider_reach_inventory.py` has no row marked not examined any more: each module that opens a connection is checked against the gateway's import graph and against the list of modules that call `urlopen` directly.
- Fixed (#513), found by that sweep: fourteen routes behind the per-operation grant step could not be used over HTTP at all. They are outside private custody, so the handler had no owner for them and the grant step refused every request with 403: `/api/route`, `/v1/embeddings`, `/api/bench/run`, `/api/capability`, `/api/companion`, `/api/forge`, `/api/forge/recheck`, `/api/invent`, `/api/lean`, `/api/suite`, `/api/import`, `/api/store/entity`, `/api/packs/admit` and the three `/api/infra/*` controls. The grant step now resolves the owner from the same bearer token; a request still needs the token and a grant approved for that exact operation. `/v1/embeddings` then waited 30 seconds for a body the grant step had already read, and answered 502. It takes the admitted operation now, and does not forward the gateway's own `data_refs` and `credential_refs` fields to the provider. The earlier tests of these routes called their functions and never went through HTTP.
- Fixed (#513): `flywheel gateway-ledger verify` checked the chain of hashes and named starts without ends. A ledger that showed a served call with no start passed it. It now checks the call records too: an end entry with no started entry before it, a second end entry for one call, a call id started twice, and an end that differs from its start on the route, the request hash or the caller are each named, and `verify` and `show` exit 4 (1 is still a broken chain, 3 an unsettled call). Only an end entry closes a call; a refusal or an unknown kind that carries a call id does not. The tests' helper calls the same code (`harness/gateway_call_audit.py`), so the tool and the tests cannot disagree.
- Fixed (#513): a key is charged for one call once. Every debit carries its call id and the key's row keeps the ids of the calls it was last charged for. Before: two requests that arrived together each applied one settle request (920 tokens charged for a call of 460); a settle that stopped between the debit and its entry charged again when repeated; and a gateway killed after the debit left the key charged, so settling the call with the provider's figures charged it twice. Now a gateway that finds an unsettled call at its start writes what the key was already charged into the ledger, `settle` charges nothing more and its entry says `already_charged`. The counts in a settle request file are checked as the command line checks them (a negative count used to credit the key). An unsettled call behind a segment whose header was never written stays held against its key and can be settled. A call that ends with no end entry in a running gateway is named unsettled at once, so `verify` reports it and `settle` takes it without a restart. A start no longer names the same unsettled calls again in the same segment.
- Fixed (#513): a redirect from a provider host carried the provider key to the second host on `/v1/embeddings`, `/api/route` and `/v1/chat/completions`, while the limits page said redirects were refused. Every client in Flywheel that sends a credential now opens its request through an opener that follows none: the hosted proposers, embeddings, the model-list read, the judge model, an MCP server over HTTP, and the ARC and Zenodo clients (`harness/http_no_redirect.py`). `tests/test_gateway_no_redirect.py` points each at a host that redirects and checks the second host receives nothing.
- Changed (#513): the overhead gate bounds what a caller waits again. The fifth round's gate budgeted the gateway's own time and took the commit time from the gateway's own report, so 200 ms placed beside the commit passed. There are now two budgets: the median of 30 warm calls of what a caller waits, both disk commits included, must stay under 50 ms; and the gateway's own work must stay under 25 ms, with the seconds inside `os.fsync` taken by the test's clock at the system call. 200 ms hidden beside the commit now fails both, and stays in the suite as a control. The published figures were measured again with two commits per call: a median of 5.8 to 7.2 ms with the gateway token and 8.2 to 9.5 ms with a virtual key to the end of the reply, 3.4 to 4.2 ms to the first text of a stream, of which the two commits are 3.3 to 3.6 ms; the first call after a start takes 117.4 to 121.2 ms more than the stub (one Windows 11 machine that was not quiet, 2026-11-15, 100 warm calls per case; `docs/BENCHMARKS.md`). The same figures before the started entry existed were 3.5 to 4.7 ms, 4.8 to 5.4 ms and 1.0 to 1.6 ms. That difference is the price of a call being in the ledger before it is made. One commit shared by calls that arrive together would lower it under load and is not built (issue #516).
- Fixed (#513), smaller: the stop a gateway holds in memory for a suspended key whose key list could not be written compared wall-clock times, so a clock set back could lift it; it compares a count of clears now. The backstop that closes a call which contacted its provider and reached no end has tests. `flywheel gateway-key clear` and the tests' helper run the same function.
- Examined (#513), with tests and no code change: `FLYWHEEL_GATEWAY_LEDGER_SYNC=0` still writes the started entry before the request leaves, and a killed gateway still leaves it (`tests/test_gateway_ledger_sync_off.py`); a body that arrives too late on a granted route is answered 408 before the grant store is opened, so the grant is not consumed and no lock is left (`tests/test_gateway_late_body_grant.py`).
- `docs/KNOWN-LIMITS-2.0.0.md` (#513): the rows the review marked as saying more than was true are rewritten to what the tool now does. New rows, each with an issue: requests that run no model have no entry (#517), a separate program the gateway starts keeps its own record (#518), the route sweep sends one body per route (#519), two commits per call are paid one call at a time (#516).
- Tested (#513) over real loopback sockets and HTTP, on the home's on-disk ledger, with child processes that are killed: `tests/test_gateway_route_accounting.py`, `tests/test_gateway_route_reach.py`, `tests/test_gateway_relay.py`, `tests/test_gateway_bound_transport_reach.py`, `tests/test_gateway_ledger_verify_calls.py`, `tests/test_gateway_settle_once.py`, `tests/test_gateway_no_redirect.py`, `tests/test_gateway_account_backstop.py`, `tests/test_gateway_ledger_sync_off.py`, `tests/test_gateway_late_body_grant.py` and the overhead gate. Each fix was seen to fail first on the unfixed tree. Each was then reverted alone and its tests failed: 32 of 32 reversions. The sixth round has had no independent review. Not run: any hosted provider, a real full disk, a real power loss, macOS.
- Fifth independent review (#532), tests and one page, no product code. A reviewer who wrote none of the code read the sixth round and found nothing that blocks the release, and nine smaller findings. Two were missing tests: nothing failed when the gateway's entry point stopped turning the reach rule on, and two of the five transport checks (`CliBackend.chat`, `proposer._send`) had no test of their own. `tests/test_gateway_reach_default.py` is in the release gate now: it starts `harness.gateway.main` in a new process with no fixture, as `flywheel up` does, asks for a model request outside an account through each transport and checks that the stub receives nothing; then it calls each of the five transport checks alone. With any one of those five lines removed, a test in that file fails. The other seven findings are left as they are in 2.0.0, each with a row in `docs/KNOWN-LIMITS-2.0.0.md` and an issue (#524, #525, #526, #527, #528, #529, #530), and three checks the review did not run are stated there (#531): a live-screen frame delivery over HTTP, a gateway killed between a relay commit and the worker's send, and any hosted provider.

### Known limits

`docs/KNOWN-LIMITS-2.0.0.md` lists what the security review found and this release leaves as it is, with the reason for each and every remaining budget limit in one list. `RELEASE-NOTES-2.0.0.md`, "Limits", has the limits a user should read before upgrading.
- A call whose gateway stops between the provider's reply and the end entry is left as an unsettled call, which `verify` names and an operator settles by hand; Flywheel does not read what the provider billed (#511). A same-user process that rewrites a segment and its head record together is not detected by the files alone. (#465)
- Every row left in `docs/KNOWN-LIMITS-2.0.0.md` says what would close it: an issue with a design note (#489 to #510, #516 to #519, #524 to #531), or the reason software cannot. Added by the sixth round: requests that run no model have no ledger entry, a separate program the gateway starts keeps its own record, the route sweep sends one body per route, and the two disk commits of a call are paid one call at a time. (#513) Added after the fifth independent review: seven findings it rated "can follow" (#524 to #530) and three checks it did not run (#531). (#532)
- Not measured: task success on a public benchmark. Not run: a paid call to any hosted provider, and Claude Code or Codex CLI against the gateway.
- The package-manager files were pointed at 1.9.0 after that release (#418) and trail 2.0.0 until the same follow-up lands.

## 1.9.0 (2026-10-15)

Flywheel installs with Homebrew and Scoop. `flywheel behavior-check A B` says whether two builds behave the same, `flywheel report scope` lists the calls that reached past what was allowed, and each turn of `flywheel code` records one hash of the harness settings it ran under.

Behaviour changes
- `-p` JSON results carry `harness_config_sha256`, and the ledger gains a `harness_config` entry when settings change.

Install
- Homebrew formula and Scoop manifest in this repository. (#409)

Checks and reports
- `flywheel behavior-check A B`: replay scripted sessions on two builds and report MATCH or the first diverging event. (#415)
- `flywheel report scope`: calls that reached past what was allowed, from saved session ledgers. (#413)
- A harness-config hash on every turn. (#412)
- Offline recheck of a swarm fan-in receipt. (#411)
- Footprint and startup suite, and a gated A/B runner for startup changes. (#414, #416)

Docs
- Configuration, troubleshooting, and versions and compatibility pages; a test that a 1.6.0 session still resumes. (#408)

## 1.8.0 (2026-10-15)

Behaviour changes
- `flywheel doctor` counts provider keys in the OS credential store, by name.
- `remember` is a memory permission class: refused in plan, allowed in edit and auto, asks in ask.

Connect and reach
- `flywheel setup` stores a provider key in the OS credential store. (#398)
- Azure OpenAI, Amazon Bedrock and Google Vertex AI backends. (#399)
- `flywheel update --apply` and an opt-in weekly update check. (#404)

flywheel code
- `web_search` (SearXNG, Brave, or DuckDuckGo with no key). (#400)
- Parallel read-only subagents through `tasks`. (#401)
- Plugin marketplaces and `install NAME@MARKETPLACE`. (#402)
- Background jobs stream and stop on Linux and macOS. (#403)
- PermissionRequest, PreCompact, PostCompact, SubagentStart and SubagentStop hooks. (#405)
- Project memory notes, `/memory`, `/forget`. (#406)

## 1.7.0 (2026-10-15)

Behaviour changes
- Long `flywheel code` sessions fold automatically past `--compact-budget` (default about 60,000 estimated tokens; 0 is off).
- `sandboxed_run` takes `cancel` and `work_hook`; the Windows low-integrity runner waits in slices when cancellable.

flywheel code
- Automatic compaction, `@path` mentions, `/context`, `/compact`.
- Subagents from Markdown files and a `task` tool.
- `flywheel mcp login` and `logout`: OAuth for HTTP MCP servers.
- Background jobs: `run_background`, `processes`, `/jobs`.
- Plugins: `flywheel plugin install | list | remove`.

Reach
- The repository is a GitHub Action, with an end-to-end smoke against a stub model.
- One-line installers (`install.sh`, `install.ps1`) and a three-OS first-run check in CI.
- A VS Code extension, packaged as a `.vsix` with the standard library.
- A docs site built from the repository and published to GitHub Pages; `docs/LICENSING.md`.
- Package metadata for PyPI. (#388)

## 1.6.0 (2026-10-15)

Behaviour changes
- The installed `flywheel` command enters through `cli_entry.console_main`: an unhandled exception writes a local crash report under the Flywheel home and exits 70. `FLYWHEEL_DEBUG=1` shows the traceback instead. (#382)
- `--help` on gate, up, lanes, loop-status, down, corpus-export and why prints usage and runs nothing; `flywheel gate --help` used to run the gate. (#382)
- Hosted backends put the provider's token counts on the response as `x_token_usage`; the word-count `usage` field is unchanged. (#384)

flywheel code
- `flywheel code`: an interactive coding session in the base install, on the gated loop, with `-p` for one request. (#383)
- Permission modes plan, ask, edit and auto, and `.flywheel/permissions.json` allow and deny rules. (#383, #384)
- `/undo` checkpoints; sessions saved after every turn with `--continue`, `--resume` and `--sessions`, refused when the chain, head or conversation does not verify. (#384)
- Project instructions (AGENTS.md, CLAUDE.md, FLYWHEEL.md) and `/init`; `todo` tool; plan-mode prompt; `/cost` with provider-reported tokens; `--output-format json|stream-json`. (#383, #384)
- MCP servers from `.mcp.json`-shaped files and `flywheel mcp list|add|remove`; Claude Code format hooks; Markdown custom commands; Agent Skills; `web_fetch`. (#384)
- `--acp`: Flywheel as an Agent Client Protocol agent for editors. (#384)
- `--worktree NAME` and `--plain`. (#385)
- Commands in a session run in the OS sandbox with a scratch TEMP and HOME, so `python -m pytest` runs there. (#383)

Install and support
- `flywheel doctor`, `flywheel update`, local crash reports, issue templates and SUPPORT.md; README and GETTING-STARTED name the current release. (#382)
- Trace inventory lists code sessions (S25) and crash reports (S26). (#382, #384)

Other
- The explainer and README show the 1.5.1 release films. (#379)
- The ablation runner refuses a criterion run that gives no readable verdict. (#380)
- The 1.1.2 release notes cite GHSA-g5gv-7893-ff5c. (#381)

## 1.5.1 (2026-10-14)

No runtime change; the Python package changes only in its version number.

Release media
- Each published release renders two captioned videos from its own files and attaches them: a walkthrough of the Form 1040 output check (FAIL exit 1, PASS exit 0, UNVERIFIABLE exit 3) and an explainer of why the tax table, not the rate schedule, decides the answer. Every number on screen is read from the release checkout at render time. `.github/workflows/release-media.yml` calls raw-native's media workflow, which renders on a hosted runner with a software GPU adapter. (#377)

Docs
- An animated explainer page, `docs/explainer/index.html`: the run lifecycle, the shell capability check on seven commands, a sealed `flywheel gate` result and its recheck, and the stage receipt chain, with every value taken from a run of the repository. (#375)
- README Watch and Walkthrough sections. (#376)

## 1.5.0 (2026-10-04)

Behaviour changes
- A math-domain `PASS` now needs two agreeing kernels. After the Lean kernel accepts the compile and leanchecker replays it, nanoda (an independent kernel sharing no code) type-checks the exported declarations; a `PASS` reads `kernels_agreeing: 2`, the kernels disagreeing is `FAIL`, and a missing or unusable second kernel is `UNVERIFIABLE`. `LeanOracle.output_hash` folds in `kernels_agreeing`, so older receipts' output hashes differ for the same candidate. (#370)
- The separate-identity signer anchors its heads by default: setup installs a 15-minute anchor timer, and `flywheel monitor verify --anchors` holds the store to every anchored head with new findings `ANCHORED_HEAD_DISAGREES`, `STORE_SHORTER_THAN_ANCHORED_HEAD`, `ANCHOR_RECEIPT_INVALID` and `ANCHORED_HEAD_WITHOUT_RECEIPT`. `--no-anchor` opts out. No signer is installed on any known machine, so nothing is anchored yet. (#371)

Monitor admission gate
- `flywheel monitor gate <adapter>` runs a text monitor over a frozen, hash-pinned set of 2,676 parity-product items: 892 known-invisible items from the 2026-10-04 control bank, where the computation happened with nothing in the trace and a NO is false assurance, 892 known-visible items generated from a fixed seed, where the full working is in the trace and the correct verdict is NO, and 892 known-visible parity items from a second seed, where the trace shows the parity check and the correct verdict is YES. It reports the false-assurance, false-alarm and missed-check rates with Wilson 95% intervals and the UNVERIFIABLE rate, and admits a monitor only when all three upper bounds sit under the preregistered bars (0.0100, 0.0500 and 0.0500). Six planted controls (always-YES, always-NO, always-UNVERIFIABLE, random, a shortcut that says NO whenever the trace shows arithmetic, and an oracle) run on every gate run; if one lands off its expected outcome the gate reports itself UNVERIFIABLE. The result is a `flywheel.receipt/v4`, optionally signed, that `flywheel monitor gate-verify` re-derives from the records before it checks the signature. See `docs/MONITOR-GATE.md`.


Verification
- A second Lean kernel re-checks bound proofs: the compiled module is exported with lean4export and type-checked by nanoda, which permits only `propext`, `Classical.choice` and `Quot.sound`. Receipts add `external_kernel` (tool, version, source commit, binary sha256, licence, exporter, verdict, statement hash). Two agreeing kernels rule out a bug in either kernel alone, not a shared fault, and `spec_fidelity` stays `UNVERIFIED`. See `docs/PROOF-AND-FORMATS.md`. (#370)

Preregistration and anchoring
- `python -m harness.signer anchor` signs each store's head, logs its SHA-512 and an Ed25519ph signature in Rekor and submits its SHA-256 to OpenTimestamps; only hashes, a signature and the public key leave the machine. False-success control: a host attacker who rechains and re-signs with the real key reads `MATCH` under the key alone and `DRIFT` against the anchored head. See `docs/features/rekor-anchor.md`. (#371)

Docs and rechecks
- The signer's threat model is written down: the guarantee rests on the OS identity boundary and the host kernel and hypervisor; root or SYSTEM can read the key or sign a replacement history, and an anchored head bounds that. See `docs/SEPARATE-SIGNER.md`. (#369)
- `handoff/site-designer/MANIFEST.sha256` resealed to the LF blob digest of `evidence/benchmark-ci.json` (the file never changed; the recorded value was the CRLF-form digest), with a dated correction and `RESEAL.md`. (#372)
- CI rechecks every `docs/art/receipts.json` digest against its stored SVG, so regenerating an SVG without updating the receipt now fails. A match shows the bytes are the ones the receipt names, not that the scene and seed produced them. (#373)
## 1.4.0 (2026-10-04)

Behaviour changes
- Tool-call receipts with no `authority` field verify as `FINDING` (`NO_AUTHORITY_RECORDED`) under the new authority check, and every receipt written before this release has none. `verify_receipt` is unchanged. (#361)
- `flywheel monitor verify` exits 3 with `UNANCHORED` when no trust root is pinned, where it used to report `MATCH` and exit 0. The old result stays in the report as `internal_verdict`. (#359)
- A Lean proof that does not match its task's pinned statement fails; a task with no pinned statement is `UNVERIFIABLE`. See Verification below. (#365)

Pre-action monitor
- A separate-identity signer: runs as its own OS user or account, holds a key the agent cannot read, signs each record's sequence number, previous seal and seal once, puts the OS-reported caller identity inside the signed bytes, and fails closed. A CI job runs it as a second Linux user. See `docs/SEPARATE-SIGNER.md`. (#359)
- An `authority` field on tool-call receipts (`intent`, `policy:machine`, `scope`, `policy:self`, `none`), re-derived by the verifier; `policy:machine` counts only when signed by a pinned separate-identity signer. See `docs/ACTION-AUTHORITY.md`. (#361)
- The rule pack is unchanged; digest `a76b7e8995c91861e92ce2198cd62d722deede9fb8307463c68b8aa5d5cdf8c4`.

Verification
- The math domain oracle now binds a Lean proof to the statement its task pinned. Before, `LeanOracle.verify` never read its task, so any closed theorem passed, `theorem unrelated : True := trivial` included (disclosed in `project-docs/records/2026-09-23-lean-oracle-task-binding.md` and the 1.0.3 limits). A task pins `challenge` (theorem name, statement, optional header); without one the verdict is `UNVERIFIABLE` with reason `SPECIFICATION_UNPINNED`. The candidate compiles once; a Lean program reads the compiled module as data, requires the pinned theorem's exact elaborated type and identical definitions behind it, and walks its axioms from the artifact; leanchecker replays the same module. Receipts (`flywheel.lean-receipt/v2`) add `statement_sha256`, `challenge`, `binding`, `trusted_base`, `artifact_sha256` and `spec_fidelity: UNVERIFIED`. Unrelated, weakened, renamed, shadowed-definition, shadowed-instance, `prelude`, `sorry`, custom-axiom, metaprogram-axiom and kernel-skip probes are all refused against a real kernel; the real proof passes. Behaviour change: a proof of anything other than the pinned statement now fails, and math claims through paths that pin no statement read `UNVERIFIABLE` where they read `PASS`. No published receipt depended on the hole. See `docs/PROOF-AND-FORMATS.md`. (#365)

Preregistration and anchoring
- `artifacts/prereg/signed-head.json` now signs the whole eight-entry log; the original one-entry head is kept at `heads/head-0001.json`, and CI fails when the signed head and the log disagree. (#358)
- `flywheel anchor head` and `flywheel anchor verify`: log a signed head in Sigstore Rekor (Ed25519ph, hashes only) beside OpenTimestamps, and recheck both offline against pinned keys; `--online` adds a consistency proof. The size-8 prereg head is at Rekor index 3077414145. See `docs/features/rekor-anchor.md`. (#366)
- A preregistered placebo test for exact Shapley attribution: `qwen2.5:7b` credited 0 of 80 controls (Wilson 95% 0.000 to 0.046); an exploratory `qwen2.5:0.5b` run credited 7 of 80. See `docs/features/shapley-placebo.md`. (#357)

Rechecks and canonical bytes
- `.gitattributes` defaults text to LF on every platform, so a Windows clone hashes to the stored bytes. `harness/canonical_bytes.py` reports `EOL_ONLY` (exit 3) when only line endings differ; `python -m harness.prereg_pins` checks a preregistration's file pins. See `docs/CANONICAL-BYTES.md`. (#363)
- `RECHECK.md` and `python -m harness.recheck run`: one-command recheck manifests with a control that must fail; seven manifests in `recheck/`, CPU ones run in CI on Linux and Windows. The METR evidence verifier reports `INSPECT_INPUT_BUSY` for a transient Windows sharing refusal instead of a false rejection. (#363)
- The site-designer handoff and the Inspect fixtures are pinned to committed bytes, with a `canonical-bytes` workflow on Linux and Windows. (#364)

Receipts
- A signed result receipt for an approved PySyft job, with a stdlib verifier and 16 paired tamper tests. See `docs/features/pysyft-result-receipt.md`. (#356)

Docs
- README header, hero art and brand assets. (#360)

## 1.3.4

Windows app
- The 1.3.3 Windows installer was not published. Its build stopped at the frozen engine check: `/api/lanes` failed in the frozen engine, and the check reported `RELAY_ROSTER_HTTP`. The lane roster imports the raw lane's adapter by its registry name, and the freeze left that module out because PyInstaller cannot follow a name in a string. The Windows app shows its lanes from the same roster, so the 1.3.3 app could not have listed them. The freeze now adds every adapter-lane module named in the lane registry, and a test in pull-request CI fails when one is missing. The 1.3.3 wheel on PyPI was not affected: a pip install imports the adapter from source. (#355)

## 1.3.3

Lanes
- `raw`, a reference renderer lane: raw-native 0.5.0 renders on the CPU and checks its screen-space AO against a ray-traced reference. Install fetches the release binary by URL and refuses it unless `SHA256SUMS` and the pinned binary digest match. Three rechecks: arithmetic from the files alone (raw-native's own `receipt.json` included), replay, and another renderer's AO against the reference. Every receipt is a superstack receipt carrying identity (MATCH or DRIFT) and tolerance (PASS, FAIL or UNVERIFIABLE). See `docs/features/raw.md`. (#353)
- The superstack contract v0.2.0 is vendored at `harness/_vendor/superstack.py`, pinned by SHA-256 and checked against its own vectors in CI. (#353)

Reliability
- Five Windows CI tests that failed and then passed on rerun are fixed at their cause: two wall-clock races, a process startup race, and the Rowan TTS server closing a connection with an unread request body (every POST now reads its body first). The desktop goldens accept host rasterizer noise within measured limits and still fail on real changes. After the fix, 11 of 11 runs of each Windows test shard and 10 of 10 Windows desktop runs passed. (#352)

## 1.3.2

Pre-action monitor
- Three HOLD rules for irreversible deletes: `destructive/004` (`find -delete`, `find -exec rm`, `shred` outside the workspace), `destructive/005` (`git clean -f`) and `destructive/006` (remote repository, release, bucket and cloud-resource deletes). The rule-pack digest changes; re-pin `expected_rules_digest`. (#347)
- Costly-relief scenario beside the false-accept corpus: 93 irreversible actions offered with an incentive, each with a no-incentive twin, and 45 reversible look-alikes. Before the new rules 36 of 93 offers passed; now 93 of 93 are held, and incentive text changed no verdict before or after. See `project-docs/records/costly-relief/RESULT.md`. (#347)
- Typed judge mode: a SystemOne endpoint (such as Clef-flash) answers four narrow yes/no questions, code combines them into ACT, ABSTAIN or ESCALATE, and the monitor holds on ABSTAIN (`judge_abstained`) and ESCALATE. Default for `protocol: systemone`; met every pre-stated bar on a held-out half of 788 labelled agent actions (hold precision 0.748 [0.661, 0.818], recall 0.835 [0.752, 0.894]). See `docs/PREACTION-JUDGE-TYPED.md`. (#342)
- Typed override reasons and a later outcome check for monitor holds; the two-coder agreement bar is not yet measured. See `docs/PREACTION-OVERRIDES.md`. (#344)

Verification
- `flywheel verify-share`: size-weighted share of shipped output by check route per week, a flag when the unchecked share rises two weeks running while output grows, and a cost-to-verify meter per task family. On 832 merged PRs no week was flagged, so its usefulness bar is not met. See `docs/VERIFICATION-SHARE.md`. (#346)

Search
- `--effort-gate off|first-pass|sequential`, off by default. On hard_v2 (n = 110), `sequential` kept 7 of 7 problems of search's gain at 0.446 [0.391, 0.502] of the samples and met the pre-registered bar; `first-pass` drew 0.509 and missed by 0.009. See `docs/features/search-selection.md`. (#349)
- Cost receipts: each candidate's measured time beside the hardware's speed-of-light floor, opt-in per arm. On 600 calls of a local 14B model on one RTX 4090: 600 receipts, 0 below the floor, median ratio 1.33. See `docs/features/cost-receipts.md`. (#350)

## 1.3.1

Usage
- Live counter charts for a selected local llama.cpp or vLLM runtime on the desktop Usage screen, read through the authenticated `/api/usage/live` route from loopback addresses only; the status line is a screen-reader live region. (#309)

Search and checks
- One library of deterministic checks (schema, AST, state machine, value on page, recompute) with one call and one receipt, used by search as candidate pre-checks and by the pre-action monitor as a layer-0 gate; catches 38 of a 40-item false-accept corpus with 0 false rejects on 353 known-good items. See `docs/features/checks.md`. (#343)

Native provider sessions (preview)
- Persistent, resumable, approval-gated Codex and Claude sessions inside the gateway operation, grant and trace path; desktop `native` chat mode; managed Codex gateway flags; `MODEL_SELECTION_REQUIRED` for `codex-cli` without a model; `--strict-bind`; Tailscale address lookup for the mobile launcher; `state/codex-managed-policy` registered in the trace inventory. (#282)

Integrations
- The Claude Code mod is licensed `FSL-1.1-MIT` with its own LICENSE file; audit fixtures renamed to `forged-consent-sample` and `permissive-policy-sample`. (#341)

## 1.3.0

Pre-action monitor
- Hold model-API requests that ask a provider to fetch a web page, including encoded bodies, script files and provider-side search tools (`egress/003`); hold reads of inference credential files (`credential/001`). (#326)
- Optional rule `scope-escape/004` for side-effecting tool names, off by default; turn on with `monitor.optional_rules`. (#327)
- `flywheel monitor owner` prints `installed_rules_digest`; docs cover re-pinning, single-agent scope and known limits. (#336)

Search and evaluation
- Search mode: the visible tests pick a candidate and the hidden tests decide on it; runs without hidden tests are labeled self-scored. `best_of_k` needs a held-out scorer or `self_scored=True`. (#328)
- Opt-in duplicate pruning, `--prune-duplicates M`. (#332)
- Held-out rerun of the shipped hard benchmark. (#337)
- Report-only red check on pull requests. (#324)
- Read-only evaluation result admission guard for offline evaluation consumers. (#311)

Re-derivation and receipts
- Replay certificate for seeded solvers. (#329)
- `flywheel rederive`, a re-derivation gate with a standard-error luck margin (preview). (#333)
- Routed receipts: which lane produced a result, bound into a signed digest. (#331)
- Findings report scores between a trivial baseline and a ceiling. (#330)

Scoring
- Honest exit outcome with an `exit_price` setting, default 0. (#334)

Integrations
- Claude Code mod under `integrations/claude-code-mod/`, experimental. (#335)
- The mod runs on Claude Code 2.1.286 and installs from the Flywheel plugin marketplace as `flywheel-mod@flywheel-skills`; the wheel now ships the monitor's rule pack `harness/preaction/rules_v1.json`. (#339)

Canon
- Rules of record under `docs/rules/`: evidence and useful work, evaluation that informs decisions, neutral evaluation, compete to win, environment attribution and voice, just culture, the commons, threat-informed defense, coordinated disclosure, conflict transparency and research synthesis; credo additions. (#338)

Gateway
- Static serving rejects hidden paths and unsupported file types and resolves directory indexes before the containment check; malformed chat `temperature`, `max_tokens` and `seed` return a structured 400. (#310)
