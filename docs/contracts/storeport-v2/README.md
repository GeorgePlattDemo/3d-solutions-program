# StorePort v2

Program-owned specification for the interface between User-1 and independently configured Store nodes.

## Status

- Version: 2.1.0 ([OpenAPI 3.1](openapi.yaml))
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

The same conformance cases must pass against independently configured Store nodes. Store One and [Store Two's working local two-yard exchange](https://github.com/GeorgePlattDemo/Store-2/blob/main/verify.mjs) demonstrate that one customer-defined work package can be evaluated independently against each Store's own stock, registered capabilities, prices and operating rules. The definition does not change to accommodate the supplier. Two yards demonstrate the interface, not a limit: additional Stores can participate through the same specification without rewriting User-1.

Local business data, inventory, capabilities, prices and supplier decisions remain in the Store repository.

## Wire profile

Version 2.1.0 corrects the 2.0.1 placeholders. The URL prefix stays `/v1`. The `authorized-work-v2` envelope carries selected `work-package-v2` records including requested and included labor and exclusions. Approval covers the SHA-256 of the exact UTF-8 JSON serialization of each disclosed package. Never reorder fields between approval and replay. The private record revision stays in User-1.

A `store-node-reply-v1` declares `StorePort-v2` and pairs each answer with its package digest in order. A supported budget alone grants no reservation. Acceptance requires the complete issued offer, the same actor and explicit consent. A business refusal can return HTTP 200. Only a bound reserved receipt counts as acceptance. A valid unchanged decision can be retried under the original offer ID. After edits or expiry use lookup only.

The [shared check](../../../tools/storeport.py) validates real HTTP exchanges on disposable yards, including refusal, recovery, actual part dimensions, operation placement, allocation and physical hold. Store One’s 1,431-cent commercial fixture and the separate frozen System bridge each have their own evidence. The 1,085-cent wood budget has a different scope.
