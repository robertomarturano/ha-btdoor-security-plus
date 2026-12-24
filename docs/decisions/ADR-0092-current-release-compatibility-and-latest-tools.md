# ADR-0092 — Current-release compatibility and latest stable tools

## Status
Accepted — 23 December 2026. Supersedes the target range and primary environment of ADR-0028 and the Python version of ADR-0091.

## Context
The matrix stopped at Home Assistant 2026.7 while 2026.12 was already released. Validation tools were pinned to exact versions although ADR-0091 requires the latest stable Ruff. The rules named Python 3.13, but Home Assistant has required Python 3.14.2 or later since 2026.3.

## Decision
- Support extends from the minimum in `hacs.json` (2026.1.0) to the current stable Home Assistant release, including future years. A new release is added without waiting for a product milestone. Older documents that say "2026.x" are read with this meaning.
- The primary validation line is the current stable line, recorded once as `primary_validation` in `PROJECT_MANIFEST.yaml`.
- `tools/compatibility/release_matrix.py` builds the CI matrix from published stable releases: the latest patch of every monthly line, with the Python line that release requires. `--check` reports releases missing from the compatibility matrix.
- Ruff, mypy, pytest, its plugins, type stubs and Home Assistant are not pinned: every validation installs the latest stable version and records it as evidence. Integration runtime requirements stay pinned in the integration manifest.
- Canonical validation runs on the latest patch of the Python line used by the current Home Assistant release, now 3.14. Integration source stays compatible with Python 3.13 while the minimum supported release allows it.

## Consequences
A new tool or Home Assistant release can make validation fail without a repository change. This is intended: the finding is corrected, never suppressed. Reproducing an old run requires the versions recorded in its evidence. Import and API checks still do not replace runtime and device validation.
