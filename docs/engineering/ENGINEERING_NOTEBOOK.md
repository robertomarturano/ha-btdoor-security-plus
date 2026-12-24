# Engineering Notebook

<!-- checkpoint-2026-10-30:start -->
## Operational checkpoint — 30 October 2026

Documentation alignment on 30 October records relocation, candidate-specific validation and completed post-restart diagnostics. Existing source/test changes, approved roadmap identifiers and public APIs were preserved. Six release-compatibility summaries were updated; no UI strings changed and no human translation review is claimed. See [scope and results](../validation/OCTOBER_2026_VALIDATION_STATUS.md).
<!-- checkpoint-2026-10-30:end -->

## 2026-07-21 — 1.1.0-rc.9 documentation reconstruction

### Goal
Create one coherent product history as 1.0 Foundation → 1.1 Core Stable, preserve forensic traceability and identify lost requirements or incomplete implementation.

### Inputs
- 1.1.0-rc.8 source archive;
- active and archived release notes;
- changelog and ADRs;
- tests, entity platforms, services, managers and project manifests;
- RC.8 validation report and continuity handoff.

### Decisions
- Historical 3.x–6.x labels are provenance only.
- Active product documentation begins at reconstructed 1.0 Foundation.
- Exact old archives and ADR acceptance labels are not rewritten.
- Home Assistant compatibility target is 2026.x with evidence levels and exact tested patch versions.
- English is normative for deep engineering documents; user-facing documents remain localized.

### Findings
- Changelog contained duplicate releases, multiple roots and unordered additions.
- Active locale documents contained Alpha.3/6.1 placeholders.
- Compatibility and quality policies referred to obsolete release labels.
- Architecture documentation omitted lifecycle, multi-entry isolation, gate safety and Support Bundle boundaries.
- No active engineering notebook existed.
- ADR-0024 is absent.
- Several retained capabilities were implemented and tested but insufficiently documented: call journal, media diagnostics, sentence management, dashboard resolver, service ownership and registry topology validation.

### Runtime impact
None intended. Version changed only to identify the documentation-governance candidate.

### Follow-up validation
Run source checks, documentation QA, focused regression tests, HACS/hassfest and real Home Assistant lifecycle tests before Stable.

## 2026-07-21 — Complete archive archaeology

### Scope
Audited all 47 files under the removed internal archive, including planning, release and validation evidence.

### Key result
Historical numbering was confirmed to describe one continuous integration. Useful requirements were merged into the 1.0/1.1 model without rewriting the archived evidence.

### Recovered defect
The certificate-expiry blueprint and entity resolver still refer to a certificate days-remaining sensor that is not implemented. This must be implemented or the incomplete feature removed before Stable.

### Other retained obligations
Multi-entry lifecycle symmetry, no-action-on-lifecycle, registry identity preservation, private exports, managed sentence ownership, TLS verification truthfulness and bounded media diagnostics remain explicit release gates.

## Governance and Continuation Package — 2026-07-22

- Consolidated the authoritative workflow, Definition of Ready and Definition of Done.
- Added permanent policies for documented quality reviews, security, benchmarks, translations, automation assets and release publication.
- Rebuilt the Continuation Package contract so a new session can resume from repository evidence rather than personal memory.
- The official roadmap content was not modified.

## 2026-07-22 — Documentation consolidation and orphan audit

Reviewed the complete continuation package for duplicate normative documents and orphaned structures. Governance, repository, benchmark, release-policy and validation material was consolidated into canonical locations. Superseded source documents were archived rather than deleted. Deprecated roadmap and handoff entry points were retained only as compatibility pointers. The official roadmap content was not modified.
## 2026-07-22 — Active package cleanup and validation consolidation

Removed the internal archive, deprecated pointers and archive-only audits. Consolidated RC.15 validation evidence under `docs/validation/`, introduced the Validation Maintenance and Update gate, updated canonical tests and added repository orphan/inventory checks.

## 2026-07-22 — Phase 6A Governance Automation

Implemented the first executable governance layer over the existing canonical documents and registers. The framework validates governance structure, handoff continuity, release-readiness structure, repository integrity, repository hygiene and health evidence. It generates separate governed-assessment, automated-health and compliance indicators so that missing or blocked execution cannot be hidden by a manually assigned score.

## 2026-07-22 — Phase 6B Repository Rationalization

- Introduced the canonical-document registry as the governed source-of-truth map.
- Added dependency graph generation, Markdown-link validation, exact duplicate detection and repository metrics.
- Classified unreferenced files conservatively to avoid deleting Home Assistant convention-loaded assets.
- Integrated the rationalization check into governance automation and CI.
- Accepted ADR-0058.

## 2026-07-22 — Phase 6C Quality and Release Intelligence

Implemented structured evidence, risk, technical debt and decision traceability registries. Added automated consistency validation and a release decision engine. The engine intentionally distinguishes tooling success from release approval: the framework can pass while the Final decision remains BLOCKED because required evidence is still missing.

## 2026-07-22 — Phase 6D Runtime and Release Certification

