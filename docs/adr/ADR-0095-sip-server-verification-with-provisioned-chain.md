# ADR-0095 — SIP server verification with the provisioned chain

## Status
Accepted — 24 December 2026.

## Context
`verify_server` checked the SIP server only against the system authorities. The BTicino server uses a private authority, so enabling the option always stopped the connection. The integration already received and stored the BTicino chain (`ca-chain.pem`) but never used it. That chain ends at the intermediate authority, without its root.

## Decision
- When `verify_server` is on, the client trusts the system authorities and the provisioned chain. The intermediate is accepted as a trust anchor (`VERIFY_X509_PARTIAL_CHAIN`). The server name is always checked.
- If the configured chain file is missing or unreadable, the connection fails with an explicit error. There is no fallback to an unverified connection.
- An entry without a chain path uses the system authorities only.
- `verify_server` stays off by default. Changing the default needs evidence from more installations and a new decision.
- The BTicino root is not distributed with the integration.

## Consequences
With the option on, a new BTicino intermediate stops the SIP connection, including gate opening, until the chain is renewed or the option is disabled. With the option off nothing changes.
