# Flywheel features

Each Flywheel feature is a lane. A lane works on its own, and it connects to the
other lanes through JSON files with a published format. This page lists the
lanes; each linked doc covers what the feature does, how to use it step by step,
its reference, and how to combine it with other lanes.

## The feature docs

Verification and evidence
- [crucible](crucible.md): falsifiable verification and re-check to a closed MATCH /
  DRIFT / UNVERIFIABLE verdict.
- [raw](raw.md): a reference renderer that checks fast AO against ray-traced truth and
  writes a certificate you can recheck from the files alone, by replay, or against
  another renderer.
- [gather](gather.md): research intake with provenance receipts; the verified-data intake.
- [criticality](criticality.md): distance to criticality (d2) for one time series, in bits
  per step, with the paper's benchmarks reproduced and a past-only detrend for early-warning reads.
- [shapley-placebo](shapley-placebo.md): a placebo test for exact Shapley attribution
  over sources; how often an empty, irrelevant or shuffled source gets credit, with
  Wilson intervals.
- [swarm-fanin](swarm-fanin.md): an offline recheck of a swarm's sealed fan-in
  receipt, with its measured cost at 8, 64 and 512 children.
- [rekor-anchor](rekor-anchor.md): anchors a signed head in Sigstore's Rekor log and in
  Bitcoin through OpenTimestamps, two timelines the author does not run, with an
  offline verifier.
- [pysyft-result-receipt](pysyft-result-receipt.md): a signed receipt that binds a
  published score to the exact PySyft job a data owner approved, checkable with no
  access to the model or the data.
- [eval-runtime-and-access](eval-runtime-and-access.md): eval receipts that name the
  serving runtime and what the evaluator could see, with a rerun witness and a
  claim-scope refusal.
- [proof-surface](proof-surface.md): stdlib contract validators and domain proof-packet
  wedges; one re-derivable proof packet per action (composed via accountable-surface).
- [data-forge](data-forge.md): six-stage fail-closed dataset synthesis, domain
  validation (HIPAA Safe Harbor, SI physics), and RFC 6962 Merkle sealing.
- [tpm-failsafe](tpm-failsafe.md): Stage L / Stage F governance attestation,
  monotonic policy clock, and 29 red-team replay/rollback/fork controls.
- [remedy-and-weight-audit](remedy-and-weight-audit.md): Check-Contest-Obtain-Remedy
  receipt chains (`harness.remedy`) and local weight/binary integrity and egress
  auditing (`harness.weight_audit`).
- [epigenetics-economy](epigenetics-economy.md): zero-inference LoRA weight-spectrum
  forensics, oracle-gated SHA-256 checked-claim economy, and 48-byte latent handoff.
- [pqc-security-oracle](pqc-security-oracle.md): defensive NIST FIPS 203/204/205
  concrete-security Core-SVP floor checks and galactic crossover oracle (open math only,
  zero live targets).

Knowledge, memory, continuity
- [durable-log-rag](durable-log-rag.md): append-only 256-token RAW-RAG hash-chained
  durable log, auto-ontology graph, and cross-harness compaction-survival oracle
  (100% Recall@1 vs 62.5% lossy baseline).
- [index](index.md): workspace map, symbol graph, and verified wiki.
- [canon](canon.md): provider-neutral memory bank and personality container.

Discourse and writing
- [chorus](chorus.md): re-derivable discourse digest (themes, dissent, receipt).
- [articulate](articulate.md): writing-quality and AI-tell detector and editor with
  content-free audit receipts.

Orchestration and action
- [forum](forum.md): witnessed causal ledger and model-agnostic routing.
- [footprint](footprint.md): installed size, time to the `flywheel code` prompt and
  memory at that point, measured on a release build.
- [accountable-surface](accountable-surface.md): witnessed perception, an operator-grant
  gate, self-verifying effectors, and a tamper-evident journal.
- [coherence-membrane](coherence-membrane.md): externalized perception organs into
  receipt-shaped observations (composed via accountable-surface).

More lane docs (telos, mneme, relay, plexus, learn, calibrate-pro, bulletin, writing, and
the bundled local-model engine lane) are being added; each lane is declared and health-
probed in the lane roster (harness/lanes_registry.py).

## How they compose: a worked example

The claim-verification pipeline (harness/compose_claim.py) chains three lanes through
their seams:

1. gather turns sources into a witnessed digest. Every item carries a provenance receipt,
   and the digest is sealed.
2. chorus reads the same corpus into a deterministic digest: themes, the sharpest dissent,
   and a receipt that re-derives from the raw text.
3. crucible adjudicates a falsifiable claim against the gather digest with an arithmetic
   MATCH / DRIFT / UNVERIFIABLE verdict, recomputed from the record, no model in the
   verdict.
4. A bundle binds the three stage fingerprints into one receipt a third party re-runs.

The bundle attests that these stages ran over this evidence and reproduce these
fingerprints. It does not prove the claim is true of the world. That boundary is the whole
point, and it holds for every composition. A receipt proves a check reproduces. It does
not prove the answer is correct.

## The general seam

A lane consumes a peer's receipted output and emits its own receipted output. gather emits
a digest that chorus, index, and crucible consume. crucible's GatherDigestMeasure consumes
a gather digest and turns it into a measurement. forum records the whole run to a witnessed
ledger. accountable-surface gates and journals any action a composition takes. Because the
seams are data contracts, not internal calls, you can swap a lane or add one without
touching the rest.

## See also

- [FLYWHEEL-1.0.0-OVERVIEW.md](../FLYWHEEL-1.0.0-OVERVIEW.md): the engine overview, the
  full feature set, and an install-to-first-verdict walkthrough.