Implemented environment-labelled certification. Repository-local checks are executable; Home Assistant 2026.x, HACS lifecycle and interactive UX evidence remain intentionally pending until run on target infrastructure.

## 2026-07-22 — Phase 6E Target Validation Pack

Implemented portable target evidence collection and immutable import. The framework intentionally leaves Final BLOCKED until a complete Home Assistant 2026.x run is supplied.

## 2026-07-23 — Phase 7C RC Approval assessment

- Read the canonical workflow from `docs/project/WORKFLOW.md` and confirmed Phase 7C as the next approved roadmap activity.
- Executed Quality Scale, Project Impact, Governance, repository validation, health regeneration, Release Readiness and Release Decision checks.
- Confirmed repository-local checks pass and Quality Scale remains Gold.
- Recorded the Release Decision Engine result as BLOCKED by target-runtime, benchmark, UX/accessibility, publication and external Quality Scale evidence.
- Did not start Phase 7D and introduced no runtime change.

## 2026-07-27 — GitHub Sandbox Validation Gate and Ruff remediation path

GitHub Ruff validation exposed a large set of formatting, import and modernisation findings that were not reproduced locally because the execution environment could not retrieve the official Ruff binary. The project adopted ADR-0091: GitHub-hosted validation is now mandatory evidence for every RC and Final release, while local validation remains a prerequisite where available.

Two workflows were introduced. The read-only workflow validates the exact commit and blocks release. The manual remediation workflow installs the latest stable Ruff, applies supported fixes and formatting, runs the complete validation suite, and commits only after success. No lint rule or Quality Scale requirement was relaxed; the GOLD threshold remains mandatory. RC15 remains blocked until the remediation workflow and subsequent read-only workflow both pass on GitHub.

## 2026-07-27 - GitHub validation failure triage

Reviewed the GitHub validation log and identified 882 Ruff findings across 121 files plus an invalid Python/Home Assistant compatibility matrix. Updated the sandbox/remediation workflows and compatibility runtime mapping. Mechanical Ruff remediation is now persisted before semantic residual failures are reported, preventing the previous all-or-nothing workflow from discarding valid safe fixes. Release remains blocked pending a fully green read-only validation run with GOLD retained.

## 2026-07-27 — GitHub Actions effective-validation remediation

### Trigger

GitHub accepted the workflow files after the `runner.temp` correction, but acceptance was incorrectly treated as if repository validation had occurred.

### Findings

- Workflow syntax and workflow execution evidence had been conflated.
- The canonical sandbox runner did not install or execute mypy.
- `pytest-asyncio` was not explicitly installed even though the suite loads its plugin explicitly.
- The main Validate Python job duplicated only part of the canonical sequence.
- No dependency-free contract prevented removal of mandatory workflow jobs or reintroduction of direct shell execution.

### Remediation

- Added `tools/validation/check_github_workflows.py` and regression coverage.
- Expanded the canonical runner to execute Ruff format/lint, mypy, compile, JSON validation, pytest and all repository gates.
- Preserved exit codes through `set -euo pipefail` and a logged-command wrapper.
- Changed `validate.yml` to call the canonical runner and upload evidence even on failure.
- Added a canonical GitHub Actions validation contract and synchronized quality, release, governance and handoff documentation.

### Evidence status

- Workflow contract: locally executed, PASS.
- Bash syntax and Python compilation for the new tooling: locally executed, PASS.
- Individual repository integrity checks: locally executed, PASS.
- Ruff and mypy: NOT VERIFIED locally because the package index returned HTTP 503.
- Full pytest suite: NOT VERIFIED locally; execution progressed through the suite but exceeded the available local command window.
- HACS, Hassfest and GitHub-hosted matrix: NOT VERIFIED until the updated commit is pushed and the remote workflows complete.

The release remains BLOCKED until all mandatory remote jobs are green.


## Linux validation completion — 2026-10-27

Resolved validation portability and dependency gaps. Canonical Linux execution passed all gates, 347 tests, mypy and fresh coverage above 95%, while hashes proved no source mutation. Protocol audit compared 59 SIP methods and byte-identical Cloud source against the previous delivered package. Final remains BLOCKED pending target evidence.

## Local reconciliation — 2026-12-23

### Goal
Bring the local tree back to the source installed on 30 October without losing local work.

### Findings
- The local history was a disconnected root commit whose tree equals `origin/main`. This gave a real base for a three-way comparison with candidate `f6489f0`.
- An AST comparison of every source difference found no independent local feature: the local edits were an earlier stage of the same Ruff remediation.
- Two test failures after the first merge came only from the stale generated inventory.

### Decisions
Source, tests, tools and workflows come from the candidate; October documentation was merged; generated documents were regenerated. Installation details were removed because the repository is public. Evidence: [local reconciliation](../validation/LOCAL_RECONCILIATION_2026-12-23.md).

## Current-release compatibility — 2026-12-23

### Trigger
The matrix ended at Home Assistant 2026.7 and the tools were pinned, although Home Assistant 2026.12 was released and ADR-0091 required the latest Ruff.

