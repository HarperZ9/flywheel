# Flywheel 2.5.0

Released 2026-12-18.

Flywheel 2.5.0 wires all 34 Flywheel packages into the Desktop Registry and pure BuildLang WebAssembly Unified Cockpit (`site/cockpit.bld`, `site/cockpit.wasm`), adds the zero-Python native BuildLang CLI (`packages/flywheel-bld-oracle/flywheel_cli.bld`) and portable cross-platform C11 desktop host (`site/flywheel_desktop_app.bld`, `site/bl_desktop_app_host.c`), synchronizes `Formula/flywheel.rb` and `bucket/flywheel.json` onto PyPI `flywheel-verify` 2.3.0, and aligns `flywheel-verify` and Flywheel Desktop on 2.5.0 (`2.5.0+46`) while preserving 100% offline verification compatibility with sealed 1.x and 2.x records.

## Highlights in 2.5.0

- **34-Package Unified Cockpit & 5-View Workbench (Pure BuildLang WASM & Native Desktop):** Connects all 34/34 Flywheel verification, routing, and provenance packages across the Desktop Registry (`desktop/lib/models/packages_catalog.dart`), unified module gate (`packages/bld-verifiers/flywheel_unified_module_gate_w113.bld`), WebAssembly cockpit (`site/cockpit.bld`), and zero-Node/zero-Python native desktop host (`site/flywheel_desktop_app.bld` + `site/bl_desktop_app_host.c`).
- **Native BuildLang CLI (`packages/flywheel-bld-oracle/flywheel_cli.bld`):** Adds a standalone BuildLang CLI entry point alongside the Python `flywheel-verify` CLI.
- **Package Manager & Monorepo Version Alignment:** Updates `Formula/flywheel.rb` and `bucket/flywheel.json` to PyPI `flywheel-verify` 2.3.0, and aligns `pyproject.toml`, `desktop/pubspec.yaml` (`2.5.0+46`), `desktop/lib/version.dart`, `CITATION.cff`, `codemeta.json`, `llms.txt`, `README.md`, `QUICKSTART.md`, and `CHANGELOG.md` on 2.5.0.

## Integrity and Licensing

- Shipped rule-pack SHA-256 digest: `a76b7e8995c91861e92ce2198cd62d722deede9fb8307463c68b8aa5d5cdf8c4`.
- Licensing terms for the engine, desktop app, and bundled harnesses live in `docs/LICENSING.md`.
