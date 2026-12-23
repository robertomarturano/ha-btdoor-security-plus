# Gate command and interface translations — 23 December 2026

**Package family:** `1.1.0-rc.15-phase7c-github-publication-ready`  
**Release decision:** BLOCKED.

## Gate command could be sent twice

If the connection failed after the gate command had been sent and before its confirmation, `async_open_gate` rebuilt the session and sent the command again. A test with an isolated transport reproduced two `MESSAGE` requests for one press. This contradicted ADR-0027 and the documented no-blind-retry rule.

Now a transport failure is retried only before the command is sent. After that the client raises `BticinoSipDeliveryUnknownError`, a subclass of the existing connection error, drops the session, emits `gate_open_failed` and explains that the gate may have opened. The bounded retries on explicit 404 and authentication rejections are unchanged, because those answers mean that the command was not delivered. SIP messages, timeouts, service names and the response payload are unchanged.

Consequence: a command sent on a connection that has just died is reported as failed and must be repeated by the person, after checking the gate.

## Interface translations

All 17 interface locales now contain translated text. Eleven contained almost only English; German, Spanish, French and Dutch were about one quarter English. The English text of one button was Italian and was corrected. A regression test rejects copied English phrases and changed placeholders. Native-speaker review has not been performed.

## Repository links

The GitHub account was renamed to `robertomarturano`. The manifest code owner, documentation and issue-tracker links and the device configuration link now use the new name. Older dated evidence keeps the previous address, which GitHub redirects.

## Checks

| Check | Result |
| --- | --- |
| Tests written first | Failed on the previous source, pass on the corrected one |
| Canonical runner `github_sandbox_validate.sh check` | PASS, 412 tests, coverage 95.09% |
| Import/API smoke | PASS on the 12 released Home Assistant lines, 2026.1.3 to 2026.12.3 |

## Not executed

Tests on the physical gate, on the BTicino cloud and on the installed Home Assistant. The corrected source is not installed.
