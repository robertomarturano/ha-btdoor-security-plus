# Release channels — 23 December 2026

**Package family:** `1.1.0-rc.15-phase7c-github-publication-ready`  
**Release decision:** Final BLOCKED. Beta pre-release `v1.1.0-rc.15`.

## Finding

The release workflow published every tag as a stable release. The three tests written first failed on the previous workflow and pass on the corrected one: suffixed tags are pre-releases, a tag must belong to the branch of its channel, and both channels run validation.

## Checks

| Check | Where | Result |
| --- | --- | --- |
| Canonical runner on the complete tree | Maintainer, clean Linux copy | PASS, 415 tests, coverage 95.09%, Ruff, mypy, governance |
| Import/API smoke | Maintainer | PASS on 12 Home Assistant lines, 2026.1.3 to 2026.12.3 |
| HACS, Hassfest, Ruff | GitHub, `beta` and tag | PASS |
| Release archive | Downloaded from GitHub | Checksum correct; excluded folders absent |

The published integration code equals the validated tree. The public copy differs only by the folders, workflows and links excluded by [ADR-0093](../adr/ADR-0093-release-channels.md).

## Not executed

Installation through HACS, upgrade, rollback and tests on a physical gate or an installed Home Assistant.