### Findings
- Current Home Assistant types its schemas with `probatio` and serves `import voluptuous` from it at runtime, so existing imports still work and only type checking fails.
- `device_registry.devices` changed from mapping to collection. The simulated registry in the tests could not show it; registering the devices in an isolated real registry did, together with further `DeviceInfo` and `via_device` deprecations.
- Eleven of the 17 interface locales contain almost only English text.

### Decisions
ADR-0092 sets the compatibility window and the latest-stable tool policy. The remaining deprecations have a 2027 deadline and are tracked as known issues, not hidden. Evidence: [current-release validation](../validation/CURRENT_RELEASE_VALIDATION_2026-12-23.md).

## Gate command and translations — 2026-12-23

### Trigger
Code review found that a connection lost between command and confirmation led to a second command.

### Findings
A test with an isolated transport showed two requests for one press. The rule already existed in ADR-0027 and in the architecture documents, but no test protected it. Existing tests covered only the 404 and authentication repetitions.

### Decisions
Retry only before sending; report an unconfirmed send as failed with an explicit warning. Losing an automatic recovery is preferred to moving a gate twice. All 17 locales were translated and a test now rejects copied English text. Evidence: [report](../validation/GATE_COMMAND_AND_TRANSLATIONS_2026-12-23.md).

The GitHub account was renamed to `robertomarturano`: active links were updated, so they no longer depend on GitHub redirects. Dated evidence was left unchanged.

## Release channels — 2026-12-23

The owner asked for two branches, `beta` and `main`, with `main` reserved for stable releases. Reading the release workflow first showed that it would have published the release candidate as the latest stable version; it now derives the channel from the tag. Decision: [ADR-0093](../adr/ADR-0093-release-channels.md).

The first tag still contained the excluded folders. It was recreated once, before any download, on a clean `beta` history. Published tags stay unchanged from now on.

## Device model migration — 2026-12-23

### Goal
Remove the device-registry calls with a 2027 deadline and the setup import that blocked the event loop, without changing devices.

### Findings
- `async_get_or_create` accepts `via_device_id` only in recent releases, but `async_update_device` accepts it in all of them, from 2026.1. Linking after creation avoids version branches.
- `async_get_device` also ends in 2027.8; earlier notes gave no date.
- Several tests compared source text and simulated `DeviceInfo` as a dictionary, so they could not reveal the deprecation. The registry tests now use an attribute-only object and refuse `via_device`.
- The blocking import came from the lazy `managers` package. The other setup subsystems were also read in the event loop, only without a warning.

### Decisions
Lookups are limited to the configuration entry, because identifiers are no longer unique across entries. All setup subsystems are loaded together in the import executor. Evidence: [report](../validation/DEVICE_MODEL_MIGRATION_2026-12-23.md).

## Installation of 1.1.0-rc.16 — 2026-12-23

The certificates are stored inside the component folder, so an update must replace single files and never the folder. The registry before and after the restart differs only in the version, which confirms the device model migration on a real installation. Evidence: [report](../validation/INSTALLATION_1.1.0-rc.16_2026-12-23.md).

## Hassfest configuration-schema warning — 2026-12-23

`async_setup` registers services and intents and ignores YAML. `CONFIG_SCHEMA` now uses `config_entry_only_config_schema`, available from Home Assistant 2026.1. Hassfest itself runs only on GitHub, so the warning is confirmed closed at the next publication.

## SIP server verification — 2026-12-24

### Goal
Find out whether the SIP server certificate can be verified, then make the existing option usable.

### Findings
- The server presents a private BTicino chain. The provisioned `ca-chain.pem` holds only the intermediate, identical to the one presented by the server.
- The option used the system authorities only, so it could never succeed on this server. Loading the chain is not enough either: OpenSSL also needs the partial-chain flag, because the root is missing.
- Certificate renewal did not store the chain path.

### Decisions
Accept the provisioned intermediate, keep the name check, fail closed and keep the option off by default: [ADR-0095](../adr/ADR-0095-sip-server-verification-with-provisioned-chain.md). The tests use a real TLS server on the local host with a private chain, not a simulated context. Evidence: [report](../validation/SIP_SERVER_VERIFICATION_2026-12-24.md).

## Quality gate alignment — 2026-12-24

### Goal
Make the internal Gold gate as strict as the official Quality Scale rules, and close the gaps it was hiding.

### Findings
- Total coverage hid 21 modules at 95% or less, among them `sip_client.py` and `__init__.py`.
- Four form fields had no description and the guides described only part of the setup.
- The new failure tests found no defect. `_async_close` in `sip_client.py` has no caller in the integration; it was left in place because removing it is not part of this work.

### Decisions
Measure every module, require 100% of the configuration flow and compare the guides with the interface names: [ADR-0096](../adr/ADR-0096-quality-gate-aligned-with-official-rules.md). Evidence: [report](../validation/QUALITY_GATE_ALIGNMENT_2026-12-24.md).
