# Contract Governance

Automation doesn't inherit authority from competence. It earns permission to proceed through verification.

George Platt reviews changes to controlling definitions, requirements, reference results, conformance cases and protection rules. A changed reference requires the prior result, the proposed result and the reason for the difference in the pull request. Passing a revised test alone does not establish equivalence.

Definitions 2.0 has controlled since 26 December 2026. The [original release](https://github.com/GeorgePlattDemo/3d-solutions-program/blob/fae317fa0d639281f45a8a8a12307c1fa5174198/docs/DEFINITIONS.md) remains evidence at Git blob `67ef0b248ee6f9efceeae2ec671a02c987e9b2a5`. The current three-stage text and executable StorePort profile are pinned by [the conformance check](../../tools/storeport.py).

Program is the sole authority for common contract versions and shared meaning.

## Adopted versions

| Version | Location | Status |
|---------|----------|--------|
| store-contracts-1 (v1) | Preserved in Store One 20-runtime/contracts/ | Historical pin. Do not overwrite hashes or version labels. |
| StorePort 2.1.0 | docs/contracts/storeport-v2/ | Current approved specification for new work. |

## Rules

- No competing definitions.
- Local copies or generated artifacts must identify their exact adopted version and content identity.
- A consequential evaluator change must be attributable to a changed release identity.
- Historical pins are not altered to achieve a passing test.
- physicalRelease remains false. Software evidence is not physical manufacturing authority.
