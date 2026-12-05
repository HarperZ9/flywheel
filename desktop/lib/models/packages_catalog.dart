// packages_catalog.dart - Single-source catalog of all 34 Flywheel packages.
// Eliminates the 18 previously siloed packages so every module in `packages/`
// is inspectable and filterable directly inside the Flywheel Desktop GUI.

class FlywheelPackageEntry {
  final String id;
  final String category;
  final String role;
  final String surface;

  const FlywheelPackageEntry({
    required this.id,
    required this.category,
    required this.role,
    required this.surface,
  });
}

const List<FlywheelPackageEntry> kFlywheelPackagesCatalog = [
  // Core Lanes (16)
  FlywheelPackageEntry(id: 'accountable-surface', category: 'Verification', role: 'Accountable tool and receipt boundary', surface: 'Tools & Audit'),
  FlywheelPackageEntry(id: 'articulate', category: 'Writing', role: 'Register-adaptive prose checker and voice workbench', surface: 'Lint'),
  FlywheelPackageEntry(id: 'bulletin', category: 'Media', role: 'Bulletin media capture and synthesis', surface: 'Feeds'),
  FlywheelPackageEntry(id: 'canon', category: 'Governance', role: 'Canonical rule and citation anchor', surface: 'Registry'),
  FlywheelPackageEntry(id: 'chorus', category: 'Routing', role: 'Multi-model panel comparison and consensus', surface: 'Compare'),
  FlywheelPackageEntry(id: 'crucible', category: 'Verification', role: 'Adversarial test harness and planted controls', surface: 'Eval'),
  FlywheelPackageEntry(id: 'discover', category: 'Search', role: 'Cross-corpus signal and capability discovery', surface: 'Registry'),
  FlywheelPackageEntry(id: 'emet', category: 'Verification', role: 'Truth-bound claim auditing and fact receipts', surface: 'Audit'),
  FlywheelPackageEntry(id: 'forum', category: 'Routing', role: 'Structured deliberation and gate routing', surface: 'Forum'),
  FlywheelPackageEntry(id: 'gather', category: 'Ingestion', role: 'Deterministic web, paper, and video deconstruction', surface: 'Browser'),
  FlywheelPackageEntry(id: 'index', category: 'Memory', role: 'Graph, focus, and router indexing', surface: 'Graph'),
  FlywheelPackageEntry(id: 'learn', category: 'Tutoring', role: 'Mastery tracking and proof lessons', surface: 'Academy'),
  FlywheelPackageEntry(id: 'mneme', category: 'Memory', role: 'Long-term cross-session recall store', surface: 'Memory'),
  FlywheelPackageEntry(id: 'plexus', category: 'Routing', role: 'Pipeline wiring and dependency planner', surface: 'Plan'),
  FlywheelPackageEntry(id: 'relay', category: 'Models', role: 'Local model orchestration and run sessions', surface: 'Endpoints'),
  FlywheelPackageEntry(id: 'service-desk-incident-env', category: 'Evaluation', role: 'Incident-response simulation benchmark', surface: 'Eval'),

  // Previously Siloed Packages Now Wired (18)
  FlywheelPackageEntry(id: 'accountable-engine', category: 'Verification', role: 'Core accountability execution engine', surface: 'Registry'),
  FlywheelPackageEntry(id: 'agent-hook-pack', category: 'Harness', role: 'Pre/post tool policy hook bundle', surface: 'Registry'),
  FlywheelPackageEntry(id: 'agent-routing-kit', category: 'Routing', role: 'Deterministic capability router', surface: 'Registry'),
  FlywheelPackageEntry(id: 'behavior-transform.io', category: 'Evaluation', role: 'Behavioral transformation and drift probes', surface: 'Registry'),
  FlywheelPackageEntry(id: 'bld-verifiers', category: 'BuildLang', role: 'Pure BuildLang certified verification kernels', surface: 'Registry'),
  FlywheelPackageEntry(id: 'coherence-membrane', category: 'Governance', role: 'Cross-surface coherence boundary filter', surface: 'Registry'),
  FlywheelPackageEntry(id: 'context-curator-lite', category: 'Memory', role: 'Lightweight context pruning and packing', surface: 'Registry'),
  FlywheelPackageEntry(id: 'flywheel-bld-oracle', category: 'BuildLang', role: 'BuildLang native oracle and receipt verifier', surface: 'Registry'),
  FlywheelPackageEntry(id: 'model-provenance-validator', category: 'Provenance', role: 'Model weight and manifest provenance check', surface: 'Registry'),
  FlywheelPackageEntry(id: 'phantom', category: 'Security', role: 'Containment and isolation probe suite', surface: 'Registry'),
  FlywheelPackageEntry(id: 'proof-surface', category: 'Provenance', role: 'Machine-checkable proof surface emitter', surface: 'Registry'),
  FlywheelPackageEntry(id: 'proof-surface-report', category: 'Provenance', role: 'Proof surface HTML/JSON report builder', surface: 'Registry'),
  FlywheelPackageEntry(id: 'public-surface-sweeper', category: 'Security', role: 'Public release privacy and path sweeper', surface: 'Registry'),
  FlywheelPackageEntry(id: 'repo-proof-index', category: 'Provenance', role: 'Repository-wide proof and receipt index', surface: 'Registry'),
  FlywheelPackageEntry(id: 'seal-watch', category: 'Provenance', role: 'Continuous SHA-256 seal drift monitor', surface: 'Registry'),
  FlywheelPackageEntry(id: 'secret-redact-io', category: 'Security', role: 'Deterministic secret and PII redaction IO', surface: 'Registry'),
  FlywheelPackageEntry(id: 'terminal-state-fixtures', category: 'Evaluation', role: '324 terminal-state verification fixtures', surface: 'Registry'),
  FlywheelPackageEntry(id: 'workflow-harness-lite', category: 'Harness', role: 'Minimal zero-dependency workflow runner', surface: 'Registry'),
];
