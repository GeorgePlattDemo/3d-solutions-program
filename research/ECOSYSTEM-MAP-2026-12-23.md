# Engineering compass and ecosystem map

## Current architecture

The [three stages](../README.md#ecosystem-map) preserve the frozen System and Store Zero demonstration. [User-1](https://github.com/GeorgePlattDemo/user-1) owns one home record. Store One is the modeled independent yard. [Store Two](https://github.com/GeorgePlattDemo/Store-2/tree/7c3d941ba8e67977fb9e2da4a571f01d150cb522) runs the shared evaluator with its own fictional operating data. The same selected brace package can receive two offers and one simulated reservation. Deck fulfillment remains an offline illustration. Independent commercial network operation remains open.

Each supplier has its own address and identity. The common versioned StorePort contract carries the approved job and revision, never the home export. Each supplier evaluates its own stock, registered operations, capacity and commercial terms. A budget alone cannot be accepted. Selection binds the supplier, definition, offer, price, terms and expiry. A retry retrieves the same receipt. Physical release remains blocked. Reuse the same conformance tests before adding a provider. No network participant sets another participant’s prices.

## Historical evidence and open questions at the time

23 December 2026. This is a Program research document. It does not change a definition, a price, a Store pin, or a public README. Code elsewhere can be replaced. The relationships below are what a later implementation has to keep.

The earlier review, written before the capability and disclosure increments, is preserved unchanged as [ENGINEERING-COMPASS-2026-12-23.md](specimens/ENGINEERING-COMPASS-2026-12-23.md). Where that specimen and this page disagree, this page is the later status and the specimen is the earlier one. Neither is a specification.

## Status of the three increments

| Place | What was published | Commit |
| --- | --- | --- |
| [Store One PR 14](https://github.com/GeorgePlattDemo/store-one/pull/14) | Isolated registration of the existing far-edge profile, then disable. Evidence and the plan overlay. | `509256306a6b28f5b29a03c7bca73e34ba53d8a1` on `review/vertical-slice-2` |
| [User-1 PR 12](https://github.com/GeorgePlattDemo/user-1/pull/12) | Owner-confirmed disclosure, entity-bound measurements, one fictional utility comparison. | `d3bdf9ef9310e24793af1e22e1f97891875df976` on `review/vertical-slice-2` |
| System and Store Zero | Read only. Not changed by this map. | System `d2686cd01a52fa1c14a8cc03eed220e63832a294`. Store Zero `bd34a8b548832396c6810459f68a2663b87a7aaf`. |

Implementation detail lives in those repositories:

- [Store capability note](https://github.com/GeorgePlattDemo/store-one/blob/509256306a6b28f5b29a03c7bca73e34ba53d8a1/04-evidence/CAPABILITY-REGISTRATION-2026-12-23.md)
- [Store status overlay](https://github.com/GeorgePlattDemo/store-one/blob/509256306a6b28f5b29a03c7bca73e34ba53d8a1/04-evidence/STATUS-2026-12-23.md)
- [User-1 home status](https://github.com/GeorgePlattDemo/user-1/blob/d3bdf9ef9310e24793af1e22e1f97891875df976/04-home/STATUS-2026-12-23.md)
- [User-1 continuity specimen](https://github.com/GeorgePlattDemo/user-1/blob/d3bdf9ef9310e24793af1e22e1f97891875df976/04-home/CONTINUITY.md)

The code commits under those heads are `af50e8cc62111700c47986f1265860b3508f4679` in Store One and `63e3f0df41f791292557bbd82081833ff4034fd0` in User-1.

Publication run, Node v22.24.0, not a claim that GitHub Actions has finished:

| Check | Result |
| --- | --- |
| User-1 `npm test` | 31 pass, 0 fail |
| Intake gate rehearsal | exit 0 |
| Sharing rehearsal | 7 ok |
| Regional rehearsal | 11 ok |
| Store One `20-runtime` `npm test` | 84 pass, 0 fail |
| Manufacturing and yard tests, `SYSTEM_ROOT` set to a System checkout with dependencies installed | 31 pass, 0 fail |
| System bridge | `QUOTED`, manufacturing `10.31`, customer total `1431` cents, `issues` empty |

That 1431-cent System total is not the StorePort modeled brace of $14.31. Canonical manifest pins match `JSON.stringify` of the parsed objects. Raw indented file bytes differ by design and were not regenerated.

## Objective

Scan-to-Build is the entry point to an owner-controlled record of a home. Information moves before material. The owner defines a need once and does not redraw it, buy a CAD seat, or re-explain it to every supplier. A yard answers from its own stock, registered capability, rates, and constraints. The helper can explain, compare, and prepare a disclosure. It does not price the work, choose the seller, or spend the owner's money.

The public question is whether registered local processing, fed by a stable home record, can keep more of the value of ordinary woodwork near the forest and the household. [EVIDENCE.md](../EVIDENCE.md) states the regional conditions and the limits of those sources. [The Charlotte study](Charlotte-Report-and-Evidence.md) is a separate regional specimen. [The supervised trial](../SUPERVISED-LABORATORY-CELL-TRIAL.md) is a proposed apparatus, not a completed installation. Patent texts stay in Store Zero. This page does not reinterpret them.

## One specimen

The chain below uses the fictional Home-1 record and two jobs that already exist: the SPF brace pair (`home-1:0`) and the pine alcove (`home-1:1`, configuration `ALCOVE-USER1`). No second demonstration was built.

### Material chain

| Handoff | Actor | Information | Evidence required | Physical movement | Cost basis | Unresolved |
| --- | --- | --- | --- | --- | --- | --- |
| Forest to log | Landowner, logger | Species, tract, harvest authority | Origin record the owner of the log can show | Log leaves the stand | Stumpage and logging, not measured here | No chain-of-custody document is attached to the modeled pine board |
| Log to board | Mill | Grade, moisture, yield | Grade stamp or mill tally | Sawing and drying | Mill cost, not measured here | The catalog sku does not name a mill |
| Board to yard | Carrier, yard | Tally, sku, condition on arrival | Receiving count against the tally | Freight | Freight unknown | Stock notes say the counts are not physical |
| Yard inventory to registered processing | Yard | Job definition plus the yard's own envelope | Registration revision, on-hand, rate | Board moves to the machine only after a separate physical authority | Modeled occupancy when the profile is registered | `physicalRelease` is false |
| Processing to home component | Yard, owner | Finished size, operations performed, refusal if any | Inspection against the definition | Delivery or pickup | Delivery unknown | No fabricated part exists |
| Remnant | Yard | Usable offcut or waste | Measured remnant and its next use | Stays at the yard or returns | No remnant credit in the modeled budget | Reuse is not demonstrated |

### Home chain

| Handoff | Actor | Information | Evidence required | Movement | Unresolved |
| --- | --- | --- | --- | --- | --- |
| Land and structure to a component identity | Owner | Room, opening, or assembly id | Dated fact with source and ref | None | Parcel and utility sources are unconnected |
| Need to a project | Owner | What should change, and what must not | Project notes kept apart from accepted facts | None | The sill review is a second project on `W-001`, not a seventh disclosed package |
| Project to a provider | Owner, then one yard | Only the selected package | Preview the owner can cancel | None until confirm | Confirm still asks every configured node. It does not yet pick a single recipient |
| Answer to a decision | Owner | Separate answers, refusals, and an unreachable node | Revision of the package that was sent | None | Store accept does not store that preview's expiry |
| Decision to an outcome | Owner, provider, inspector | Proposed, approved, delivered, verified | Four different records | Material moves only after approval that this software does not grant | Month 12 in the continuity note is not built |
| Outcome back to the home | Owner | What was actually installed | New fact on the same entity. Prior facts remain | None | No installed-component write-back was executed |

### Skill chain

| Handoff | Actor | Information | Evidence required | Unresolved |
| --- | --- | --- | --- | --- |
| Requirement to a skill | Owner definition, yard | Which operation is named | The operation id on the package | Naming an operation is not a certificate |
| Skill to a qualification | Trainer, yard, trade board | Who may run it | A credential the provider can show | No registry was queried |
| Qualification to the work | Provider | The admitted job | The registered envelope and the person's authority | Software registration is not the person's qualification |
| Work to inspection | Inspector, owner | What was checked against the definition | A recorded difference, including a pass | Inspection was not executed |

Governing documents for these rows are [EVIDENCE.md](../EVIDENCE.md), Store One's source register and participation table, and System's shared definitions at `d2686cd0`. This page does not replace them.

## Reverse information

An unmet need, if the owner voluntarily authorizes an aggregate, could tell a yard which operation to register, a mill which grade is being refused, a school which skill is missing, and a public study where repair is being abandoned. The aggregate must not carry the home record, the street address, the parcel id, utility bills, or a single household's project notes.

An inquiry is not a sale. The capability experiment showed a quote that does not reduce on-hand. User-1's regional rehearsal, which passed on this run, already refuses to turn statistics into a card the reader did not consent to. No such aggregate was published.

## Participation on this specimen

Each row is a research assignment. No institution has accepted one.

| Discipline | Question | Input | Method | Output | Evidence already in hand | A negative finding would be | Who uses it |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Forestry and wood science | Does the modeled pine select board correspond to a grade and a yield a mill would actually ship for this alcove? | `ALCOVE-USER1` and sku `S1-PINE-1X8-120-001` | Compare grade, moisture, and yield on one real tally. Do not change the job text. | A yield record, or a refusal to treat the sku as that board | Catalog text only. Origin is not on the sku | The sku cannot be tied to a grade. The local route has no wood-science claim | Mill and yard inventory |
| Manufacturing and controls | Can the registered far-edge profile be held, cut, and inspected inside the stated bounds? | SELECT-1 bounds: 1 in tool, 0.75 in pass, 48 in/min, 0.5 in removal, finished width 7.25 in | One supervised piece. Software `physicalRelease` stays false | Inspection against 7.25 in, plus every condition not tested | Modeled `SUPPORTABLE` only while the flag is on. Disable restores `OPERATION_NOT_REGISTERED` | The part misses the width, or the hold is unsafe. The registration was not a machine | Cell lead |
| Computer science | Does the authorized package survive the handoff without the rest of the home, and can a stale revision be refused? | Fictional Home-1 export | Preview, cancel, confirm, then change a bound fact | Wire bytes and a refusal before transmission | Confirm omits the address. Cancel and a stale revision send nothing. Wood ingress still accepts the export | A private fact reaches a supplier, or a stale approval still transmits | The next integrator |
| Workforce and trade education | Which human skill does the registration remove, and which does it leave? | The alcove operations and the brace spots | List the tasks a person still performs at the yard and at the house | A training outline with the tasks the software does not cover | The owner does not redraw. Programming of this one profile is the existing SELECT-1 record, not a measured hour | The yard still needs a programmer per order. The training claim fails | A community-college instructor |
| Business and economics | Does the yard's own price, not a shared average, explain the difference between two answers? | Same job, $29.70 versus $31.70, same registration | Change only the unit price | The material delta and an unchanged machine charge | 2,000 cents on 10 boards. Machine cents stayed 9,104 | The delta is not explained by the price change. Do not claim a saving | A yard owner |
| Ecology and GIS | For this one alcove, is repair or local milling the smaller material movement? | Origin unknown, freight unknown, remnant uncredited | Measure miles and the offcut on one real board. Do not invent either | A comparison with the unknowns still labeled | None of those quantities are in the modeled answer | Local processing moves more material, or induces a replacement the owner did not need | A logistics reviewer |
| Public policy and economic development | Which existing program could host one supervised piece without a new agency? | [EVIDENCE.md](../EVIDENCE.md) institutional notes | Ask one willing shop or college. Record a refusal | A single site, a stop condition, and the rule that already applies | No site has agreed. NCMEP and extension are cited as capacity, not as partners | No host, or the host would have to waive a safety rule. Stop | A study coordinator |
| Human factors | Can an owner see what will be sent, refuse it, and continue with the helper off? | The live intake buttons and the helper | One person, fictional data, helper on and off | Whether they can name the selected package and cancel | The manual preview does not send. The helper's quote tool does not send | The owner cannot tell a preview from a sent quote. The control claim fails | The owner, and whoever writes the next screen |

## Conventional route and this route

Figures in the modeled column are the yard A budget from the capability note. They are not savings.

| Step | Conventional | This route | Class |
| --- | --- | --- | --- |
| Owner states the need | Drawings or a site visit, repeated per supplier | One package, reused | Specified. Reuse of the alcove geometry was observed when other rooms changed |
| Interpretation and programming | A person reads the drawing per order | The yard points at SELECT-1. Hours were not measured | Shifted upstream only as a registration. Labor hours unknown |
| Material | Mill, distributor, or the contractor's truck | Modeled on-hand at $29.70 | Modeled. Freight unknown |
| Processing | Contractor or factory | 1,310.909 modeled seconds, of which 507.947 are the mill pass | Modeled. Not measured time |
| Handling inside that occupancy | Usually invisible in a contract price | LOAD 360 s and RELEASE 240 s already inside the 1,310.909 | Do not add them again |
| Delivery, packaging, energy | In the contractor's price, usually unlabeled | Not in the answer | Unknown |
| Remnant | Often discarded or kept by the contractor | No credit | Unknown |
| The owner's choice | Accept a bid | Separate answers. Equal prices are not the same answer | User-1 refuses a stale revision. Store receipt binding is open |

A conventional contractor or a factory can be the better route when the geometry is one of a kind and the registration would never be reused, when the legal work is a licensed trade the yard does not hold, when the material is already at a factory that makes that exact product, or when freight of a specialty board would exceed the local stock. Those conditions are not priced here. The model does not decide them.

## Smallest North Carolina field study

One willing yard or school shop in the Piedmont, one pine board, one far-edge profile taken from the existing SELECT-1 bounds, one inspector who is not the programmer. The software result stays `physicalRelease: false`. The study records the finished width against 7.25 in, the hours of setup, the offcut, and the freight of that board. It stops if the hold is unsafe or the host cannot show who is allowed to run the tool. It is not a statewide deployment, a new agency, or a commitment by any institution named in [EVIDENCE.md](../EVIDENCE.md).

## Defects left open

| Defect | Repository | Path | Consequence | Release blocking | Smallest next test |
| --- | --- | --- | --- | --- | --- |
| Store accept re-quotes and does not keep the owner's preview revision or expiry | Store One | `20-runtime/system/node-answer.mjs` `acceptPackage` | An equal modeled price can be a different job. User-1 blocks a stale preview before the call. The store receipt is not bound | Yes, before any real acceptance | A store test that rejects accept when the supplied revision does not match the quoted job. Not written. A new commercial engine was not started |
| Wood route still accepts the full export at the User-1 boundary | User-1 | `server.mjs` wood budget, `04-home/envelope.mjs` | 15,806 inbound bytes included the fictional address. The supplier call on that envelope was 1,521 bytes and did not include it. The window call was 238 bytes and did not include it | Not a demonstrated supplier leak on the envelope path. Privacy is still incomplete at ingress | A test that a non-envelope body passing verification cannot carry household facts. Not written |
| Confirm still addresses every configured node | User-1 | fan-out confirm | Comparison is explicit, but a single-recipient send is not separate from comparison | No, for the comparison that was specified. Yes, before a one-yard production send | A confirm that names one node and shows the others were not called |
| External accounts | User-1 | utility rows on the twin | Bills are fictional. Green Button, parcel, manufacturer, and license sources are unconnected | Yes, before any live account | Do not invent a client. Record the owner-supplied file and its date |
| Physical profile | Program, then a shop | [supervised trial](../SUPERVISED-LABORATORY-CELL-TRIAL.md) | The modeled answer is not a part | Yes, before any claim of manufacture | The one-board study above |

## What a later reader can trust

Specified means a governing document requires it. Implemented means the cited source contains it. Locally observed means a command on this publication run produced it. Modeled means a calculation with `physicalRelease` false. Proposed means this page or the continuity note, and not an executable path. Externally verified means a party outside these repositories confirmed it. Nothing in this map is externally verified. Skipped means the System-bridge test when `SYSTEM_ROOT` is unset. That skip is not a pass.
