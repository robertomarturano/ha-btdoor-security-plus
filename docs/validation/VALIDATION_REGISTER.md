# Validation Register

<!-- checkpoint-2026-10-30:start -->
## Operational checkpoint — 30 October 2026

The verified and deployed candidate is commit `f6489f092280b2d358200602adb4dccdecec1742`. Its Linux/CI checks passed (347 pytest tests, Ruff/format, mypy, 95.01% coverage and governance). After the user-managed restart, Home Assistant 2026.10.4 loaded BTDoor; Cloud, certificate, TLS and SIP diagnostics passed. SSH confirmed all 119 component files and unchanged hashes for four PEM files.

These results apply to that candidate, not automatically to this existing local worktree. Final remains **BLOCKED**: physical tests, benchmarks, lifecycle/HACS/rollback, security and interactive UX are not completed. TLS server identity verification remains disabled; the two pre-existing HA warnings remain. No physical command was executed.

The authoritative scope, provenance, current workspace and next steps are in the [October validation status](OCTOBER_2026_VALIDATION_STATUS.md). Older results and resume instructions below are retained as historical context and are superseded where they conflict with this checkpoint.
<!-- checkpoint-2026-10-30:end -->

**Update, 23 December 2026:** version `1.1.0-rc.16` replaced that candidate on the installed system ([evidence](INSTALLATION_1.1.0-rc.16_2026-12-23.md)). The checkpoint above is history.

| Validation domain | Current evidence | Status | Required next update |
|---|---|---|---|
| Repository integrity | `VALIDATION_REPORT_1.1.0-rc.15.md` | Current static evidence | Any repository structure or tooling change |
| Tests and QA | `VALIDATION_REPORT_1.1.0-rc.15.md` | Current for packaged RC | Any implementation change |
| Documentation and links | `VALIDATION_REPORT_1.1.0-rc.15.md` | Current | Any documentation change |
| Roadmap and ADR integrity | `VALIDATION_REPORT_1.1.0-rc.15.md` | Current | Any roadmap/ADR change |
| Architecture, ecosystem, AI and API | `VALIDATION_REPORT_1.1.0-rc.15.md` | Current static evidence | Any contract change |
| Translation | `VALIDATION_REPORT_1.1.0-rc.15.md` and `../i18n/TRANSLATION_REVIEW.md` | Current static evidence | Any string or locale change |
| Compatibility | `VALIDATION_REPORT_1.1.0-rc.15.md` and compatibility matrices | Partial; runtime proof still release-specific | Final runtime matrix execution |
| Benchmark | `../benchmarks/reports/1.1.0-rc.15.md` | Baseline record | Any performance-relevant change |
| Security | Security review documents | Maintained policy; release evidence required | Any security-relevant change |
| Handoff continuity | `VALIDATION_REPORT_1.1.0-rc.15.md` | Current | Every package build |
| GitHub/HACS publication | `../repository/validations/1.1.0-final.md` | Pending Final Release | Before Final publication |

| Project Health Dashboard | `../project/PROJECT_HEALTH_DASHBOARD.md` | Current for this package | After any gate or evidence change |

## Maintenance record

- **2026-07-22:** gate-based workflow and generated Project Health Dashboard introduced; dashboard added to validation maintenance.
- **2026-07-22:** fragmented RC.15 integrity and QA reports consolidated into one canonical validation report; historical archive removed; Validation Maintenance and Update gate introduced.

## Phase 6A Governance Automation

| Validation | Tool | Evidence | Status |
|---|---|---|---|
| Governance structure | `tools/governance/check_governance.py` | `docs/project/GOVERNANCE_AUTOMATION.md` | Implemented |
| Handoff continuity | `tools/handoff/check_handoff.py` | `handoff/` | Implemented |
| Release readiness structure | `tools/release/check_release_readiness.py` | release and validation documents | Implemented |
| Health and compliance | `tools/health/calculate_health.py` | `project_health_calculated.json` | Implemented |
| Consolidated execution | `tools/governance/run_governance.py` | `governance-automation-report.json` | Implemented |

## Phase 6B — Repository Rationalization

| Check | Evidence | Status |
|---|---|---|
| Canonical registry completeness | `docs/project/canonical_documents.json` | PASS |
| Markdown reference integrity | `docs/project/repository_metrics.json` | PASS |
| Exact active-document duplicate detection | `docs/project/repository_metrics.json` | PASS |
| Dependency map generation | `docs/project/repository_dependency_map.json` | PASS |
| Governance integration | `docs/validation/governance-automation-report.json` | PASS |

## Phase 6C — Quality and Release Intelligence

