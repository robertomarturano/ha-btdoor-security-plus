# Target Validation Pack

<!-- checkpoint-2026-10-30:start -->
## Operational checkpoint — 30 October 2026

The verified and deployed candidate is commit `f6489f092280b2d358200602adb4dccdecec1742`. Its Linux/CI checks passed (347 pytest tests, Ruff/format, mypy, 95.01% coverage and governance). After the user-managed restart, Home Assistant 2026.10.4 loaded BTDoor; Cloud, certificate, TLS and SIP diagnostics passed. SSH confirmed all 119 component files and unchanged hashes for four PEM files.

These results apply to that candidate, not automatically to this existing local worktree. Final remains **BLOCKED**: physical tests, benchmarks, lifecycle/HACS/rollback, security and interactive UX are not completed. TLS server identity verification remains disabled; the two pre-existing HA warnings remain. No physical command was executed.

The authoritative scope, provenance, current workspace and next steps are in the [October validation status](../validation/OCTOBER_2026_VALIDATION_STATUS.md). Older results and resume instructions below are retained as historical context and are superseded where they conflict with this checkpoint.
<!-- checkpoint-2026-10-30:end -->

**Update, 23 December 2026:** version `1.1.0-rc.16` replaced that candidate on the installed system ([evidence](../validation/INSTALLATION_1.1.0-rc.16_2026-12-23.md)). The checkpoint above is history.

This area contains the executable and auditable process used to collect the five target-environment evidence sets required for `1.1.0 Final`.

The pack never promotes a target status merely because a result file exists. A run must identify a supported Home Assistant (2026.1.0 or later) environment, retain sanitized evidence paths, validate every required check and include explicit operator attestation. The current stable line, now 2026.12.x, is the reference target and must be represented in the final certification evidence set.

## Operator documents

- `FIELD_EXECUTION_CHECKLIST.md` — exact field sequence and acceptance expectations.
- `EVIDENCE_SANITIZATION_GUIDE.md` — mandatory privacy and secret-handling rules.
- `TARGET_VALIDATION_GUIDE.md` — command workflow.
- `TARGET_VALIDATION_POLICY.md` — governing policy.

## Commands

```bash
python tools/target_validation/target_validation.py init --run-id <id>
python tools/target_validation/target_validation.py collect --run-id <id>
python tools/target_validation/target_validation.py status --run-id <id>
python tools/target_validation/target_validation.py validate --run-id <id>
python tools/target_validation/target_validation.py import --run-id <id>
```

`collect` reads `HA_URL` and `HA_TOKEN` from the environment. The token and full URL are never written to disk; only a host label is retained.

Imported evidence is stored below `docs/target-validation/runs/`. The certification engine consumes only runs whose `import_status` is `ACCEPTED`.
