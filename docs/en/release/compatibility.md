# Compatibility

<!-- checkpoint-2026-10-30:start -->
## 2026-10-30

On 30 October 2026, the deployed candidate passed non-actuating checks on Home Assistant 2026.10.4 after the user restart. All 119 component files and unchanged certificate/key hashes were verified over SSH. Full lifecycle, HACS/rollback, security, physical and UX certification remains pending; this evidence does not certify a different local working tree.

[2026-10-30](../../validation/OCTOBER_2026_VALIDATION_STATUS.md).
<!-- checkpoint-2026-10-30:end -->

BTDoor Security+ targets **Home Assistant Core 2026.1.0 up to the current stable release**. The current line, now 2026.12.x, is the primary release-validation environment, while the minimum supported 2026.x release is accepted only after the compatibility gates pass. Import success alone is not proof of runtime compatibility.

Evidence is recorded separately for compilation, automated tests, Home Assistant runtime, physical gateway, Alexa and Google Assistant. Clean installation, supported upgrade, setup, reload, unload, restart, registry identity and multi-entry isolation are mandatory Stable gates.

Alexa has real-user discovery and operation evidence. Google Assistant is architecturally supported through Home Assistant entity exposure but is currently marked unverified. See `../../compatibility/COMPATIBILITY_MATRIX.md` for exact status.
