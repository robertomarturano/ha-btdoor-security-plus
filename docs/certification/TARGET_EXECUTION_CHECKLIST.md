# Target Execution Checklist

<!-- checkpoint-2026-10-30:start -->
## Operational checkpoint — 30 October 2026

The verified and deployed candidate is commit `f6489f092280b2d358200602adb4dccdecec1742`. Its Linux/CI checks passed (347 pytest tests, Ruff/format, mypy, 95.01% coverage and governance). After the user-managed restart, Home Assistant 2026.10.4 loaded BTDoor; Cloud, certificate, TLS and SIP diagnostics passed. SSH confirmed all 119 component files and unchanged hashes for four PEM files.

These results apply to that candidate, not automatically to this existing local worktree. Final remains **BLOCKED**: physical tests, benchmarks, lifecycle/HACS/rollback, security and interactive UX are not completed. TLS server identity verification remains disabled; the two pre-existing HA warnings remain. No physical command was executed.

The authoritative scope, provenance, current workspace and next steps are in the [October validation status](../validation/OCTOBER_2026_VALIDATION_STATUS.md). Older results and resume instructions below are retained as historical context and are superseded where they conflict with this checkpoint.
<!-- checkpoint-2026-10-30:end -->

**Update, 23 December 2026:** version `1.1.0-rc.16` replaced that candidate on the installed system ([evidence](../validation/INSTALLATION_1.1.0-rc.16_2026-12-23.md)). The checkpoint above is history.

Use this checklist on a supported Home Assistant 2026.x instance.

## Runtime

- clean installation;
- integration setup duration;
- restart and reload;
- idle and workload CPU/RAM;
- event latency;
- 24-hour stability.

## Compatibility

- update from previous supported release;
- entity and device continuity;
- diagnostics and support bundle;
- rollback.

## HACS and GitHub

- repository validation;
- HACS clean install;
- HACS update;
- release tag, ZIP and checksum;
- rollback asset.

## Security

- no credentials in logs or diagnostics;
- secret storage verified;
- network exposure reviewed;
- dependencies reviewed.

## UX and accessibility

- dashboard rendering;
- labels and translations;
- keyboard navigation;
- screen-reader behavior;
- contrast and icon clarity.
