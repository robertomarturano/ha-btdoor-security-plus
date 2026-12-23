# Consolidated Validation Report — 1.1.0-rc.16

**Status:** Current consolidated validation evidence  
**Release:** `1.1.0-rc.16`  
**Release decision:** BLOCKED for the stable release.

## Result

| Check | Result |
| --- | --- |
| Canonical runner on a clean Linux copy | PASS: tests, coverage above 95%, Ruff, mypy, governance |
| Import/API smoke | PASS on the 12 released Home Assistant lines, 2026.1.3 to 2026.12.3 |
| Device registration in an isolated real registry | PASS on the same 12 lines, no deprecation logged |
| HACS, Hassfest and Ruff | Run on GitHub for the published branch and before the tag |

Details: [device model migration](DEVICE_MODEL_MIGRATION_2026-12-23.md). The change of the gate command was validated with the previous version: [report](GATE_COMMAND_AND_TRANSLATIONS_2026-12-23.md).

## Not executed

Physical gate, real calls, complete setup on an installed Home Assistant, upgrade and rollback, benchmarks, security review of the server certificate setting, native-speaker review.

## Earlier evidence

The policies and evidence consolidated for [1.1.0-rc.15](VALIDATION_REPORT_1.1.0-rc.15.md) remain valid where this version did not change the subject. The governance package keeps its phase name, `1.1.0-rc.15-phase7c-github-publication-ready`.
