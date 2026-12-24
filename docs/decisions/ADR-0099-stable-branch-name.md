# ADR-0099 — The stable branch is named `stable`

## Status
Accepted — 24 December 2026. Changes only a name in [ADR-0093](ADR-0093-release-channels.md).

## Context
The repository has two release channels, beta and stable, but the stable branch was named `main`. The name did not say what the branch contains.

## Decision
- The branch `main` is renamed `stable`. Its content and history do not change.
- The release workflow accepts tags without a suffix only from `stable`.
- Everything else in ADR-0093 stays valid, reading `stable` instead of `main`.

## Consequences
GitHub redirects links to the old branch name. A local clone that follows `main` must switch to `stable`. Historical documents keep the old name.