| Check | Evidence | Status |
|---|---|---|
| Evidence registry integrity | `../quality/quality_release_intelligence.json` | Implemented |
| Risk-to-evidence consistency | `../quality/risk_register.json` | Implemented |
| Technical debt separation | `../quality/technical_debt_register.json` | Implemented |
| Decision traceability | `../quality/DECISION_TRACEABILITY.md` | Implemented |
| Release decision explanation | `../quality/RELEASE_DECISION_REPORT.md` | Implemented; Final currently expected to remain BLOCKED |

## Phase 6D — Runtime and Release Certification

| Certification | Evidence | Status |
|---|---|---|
| Repository-local runtime | `../certification/runtime_certification.json` | VALIDATED |
| Repository metadata compatibility | `../certification/compatibility_certification.json` | VALIDATED |
| Repository security scan | `../certification/security_certification.json` | VALIDATED; target review pending |
| Structural UX/accessibility | `../certification/ux_accessibility_certification.json` | VALIDATED; interactive review pending |
| Home Assistant 2026.x runtime | `../certification/reports/RUNTIME_CERTIFICATION_REPORT.md` | PENDING target execution |
| HACS install/update/rollback | `../certification/reports/COMPATIBILITY_CERTIFICATION_REPORT.md` | PENDING target execution |
| Final release certification | `../certification/release_certification.json` | BLOCKED by five target evidence items |

## Target Validation Pack

- Framework: PASS
- Imported target runs: none
- Final target evidence: PENDING
- Validator: `python tools/target_validation/target_validation.py validate --run-id <id>`

### Phase 6E validation result

- Pytest: 200 passed
- Governance orchestrator: 12/12 PASS
- Repository hygiene: PASS
- Release certification: BLOCKED pending imported target evidence

| Phase 7B Home Assistant certification harness | PASS | Repository harness validated; live Home Assistant 2026.x execution remains pending |


## Ruff residual remediation — 2026-10-27

Latest local evidence: [Ruff residual remediation](RUFF_RESIDUAL_REMEDIATION_2026-10-27.md). Ruff: 77 to 0; format check passes. Windows/Python 3.12 pytest: 337 passed, 3 existing failures reproduced on the original ZIP. mypy executed and failed (160 diagnostics, including missing Home Assistant imports). Fresh coverage, Linux CI, remote checks and live HA/SIP/Cloud remain unverified. Final remains BLOCKED. Historical full-pass and coverage claims do not validate this edited package.


## Linux validation completion — 2026-10-27

Latest local evidence: [Linux validation completion](LINUX_VALIDATION_2026-10-27.md). The earlier Windows failures are superseded locally; remote commit checks and live target evidence remain separate.

## Local reconciliation — 2026-12-23

Current local evidence: [local reconciliation](LOCAL_RECONCILIATION_2026-12-23.md). Final remains BLOCKED.

## Current-release validation — 2026-12-23

Current local evidence: [current-release validation](CURRENT_RELEASE_VALIDATION_2026-12-23.md) on Home Assistant 2026.12.3 with the latest stable tools. Final remains BLOCKED.

## Gate command and translations — 2026-12-23

Evidence: [gate command and translations](GATE_COMMAND_AND_TRANSLATIONS_2026-12-23.md). Final remains BLOCKED.

## Release channels — 2026-12-23

Evidence: [release channels](RELEASE_CHANNELS_2026-12-23.md), 415 tests, coverage 95.09%. The functional evidence of the gate and translation change still applies. Final remains BLOCKED.

## Device model migration — 2026-12-23

Evidence: [device model migration](DEVICE_MODEL_MIGRATION_2026-12-23.md), 416 tests, coverage 95.15%. Final remains BLOCKED.

## Installation of 1.1.0-rc.16 — 2026-12-23

Evidence: [installation](INSTALLATION_1.1.0-rc.16_2026-12-23.md) on Home Assistant 2026.12.3. The owner opened the gate on site. Other physical tests are still pending. Final remains BLOCKED.

## YAML configuration schema — 2026-12-23

417 tests on the complete tree. Hassfest not executed on this change: it runs on GitHub at the next publication. Final remains BLOCKED.

## SIP server verification — 2026-12-24

Evidence: [report](SIP_SERVER_VERIFICATION_2026-12-24.md). 427 tests on the complete tree; TLS handshake with the BTicino server verified. SIP registration with verification on, installation, HACS and Hassfest not executed. Final remains BLOCKED.

## Quality gate alignment — 2026-12-24

Evidence: [report](QUALITY_GATE_ALIGNMENT_2026-12-24.md). 522 tests, coverage 99.07%, every module above 95%, `config_flow.py` at 100%. Installation, HACS and Hassfest not executed. Final remains BLOCKED.
