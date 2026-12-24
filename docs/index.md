# BTDoor Platform Documentation

<!-- checkpoint-2026-10-30:start -->
## Operational checkpoint — 30 October 2026

The verified and deployed candidate is commit `f6489f092280b2d358200602adb4dccdecec1742`. Its Linux/CI checks passed (347 pytest tests, Ruff/format, mypy, 95.01% coverage and governance). After the user-managed restart, Home Assistant 2026.10.4 loaded BTDoor; Cloud, certificate, TLS and SIP diagnostics passed. SSH confirmed all 119 component files and unchanged hashes for four PEM files.

These results apply to that candidate, not automatically to this existing local worktree. Final remains **BLOCKED**: physical tests, benchmarks, lifecycle/HACS/rollback, security and interactive UX are not completed. TLS server identity verification remains disabled; the two pre-existing HA warnings remain. No physical command was executed.

The authoritative scope, provenance, current workspace and next steps are in the [October validation status](validation/OCTOBER_2026_VALIDATION_STATUS.md). Older results and resume instructions below are retained as historical context and are superseded where they conflict with this checkpoint.
<!-- checkpoint-2026-10-30:end -->

**Update, 23 December 2026:** version `1.1.0-rc.16` replaced that candidate on the installed system ([evidence](validation/INSTALLATION_1.1.0-rc.16_2026-12-23.md)). The checkpoint above is history.

BTDoor Platform is the umbrella architecture; BTDoor Security+ is the active access, door-entry, media, and security integration for Home Assistant.

## Start here

- [Project vision](../PROJECT_VISION.md)
- [Architecture principles](../ARCHITECTURE_PRINCIPLES.md)
- [Complete roadmap](roadmap/ROADMAP.md)
- [System architecture](architecture/SYSTEM_ARCHITECTURE.md)
- [Compatibility](compatibility/COMPATIBILITY_MATRIX.md)
- [Release process](release/RELEASE_CHECKLIST.md)
- [Validation maintenance and reports](validation/README.md)
- Project Continuity Package
- [Foundation overview](FOUNDATION.md)

## Documentation domains

- **Architecture:** runtime, entity, ecosystem, media, AI, voice, timeline, diagnostics.
- **Ecosystem:** BTicino, Netatmo, MyHOME, connected electrical, energy, climate, security.
- **AI:** vision pipeline, providers, privacy, automation boundaries.
- **API and SDK:** current contracts and future extension strategy.
- **Operations:** installation, dashboard, blueprint, release, security, performance.
- **Localization:** English, Italian, French, German, Spanish, Dutch.

Superseded material is consolidated into canonical documents and removed from active packages.

- [Architecture](architecture/README.md)

## Ecosystem foundation

- [Ecosystem documentation](ecosystem/README.md)
- [Support matrix](ecosystem/SUPPORT_MATRIX.md)
- [Capability model](ecosystem/CAPABILITY_MODEL.md)

## AI Platform Foundation

The canonical provider-neutral AI architecture is documented in [docs/ai/README.md](ai/README.md). It defines orchestration, provider contracts, privacy, local/cloud execution, normalized events and automation integration without claiming runtime-complete adapters.

## API Foundation

- [Canonical API reference](api/README.md)
- [Voice assistant exposure](api/VOICE_ASSISTANTS.md)
- [Automation examples](api/AUTOMATION_EXAMPLES.md)
