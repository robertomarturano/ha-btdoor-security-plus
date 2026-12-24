# Quality gate alignment — 24 December 2026

**Scope:** tests, form descriptions, user guides and the internal quality gate. No runtime Python file of the integration changed.
**Decision:** [ADR-0096](../adr/ADR-0096-quality-gate-aligned-with-official-rules.md).

## Result

| Measure | Before | After |
| --- | --- | --- |
| Tests | 427 | 522 |
| Total coverage | 95.46% | 99.07% |
| Modules at 95% or less | 21 | 0 of 78 |
| Lowest module | not measured by the gate | 95.24% (`support_naming.py`) |
| `config_flow.py` | 95.4% | 100% |
| Form fields without a description | email, password, SIP server, gateway; device name in the reconfiguration form | none, in 17 locales |
| Setup fields and options in the six guides | partial | all |

The new tests exercise failures of the SIP connection, the receive loop, setup and cleanup, certificate renewal, the call journal and the exported support data. They found no defect in the integration.

## Limits

- Coverage shows which lines run, not that the behaviour is right on a real system. The tests simulate Home Assistant and the BTicino services.
- Five modules are below 96%: a small addition without tests can block the gate.
- The other documentation rules are still checked by keywords.
- The new texts have not been reviewed by native speakers.

## Not executed

Installation, HACS, Hassfest, SIP registration and gate opening.

## Redaction

The gateway identifier was replaced in the July runtime evidence and in the tests. Earlier commits already published still contain it.
