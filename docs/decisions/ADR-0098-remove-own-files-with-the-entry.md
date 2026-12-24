# ADR-0098 — The integration removes its own files with the entry

## Status
Accepted — 24 December 2026.

## Context
Removing BTDoor Security+ from Home Assistant left its saved state, events, call history, exports, logs, support reports and voice sentences on the system. The call history is personal data, and the sentences stayed active without an integration behind them.

## Decision
- `async_remove_entry` deletes the files of the removed entry: three storage files, the exported call journal, logs and support reports, also in the old location.
- Voice sentences are shared by all gateways: they are deleted with the last entry, and only when unchanged since the integration wrote them.
- Certificates are not touched: their handling does not change. They stay inside the component folder and go away with it.
- Files that the integration did not create are never deleted. Shared folders are removed only when empty.
- Unloading an entry now saves events and call journal at once instead of one second later. The delayed write would have recreated the files just deleted. The stored format does not change.
- A file that cannot be deleted produces a warning in the log and does not stop the removal.

## Consequences
- Removal is permanent: installing the integration again starts with an empty history. Reload, restart, update and disabling do not delete anything.
- After removing and adding the integration again, the sentences are written at the next restart, and the existing notice asks for one more restart.
- If Home Assistant cannot unload the entry, some files may reappear until the restart.
- Files left by earlier versions of a removed entry must be deleted by hand; the guides list them.
