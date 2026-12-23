# October 2026 validation and workspace status

**Updated:** 2026-10-30  
**Package family:** `1.1.0-rc.15-phase7c-github-publication-ready`  
**Release decision:** BLOCKED; no Final approval or new release.

## Source-of-truth boundaries

| Item | Exact scope and result |
| --- | --- |
| Deployed candidate | `f6489f092280b2d358200602adb4dccdecec1742`; version 1.1.0-rc.15 |
| Verified source ZIP | `btdoor-entry-plus-linux-ci-verified-f6489f0.zip` |
| ZIP SHA256 | `1d5777b665b831a5c592b10431c094ce4b572c33975ab7a0709149a1bd62b916` |
| Local checkout | HEAD `d3b20bcc75ed3f822587fc346f1160e5a8517bec` with pre-existing implementation and test edits preserved |
| Local component comparison | 103/119 files match the deployed candidate; 16 differ or are absent |
| Documentation alignment | Documentation-only update; does not merge the candidate into this local checkout |

The local checkout must not inherit the candidate's passing tests. Before building from this directory, reconcile the pre-existing work against the candidate and validate the resulting exact commit. No uncommitted source or test changes were discarded.

## Executed checks and provenance

| Check | Result | Scope |
| --- | --- | --- |
| 77 residual Ruff findings | Resolved; Ruff and format passed | Delivered candidate, previous Linux/CI run |
| Pytest | 347 passed | Delivered candidate; not rerun for this documentation edit |
| Mypy | 0 errors across 78 source files | Delivered candidate |
| Coverage | 95.01%, above the 95% gate | Delivered candidate |
| Governance, integrity, hygiene | Passed in the previous canonical Linux run | Delivered candidate; 18 governance subchecks |
| GitHub checks | Green at the recorded delivery; PR #1 draft | Exact candidate; not queried again during this docs task |
| HA import/API smoke | Passed on 2026.1.0, 2026.3.4, 2026.5.4, 2026.6.4, 2026.7.2; isolated smoke also passed on 2026.10.4 | Does not prove full lifecycle compatibility |
| Real HA 2026.10.4 | RUNNING; BTDoor loaded after user restart | remote administration checks on 30 October |
| Real Cloud/certificates/TLS/SIP | Passed | Non-actuating diagnostics after restart; SIP may reuse its registered session |
| Real deployed file integrity | 119/119 component files matched; four PEM hashes unchanged | SSH check after restart |
| Relocation | 5,235 files before and after; no name/length differences | Whole local folder moved; not a software certification |
| Documentation checks | See `documentation_alignment_checks.json` | This documentation update only |

Supporting reports: [deployment](LIVE_VALIDATION_2026-10-28.md), [post-restart](POST_RESTART_VALIDATION_2026-10-30.md), and [redacted structured evidence](october_2026_evidence.json).
The post-restart SSH authentication blocker was resolved using the private key supplied locally by the user. The key is excluded from documentation, inventories, evidence and release archives.

## Remaining work and observations

- No gate-opening, call/audio/video or other physical test was performed.
- TLS 1.3 connected, but `verify_server=false`; this does not close the target security review.
- Existing warnings: deprecated `via_device` and a device-manager import in the event loop. No BTDoor error appeared in the queried system-log entries.
- Full clean-install, upgrade/reload/unload, HACS/rollback, benchmark, security and interactive UX evidence remains pending.
- BTDoor was not registered as an installed HACS repository. An SSH update does not certify the HACS lifecycle.
- Formal target-validation imports and Final gates are not closed by this supporting diagnostic evidence.

## Workspace and continuation

Current project directory:

```text
<local project directory>
```

The folder was moved from Downloads; that old directory no longer exists. Use relative repository paths for documentation links.
Validation support files from this session remain in the separate Home Assistant working directory; sanitized relevant evidence is now copied into this repository. The original immutable ZIP and its checksum were not changed by the documentation edit.

Continue from handoff 80 and [workspace location](../project/WORKSPACE_LOCATION.md). The next task is to reconcile this local checkout with the verified candidate, then coordinate the remaining real-device tests with the user. The user retains control of restarts; do not restart automatically or infer physical-action authorization from diagnostics.
