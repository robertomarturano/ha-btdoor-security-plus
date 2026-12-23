# ADR-0091 — GitHub Sandbox Validation Gate

## Status
Accepted — permanent release governance rule. Python and tool version policy updated by [ADR-0092](ADR-0092-current-release-compatibility-and-latest-tools.md). Place of execution updated by [ADR-0093](ADR-0093-release-channels.md): the canonical runner is executed by the maintainer before publication.

> The decision and consequences below describe the original GitHub-hosted execution. Since ADR-0093 the same gates, unchanged in strictness, run in a clean copy before publication.

## Decision
Every Release Candidate and Final release must be validated in a clean GitHub-hosted sandbox using the Python line used by the current Home Assistant release (3.14), the latest stable Ruff release available from the official Python package channel, and every repository validation tool required by the release pipeline.

The validation gate must execute Ruff formatting and lint checks, compilation, the complete pytest suite, publication preflight, repository integrity, documentation consistency, repository hygiene, governance, certification, HACS/Hassfest checks when configured, and the Home Assistant Integration Quality Scale gate.

A separate manually dispatched remediation workflow may apply Ruff's supported automatic fixes and formatter, but it must subsequently run the complete validation suite. The normal validation workflow never modifies code and must fail if the repository is dirty or any gate fails.

## Non-negotiable constraints
- No release while any mandatory check fails.
- No global suppression or weakening of Ruff rules to obtain a passing result.
- No reduction of the project's required Integration Quality Scale level.
- The current required release level remains GOLD until an explicit governed decision changes it.
- Evidence must identify exact Python and Ruff versions and be retained with release evidence.

## Consequences
GitHub is the authoritative external validation environment. Local validation remains mandatory where available, but cannot replace the clean GitHub sandbox evidence required for RC or Final approval.
