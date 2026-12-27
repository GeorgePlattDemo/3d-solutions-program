# StorePort v2

Program-owned specification for the interface between User-1 and independently configured Store nodes.

## Status

- Version: 2.0.0
- Owner: 3d-solutions-program
- Historical v1 contract set remains pinned and is not overwritten.
- Implementations must identify the exact adopted version and content identity of any local copy.

## Coverage

- Selective disclosure and work-package revision
- Identified supplier response, supported scope, refusals and price basis
- Offer identity, supplier identity, terms, scope, amount and expiry
- Explicit acceptance, idempotent reservation and receipt
- Lookup-only recovery and changed or expired offers
- No physical execution authority (`physicalRelease` remains false)

## Conformance

The same conformance cases must pass against independently configured Store One instances. A future Store Two participates by implementing this specification; User-1 is not rewritten.

Local business data, inventory, capabilities, prices and supplier decisions remain in the Store repository.
