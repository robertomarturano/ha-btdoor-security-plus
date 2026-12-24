# Data Retention

Retention must be explicit per data class. Runtime state is ephemeral; diagnostics are sanitized; media and AI observations require configurable limits; archives contain documentation only, never personal support bundles. Users must be able to remove retained media and provider-derived metadata.

Removing the integration deletes its saved state, events, call history, exports, logs and support reports ([ADR-0098](../../decisions/ADR-0098-remove-own-files-with-the-entry.md)).
