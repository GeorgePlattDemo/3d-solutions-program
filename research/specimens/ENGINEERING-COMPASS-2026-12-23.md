# Scan-to-Build engineering compass

23 December 2026. Proposed for owner review.

This document does not edit a repository, open a branch, or authorize a merge. It records what was read, what was re-executed, and what remains a specimen. Documentation here explains the software. It does not replace it.

Classification, used exactly:

| Word | Means |
| --- | --- |
| specified | A governing document requires it. |
| implemented | Current source on the named revision contains the path. |
| observed under test | This review, or a named evidence file, ran it and recorded the result. |
| modeled | A declared synthetic stock, price, slot, or sandbox. Not a live yard. |
| proposed | Named as future work. No claim that it runs. |
| externally verified | A party outside these repositories confirmed it. None of the software paths below are. |
| not verified | Not run, skipped, or outside the assertion that did run. |

A green test never promotes a modeled fact to a live one.

## 1. Custody at this inspection

No repository file was modified. Both local working trees were clean before and after the checks below. Remote heads match the local review commits. Neither pull request is merged.

| Repository | Branch read | Full HEAD | `main` | Working tree |
| --- | --- | --- | --- | --- |
| [user-1](https://github.com/GeorgePlattDemo/user-1) | `review/vertical-slice-2` | `0d014d0356355cff67f1e148c000ff8ec3ffda70` | `74365cb97f0c7c0a06adfb690d4bc8d4b456a3b2` | clean |
| [store-one](https://github.com/GeorgePlattDemo/store-one) | `review/vertical-slice-2` | `990f2b19d713554f771ad94bba729c4a71b2cf74` | `dd39b15956e522d5cfe79041f291e0fdc90afb54` | clean |
| [new-system](https://github.com/GeorgePlattDemo/new-system) | `main` | `d2686cd01a52fa1c14a8cc03eed220e63832a294` | same | clean shallow clone |
| [store-zero](https://github.com/GeorgePlattDemo/store-zero) | `main` | `bd34a8b548832396c6810459f68a2663b87a7aaf` | same | clean shallow clone |
| [3d-solutions-program](https://github.com/GeorgePlattDemo/3d-solutions-program) | `main` | `77d59b5aaf8cdc6036258aaccf998ce68fe6ac58` | same | clean shallow clone |

Pull requests, confirmed open on 23 December 2026:

| PR | State | Mergeable | Head | Checks |
| --- | --- | --- | --- | --- |
| [user-1 #12](https://github.com/GeorgePlattDemo/user-1/pull/12) | OPEN | CLEAN | `0d014d0356355cff67f1e148c000ff8ec3ffda70` | no checks reported |
| [store-one #14](https://github.com/GeorgePlattDemo/store-one/pull/14) | OPEN | CLEAN | `990f2b19d713554f771ad94bba729c4a71b2cf74` | StorePort contract pass |

Do not treat either PR as `main`. Root README blobs are unchanged from `main` (`user-1` `582028f429e751edd6db763f20b83c8fa56fc78e`, `store-one` `59a6c1e03094ba6e1bcd5ef5d256ce4546dd836e`).

Runtime used for the checks this review actually ran: Node `v22.24.0`.

### What this review ran

| Check | Result |
| --- | --- |
| Store One source-register blobs against current Program, System, and Store Zero `main` | 15 of 15 byte-identical. See §2. |
| User-1 `DEFINITIONS.md` against Store One and System | byte-identical, blob `8c9ecaae571b9063415ad3e425cda546d83649f8` |
| Canonical JSON pins versus `20-runtime/data/MANIFEST.json` on `990f2b19` | match. File-byte hashes do not. See §5.1. |
| `38-integration/yard.test.mjs` — “separate Node client uses System session and manifest”, `SYSTEM_ROOT` unset | not re-run; the test is skipped by source when the variable is absent |
| Same test, `SYSTEM_ROOT` = shallow `new-system` `main` **without** `node_modules` | **fail.** `ERR_MODULE_NOT_FOUND` for `@noble/hashes` from `src/system/hash.ts` |
| Same test after `npm install --ignore-scripts` in that temporary clone only | **pass.** One answer captured in §5.3. |
| Patent files against `store-zero/docs/patents/SHA256SUMS.txt` | both OK |
| user-1 `npm test`, store-one `npm test`, rehearsals, cluster suite | **not verified this review.** Counts in [VERTICAL-SLICE-2.md](https://github.com/GeorgePlattDemo/store-one/blob/review/vertical-slice-2/04-evidence/VERTICAL-SLICE-2.md) stand as that file’s 23 December recording, not as a second execution |

## 2. What is already preserved

Store One’s source register at `02-governance/README.md` on `990f2b19` pins fifteen files. Each local blob matches the register and the file bytes on the source repository’s current `main`:

| Local path | Blob | Source HEAD |
| --- | --- | --- |
| `01-definitions/DEFINITIONS.md` | `8c9ecaae571b9063415ad3e425cda546d83649f8` | new-system `d2686cd0` |
| `02-governance/01-3d-solutions-program/AGENTS.md` | `1bd3059183d775073bca11507d0d1fa819af3478` | program `77d59b5a` |
| `02-governance/02-new-system/AGENTS.md` | `3a1dcbdb0cd78dbb45580463f0b2d2c7c5346b95` | new-system `d2686cd0` |
| `02-governance/03-store-zero/AGENTS.md` | `a185961cfe8a218217381eb8fd0b8ff7d258d344` | store-zero `bd34a8b5` |
| `03-specifications/STB-REVISED-IMPLEMENTATION-PLAN.md` | `f4155b2cbc5290e9d455019f20b9f92ccc640620` | new-system `d2686cd0` |
| `03-specifications/STORE-NODE-SPECIFICATION.md` | `474b6b170beeff9ddb72b13e765c4485f987c0f3` | store-zero `bd34a8b5` |
| `03-specifications/STB-Service-Crosswalk.csv` | `dd02126abccdc4dd27ea0426038485165361ce15` | store-zero `bd34a8b5` |
| `03-specifications/STORE-ZERO-SPECIFICATION.md` | `40cc14482332d0b8f1c0445134e19218eea4b13b` | store-zero `bd34a8b5` |
| `03-specifications/AI-ASSISTED-INTAKE.md` | `d64c3012990dfdf9036281ac0fa11dbc5874c793` | new-system `d2686cd0` |
| `03-specifications/commercial-sequence-template.md` | `68a4709eeff4acc166b754dd178957bc3d101f5a` | new-system `d2686cd0` |
| `03-specifications/SYSTEM-MASTER.md` | `b8bf7b0789eb53b90a769feebd41b188f6a07d34` | new-system `d2686cd0` |
| `03-specifications/STORE-ZERO-MASTER.md` | `6caee15e44de7e3d579998e67f4b16b585dbfe8e` | store-zero `bd34a8b5` |
| `03-specifications/SUPERVISED-LABORATORY-CELL-TRIAL.md` | `c014fca369e1f4a83b14317eea0ed29f57620228` | program `77d59b5a` |
| `04-evidence/EVIDENCE.md` | `17c329f030069aac69213304751f37729e505535` | program `77d59b5a` |
| `04-evidence/PROJECT-1-CURRENT-DIGITAL-MANUFACTURING-PROOF.md` | `6e4eba3498b89857963113c28bb6f82bc4ac2631` | store-zero `bd34a8b5` |

User-1’s register (`02-governance/README.md`) carries the same Program, System, and Store Zero `AGENTS.md` bytes, the same `DEFINITIONS.md`, and the same intake specification. Its evaluation copy of the alcove study is blob `4e2ef708c949063f3fafe9ff5657ec97e5d8a7d2`.

`01-definitions/STATUS-AND-REFUSALS.md` is **not** byte-identical. The only difference is the cross-link block: each repository points its own narrative and skills inward and the other repository outward. Vocabulary is not forked. User-1 blob `fff51f3e742870e4fcc110ebc9fa463fd34655fb`. Store One blob `0c5eadfe9db404a8e7b4f04513ef2b72f71e5d0d`.

Patent originals in Store Zero match their recorded sums: `US9720401B2.pdf` `d6ff401ee0a60720c0d8b9819a0f828e15036deee1882da06dab7282da0311a4`, `US10768609B2.pdf` `3fd23f9dab7419098162836af25257d2736771bf27196824ad972b479a02b092`. They were not opened as text and were not changed.

### Authority, unchanged

| Owner | Keeps | Does not keep |
| --- | --- | --- |
| Program | Why, evidence limits, economics, the supervised-trial question | Job meaning, a price, a machine release |
| System | Shared meaning (`docs/DEFINITIONS.md`), the customer definition, the manifest, the decision record | Stock, Q, a second price engine |
| User-1 | The owner’s home context, facts, consent, package identity | A second definition of the job, a Store answer |
| Store | That supplier’s stock, capability, plan, answer, refusal | Rewriting the demand to become supportable |
| Helper | Advice, questions, tool calls the owner already can make by hand | Prices, species changes, verification, consent |
| Operator / qualified professional | Safety, inspection, release | Anything a test can grant |

System’s published Store pin is still Store Zero, not Store One:

- `src/system/store-candidate.ts` `inspectedCommit` `10d36c09ff6e0dac3c098a004821efea81a2b58d` (commit date 2026-10-17, message “Complete Store front door while preserving manufacturing and evidence authority”)
- `public/live/stb-store-runtime.json` `storePin` the same commit
- Protocol `STORE-ZERO-REQUEST-2`
- GitHub compare of that pin to store-zero `main` `bd34a8b5`: **diverged**, main ahead 6, behind 1

That divergence is a held pin, not a defect to fast-forward. A document update cannot repin it.

### Entry points

User-1 has a root [AGENTS.md](https://github.com/GeorgePlattDemo/user-1/blob/review/vertical-slice-2/AGENTS.md). It applies the twelve shared rules and points at User-1 responsibilities. It does not replace `02-governance/`.

Store One has **no root `AGENTS.md`**. The twelve shared rules are present only as archived copies under `02-governance/`, each still speaking for its original repository. The public root README does not link `02-governance/README.md`. A future agent can miss the register and write a second rule set. That is an entry gap, not a missing constitution. The constitution is the register.

### Plan versus current status

Keep both. Do not edit the plan so that it pretends the later tests were always done.

| Document | What it still says | What is now also true | What is still not true |
| --- | --- | --- | --- |
| `store-one/05-integration/README.md` | “The checks below are planned and unrun.” Rows 1–12, proposed contracts N-C1–N-C6. | Vertical Slice 2, on the open PR only, records a narrower local fan-out, refusals, and modeled service slots. This review additionally ran one System-session yard quote. | No row 1–12 is closed. No live yard, payment, or machine. |
| `store-one/06-participation/README.md` | “Store 1 results are still to be produced.” Recipients are unfilled roles. | The four participation levels exist in code on the review branch and are exercised in the Slice 2 recording. | No wood scientist, yard, or educator has accepted an assignment. |
| `04-evidence/VERTICAL-SLICE-2.md` | Records modeled answers and the commands that produced them. States the System bridge was not run. | Accurate for that recording. This review afterwards did run the bridge. The evidence file does not yet say so, and it should not be silently rewritten to erase the earlier “not run” sentence. | It is not a completion register for N1–N11. |
| `docs/STB-REVISED-IMPLEMENTATION-PLAN.md` | 12 December 2026. Documentation only. No implementation authority. Completion-register example is “Awaiting execution / Unverified.” | The file is still that plan, byte-identical on System `main` and in Store One. | Accepting the plan did not implement A-I through N-VIII. |
| Program `EVIDENCE.md` | Reviewed basis inside the file is Program `a62e752f`, System `19a81649`, Store `23837902`. Those are not today’s branch heads. | The file on today’s Program `main` is still that text, blob `17c329f0`. | Current `main` SHAs are not the specimen identity printed in the evidence. |

## 3. The one path a new contributor can walk

There are two reproducible software paths. They are not the same path. Neither one updates the home record with a provider outcome.

### Path A — owner package to four local nodes

**Specified** as a whole-of-home comparison with `NO_MERGE_NO_AVERAGE`. **Implemented** on the two review HEADs. **Observed under test** only in `04-evidence/VERTICAL-SLICE-2.md` (user-1 `npm test` 28 pass; store-one runtime 79 pass; yard + manufacturing 30 pass, 1 skipped). **Not verified** again in this review.

Reproduce only as that file states: check the two review branches out as siblings, and name the Store directory `store-one-main`. Node 22. Do not point `SYSTEM_ROOT` at a fake tree. Prices on this path are `priceBasis: MODELED`.

What that recording shows, and this review did not re-measure:

- One export, packages `home-1:0` through `home-1:5`, dispatched to yard-full, yard-cut, yard-quote, and yard-service.
- Reference-cell alcove refused `OPERATION_NOT_REGISTERED` (`MILL_LONGITUDINAL_PROFILE`). Select-profile, using modeled SKU `S1-PINE-1X8-120-001`, answered `SUPPORTABLE` at $29.70.
- Deck stayed pine and was refused `MATERIAL_NOT_IN_CATALOG`. No species swap.
- Quote-only accept refused `ADMIN_HOLD`.
- Service node refused an SPF or pine board with `substitution=refused`.
- Window $650 and door $1250 are ProVia-language sandbox answers. `liveApi: false` in `manufacturer-connections-v1.json`.
- Assembly $85, modeled slot count 4. A fifth quote and accept returned `STOCK_UNAVAILABLE`. Not a crew calendar.
- An unreachable node returned `ok: false` and no invented price.
- Hall measurement save wrote an owner-checked fact. It did not verify the room.

### Path B — System session into the Store One yard quote

**Implemented** at `store-one/25-network/system-bridge.mjs`. It imports `new-system/src/system/session.ts` and never the pinned Store Zero interpreter. **Observed under test** in this review, once, after dependencies were installed in a temporary clone.

Captured answer (identifiers that are random are not pins):

```json
{"state":"QUOTED","manufacturing":10.31,"totalCents":1431,"issues":[]}
```

The demand object inside the session body was equal to `38-integration/system-brace.json`’s demand (`USER_DEFINED_BOARD_V1`, saw angle 30). The full body was not equal, because `requestId` is fresh. The yard test’s own brace inquiry also expects customer `total` 1431 and audit manufacturing 1031 cents. So this pass shows: session inputs `species=spf`, `partLengthIn=16`, `sawAngleDeg=30` produce that fixture’s demand, and the **36-api yard quote** prices it as Q **$10.31** and customer total **1431 cents**.

That 1431 is not the Vertical Slice 2 adapter price. Path A’s yard-full answer for `home-1:0` is a StorePort modeled **$14.31**. Same digits, different engine, different unit, different envelope. Do not average them and do not “correct” either figure so they match.

Path B did not call `acceptCurrent`. It did not write a home record. It is not the published UI, not Railway, and not Store Zero pin `10d36c09`.

### What is still a specimen, or broken as a single chain

| Connection | State |
| --- | --- |
| Published System UI → pinned Store Zero → simulated acceptance → virtual replay | Specified and claimed by Program evidence for an older reviewed trio of SHAs. Not re-executed here. Physical admission remains blocked. |
| User-1 home record → System `session.ts` | Not connected. Parallel definitions of a brace. |
| System `session.ts` → four-node StorePort fan-out | Not connected. The bridge posts `/v1/requests` on the yard server, not `/v1/store-answer`. |
| Store answer → home record | Not connected. `/v1/home-1/accept` returns the node body and does not append a fact. |
| Accepted packet → inspection → closeout | Specified as later and separate. Demo checkout is simulated. Not verified. |
| File-byte identity of `catalog.json` / `stock.json` | Fails a `sha256sum` reading. Passes the generator’s canonical-JSON reading. See §5.1. |
| Official bridge with only `SYSTEM_ROOT` set | Fails closed if `new-system/node_modules` is absent. |

## 4. Handoff matrices

### Chain 1 — Idea to closeout

Governing trail, System `docs/DEFINITIONS.md` “Trail”: Idea is unnumbered; then Intent, the bench, the Store answers, your call, we cut it, pick up and build. “We cut it” and pickup are labeled simulated in the current application behavior. Program inspection is a different, later chain.

| Handoff | Input | Output | Party | Governing document | Implementation | Evidence | Missing | Next test |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Idea → Intent | Unnumbered intake, owner words | A candidate the owner activates | System for the public trail; User-1 for the local table | `DEFINITIONS.md` Trail; User-1 `02-governance/README.md` “Activate” | System published UI, not re-opened here. User-1 local checkpoint has no authentication. | not verified this review | User-1 says “Open System separately. No automatic handoff.” | One manual pass on `system-build-current.html` recorded against `d2686cd0`, not a new UI |
| Intent → Bench | Confirmed scope and controls | A revision the bench can operate | System | `DEFINITIONS.md`; `AI-ASSISTED-INTAKE.md` A4–A6 | Published System pages. Plan rows B-I–B-V still “stop before” persistence and dispatch. | not verified this review | Plan completion register still “Unverified” | Do not start B-I from this map |
| Bench → defined job | Revision | Independent manifest and demand | System | `DEFINITIONS.md` requirement conservation; System `AGENTS.md` chain | `compile.ts`, `manifest.ts`, `session.ts` `beginInquiry` | Path B observed the brace demand equal the yard fixture. The manifest’s job id was not pinned. | User-1 `work-package-v1` is a second envelope | Field-by-field diff of `home-1:0` against the session demand. Record differences. Do not merge. |
| Defined job → Store answer | Demand or work package | Attributed quote or refusal | Store | Store `AGENTS.md`; `STORE-NODE-SPECIFICATION.md` | Path B: `36-api`. Path A: `node-answer.mjs` StorePort. Published path: Store Zero server at the pin. | Path B observed. Path A recorded, not re-run. Store Zero not contacted. | Three engines. System pin still Store Zero. | The non-equivalence check in §7 |
| Answer → simulated acceptance | Current answer for that revision and receipt | Decision record, or a refusal to accept | System for `acceptCurrent`; the yard for commercial events; the node for `/v1/store-accept` | `DEFINITIONS.md` “Your call”; `commercial-sequence-template.md`; `session.ts` `acceptCurrent` | Implemented in session and in the yard. User-1 posts one package index to one node. | Yard test source refuses the system role (`PERMISSION_DENIED`). Quote-only `ADMIN_HOLD` is recorded in Slice 2, not re-run. `acceptCurrent` not called on Path B. | Acceptance is not written back to the home twin | One accept of the Path B quote that stops before payment and asserts `ACCEPTED_SIMULATED` only |
| Acceptance → inspection / closeout | Accepted packet | Inspected component, or a blocked release | Operator; Program for the trial method | `EVIDENCE.md` “before the evidence changes category”; `SUPERVISED-LABORATORY-CELL-TRIAL.md` | Demo pickup is simulated. `physicalAuthority: false` on the Store candidate. | Historical and current proofs say predicted occupancy only. not verified as physical work | No commissioned controller, no Cycle Start | None in software. A trial needs a separate authority. |

### Chain 2 — Forest to remnant

| Handoff | Input | Output | Party | Governing document | Implementation | Evidence | Missing | Next test |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Forest / log → mill / board | A real source leg | Board identity, distance, mass | Program states the question. No repository owns a mill feed. | `EVIDENCE.md` carbon-miles ledger | none | Published studies in that file are external citations, not this system’s shipments. | No mill record | Do not invent a Greensboro log |
| Mill → yard inventory | A received tally | On-hand parent stock | Store | Store One README; `20-runtime/data/stock.json` note | Modeled catalog, 258 items. Stock note: “Declared on-hand figures only. Not physical counts.” | Canonical pin matches the manifest. Select-profile SKU is modeled. | No supplier invoice, no moisture, no grade certificate | Keep the modeled label on the SKU. Do not replace it with a live count in a test |
| Yard → registered local processing | Eligible parent plus required operations | Plan, or a named refusal | Store | `STORE-ZERO-MASTER.md`; participation levels | Store Zero machine registration for the pinned proof. Store One `participation.mjs` allows only `CROSSCUT`, `RIP`, `MITER_LIMITED` on `STOCK_AND_CUT`. | Slice 2 recording: profile refused on the reference cell; spot refused on the cut node | Registered capability is not a qualified machine | Re-run only the existing refusal assertions. Do not add an operation to make the alcove pass |
| Processing → home / component | The answer | A component the home can point at | User-1 holds the request. Store holds the answer. | `work-package.mjs`; `DEFINITIONS.md` | Packages name species, operations, and exclusions. They do not receive a cut part back. | Slice 2 answers are quotes and refusals | No returned geometry, no installed component | None until an answer can be stored as a fact with its own status |
| Remnant / reuse | Offcut | Credit, reuse, or disposal | Store, later the home | `DEFINITIONS.md` Offcut; `EVIDENCE.md` | Evidence states Store does not credit a hypothetical remnant | Modeled assumption in the two-brace proof | No remnant ledger | Leave it uncredited. A credit would be a new economic policy (plan N-E), not a Slice 2 fix |

### Chain 3 — Home record to updated home record

| Handoff | Input | Output | Party | Governing document | Implementation | Evidence | Missing | Next test |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Home / land → space | Owner-entered or seeded facts | Rooms, openings, parcel facts | User-1 | `04-home/twin.mjs`; custody README | Seeded fictional “14 Fictional Ridge, Greensboro, NC”, parcel `NC-FICTION-014`. SQLite twin. | Slice 2: hall save, source `Owner entry`, status `Owner checked`. not re-run | Not a deed, not a survey | Keep the fictional label. Never replace it with a real address in Git |
| Space → recurring evidence | A measurement | A fact with source, date, status | User-1 | `DEFINITIONS.md` status vocabulary; intake skill | `saveRoom` / `saveOpening` append facts. Status is not promoted to Measured or Store-provided. | Recorded in Slice 2 | No third-party measure | Assert the saved status remains `Owner checked` |
| Evidence → need → possible project | Facts and owner words | A local project at Idea | User-1, then System if the owner opens it | User-1 governance transfer table; Helper skill | Local projects in the seed. Helper fallback can load and export. | Slice 2 helper test, no model key. not re-run | No automatic handoff into System Intent | Helper off and helper on must show the same holds |
| Project → provider response | Export | One answer per node | User-1 routes. Each Store answers. | `VERTICAL-SLICE-2.md`; `store-consumer.mjs` | `POST /v1/home-1/fanout` uses the server’s node list. Comparison has no combined total. | Recorded, not re-run | The HTTP body is the whole export, not a per-node subset. See §5.4. The route also accepts a caller-supplied `packages` or `twin` body. | Packet-scope test in §7 |
| Response → verified outcome | Quote or refusal | Inspection against the agreed scope | Qualified person | `EVIDENCE.md`; skill closeout sections | not implemented | not verified | No site visit, no field return from a real installer | Do not mark W-014 resolved in fixtures |
| Outcome → updated home record | A verified result | A new fact, distinct from the request | User-1 | Skill: do not infer consent or completion | Accept handler returns JSON and does not call `facts.push` | source-level reading of `server.mjs` on `0d014d03`. The write-back was not executed because there is no write. | The chain stops at the HTTP response | A test that accept leaves the fact list unchanged, until the owner authorizes a fact with an explicit status |

### Chain 4 — Skills to outcome

| Handoff | Input | Output | Party | Governing document | Implementation | Evidence | Missing | Next test |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Skills / trades → credentials and scope | Trade notes | A bounded permission, or a hold | The tradesperson; User-1 only stores guidance | `skills/README.md`; `06-participation/README.md` | Six local pages. They say they are not measurements, not code compliance, and not authorization. | Rehearsal scripts are recorded in Slice 2 (gate exit 0, sharing 7 ok, regional 11 ok). not re-run | No license, no insurer, no named person | Do not add a credential field to make the table look full |
| Credentials → provider capability | What that provider will actually do | Participation level and registered operations | Store | `participation.mjs`; N9 crosswalk | Five levels. Crosswalk is a derived export, not installed service support (plan §7). | Slice 2 level behavior recorded | N9 rows are not individually evidenced | One service id at a time, only with a cited N9 row |
| Capability → owner choice | Side-by-side answers | The owner’s selection | Owner. Helper may point. | `helper.mjs`; `DEFINITIONS.md` “Your call” | Fallback maps the word “accept” to `accept_node_offer`. It does not price. | Recorded with no model key | A live model was not used. Prompt text is not a decision. | Repeat with guidance off |
| Choice → work evidence | The selected offer | Photos, measurements, the person’s record | Operator | Program trial steps 2–3 | not implemented | not verified | — | Stop |
| Evidence → outcome | Inspection | Closed or refused work | Qualified person | `EVIDENCE.md` decision standard | not implemented | not verified | “NO BLOOD ON WOOD” still governs | Stop |

### Reverse flow — unmet need back to yards, mills, educators, researchers

Specified as separate and authorized, or not specified as a feed at all.

| Possible reader | What the documents allow | What the software does | Status |
| --- | --- | --- | --- |
| Yard considering a new operation | Program’s proposed capability-impact engine: score rejected work against a hypothetical added tool. “No such service is represented here as operational.” Tomorrow’s machine must not appear as today’s offer. | No corpus export | proposed |
| Mill / forestry | `EVIDENCE.md` asks for a route ledger before any avoided-miles claim | No shipment ledger | specified as a method, not implemented |
| Workforce educator | `06-participation` study-coordinator row: elapsed time, abandoned requests, skills, income. “Distinguish proposed roles from commitments.” No institution has accepted. | No anonymized extract | proposed |
| Researcher | Intake skill outcome contract: invite once, price-only or outcome-only, fictional rehearsals. “A job request, saved preference or payment cannot authorize publication.” | `07-sharing-rehearsal.py` checks in-memory preview bytes. User-1 preferences default private. No aggregation token. | rehearsal specified and recorded; a real aggregate feed is not verified and is not authorized by this map |
| Another supplier | Independent answer, not a blended price | Fan-out returns attributed nodes. `combinedTotalUsd` asserted absent in the Slice 2 offline test. | implemented; observed only in that recording |

## 5. Inspections requested by name

### 5.1 Manifest and hash

On store-one `990f2b19`, `20-runtime/data/MANIFEST.json` (`generatedAt` `2026-12-23T07:36:12.750Z`, `itemCount` 258):

| Identity | Value | Matches current catalog/stock objects? |
| --- | --- | --- |
| `catalogHash` via `catalogPin` (object minus `generatedAt`) | `sha256:f3320df000f8c0cdbdc0fd6fddfbbdc95e3c8a3f4d2a7e567a09c27fcdb79709` | yes |
| `files["catalog.json"]` via `JSON.stringify` of the parsed catalog | `sha256:4dd7568d44f87df17dbc8cd4d69b90cd490744da1a05ab3aaa899b309dd9f067` | yes |
| `files["stock.json"]` via `JSON.stringify` of the parsed stock | `sha256:b0c7532f01535119af60cdde1ee1b815c93908f2bcb2c5347b93625f9606d11d` | yes |
| File bytes of pretty-printed `catalog.json` | `sha256:20b0ead9d9f326531a4947d341e93456a68445705dc84ccaf22c07b28a4ddf1e` | no, and not expected by `generate-catalog.mjs` |
| File bytes of pretty-printed `stock.json` | `sha256:42a2b03a6162a9be45e5ff40d80116b472e4d3dae235ac54f63b6613eeb3c3df` | no, same reason |

`generate-catalog.mjs` hashes the in-memory objects, then writes the files with indentation and a trailing newline. The manifest keys are named like filenames. A `sha256sum` of the files therefore looks like drift. The commercial content has not drifted from this manifest. Adapter answers in the Slice 2 recording carry `catalogHash` / stock pin, not the file-byte hash. Vertical Slice 2’s warning — do not treat the manifest file entries as proof of the current file bytes — remains correct. The further inference “the catalog content no longer matches the manifest” is not correct on this commit.

Do not regenerate the catalog to “repair” this. Regeneration would change `generatedAt` and can move modeled answers.

Stock file note, read from the parsed object: “Declared on-hand figures only. Not physical counts.” Modeled.

### 5.2 Repository coupling

| Coupling | Where | Consequence |
| --- | --- | --- |
| Sibling directory must be named `store-one-main` | `VERTICAL-SLICE-2.md` reproduce block; user-1 `start-cluster.mjs` | A checkout named `store-one` does not satisfy Path A |
| Verification README still says `../store-one/...` | `user-1/05-verification/README.md` window `cmp` | A second, conflicting sibling name |
| Optional envelope import | `store-one/20-runtime/system/wood-http.mjs` and `window-http.mjs` | Loads `../user-1-main/04-home/envelope.mjs` when present; otherwise keeps the non-envelope checks. Recorded, not re-run here. |
| Bridge imports System TypeScript directly | `25-network/system-bridge.mjs` | Requires Node’s type stripper plus System’s installed dependencies. A bare `SYSTEM_ROOT` is not enough. |
| User-1 verification prose says “Use Node 24” | `05-verification/README.md` | `package.json` says `>=22`. This review and both workflow pins used 22. The prose was not changed. |

### 5.3 Official System bridge

| Condition | Result | Class |
| --- | --- | --- |
| `SYSTEM_ROOT` unset | Test declares itself skipped | not verified (by design of that test) |
| Real `new-system` `main` without installed packages | Fail, `@noble/hashes` missing | observed under test, this review |
| Same tree after `npm install --ignore-scripts` in `/tmp` only | Pass. State `QUOTED`, manufacturing `10.31`, `totalCents` `1431`, `issues` `[]`. Demand equals the brace fixture. | observed under test, this review |
| Published Railway app, Store Zero health, browser five jobs | not run | not verified |
| `acceptCurrent`, evidence, lowering | not called | not verified |

The bridge is no longer “missing code.” It is an opt-in local quote of one brace into Store One’s yard API. Slice 2 was right to mark it not run in that recording. This review does not edit that sentence in place.

### 5.4 Scoped disclosure

Specified: the homeowner controls each disclosure. A job request does not authorize publication. Preferences start private. No aggregation token.

Implemented transmission, read from `0d014d03` and `990f2b19`:

- `twin.export` returns `{ twin, packages, specSummary }`.
- `fanOutWorkPackage` posts that entire JSON to every node’s `/v1/store-answer`.
- The seeded twin includes the fictional address and parcel id.
- `packagesOf` answers from `body.packages` only. The node does not need `twin` to price.
- Each package copies measurements for its own keys, plus the whole `project.notes` object. That is narrower than the full record, and it is not what the wire sends.
- Specialty connector text says no customer data is attached to reference links. The fan-out body is a different path and does not honor that sentence.
- ProVia sandbox text says the dealer access code is ignored and omitted. That is a modeled specialty rule, not a proof about the fan-out body.
- Guest promotion can return `CONSENT_OR_SCOPE_REQUIRED`. That gate was not re-executed.

This review did not capture a packet on the wire. The finding is from the current source. Class: specified one way, implemented another way, not observed under test as a withheld-field assertion.

`POST /v1/home-1/fanout` uses the server’s node list (a caller cannot swap nodes). It will use `message.packages` or `message.twin` instead of the stored export when the body contains either. The live UI sends `{}`, so the UI path uses the twin. The route itself is not closed.

### 5.5 Entity identity

| Name | Identity on the revisions read | Do not confuse with |
| --- | --- | --- |
| System’s inspected supplier | Store Zero `10d36c09`, protocol `STORE-ZERO-REQUEST-2` | store-zero `main` `bd34a8b5` (diverged) |
| Store One yard quote location | `21-interoperability/store.json` location `STORE-1`, “Greensboro • Yard 01”, origin “Simulated Greensboro branch” | A real Greensboro yard |
| Four review nodes | `yard-full`, `yard-cut`, `yard-quote`, `yard-service` on loopback ports in `connectors.json` | The yard server’s `STORE-1` location |
| Home owner | `home-1`, schema `user-1/home-1/v2` | System record schema `STB-SYSTEM-RECORD-2` |
| Package ids | `home-1:0` … `home-1:5` | System `requestId`, which changes every inquiry |
| Catalog pin | `sha256:f3320df0…` | File-byte hash `sha256:20b0ead9…` |

Wrong-supplier and cross-origin checks exist in `38-integration/yard.test.mjs` (`WRONG_SUPPLIER`, origin 403). They were not the test re-run here. Class for those assertions: implemented, not verified this review.

### 5.6 Quote acceptance

| Act | Where | What it commits | Class |
| --- | --- | --- | --- |
| Inquiry | Yard `quote` and StorePort evaluate | No stock, in the yard tests’ own description | implemented; the “takes nothing” test was not re-run |
| System-role accept | Yard client | `PERMISSION_DENIED` in source of the role test | implemented; not re-run |
| `acceptCurrent` | `session.ts` | `ACCEPTED_SIMULATED` only when the answer is current for that revision and receipt. Duplicate receipt returns `ALREADY_ACCEPTED`. | implemented; not observed this review |
| Quote-only node | participation / Slice 2 | `ADMIN_HOLD` on accept | recorded, not re-run |
| Service slot | `23-persistence` | Modeled decrement, then `STOCK_UNAVAILABLE` | recorded, modeled, not re-run |
| User-1 accept | `server.mjs` | HTTP to `/v1/store-accept`. No home-record write. No payment. | implemented; not re-run |
| Demo checkout | System `DEFINITIONS.md` current behavior | Simulated capture. `physicalAuthority` false. | specified as simulated; not re-run |
| Live payment or order | — | — | not implemented; plan §5.4 reserves it |

## 6. Conflicts, unknowns, required approvals

Conflicts to leave visible:

1. Path A’s $14.31 StorePort brace and Path B’s $10.31 / 1431-cent yard brace are both in the tree. They are not one price.
2. `05-integration/README.md` still says every integration check is planned and unrun. Slice 2 and this bridge run are later, narrower observations. Neither cancels the other.
3. Manifest filenames do not hash as files. Canonical content hashes do match.
4. Two sibling directory names: `store-one-main` and `store-one`.
5. User-1 verification prose says Node 24; engines and the workflows say 22.
6. `EVIDENCE.md` snapshot SHAs are not today’s `main` SHAs. Today’s `main` still contains that older identity on purpose.
7. System pin `10d36c09` and store-zero `main` have diverged. Do not repin from this review.
8. Fan-out posts the home twin. The answer function ignores it. Disclosure text and the wire disagree.
9. `STATUS-AND-REFUSALS.md` cross-links differ by repository. Definitions do not.

Unknowns, not guessed:

- Whether the published Railway process is `d2686cd0`, and whether its live Store health is `10d36c09`. Not requested to be probed, and a link is not a fresh response.
- The one commit by which store-zero `main` is “behind” the pin. Compare API only. Not inspected.
- Whether CI’s StorePort job on PR 14 executed the Slice 2 capacity file or only the contract suite. The check name passed. The log was not read.
- Any real yard, mill, crew, ProVia credential, or homeowner. None are in these trees, and none should be added to close a row.

Approvals required before any edit. This compass is not that approval.

- A root Store One pointer file. It must not create a second rule set. It may only point at `02-governance/README.md` and repeat that those archived `AGENTS.md` files still govern their original repositories.
- Any change to a root README, any `AGENTS.md`, or a pinned blob in the source register.
- Any regeneration of `catalog.json`, `stock.json`, or `MANIFEST.json`.
- Any repin of `STORE_CANDIDATE` or `stb-store-runtime.json`.
- Any merge of PR #12 or PR #14.
- Any write of a provider answer into the home record.
- Any narrowing of the fan-out body.
- Any live commercial, OEM, or machine call.

## 7. Three smallest next experiments

Each one is a check a contributor can run. None of them adds a supplier, a price, a model, or a machine. None is authorized by this document.

### 1. Lock the manifest identities apart

Add a read-only assertion beside the existing runtime tests. It should compute four values and fail only if the first three move: `catalogPin`, canonical `JSON.stringify` catalog, canonical stock, and the file-byte hashes printed as informational. Expected result on `990f2b19`: the three canonical values equal `MANIFEST.json`, and the file-byte values equal `20b0ead9…` and `42a2b03a…`. Do not rewrite the files to force `sha256sum` to match. What it changes for the next person: a catalog edit fails the pin, and a whitespace-only rewrite is visible instead of looking like a corrupt manifest.

### 2. Lock the fan-out body, then decide

First test, no behavior change: post the seeded export through `fanOutWorkPackage` to a loopback recorder and assert the body contains `twin.record.facts` for “Property address” and also contains `packages` of length 6. That makes the current disclosure observable. Second change, only after a separate approval: post `packages` only, and assert the four-node statuses, refusal codes, and pins from the Slice 2 recording do not move. If they move, the nodes were depending on the home record and that dependency must be named, not papered over.

### 3. Lock the two brace answers as not equal

One test with `SYSTEM_ROOT` set to a real System checkout that has its dependencies:

- session demand deep-equals `scenarios.brace` demand
- yard `totalCents` is 1431 and manufacturing Q is 10.31
- the StorePort answer for package `home-1:0` is the recorded modeled $14.31 with its catalog pin
- the test fails if anyone asserts those amounts equal

What it changes: a future “fix the price” edit cannot land quietly. The home package and the System job remain separate until an owner decides they are one definition.

## 8. What not to do next

Do not merge the open PRs to make the map look finished. Do not rewrite `05-integration/README.md` so that “planned and unrun” disappears. Do not add a second planner, a blended price, Store Five, or a live Greensboro inventory. Do not treat Path B’s pass as proof of the published System, of payment, or of a cut part.

The map is usable if a contributor can start at Store One `02-governance/README.md`, run Path A from `VERTICAL-SLICE-2.md`, and run Path B only as the single yard quote described in §5.3. Everything past those two walks is still a specimen or a refusal.
