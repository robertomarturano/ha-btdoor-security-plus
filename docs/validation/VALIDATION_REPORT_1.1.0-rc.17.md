# Consolidated Validation Report — 1.1.0-rc.17

**Status:** Current consolidated validation evidence  
**Release:** `1.1.0-rc.17`  
**Release decision:** BLOCKED for the stable release.

## Result

| Check | Result |
| --- | --- |
| Canonical runner on a clean Linux copy | PASS: 522 tests, coverage 99.07%, every module above 95%, Ruff, mypy, governance |
| Import/API smoke | PASS on the 12 released Home Assistant lines, 2026.1.3 to 2026.12.3 |
| Server verification | PASS against a local TLS server and, for the TLS connection only, against the BTicino server |
| HACS, Hassfest and Ruff | Run on GitHub for the published branch and before the tag |

Details: [SIP server verification](SIP_SERVER_VERIFICATION_2026-12-24.md) and [quality gate alignment](QUALITY_GATE_ALIGNMENT_2026-12-24.md).

## Not executed

SIP registration and gate opening with verification on, installation of this version, upgrade and rollback, real calls, benchmarks, native-speaker review.

## Earlier evidence

The evidence for [1.1.0-rc.16](VALIDATION_REPORT_1.1.0-rc.16.md), including its [installation](INSTALLATION_1.1.0-rc.16_2026-12-23.md), remains valid where this version did not change the subject. The governance package keeps its phase name, `1.1.0-rc.15-phase7c-github-publication-ready`.
