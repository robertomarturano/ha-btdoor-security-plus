# ADR-0096 — Quality gate aligned with the official rules

## Status
Accepted — 24 December 2026.

## Context
The internal Gold gate accepted a total coverage above 95%, while the official rule asks for more than 95% in every module and 100% of `config_flow.py`. The checks on form fields and on their documentation looked only for a file or a few keywords. The gate passed with 21 modules at 95% or less, with form fields without a description and with setup fields missing from the guides.

## Decision
- `coverage_gate.py` passes only when the total and every module are above 95% and `config_flow.py` is at 100%. The report names the modules that fail.
- `config-flow` requires a description for every form field, in `strings.json` and in every locale.
- `docs-installation-parameters` and `docs-configuration-parameters` require every field and option, by its interface name, in the six complete user guides.
- An error test of the config flow removes the cause and completes the same flow.
- The other documentation rules are still checked by keywords: a passing result for them needs a human review.

## Consequences
A new module, field or option without tests, description or guide text blocks the gate. The assessment remains a self-assessment, not an official grade.
