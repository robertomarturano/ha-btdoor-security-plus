# Current-release validation — 23 December 2026

**Package family:** `1.1.0-rc.15-phase7c-github-publication-ready`  
**Release decision:** BLOCKED.

## Environment

Ubuntu under WSL, native Linux filesystem, CPython 3.14.11, Home Assistant 2026.12.3, Ruff 0.17.8, mypy 2.5.0, pytest 9.2.0, pytest-asyncio 1.5.0, pytest-cov 7.1.0. These were the latest stable versions on that day; Python is the line required by the current Home Assistant release.

## Findings before the change

The reconciled source passed Ruff, all 347 tests and the coverage gate on the new versions. mypy reported eight errors in three files:

- Home Assistant is typed against `probatio`, which also serves `import voluptuous` at runtime. Seven errors in `config_flow.py` and `services.py` were typing-only.
- `device_registry.devices` is a collection, no longer a mapping. `managers/device_manager.py` used the deprecated mapping access.

## Correction

- The two modules import the schema library from `probatio` for type checking and keep `voluptuous` at runtime, which exists on every supported release.
- Topology validation reads devices with `async_entries_for_config_entry`, available on every supported release.

No service, entity, identifier, SIP/Cloud exchange, timeout or persisted state changed.

## Results

| Check | Result |
| --- | --- |
| Ruff check and format | PASS, 222 files |
| mypy | PASS, 78 source files |
| pytest | PASS, 360 tests |
| Integration coverage | 95.01%, gate 95% |
| Governance automation | PASS, 18 subchecks |
| Canonical runner `github_sandbox_validate.sh check` | PASS |
| Import/API smoke | PASS on the 12 released lines, latest patch |
| Device registration in an isolated Home Assistant registry | PASS on 2026.1.3, 2026.7.4, 2026.10.4 and 2026.12.3; six devices, as expected with the optional voice bridge disabled |

Versions of the smoke test: 2026.1.3, 2026.2.3 (Python 3.13); 2026.3.4, 2026.4.4, 2026.5.4, 2026.6.4, 2026.7.4, 2026.8.3, 2026.9.4, 2026.10.4, 2026.11.3, 2026.12.3 (Python 3.14).

## Known limits

- Home Assistant 2026.12 logs deprecations for `via_device` (removal in 2027.8), mapping access to `DeviceInfo` (removal in 2027.12) and `async_get_device`. The integration works, but the device model must migrate.
- Of the 17 interface locales, cs, da, fi, ja, ko, nb, pl, pt, sv, zh-Hans and zh-Hant contain between 142 and 148 of 150 strings identical to English.

## Not executed

HACS, Hassfest and the GitHub-hosted matrix; live Home Assistant checks with this source; physical, lifecycle, rollback, benchmark, security and interactive UX tests.
