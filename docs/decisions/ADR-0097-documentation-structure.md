# ADR-0097 — Documentation in five sections

## Status
Accepted — 24 December 2026.

## Context
`docs` had 486 files in 38 folders. User guides, contracts, reports and evidence were side by side, several folders overlapped, and the first page still showed the October checkpoint. People who install the integration could not find the guides.

## Decision
- `docs` has one first page and five sections: `guide/<language>`, `reference`, `decisions`, `releases`, `internal`.
- The six guide languages have the same pages. A troubleshooting page, which also covers removal, is added.
- Evidence, reports, policies and history are in `internal`, which is not published, like `tools`, `tests` and `handoff`. This extends ADR-0093.
- The README, the first page and the guides do not link to unpublished folders. In the other published pages the publication step turns those links into plain text.
- Files were moved, not deleted, and references were updated. Dated evidence that lists old paths is left unchanged.
- `tests/test_documentation_structure.py` rejects a sixth section, different guide pages or sections between languages, broken relative links or anchors, and retired paths.

## Consequences
- Links from outside to old `docs` paths on the `beta` branch stop working from the next pre-release. Tags already published keep the old tree.
- A new document goes in the section described by `docs/index.md`.
- Component code, entities, services and stored data do not change.
