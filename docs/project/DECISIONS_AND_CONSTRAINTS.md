# Decisions and Constraints

<!-- checkpoint-2026-10-30:start -->
## Operational checkpoint — 30 October 2026

The verified and deployed candidate is commit `f6489f092280b2d358200602adb4dccdecec1742`. Its Linux/CI checks passed (347 pytest tests, Ruff/format, mypy, 95.01% coverage and governance). After the user-managed restart, Home Assistant 2026.10.4 loaded BTDoor; Cloud, certificate, TLS and SIP diagnostics passed. SSH confirmed all 119 component files and unchanged hashes for four PEM files.

These results apply to that candidate, not automatically to this existing local worktree. Final remains **BLOCKED**: physical tests, benchmarks, lifecycle/HACS/rollback, security and interactive UX are not completed. TLS server identity verification remains disabled; the two pre-existing HA warnings remain. No physical command was executed.

The authoritative scope, provenance, current workspace and next steps are in the [October validation status](../validation/OCTOBER_2026_VALIDATION_STATUS.md). Older results and resume instructions below are retained as historical context and are superseded where they conflict with this checkpoint.
<!-- checkpoint-2026-10-30:end -->

**Update, 23 December 2026:** version `1.1.0-rc.16` replaced that candidate on the installed system ([evidence](../validation/INSTALLATION_1.1.0-rc.16_2026-12-23.md)). The checkpoint above is history.

1. The canonical product history is 1.0 Foundation → 1.1 Core Stable → roadmap 1.2–2.0.
2. Older 3.x–6.x labels are provenance only and do not define parallel products.
3. Compatibility target: Home Assistant Core 2026.1.0 up to the current stable release, extended at every monthly release (ADR-0092).
4. Primary final-validation environment: the current stable Home Assistant line, now 2026.12.x.
5. Minimum supported release: 2026.1.0 only after the compatibility matrix gates pass.
6. The native gate action is `button.apri_cancello`.
7. The optional assistant bridge is `switch.apri_cancello_alexa` on `DeviceKind.VOICE_BRIDGE`, without `via_device`.
8. No dashboard may use the retired gate cover model.
9. Commands require explicit action, exact config-entry resolution and no blind retry.
10. Setup, migration, reload, restart, diagnostics and restoration must never open the gate.
11. Unique IDs, device/config-entry identifiers, names, areas and registry preferences are preserved.
12. Support data is centrally sanitized; credentials, secrets and private paths are never exported.
13. Unknown firmware/protocol behavior fails closed.
14. Future pairing uses owner-authorized revocable identities where technically available.
15. No identity cloning, extracted-secret distribution, TLS/auth bypass or false certification claims.
16. Google Assistant is marked unverified until a real account/device test is recorded.
17. Runtime evidence and source code are distinct release inputs.
