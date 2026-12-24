# BTDoor Platform Project Manifest

<!-- checkpoint-2026-10-30:start -->
## Operational checkpoint — 30 October 2026

The verified and deployed candidate is commit `f6489f092280b2d358200602adb4dccdecec1742`. Its Linux/CI checks passed (347 pytest tests, Ruff/format, mypy, 95.01% coverage and governance). After the user-managed restart, Home Assistant 2026.10.4 loaded BTDoor; Cloud, certificate, TLS and SIP diagnostics passed. SSH confirmed all 119 component files and unchanged hashes for four PEM files.

These results apply to that candidate, not automatically to this existing local worktree. Final remains **BLOCKED**: physical tests, benchmarks, lifecycle/HACS/rollback, security and interactive UX are not completed. TLS server identity verification remains disabled; the two pre-existing HA warnings remain. No physical command was executed.

The authoritative scope, provenance, current workspace and next steps are in the [October validation status](docs/validation/OCTOBER_2026_VALIDATION_STATUS.md). Older results and resume instructions below are retained as historical context and are superseded where they conflict with this checkpoint.
<!-- checkpoint-2026-10-30:end -->

**Update, 23 December 2026:** version `1.1.0-rc.16` replaced that candidate on the installed system ([evidence](docs/validation/INSTALLATION_1.1.0-rc.16_2026-12-23.md)). The checkpoint above is history.

| Field | Value |
|---|---|
| Repository | `ha-btdoor-security-plus` |
| Umbrella platform | BTDoor Platform |
| Active product | BTDoor Security+ |
| Current release | `1.1.0-rc.17` |
| Current package | `1.1.0-rc.15-phase7c-github-publication-ready` |
| Phase | Phase 7C — Release Candidate Approval (cold audit complete; blocked) |
| Home Assistant target | 2026.1.0 up to the current stable release; primary validation 2026.12.x |
| Documentation model | DRP 2.0 |
| Continuity package | PCP 2.0 |
| Source of truth | Repository |

## Canonical entry points

The `handoff`, `tests` and `tools` paths named in this document belong to the maintainer's complete tree and are not in the public repository ([ADR-0093](docs/adr/ADR-0093-release-channels.md)).

1. `handoff/00_PROJECT_EXECUTION_CONTRACT.md`
2. `handoff/01_PROJECT_MEMORY.md`
3. `handoff/HANDOFF_INDEX.md`
4. [`docs/index.md`](docs/index.md)
5. [`docs/FOUNDATION.md`](docs/FOUNDATION.md)
6. [`docs/roadmap/ROADMAP.md`](docs/roadmap/ROADMAP.md)
7. [`docs/release/RELEASE_CHECKLIST.md`](docs/release/RELEASE_CHECKLIST.md)
8. [`docs/validation/VALIDATION_REGISTER.md`](docs/validation/VALIDATION_REGISTER.md)

## Document lifecycle

- **Active:** normative and current.
- **Generated:** produced by validation or release tooling.
- **Deprecated:** retained temporarily as a compatibility pointer.

No critical project decision may exist only in a conversation.


## RC15 additions
- [Project Governance](docs/project/PROJECT_CONSTITUTION.md)
- Repository Integrity Suite
- Roadmap Integrity Check


## RC.15 Phase 2 architecture foundation

Canonical entry point: `docs/architecture/README.md`. The Repository Integrity Suite now includes blocking `architecture` and `mermaid` gates. Entry runtime ownership is formalized by ADR-0047.

## RC.15 Phase 3 ecosystem foundation

Canonical entry point: `docs/ecosystem/README.md`. The support matrix is normative and the Repository Integrity Suite includes the blocking `ecosystem` gate.


## RC.15 Phase 4 AI platform foundation

Canonical entry point: `docs/ai/README.md`. Provider independence, policy-first dispatch and local-first privacy are formalized by ADR-0050 through ADR-0053. RIS includes blocking `ai_documentation` and `provider_capability` gates.

## RC.15 Phase 5 API foundation

Canonical entry point: `docs/api/README.md`. Public entity, action, event, error, versioning, security and voice-assistant contracts are now normative. RIS includes strengthened `api` and new `voice_assistant_api` gates. ADR-0054 through ADR-0056 govern public surfaces, physical target isolation and assistant exposure.


## RC.15 Foundation consolidation

Canonical Foundation hub: `docs/FOUNDATION.md`. It links the architecture, governance, ecosystem, API and AI domains to the single official roadmap without creating a parallel plan.

## Project Health Dashboard

Canonical view: `docs/project/PROJECT_HEALTH_DASHBOARD.md`. Structured source: `docs/project/project_health.json`. Renderer: `tools/update_project_health.py`.

## Target Validation Pack

Canonical policy: `docs/target-validation/TARGET_VALIDATION_POLICY.md`. The pack collects, validates and immutably imports Home Assistant 2026.x runtime, compatibility, HACS, security and UX/accessibility evidence without storing credentials.

## Phase 7B status

Home Assistant certification enablement is implemented. Live-target execution remains pending and release approval is not granted.

## Pre-Phase 7C documentation consolidation

The integration version is `1.1.0-rc.17`. The canonical governance package keeps its phase name, `1.1.0-rc.15-phase7c-github-publication-ready`. Runtime lifecycle cleanup and SIP shutdown hardening are included; no feature was added. On 24 December 2026 the complete tree passes 522 tests with coverage 99.07% (every module above 95%), Ruff, mypy and governance. Active handoffs, generated health artifacts, repository inventory, localization support levels and documentation consistency validators are synchronized during Phase 7C — Release Candidate Approval.

## Release Candidate Dossier

The authoritative Phase 7C dossier is `docs/release/RELEASE_CANDIDATE_DOSSIER.md`; decision remains BLOCKED.
