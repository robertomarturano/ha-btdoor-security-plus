# Compatibility Matrix

<!-- checkpoint-2026-10-30:start -->
## Operational checkpoint — 30 October 2026

The verified and deployed candidate is commit `f6489f092280b2d358200602adb4dccdecec1742`. Its Linux/CI checks passed (347 pytest tests, Ruff/format, mypy, 95.01% coverage and governance). After the user-managed restart, Home Assistant 2026.10.4 loaded BTDoor; Cloud, certificate, TLS and SIP diagnostics passed. SSH confirmed all 119 component files and unchanged hashes for four PEM files.

These results apply to that candidate, not automatically to this existing local worktree. Final remains **BLOCKED**: physical tests, benchmarks, lifecycle/HACS/rollback, security and interactive UX are not completed. TLS server identity verification remains disabled; the two pre-existing HA warnings remain. No physical command was executed.

The authoritative scope, provenance, current workspace and next steps are in the [October validation status](../validation/OCTOBER_2026_VALIDATION_STATUS.md). Older results and resume instructions below are retained as historical context and are superseded where they conflict with this checkpoint.
<!-- checkpoint-2026-10-30:end -->

**Update, 23 December 2026:** version `1.1.0-rc.16` replaced that candidate on the installed system ([evidence](../validation/INSTALLATION_1.1.0-rc.16_2026-12-23.md)). The checkpoint above is history.

## Scope and evidence model

BTDoor Security+ targets **Home Assistant Core from 2026.1.0 up to the current stable release** (ADR-0092). Every monthly Core line is listed explicitly below. A row does not imply real-device validation unless the corresponding evidence column says so.

Evidence levels:

1. **Declared target** — intended compatibility, not yet demonstrated.
2. **Static checked** — Python compilation, JSON/YAML validation and prohibited/deprecated API scan.
3. **CI/API checked** — imports and automated tests against the exact Home Assistant Core package.
4. **Runtime validated** — clean setup, reload, unload and restart on that exact patch release.
5. **Device validated** — reference gateway and, where applicable, Alexa/Google behavior exercised on that exact patch release.

## Monthly coverage

The latest stable patch observed for each completed monthly line at the time of this review is shown as the preferred validation point. Earlier patch releases remain part of the same monthly compatibility line but are not automatically considered tested.

| HA line | Preferred exact patch | Release availability | Static | CI/API | Clean install | Upgrade | Reload/unload/restart | Gateway | Alexa | Google | Current conclusion |
|---|---:|---|---|---|---|---|---|---|---|---|---|
| 2026.1.x | 2026.1.3 | Released | Required | Import/API PASS 2026-12-23 | Pending | Pending | Pending | Pending | Pending | Unverified | Import/API checked |
| 2026.2.x | 2026.2.3 | Released | Required | Import/API PASS 2026-12-23 | Pending | Pending | Pending | Pending | Pending | Unverified | Import/API checked |
| 2026.3.x | 2026.3.4 | Released | Required | Import/API PASS 2026-12-23 | Pending | Pending | Pending | Pending | Pending | Unverified | Import/API checked |
| 2026.4.x | 2026.4.4 | Released | Required | Import/API PASS 2026-12-23 | Pending | Pending | Pending | Pending | Pending | Unverified | Import/API checked |
| 2026.5.x | 2026.5.4 | Released | Required | Import/API PASS 2026-12-23 | Pending | Pending | Pending | Pending | Pending | Unverified | Import/API checked |
| 2026.6.x | 2026.6.4 | Released | Required | Import/API PASS 2026-12-23 | Pending | Pending | Pending | Pending | Pending | Unverified | Import/API checked |
| 2026.7.x | 2026.7.4 | Released | Required | Import/API PASS 2026-12-23 | Pending | Pending | Pending | Earlier gateway evidence inherited, regression pending | Earlier Alexa evidence inherited, regression pending | Unverified | Import/API checked |
| 2026.8.x | 2026.8.3 | Released | Required | Import/API PASS 2026-12-23 | Pending | Pending | Pending | Pending | Pending | Unverified | Import/API checked |
| 2026.9.x | 2026.9.4 | Released | Required | Import/API PASS 2026-12-23 | Pending | Pending | Pending | Pending | Pending | Unverified | Import/API checked |
| 2026.10.x | 2026.10.4 | Released | Required | Import/API PASS 2026-12-23 | Pending | Pending | Restart only, candidate `f6489f0`, 2026-10-30 | Non-actuating diagnostics, candidate `f6489f0`, 2026-10-30 | Pending | Unverified | Import/API checked; loaded on a real installation |
| 2026.11.x | 2026.11.3 | Released | Required | Import/API PASS 2026-12-23 | Pending | Pending | Pending | Pending | Pending | Unverified | Import/API checked |
| 2026.12.x | 2026.12.3 | Released; primary validation line | Required | Full test suite and import/API PASS 2026-12-23 | Pending | `f6489f0` to `1.1.0-rc.16`, 2026-12-23 | Restart only, `1.1.0-rc.16`, 2026-12-23 | SIP, cloud and gate opening, `1.1.0-rc.16`, 2026-12-23 | Pending | Unverified | Automated checks passed; installed and gate opened on a real installation |

## Minimum supported release

The intended minimum is `2026.1.0`, but it must not be advertised as fully supported until the exact-package CI/API test and at least one runtime validation on the 2026.1 line succeed. HACS metadata alone is not compatibility evidence.

## Required test set for each released monthly line

For every released month, record:

- exact Core patch and Python version;
- installation method and HACS version where applicable;
- clean install and config-flow result;
- upgrade source version;
- setup, reload, unload and restart result;
- entity/device count before and after lifecycle operations;
- registry preservation for names, areas, disabled state and unique IDs;
- no-command-on-startup/reload/migration assertion;
- multi-config-entry command isolation;
- Support Bundle sanitization;
- Alexa and Google status as independently verified, inherited or unverified.

## Stable release rule

1.1.0 Stable requires at minimum:

- CI/API checks on all released monthly lines from 2026.1 to the current one;
- runtime validation on the minimum line, at least one intermediate line and the current stable line;
- exact-patch evidence in the release validation report;
- no use of APIs introduced after the declared minimum unless guarded;
- every new monthly line added to this matrix after its official release; `python tools/compatibility/release_matrix.py --check` reports missing ones.
