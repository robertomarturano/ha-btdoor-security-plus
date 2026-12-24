# ADR-0093 — Beta and stable release channels

## Status
Accepted — 23 December 2026. The branch `main` is now named `stable`: see [ADR-0099](ADR-0099-stable-branch-name.md).

## Context
The repository mixed work branches with `main` and had no published releases. The release workflow marked every tag as a stable release, so a release candidate would have been offered to every user as the latest version.

## Decision
- `beta` receives development and pre-releases. Their tags have a suffix, for example `v1.1.0-rc.15`, and are published as GitHub pre-releases.
- `main` is reserved for stable releases. Their tags have no suffix, for example `v1.1.0`. Until the first stable release, `main` contains only a notice and the license.
- The release workflow refuses a tag whose commit is not on the branch of its channel.
- `beta` is the default branch until the first stable release, because HACS needs the integration on the default branch when no stable release exists. Afterwards `main` becomes the default.
- The public repository contains the integration, its documentation and the release workflow. Development tools, tests and handoffs are kept by the maintainer and are not published. The complete validation runs before every publication; HACS, Hassfest and Ruff run on GitHub.
- Publishing a pre-release does not change the Final decision: a stable release still requires `APPROVED`.

## Consequences
Work branches start from `beta` and are deleted after merging. The first stable release replaces the notice on `main` with the approved `beta` commit. Published tags are not moved: a correction gets a new version.
