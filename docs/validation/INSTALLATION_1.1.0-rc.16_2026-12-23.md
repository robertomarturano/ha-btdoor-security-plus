# Installation of 1.1.0-rc.16 — 23 December 2026

**Release decision:** BLOCKED for the stable release.

The published pre-release was installed over candidate `f6489f0` on the owner's Home Assistant 2026.12.3, with the owner's approval. A Home Assistant backup and a copy of the component were made first; neither was restored as a test.

| Check | Result |
| --- | --- |
| Files | 26 replaced; all 119 match the release by hash |
| Certificates | 4 files unchanged after installation and restart |
| Restart of Home Assistant Core, requested by the owner | Completed |
| Start of the integration | SIP registered and cloud connected in the integration's own event record |
| Device registry | 6 devices; only the version changed, ids, names, areas and links are the same |
| Entity registry | 52 entries, unchanged |
| Gate opening on site, by the owner | The gate opens. Two presses 23 seconds apart gave two confirmed commands, both answered 200 in less than half a second |
| Log after the restart | No deprecation, blocking import or error from the integration |

## Not executed

The current state of each entity was not read, because the maintenance access has no permission for it. Also not executed:

calls and media, the `developer_test` diagnostics, a restore, and the loss of connection during a gate command on the real system.
