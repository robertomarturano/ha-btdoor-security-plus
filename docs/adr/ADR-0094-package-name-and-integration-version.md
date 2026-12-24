# ADR-0094 — Package name and integration version

## Status
Accepted — 23 December 2026.

## Context
Phase evidence, certificates and continuity documents refer to the governance package `1.1.0-rc.15-phase7c-github-publication-ready`. Publishing `1.1.0-rc.16` required a new integration version, but the phase and its evidence did not change.

## Decision
- The integration version, in the manifest and in `const.py`, changes with every publication.
- The governance package keeps its phase name until the phase changes.
- Release notes and the consolidated validation report are created for each integration version.

## Consequences
The two values may differ. Documents state which one they mean, and existing phase evidence is not rewritten.
