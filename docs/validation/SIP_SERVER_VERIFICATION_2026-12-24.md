# SIP server verification — 24 December 2026

**Package family:** `1.1.0-rc.15-phase7c-github-publication-ready`  
**Release decision:** BLOCKED.

## Analysis of the server

TLS connections only, without SIP registration or commands. The server presents a certificate for its own name, valid until 27 March 2028, a BTicino intermediate (until 2033) and a private BTicino root (until 2035). The chain provisioned on the owner's installation holds only the intermediate, with the same SHA-256 fingerprint.

## Change

`verify_server` now also trusts the provisioned chain. The rules are in [ADR-0095](../adr/ADR-0095-sip-server-verification-with-provisioned-chain.md). The option remains off by default; with the option off the TLS context is unchanged.

## Checks

| Check | Result |
| --- | --- |
| Tests written first | Failed on the previous source, pass on the new one |
| Private chain, wrong name, other authority, no chain, unusable file, option off | PASS against a real TLS server on the local host |
| New client code against the BTicino server, option on, with the intermediate | TLS 1.3 established, name verified |
| Same, without the chain or with a missing file | Refused with an explicit error |
| Canonical runner `github_sandbox_validate.sh check` | PASS, 427 tests, coverage 95.46% |
| Import/API smoke | PASS on the 12 released Home Assistant lines, 2026.1.3 to 2026.12.3 |

The connections to the BTicino server used a temporary self-signed client certificate, so they do not prove client authentication.

## Not executed

SIP registration and gate opening with verification on, installation on Home Assistant, other BTicino installations, and HACS and Hassfest, which run on GitHub at the next publication.
