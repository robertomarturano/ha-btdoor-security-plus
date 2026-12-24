# Validation

<!-- checkpoint-2026-10-30:start -->
## Operational checkpoint — 30 October 2026

The verified and deployed candidate is commit `f6489f092280b2d358200602adb4dccdecec1742`. Its Linux/CI checks passed (347 pytest tests, Ruff/format, mypy, 95.01% coverage and governance). After the user-managed restart, Home Assistant 2026.10.4 loaded BTDoor; Cloud, certificate, TLS and SIP diagnostics passed. SSH confirmed all 119 component files and unchanged hashes for four PEM files.

These results apply to that candidate, not automatically to this existing local worktree. Final remains **BLOCKED**: physical tests, benchmarks, lifecycle/HACS/rollback, security and interactive UX are not completed. TLS server identity verification remains disabled; the two pre-existing HA warnings remain. No physical command was executed.

The authoritative scope, provenance, current workspace and next steps are in the [October validation status](OCTOBER_2026_VALIDATION_STATUS.md). Older results and resume instructions below are retained as historical context and are superseded where they conflict with this checkpoint.
<!-- checkpoint-2026-10-30:end -->

**Update, 23 December 2026:** version `1.1.0-rc.16` replaced that candidate on the installed system ([evidence](INSTALLATION_1.1.0-rc.16_2026-12-23.md)). The checkpoint above is history.

This directory is the canonical home for validation policy, the validation register and release-scoped consolidated validation reports.

- [Maintenance policy](VALIDATION_MAINTENANCE_POLICY.md)
- [Validation register](VALIDATION_REGISTER.md)
- [Quality gate alignment](QUALITY_GATE_ALIGNMENT_2026-12-24.md)
- [Current RC.17 report](VALIDATION_REPORT_1.1.0-rc.17.md)
- [Previous RC.16 report](VALIDATION_REPORT_1.1.0-rc.16.md)
- [Previous RC.15 report](VALIDATION_REPORT_1.1.0-rc.15.md)

GitHub and HACS Final Release publication evidence remains under `docs/repository/validations/` because it validates an external distribution lifecycle rather than only repository content.
- [GitHub Actions validation contract](GITHUB_ACTIONS_VALIDATION.md)

A workflow accepted by GitHub is only syntactically valid. Release approval requires executed commands, exit codes and retained evidence for the exact commit.
