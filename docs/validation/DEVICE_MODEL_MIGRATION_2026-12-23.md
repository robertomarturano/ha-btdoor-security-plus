# Device model migration — 23 December 2026

**Package family:** `1.1.0-rc.15-phase7c-github-publication-ready`  
**Release decision:** BLOCKED.

## Change

| Before | Removed in | Now |
| --- | --- | --- |
| `via_device` in `DeviceInfo` and `async_get_or_create` | 2027.8 | Link by registry id with `async_update_device(via_device_id=…)`, set at registration |
| `async_get_device(identifiers=…)` | 2027.8 | Search among the devices of the same configuration entry |
| Mapping access to `DeviceInfo` | 2027.12 | One metadata dictionary builds both the registration and `DeviceInfo` |

These calls exist in every supported release, so no version-specific branch is needed. `DeviceInfo` attached to entities no longer carries the gateway link: devices are registered before the platforms, and the link stays unchanged when entities are added.

The setup subsystems, including the device manager, are now loaded in the Home Assistant import executor.

Identifiers, names, models, visibility rules, entities and stored state are unchanged.

## Checks

| Check | Result |
| --- | --- |
| Tests written first | Failed on the previous source, pass on the new one |
| Isolated real registry, 12 Home Assistant lines from 2026.1.3 to 2026.12.3 | Gateway links and device ids stable after entity attachment and a second registration; no deprecation logged |
| Setup imports on 2026.1.3 and 2026.12.3 | 44 modules loaded in the executor, none left for the event loop |
| Canonical runner `github_sandbox_validate.sh check` | PASS, 416 tests, coverage 95.15% |
| Import/API smoke | PASS on the 12 released Home Assistant lines |

The isolated registry has one configuration entry without the voice bridge, which is off by default.

## Not executed

Installation, a complete setup on the owner's Home Assistant, physical tests, and HACS, Hassfest and Ruff on GitHub.
