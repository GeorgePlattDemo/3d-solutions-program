# Definitions — Scan-to-Build Program

Global Intelligence. Local Manufacturing. Individual Control.

3D Solutions LLC · Greensboro, North Carolina · 25 December 2026

Controlling Program-wide definitions release · STB-DEFINITIONS-2.0

## 0. Start here: what this document controls

The person who needs something defines what must be achieved. Information travels before material. A supplier answers from its own facts. A qualified person decides whether physical work can proceed. The individual keeps the consequential record.

Define it once. Nobody downstream should have to redraw it.

These definitions give the four application generations a common language, regardless of which engineer, supplier, software system, AI model or repository implements a particular function. The purpose is not to prescribe one permanent technology stack. It is to prevent changes in technology from changing who decides, what is known, what is promised, what may be shared, what must be preserved and what counts as evidence.

A home is the eventual beneficiary of a network of independently capable participants, not a lead-generation record owned by the next seller. Scan-to-Build is the first bounded inquiry into that larger proposition.

### Adoption and custody

This release establishes Program as the sole controlling source of common vocabulary and cross-generation invariants upon publication on Program main. Do not merge its activation PR before all four consumer repositories (System, Store Zero, User-1 and Store One) have integrated the matching conditional Rule 5 and reviewed their affected links, local profiles, tests and source registers. Until that publication, the existing [System definitions](https://github.com/GeorgePlattDemo/new-system/blob/d2686cd01a52fa1c14a8cc03eed220e63832a294/docs/DEFINITIONS.md) remain controlling; this review branch alone has no effect on them. After activation, the three original full copies and the copied governance/specifications remain exact historical or compatibility specimens, not additional authorities. This migration does not adopt an unimplemented feature, repin a running application, expand a machine envelope, establish legal compliance, authorize a commercial act, relax a test or grant physical release.

Program owns the common meaning of terms and cross-generation invariants. The individual applications own their implementation and the meaning of their versioned local interfaces within those invariants. Each participating provider retains authority over its own facts and offers. A legal or safety obligation applicable to the activity takes precedence over a Program definition. No internal glossary, terms-of-service clause or model instruction can confer a license, legal title, regulatory exemption or physical execution authority.

The governing source order is:

| Layer | What governs | What it cannot do |
| --- | --- | --- |
| Applicable law, site safety rules and authorized professional judgment | Legality, qualifications, safety and actual authority | Be overridden by software, convenience or a definition |
| Owner-approved Program governance and shared definitions | Common semantics, separation of authorities, conservation of requirements and evidence | Set a yard's price, promise inventory, certify a machine or approve a personal disclosure |
| Owner-approved engineering specification and versioned domain contracts | Exact geometry, interfaces, data structures, validation and applicable execution boundaries | Quietly contradict the common meaning or replace law |
| Identified provider facts, accepted terms and granted permissions | Site-specific availability, rate, registered capability, scope, access, offer and decision | Rewrite the person's request or another participant's evidence |
| Code, identified configuration and tests | What a particular release actually implements and what the tests observed | Prove an unobserved outcome or retroactively change a requirement |
| Research propositions, examples, field notes and AI suggestions | What to investigate, alternative explanations and possible improvements | Be promoted to facts, specifications, offers or permissions by repetition |

The Seventh Edition Research Prospectus establishes the full research proposition, including §§1–2 (demand, access and resource use), §4 (the application and home record), §7 (evidence and NC coordination), §§8–10 (decision tests and participation), §11 (stewardship), and Appendix C (reader-level definitions). The Master Document Index and Reading Guide routes participants into that evidence. Both are owner-selected Dec. 25 documents: [Seventh Edition Research Prospectus](../research/Scan-to-Build-Research-Prospectus-Seventh-Edition.pdf) and [Master Document Index](../01-MASTER-DOCUMENT-INDEX.md). The R11 circulation packet carries the independent Charlotte report and coordination inquiry; the private four-page outreach cover must not become public definitions material. The Program ecosystem map and evidence register, issued patents and actual specifications retain their separate provenance. They are not superseded by this glossary.

### Read by subject

| Subject | Entry |
| --- | --- |
| Roles, four generations and binding decisions | [§1](#1-roles-generations-and-authority) |
| Home, land, utility, maintenance, measurement, repair and outcome | [§2](#2-home-land-and-lifecycle) |
| Demand, interoperability, proposal and commercial fulfillment | [§3](#3-demand-decisions-offers-and-commerce) |
| Forest, mill, distributor, yard, material logistics and environmental accounting | [§4](#4-material-chain-logistics-and-environmental-consequences) |
| Services, qualified people, equipment, skills and public assistance | [§5](#5-people-skills-service-and-local-capability) |
| Privacy, custody, identity, sharing, security and deletion | [§6](#6-privacy-data-custody-identity-and-security) |
| AI, tools, agency, sources, verification and evaluation | [§7](#7-ai-integration-model-independence-and-evaluation) |
| Data and interface contracts; adopted rules versus candidate standards | [§8](#8-integration-interoperable-contracts-and-versioned-data) |
| Status, refusal and evidence; observable acceptance conditions | [§9](#9-status-refusal-proof-and-the-information-trail) |
| Legal and commercial launch gates | [§10](#10-legal-privacy-and-operational-launch-vocabulary) |
| What adjacent companies and protocols actually offer | [§11](#11-what-adjacent-platforms-do-what-we-should-learn) |
| Mathematically and physically exact inherited definitions | [§12](#12-inherited-engineering-and-operational-definitions-complete-system-baseline) |
| Reconciliation, versioning, and no-cut migration plan | [§13](#13-change-control-conformance-and-source-register) |

A term is included where it resolves a meaningful difference, identifies a record or handoff, or prevents an incorrect action. Generic software vocabulary is retained from System where it already serves that purpose. Terms in §§1–10 extend existing meanings; the inherited engineering vocabulary in §12 remains complete. Generation-specific behavior in §12 describes Zero's reference implementation, not compulsory behavior for all later generations. The term index and existing anchors are part of the migration review; links to the source remain valid until successor links are verified.

<a id="roles-and-generations"></a>

## 1. Roles, generations and authority

### 1.1 A progression, not four copies of the same business

Generation = a bounded demonstrable increment of the same proposition. Four generations are numbered Zero through Three; they correspond to progression steps 1 through 4. Do not confuse them with the existing Store/cell evidence stages 1–4 in §12, or with the original Six-step Trail.

| Progression | Application generation and present scope | Question demonstrated | Distinct test and documentary route |
| --- | --- | --- | --- |
| 1 | G0 / System (User Zero) + Store Zero; existing software reference | Can one confirmed requirement yield correct part geometry, independent Store evaluation, budgetary Q and meaningful refusals? | Same brace at 16 and 18 inches, new Store answer; exact accepted packet and virtual replay; physical admission blocked. [System](https://github.com/GeorgePlattDemo/new-system) · [Store Zero](https://github.com/GeorgePlattDemo/store-zero) |
| 2 | G1 / User-1 + Store One; inspectable extension | Can an independent yard represent its own stock, rates, services and registered capabilities, and respond to one selected package without seeing the home? | Same alcove; withdraw/register modeled service; change local board price; inspect separate answers, disclosure and refusals. Home-1 already exposes early continuity experiments; they are not full G3. [User-1](https://github.com/GeorgePlattDemo/user-1) · [Store One](https://github.com/GeorgePlattDemo/store-one) |
| 3 | G2 / User-2 + Store Two (proposed, no assumed repository or deployment) | Can independently operated yards, mills, manufacturers, specialist trades and carriers answer one stable definition using interoperable, attributable facts? | One board across identified supply and transformation events; competing offers, partial scope, substitute proposal and refused capacity; no merged fictitious price or hidden redisclosure. |
| 4 | G3 / User-3 + Store Three (proposed, final surface names subject to owner decision) | Can the home record and optional AI support ongoing household decisions across that network, including repair, wait and no purchase, while preserving every actor's authority? | Same alcove returns as an installed asset; later maintenance or repair reuses its evidence. Add independent utility, roof or window inquiries; verify data access, conflicts, non-AI parity and qualified decisions before real-world action. |

These are evidence increments and future profiles, not inferences about completed work. Preserve the older demonstrator as a reproducible specimen. A new generation may reuse the previous contracts, tests and implementation or replace code under conformance. It must not create another authority for geometry, stock, machine safety, authorization or price. A “show all the work” surface may expose a reference, ledger, contract and refusal; a simpler consumer surface may collapse that detail, but cannot erase it or weaken the same boundary. A successful G0 test does not certify a G3 function.

### 1.2 Who decides

| Term | Definition and authority boundary |
| --- | --- |
| Individual / person | The intended beneficiary of the system, whether or not that person is a homeowner, buyer, licensee or property owner. |
| Homeowner | A person or entity with relevant ownership rights to a dwelling. Ownership of the dwelling does not establish exclusive control of occupants' personal data or third-party IP. |
| Resident / occupant | Person living in or using the dwelling, including a tenant, child or guest. May be a data subject without authority to alter property or incur charges. |
| Authorized household representative | Human acting for a defined person or property in an expressly granted scope. Verify who granted the authority, purpose, expiry and any applicable limitations. |
| Customer | Party requesting or acquiring the particular product or service. May differ from the occupant, owner and payer. |
| Payer | Actor responsible for a specified payment. Payment permission does not establish property rights, project approval or construction authority. |
| Record steward | Responsible custodian who provides access, continuity, correction, portability and lawful retention. Stewardship does not confer ownership of every fact in the record. |
| Project tool builder | Human or governed software that constructs the controls, dependencies and admissible requirements for a particular family of work. Intent establishes those controls; the Bench operates the identified controls. Not a generic configurator, manufacturing planner or seller. |
| System / user application | Owns preservation of customer meaning, confirmed revisions, selected disclosure, transport and owner-facing records. Any probabilistic interpretation is a proposal. |
| Store / provider node | Independently accountable source of a defined supply or service answer. It owns its stock, allocation, offering, capacity, terms, rates and registration, not the customer's design. |
| Network directory | Discoverable publication of suppliers or service capabilities, coverage areas and access requirements. Listing is neither endorsement nor a guarantee of current availability. |
| Platform operator | Party operating the software infrastructure. Its actual activities, not its chosen label, determine obligations; it is not necessarily the seller of record, general contractor, controller operator or payment processor. |
| Qualified professional | Person authorized under the relevant jurisdiction and context to make a restricted engineering, inspection, installation or other professional decision. A title in a directory alone is not a qualification check. |
| Machine or cell steward | Party responsible for actual local equipment configuration, job eligibility, training, maintenance, safe access and applicable physical authorization. |
| Operator | Person authorized for the particular local equipment and operation. May stop work; cannot promote a refusal or missing release into a permitted action. |
| Independent assessor | Reviewer who records methods, conflicts, observations and limitations without acting as the party being assessed. |
| Research participant | Consenting participant in an authorized study, not automatically a customer or a person consenting to commercial data use. |
| Coordinating lead | Named person or institution that explicitly accepts responsibility for a bounded assessment, associated decisions and handoffs. A referral, reply or expression of interest is not an accepted lead. |

The authority ledger for each action identifies who may propose, confirm, issue, receive, execute, revoke and verify it. For each role record scope, identifier, source, evidence, validity and unresolved limits. Authority may be shared or delegated within legal limits; it does not migrate implicitly with data. The homeowner sits at the top of the design objective, not above another participant's safety, legal or professional obligations.

### 1.3 Cross-generation invariants

1. Preserve the person's declaration and its source; derive, but do not silently replace, its meaning.
2. Identify the home entity, project, requirement and revision separately. An address is not a project identifier or a universally shareable key.
3. Propagate all required dimensions, features, datums, tolerances, materials, unknowns, source rights and relevant constraints across the admitted scope. Never reduce the work merely to obtain a favorable answer.
4. The participant creating a claim owns its attribution and correction. The user's record may preserve it without becoming its issuer.
5. Independent providers evaluate separately and return attributable results, including partial scope, refusals and no response. A comparative view is not a merged supplier.
6. Before each external disclosure or consequential act, verify the current permission, recipient, purpose, exact revision, terms and necessary fields. Reject stale or absent authority.
7. Separate information, commercial and physical steps. A successful calculation, receipt, payment, AI message, registration or installation report does not confer the next authority.
8. Maintain a useful manual path. Disabling AI must not invalidate a person's record, mathematics, ability to obtain an answer, or control of the decision.
9. Preserve and qualify uncertainty, changes and outcomes. Seek a reasoned stop as readily as a purchase. Do not claim a live integration, observed savings, factory output, physical release or public benefit based on a fixture.
10. Construct interfaces so improvement or replacement of one participant does not require reconstruction of everybody else's information or appropriation of the home archive.

<a id="home-and-lifecycle"></a>

## 2. Home, land and lifecycle

### 2.1 The enduring object, not the next transaction

| Term | Definition |
| --- | --- |
| Home record | Persistent, versioned, owner-directed collection of evidence and decisions about a dwelling across projects, systems, providers and time. It includes only information the steward has permission to hold. |
| Home as a twin / digital home twin | An evidence-bearing information representation connected to the actual physical dwelling and its changing state. May contain spatial, non-spatial, material, financial, maintenance and operational facts. Not necessarily a 3D image, real-time sensor feed or authoritative survey. The demonstration is a fictional record, not a verified real property twin. |
| Property record | Relationship of geographic, cadastral, title, tax, valuation or regulatory facts to a legal property. Preserve each source, observed date and jurisdiction. It is not an authoritative title opinion, survey or market appraisal. |
| Parcel identifier | Issuer-specific identifier for an assessed or cadastral unit. Bound to jurisdiction and revision; a parcel can contain multiple structures and multiple residences. |
| Asset identifier / entity reference | Stable local identity for a room, opening, component, system, installation, tool or other tracked thing. Survives change of label or supplier. Avoid public stable household identifiers where unnecessary. |
| Room / opening / building component | Distinct identified part of a property model with its own observations and relationships. One opening can relate to several projects without duplicating the opening. |
| System of the home | Related assets performing a household function, e.g., water, electricity, thermal envelope, HVAC, drainage, structural support or security. The word does not imply complete verified connectivity or condition. |
| Installed asset | Identified object or component whose actual installation is supported by an attributable completion/inspection record. An ordered replacement is not an installed asset. |
| Asset history | Time-ordered observations, revisions, interventions, receipts, warranty records, disputes and outcomes concerning an asset, with subject and source identity. |
| Condition observation | Attributable statement of present observed condition. A photograph, a sensor alert, an owner's report and a qualified inspection carry different provenance and uncertainty. |
| Defect hypothesis | Candidate explanation for an observed problem. Not a verified defect, diagnosis or safe-to-use determination. |
| Installed baseline | Accepted factual representation of the installed configuration, including unknowns, scope and observation date. Not created from the original plan alone. |
| Repair | Intervention restoring agreed function or condition of an existing asset with a defined scope. |
| Maintenance | Planned or responsive work to retain function, reliability or condition. Can be recommended without being commissioned. |
| Replacement | Substitution of one existing asset with another. Keep old identity and disposition, and create an identified successor rather than overwrite history. |
| Retrofit | Change improving a declared performance dimension of an existing asset or system. Require the baseline, predicted increment and measured outcome to remain separate. |
| Useful life | Service duration under stated conditions, not warranty length or guaranteed future life. |
| Service equivalence | Explicit performance, safety, dimensions, accessibility, lifespan and other functional criteria used to compare alternatives. No environmental or economic ranking without a defensible comparable scope. |
| Warranty / guarantee | Issuer-specific undertaking with scope, exclusions, dates, transferability and claim process. A summary or interpreted document is not confirmation that a claim is covered. |
| Incident / callback | Reported issue after a prior service; associate with asset, provider, work scope, dates, remedy and unresolved status. |
| Outcome write-back | Import of attributable evidence of what was delivered, installed, paid, inspected or refused, associated with the exact project, revision, asset and provider. Preserve source and differences. No fabricated success or automatic override of established facts. |
| Home transfer | Deliberate transfer of appropriate building and installation records to an authorized successor. Personal finances, private notes, security information, other occupants' data and non-transferable third-party content are excluded unless separately permitted. |
| Portability | Ability to obtain and restore a documented, versioned copy without dependence on the current seller, AI provider or a single vendor license. Retain explicit restrictions and missing resources. |
| Owner continuity | Ability to resume a project or home history with stable identities and provenance across time, devices, helpers and providers. |

A rendering can help someone understand a proposed shelf. A home record ties that shelf to its opening, controlling measurement, selected material, paid and delivered scope, installation date and later repairs. Neither the rendering nor the proposed bill of materials establishes that work actually happened.

### 2.2 External home facts and reconciliation

| Term | Definition |
| --- | --- |
| Capture source | Original scan, measured report, drawing, photograph, document, meter statement, data feed, imported plan or human declaration. Preserve identity, acquisition method, applicable rights, units, time, scope and missing facts. |
| Imported evidence | Source-linked observation retained as imported. Extraction or normalization does not turn it into a verified measurement. |
| Observation identity | Combination of the observed entity reference, property/attribute, source, method, units and date; retain a stable record ID. A similarly labeled opening is not the same entity. |
| Conflicting observation | Multiple inconsistent claims about the same attribute and applicable context. Preserve them side-by-side, with source and impact on identified projects. |
| Source freshness | Age and stated validity of an observation relative to this inquiry. Old records may remain useful history but cannot become current merely by being reopened. |
| Field verification | Inspection or measurement by the responsible qualified person under the applicable method. Identifies corrected values and unresolved conditions; not supplied by image inference alone. |
| Utility account | Relationship with a utility and its account holder. The holder may authorize defined access. The existence of an account number in a document is not permission to connect or disclose it. |
| Meter reading | Consumption-related observation with meter ID, time interval, units, source, reading vs estimate and applicable multiplier. |
| Utility statement | Issued billing record for a period. Separate consumption, tariff/rate, fixed and variable charges, fees, taxes, adjustments and meter readings. |
| Consumption reconciliation | Deterministic comparison of documented consumption, billing period, rate structure and charges with explicit arithmetic and any unknown assumptions. Never infer the cause of a change from a bill alone. |
| Energy performance observation | Measured or source-derived performance value with units, conditions, weather/occupancy basis and period, distinguished from modeled performance. |
| Assessment value / market observation | Source-specific property value at a date for an identified purpose (assessment, listing, sale, appraisal, estimate). These values are not interchangeable or current legal appraisals. |
| Regulatory fact | Attributable statement from the relevant authority about a permit, parcel, building code, license, inspection or eligibility condition. Verify jurisdiction and effective date before relying on it. |
| Lifecycle cost | Identified stream of acquisition, operation, maintenance, repair, disposal and residual values over a stated horizon; distinguish estimates from actual costs, and disclose assumptions. |

For a conflicting W-001 window measurement, hold the affected project and preserve the earlier value; an edit to W-002 or another room must not move that measurement. For a rising bill, show which values changed, what cannot be reconciled and what evidence would resolve it. Do not prescribe a repair or submit household records to a supplier as a shortcut.

<a id="demand-and-commerce"></a>

## 3. Demand, decisions, offers and commerce

Use the established definitions of Idea, Intent, Bench, Project, Definition, Requirement, Constraint, Admissible, WorkPacket, Store inquiry, Store response, Q, Estimate, Quote, Reservation and Order in §12. There is one demand chain, not a new planner.

### 3.1 From demand to independently answerable work

| Term | Definition |
| --- | --- |
| Individually defined work | Work distinguished by an individual's actual requirements and dependencies rather than a preselected SKU; cost of one-off preparation may matter even for small jobs. |
| Demand signal | A declared need, inquiry, configuration, refusal or abandoned attempt recorded in appropriate scope. It does not establish a purchase, market size or willingness to pay. |
| Demand resolution | Progressive movement from incomplete need to sufficiently defined, admissible, attributable requirements; may resolve as proceed, no action, referral, revise, repair or refuse. |
| Demand baseline | Observed inquiries, including declined, unmet and abandoned requests, measured under a declared method before a hypothetical capability is added. Sales alone are not that baseline. |
| Requirement conservation | Inherited engineering principle; for the commercial and home chain it also means no omitted service, material, permission, scope or unresolved constraint. Only the responsible actor may issue an explicit revision to change it. |
| Project scope | Defined inclusion, exclusion, boundaries, dependencies and responsibility for a particular project/revision. |
| Scope decomposition | Identifying bounded components or work packages while retaining the complete requirement and relationships. Cannot be used to hide an unsupported part or fragment work to evade legal or safety requirements. |
| Work package | Domain-neutral, identified and versioned subset of an approved project, containing the requirements needed for a named answer. The packet may include material, geometry, operations, service, or specialty-product fields as needed. Distinct from Zero's specific accepted manufacturing job packet. |
| Package disclosure | Recipient-specific authorized copy of only needed fields from a version of a work package; not the whole home or other projects. |
| Inquiry routing | Choosing and addressing appropriate provider nodes for a defined need, with owner-directed selection and separate authorization. Discovery may occur without disclosing the job. |
| Provider discovery | Query for public offerings, service areas, qualification information and capabilities. Does not transmit a household's private record or guarantee supportability. |
| Fan-out | Sending the same identified demand or an explicitly justified recipient-specific projection to multiple separately selected recipients. Preserve each payload, response and provenance. |
| Alternative | Distinct candidate definition or fulfillment path that preserves the user's objective and clearly records changed constraints or scope. |
| Substitution proposal | Provider's or System's explicit proposed replacement requiring a new confirmed definition when the user's requirements change; never an unannounced change to species, grade, dimensions, hardware or performance. |
| Hybrid fulfillment | Combination of registered machine work, merchant-supplied goods and people performing remaining handling, inspection, fitting, finishing, assembly or regulated work. Each answer must disclose who does what and remaining requirements. |
| Human handoff | Transmission of a bounded inquiry or responsibility to an identified person, including the relevant record, next action, limits and consent. Not a claim that they accepted it. |

### 3.2 Commercial vocabulary extensions

| Term | Definition |
| --- | --- |
| Modeled budget | Calculated illustration based on declared fictional or modeled catalog, capacity and rate; not an actual offer. For Zero use the narrower inherited Q definition, not a binding quote. |
| Price basis | Source and conditions of a displayed amount: e.g., modeled, observed, supplier-provided, measured actual, binding offer or paid. Cents, currency, tax, quantity, scope, time and exclusions must be identifiable. |
| Independent offer | Identified seller's attributable proposal concerning a stated scope, units, quantities, exclusions, terms, validity and price. Keep one seller's offer apart from another's. |
| Comparative view | Presentation of independently attributed answers on a common relevant basis. Surface differing scopes, missing costs, confidence, validity and conflicts. Do not infer an all-in amount where a necessary component is unknown. |
| Package / basket | Set of selected items or packages, potentially from multiple providers. A display total must distinguish confirmed amounts, estimates, fees, taxes, unavailable lines and unselected alternatives. It is not a combined offer unless a clearly accountable seller actually issues one. |
| All-in cost | Explicitly scoped cost of obtaining the required result, including applicable labor, material, services, freight, taxes, fees and exclusions. Unknown required amounts mean unresolved all-in cost. |
| Partial offer | Provider answer for only a named subset of work; identifies every remaining item, cost or constraint. Does not satisfy whole-job Q. Partial acceptance must be explicit and cannot erase the unfulfilled work. |
| Offer revision / expiry | Exact version and validity window of the provider's offer, linked to demand revision and basis. A new answer at the same price is a distinct offer. |
| Acceptance binding | Proof the authorized customer accepted the exact supplier, offered scope, terms, price, currency, expiry and demand revision actually received. Store must reject a stale, altered or unrelated acceptance rather than silently re-quote and accept. |
| Quote-only disposition | Supplier can return an estimate or offer but does not expose booking, order or reservation authority through the interface. |
| Capacity assertion | Time-bounded provider statement of available qualified service or equipment capacity; not a reserved service slot. |
| Service reservation | Specific slot or resource committed under stated conditions by the party controlling it. Not inferred from parallel requests successfully priced. |
| Order acknowledgment | Seller's attributable confirmation of receipt/acceptance under its applicable process. Distinct from customer request, payment capture and physical admission. |
| Payment authorization | Defined payer approval for merchant, amount/currency, purpose, conditions and validity. Does not itself transfer funds. |
| Payment capture / settlement | Processor and merchant records of a payment operation and subsequent settlement; preserve identifiers, status, amount, fees, reversals and timing. No model-generated “paid” event. |
| Change order | Attributable revision of approved project scope, price or terms after assent, requiring the relevant parties' new approval and any necessary re-verification. |
| Invoice | Supplier's accounting demand for payment for defined goods/services. Not proof of payment or satisfactory completion. |
| Receipt | Attributable record of a specific event. Qualify it: request, evaluation, disclosure, acceptance, payment, dispatch, custody, completion or inspection receipt. |
| Paid amount | Evidence-supported net payments for stated scope, time and currency; distinguish gross invoiced, discounts, credits, refunds, grant/third-party contributions and household out-of-pocket costs. |
| Dispute / remedy | Attributable challenge and resolution process preserving the originally accepted terms, evidence, response, credits or correction and remaining dispute. |
| Commercial closeout | Recorded closure of applicable commercial responsibilities, including outstanding deliveries, credits or disputes. Separate from physical completion and verified performance. |
| Platform fee / referral compensation | Amount or relationship that may create an incentive for referral, ranking, or checkout; disclose to users before the consequential decision and separate it from provider price. |
| Conflict of interest | Interest that could affect advice, ranking, research, or provider selection. Record the relationship and relevant incentives; do not disguise sponsored placement as an independently optimal result. |
| Unfulfilled demand | Requirement not satisfied, even if some line items were offered, purchased or delivered. Preserve it through closeout. |

A modeled Q, estimate, commercial offer, order, stock reservation, payment and inspected installed result are separate records with separate issuers. Do not store them as one “completed” flag. Commercial law may assign legal effect to an agreement even when the UI is incorrectly labeled; legal review must examine the actual flow, terms and representations.

<a id="forest-to-home"></a>

## 4. Material chain, logistics and environmental consequences

Species, grade, dimensions, MaterialSpec, SKU, Lot, Tally, Stock, Yield, offcut, waste and registered machine terms retain the exact meanings in §12. The following extend the information trail from forest to installed object.

### 4.1 From a log to a board, yard and home

| Term | Definition |
| --- | --- |
| Source region / harvest origin | Declared geographic origin of a raw material using the appropriate specificity, issuer, date and evidence. Distinguish estimated origin, confirmed lot-linked origin and unknown. Not the seller address. |
| Forest management unit | Identified relevant forest area or management unit where claims about origin or management apply. Restrict precise sensitive landowner coordinates when not necessary to share. |
| Harvest event | Attributable removal of raw material from a source; includes the declared identity, time, location scope, amount, relevant permissions and evidence. |
| Log / raw fiber lot | Raw material or identified batch prior to mill transformation. Preserve grouping and units; avoid fictitious per-board traceability where material was pooled. |
| Mill | Facility carrying out specified transformation such as sawing, drying, grading or further processing. A distributor may not be the manufacturing mill. |
| Transformation event | Attributable conversion of identified input(s) to output(s), such as log to green lumber, drying, grading, treatment, planing, material prep or part manufacturing. State input-output links, quantities/units, byproducts, yield, loss and uncertainty where available. |
| Material lineage | Identity and transformation relationships from source lot to product or part; allows splitting, aggregation and mixing under explicit methods. It is not an unsupported claim of individual board tracking. |
| Physical custody chain | Record of actual transfers of possession of material, with time, parties, location, item or lot, quantity and evidence. Distinct from data custody and commercial title. |
| Certified chain-of-custody claim | Claim issued under a recognized scheme for a specified organization, material/product, scope and date with applicable transaction documents. A material record must preserve the exact claim without inventing certification for the downstream part. |
| Digital Product Passport (DPP) | Product-specific digital information governed by the applicable market, rules and access profile. The EU [ecodesign framework](https://eur-lex.europa.eu/eli/reg/2024/1781/oj/eng) establishes a passport approach implemented through applicable product-specific acts. A generic household record is not an official DPP or proof of conformity. |
| Material passport | Versioned representation of relevant identity, source, composition, treatments, condition, provenance, repair/reuse and end-of-life information. May be partial; not itself an official certificate, regulatory declaration or EUDR proof. |
| Grade assertion | Reported or certified grade with responsible issuer, grading rule, material identity, date and conditions. A market label is not a verified grading claim. |
| Treatment record | Actual identified preservative, process, applicable hazard/use class, retention and evidence supplied by responsible actor, as available. Do not infer from color or species. |
| Material suitability assessment | Whether material meets the particular structural, moisture, durability, finish, occupancy or use requirements; reserve restricted judgments to qualified actors. |
| Stock identity mapping | Explicit relationship between a merchant offering, lot, material specification and manufacturing eligibility. Different catalogs are independent until an identified mapping is established. |
| Allocation ledger | Identified assignment of material quantities/parents and residuals to approved requirements under provider-owned rules. Conservation of input and output is checked independently of price. |
| Remnant disposition | Recorded ownership, suitability, retained length/quantity and disposition of the remainder. Reuse, return, stock, scrap, disposal or donation are distinct. |
| Freight leg | Bounded movement of identified material or goods between actual origin and destination, with carrier, mode, weight/quantity, distance basis, date, packaging and charges where known. |
| Delivery route | Ordered legs and handoffs for the specified material; separate possible, scheduled, dispatched and delivered states. A provider's headquarters is not a shipment origin. |
| Consolidation | Combining independently identified material movements in a shared shipment while preserving quantities, allocation, costs, delivery conditions and provenance. |
| Reverse logistics | Return movement for repairs, reusable parts, remnants, packaging, returns or disposal. It is not automatically free or environmentally beneficial. |
| Locality | A stated geographic scope for one particular activity: harvest, manufacturing, stocking, transport, sale, employment or consumption. Label each separately; “local” is not a universal environmental or economic rating. |
| Logistics cost | Attributable freight, handling, packaging, storage, pickup or return costs under a declared scope. Distinguish modeled and actual; prevent double counting within machine occupancy or another included charge. |
| Supply continuity | Ability to source the required material and service under actual provider constraints and time; discovery and historical availability are not commitments. |
| Supply network | Independent participants and their exchange boundaries: forest, mill, broker/distributor, yard, manufacturer, service provider, carrier, customer and other relevant parties. No assumption that all must take part in every job. |
| Traceability granularity | The finest level (unit, bundle, batch, lot, mill, region, unknown) supported by actual evidence. Never manufacture false precision. |

One possible record trail: identified harvest lot → mill intake → drying/grade/treatment transformation → distributor shipment → yard receipt → SKU and lot-linked stock assertion → customer-defined demand → allocation → actual machining event and inspection → delivered part → installed asset → later repair or reuse. Each link requires actual evidence and source authority. Existing StorePort catalogs do not establish timber origin or physical movement. A missing mill link remains missing.

### 4.2 Research and fair comparisons

| Term | Definition |
| --- | --- |
| Environmental claim | Statement about emissions, sustainability, sourcing, recyclability, biodiversity, water or other environmental consequence; keep scope, method, assumptions, basis and qualifications with the claim. |
| Functional unit | Quantified comparable service or output, including relevant performance and duration, used as the basis for comparative study. |
| System boundary | Declared included/excluded processes and life-cycle stages. e.g., harvesting, drying, production, rejected parts, freight, warehousing, pickup, installation, maintenance and end of life. |
| Life-cycle inventory | Quantified material, energy, emissions and other inputs/outputs within a defined boundary, with sources and uncertainty. A forecast is not a measured inventory. |
| Life-cycle assessment (LCA) | Methodologically defined environmental assessment over a product's or service's declared life cycle. Method, functional unit, boundary and data quality must be exposed; not a blanket term for a mileage estimate. |
| Embodied impact | Environmental burden attributable to material, processing and associated defined stages. A carbon figure is one metric, not all environmental impacts. |
| Transportation intensity | Freight-related distance, mode and quantities expressed under the selected metric, such as mass-distance; not simply straight-line distance from household to store. |
| Counterfactual / comparator | Explicit alternative that would plausibly have occurred without the intervention. Do not treat a hypothetical factory route as observed behavior. |
| Displacement | Existing consumption or process genuinely replaced by another. Establish what is no longer purchased or performed. |
| Induced demand / rebound | Additional consumption or changed use associated with reduced cost or friction. Measure rather than assume that easier access means fewer resources consumed. |
| Resource productivity | Equivalent useful service achieved per declared unit of material, energy or other resource. Distinguish throughput or revenue from efficient resource use. |
| Local value added | Value generated in the declared region by identified activities, assessed under a stated accounting method. Separate intermediate inputs, wages, margin, capital costs and leakage. Local sales are not all local value added. |
| Income incidence | Where the economic consequences actually accrue, including households, workers, businesses, landlords, transport and remote owners. |
| Access failure | Person or organization unable to enter, complete or afford a path for a documented reason. Include abandoned tasks and declined alternatives in the research denominator. |
| Equity of access | Distribution of opportunity, costs, participation and burdens under specified measures; includes transport, accessibility, technology, language, literacy, affordability and skill barriers. |
| Net public benefit | Measured and contested balance of social, environmental and economic effects against identified alternatives, not implied by patents, investment, a locally sourced board or a successful demo. |

Measure energy and waste per year of equivalent service where applicable, alongside total demand and distribution effects; record losses, uncertain data and negative outcomes. Certification is evidence of a defined claim, not proof of net lower impact. Audit model assumptions before environmental marketing, grant reporting or a public “local” claim.

<a id="people-and-capability"></a>

## 5. People, skills, service and local capability

| Term | Definition |
| --- | --- |
| Service requirement | Work requested from another party with scope, prerequisites, expected result, site conditions, jurisdiction and requested timing. A task description is not a booking. |
| Service registry | Provider-controlled catalog of services, declared scope, capacity, conditions, price basis, decision gates and refusal rules. Listing is not lawfully qualified availability. |
| Registration | Identified, authorized declaration of applicable operations, conditions, limits, evidence and responsible issuer. A registered machine has only the recorded envelope; a registered service has only the recorded scope. |
| Capability registry | Identifies holder, operations, supported inputs, constraints, evidence level, validity, revision and refusal reasons. Separates machine function, supplier inventory, service capacity and required personnel. |
| Bounded manufacturing cell | Equipment with specifically registered operations and safeguards qualified for its declared use. Actual safety and operating permission remain local. |
| Reusable engineering | Engineering knowledge and derivation rules developed and reviewed once for a class of supported work, applied to identified requirements without downstream redrawing for each admitted request. |
| Specialist intervention | Work needing human judgment or expertise not included in the currently registered path. Identify the skill, purpose, time, dependency and resulting evidence; do not hide it in a nominally automated path. |
| Qualification | Established competence or entitlement for a scoped task under its applicable requirements. Different from experience, training attendance, licensure, insurance and certification. |
| Credential | Attributable statement about an actor's identity, training, license, certification or authorization, with issuer, scope, jurisdiction, dates and status. Validate where required against the issuer. |
| License | Jurisdiction-specific permission issued by the competent authority to perform defined regulated work. Distinguish individual and business licenses. Verify scope, status and permit requirements. |
| Certification | Attestation under a named certification scheme about specified competence, product, management system or process. Not universal approval for all activities. |
| Insurance evidence | Identified insurance record showing insured party, coverage type, applicable limits and validity, subject to verification and exclusions. Not a guarantee of compensation or competence. |
| Skill requirement | Knowledge or competence needed for a particular task or role, with performance expectation and assessment method. Avoid confusing a job title, credential or training program with demonstrated skill. |
| Training pathway | Identified educational process through which a person can develop and demonstrate a required skill. Include prerequisites, assessment, accessibility and employer demand. |
| Service-area assertion | Provider-declared geographic service scope, subject to actual capacity, licensing and terms. Nearest provider is not necessarily eligible. |
| Qualified referral | Attributable introduction to a potential provider subject to appropriate credential, scope and consent checks. It is neither an acceptance nor an endorsement. |
| Permit / inspection requirement | Applicable authority's condition for lawful work or verification. The platform can record a requirement or verified official status; it cannot issue a permit or inspection sign-off unless it is actually the authorized issuer. |
| Field return | Information returned from a visit, inspection or assessment, with measurements, corrections, limitations and responsible actor. A fictional simulation is not a field visit. |
| Safety hold | Refusal to advance a physically consequential step pending required resolution, qualification or release. Must not be bypassable through a commercial or AI path. |
| Accessibility accommodation | Adjustment or support making a task usable by a person with a documented or stated need, without inferring sensitive status or diminishing safety. |
| Public assistance program | Identified government or partner-administered benefit, grant, rebate or service, with actual program source, administering body, eligibility rule version, funding/time limits and application process. |
| Eligibility indication | Application of stated requirements to available facts, carrying unknowns and source/date. Not agency determination, award or available funding. |
| Institutional coordination | Explicit agreement among responsible bodies about a common inquiry, ownership, handoffs, decision criteria and next action. Multiple separate referrals do not by themselves establish coordination. |
| Research gate | Predetermined decision condition with responsible reviewer and observable evidence; can lead to continue, revise, defer or stop. |
| Evidence level | Kind and scope of evidence: e.g., declared, source-reviewed, fixture-tested, integrated, independently observed, physically measured, qualified or verified. Higher levels do not follow automatically from a lower level. |

Separate availability from qualification and qualification from authority. A yard may be able to sell lumber, but not qualified to install a window; a licensed contractor may be unavailable; a machine may be present, but unsuitable for this material or operation. A listing of a credential does not qualify an AI to perform the associated trade.

<a id="privacy-and-custody"></a>

## 6. Privacy, data custody, identity and security

Existing User-1 sovereignty and shared-outcome contracts give the starting posture: keep everything private by default; the individual controls what is disclosed and why; retain the project history when a provider changes. The following are cross-generation operating requirements, not claims of legal compliance or deployed security.

### 6.1 Meanings and boundaries

| Term | Definition |
| --- | --- |
| Homeowner data sovereignty | Operating commitment to meaningful access, custody, selective disclosure, portability, correction, and control of use of the owner's authorized records. Not a blanket legal property right over occupants' data, proprietary designs, supplier business records or third-party copyright. |
| Personal information / personal data | Information identifying or reasonably linkable to a person under the applicable law; terminology and scope differ by jurisdiction. Property records, precise locations, utility patterns, photographs and project combinations may identify people even without their names. |
| Sensitive household information | Data whose exposure may harm safety, finances, privacy or security, such as detailed floor plans, exact address, access codes, valuables, utility activity, occupancy patterns, vulnerable residents, images and account identifiers. Treat based on actual risk, not only statutory categories. |
| Data subject | Identified or identifiable person to whom personal data relates, whether or not that person owns the home or account. |
| Data controller / processor | Legal roles determined by applicable law and actual responsibility for deciding or carrying out data processing. Internal naming does not settle those roles. |
| Data steward / custodian | Party entrusted with protecting and making records accessible in a defined scope; can have additional legal roles and obligations. |
| Processing purpose | Declared, bounded reason for a particular use of data; examples include local recordkeeping, specified quote, site visit, external AI interpretation, statistics, public posting, statutory recordkeeping. One purpose does not imply another. |
| Legal basis | Recognized justification under the applicable law for a particular processing activity. Owner confirmation can be an additional operational safeguard, but may not satisfy every legal requirement and is not the only possible lawful basis. |
| Permission grant | Specific, attributable operational delegation identifying grantor, recipient, purpose, resource, actions, fields, revision, validity and restrictions. Distinguish one-time and standing grants. |
| Consent | Affirmative and appropriately informed choice for a particular use, with a lawful method of withdrawal where required. The word has jurisdiction-specific legal requirements. A blanket terms checkbox does not establish STB's recipient- and purpose-specific release authorization. |
| Access scope | Exact resources, operations and context allowed to a principal; e.g., selected dimensions to one quoting yard, read only, until a given expiry. |
| Least privilege | Permit only the privileges needed for the narrowly identified task. Deny by default; do not grant an entire home or unrelated account for convenience. |
| Data minimization | Collect, retain, expose and transfer the least information necessary for the identified purpose. Re-evaluate as scope changes, not just at original collection. |
| Selective disclosure | Produce an approved projection of specific fields for a particular recipient and purpose, preserving necessary requirements without unrelated identifying information. |
| Disclosure preview | User-readable and inspectable representation of the actual payload, selected recipient, purpose, revision, relevant retention/use limits and omitted sensitive data before release. |
| Disclosure receipt | Record of who authorized and received what, purpose, identity/digest of actual transmitted bytes, time, permission basis and result. A log of a planned send is not evidence it occurred. |
| Revocation / withdrawal | Stop future use/access where the platform or grant controls it, with timestamp and recorded limits. It cannot recall copies already lawfully retained or independently redistributed; do not promise otherwise. |
| Retention schedule | Defined duration and disposition per data category, purpose, actor and obligations, including backups, model-provider logs and incident or litigation holds. No indefinite retention simply because storage is cheap. |
| Deletion / erasure request | Scoped request and resulting verified deletion or documented lawful retention exception. Deletion from active UI alone is not deletion from all backups or recipients. |
| Correction | Attributable amendment or superseding record that preserves the distinction between original evidence and corrected current use; restrict/erase personal data as legally required rather than make audit immutability an excuse to retain all raw data. |
| Pseudonymisation | Replacing direct identifiers with other identifiers while retaining potential linkage. It is not proof that the record is anonymous. |
| De-identification | Risk-reduction process to remove or transform identifiers and linkable information under a specified method; re-identification risk remains an explicit assessment. |
| Aggregation | Statistical combination of appropriate authorized records with minimum group sizes, suppression, privacy-risk review and review of repeated queries. A small cohort or unique project may still identify a household. |
| Data residency | Geographic location of specified processing/storage. Record exceptions and transfers. Residency alone does not establish lawful processing, confidentiality or no training. |
| Processing agreement | Contract defining provider processing role, lawful instructions, allowed purposes, security, retention, subprocessors, incident reporting, assistance and deletion/return, to the extent relevant. |
| Subprocessor / downstream recipient | Third party that may process or receive data through another participant; identify actual flows, policies and contractual assurances before transfer. |
| Data-use license | Specific legal permission to handle content in stated ways. Storing a document to answer a household question does not require unrestricted perpetual transfer or model-training rights. |
| Secondary use | Use beyond the originally approved service purpose, including product development, targeted lead generation, advertising, resale, population research or model training. Require separate rights review; optional owner agreement must be genuinely separate. |
| Private mode | Fully useful path with no external AI or public contribution and no unapproved supplier disclosure. It may still involve authorized local/account services and necessary lawful processing; state the actual architecture. |
| Export / restore | Versioned, usable copy with manifest, records, references, provenance, schema and stated exclusions; test that an authorized owner can restore without the source provider. |
| Access control | Enforced policy determining whether a verified principal may perform an action on a particular resource in the present context. A visible UI button, model refusal or guessed ID is not access control. |
| Authentication factor | Evidence used to establish identity. Separate user account, household role, tenant, device and service identities. |
| Role-based / attribute-based access control | Decisions based on accepted roles or attributes, applied at each protected resource/action, together with consent and current scope as needed. |
| Tenant isolation | Enforced separation between independently controlled households or businesses. A correct session must not allow access to another party's object by replacing an ID. |
| Credential / secret management | Protection, limited storage, use, rotation and revocation of API keys, tokens and other secrets; exclude them from models, URLs, shared logs and exports unless strictly required for an authorized protected process. |
| Audit event | Minimal attributable record of a consequential decision, disclosure, change, denial or outcome. Preserve identity and integrity without turning logs into an unbounded copy of the household's sensitive information. |
| Security incident / personal-data breach | Security event with actual or potential compromise; breach is a legal determination under applicable definitions and reporting rules. Preserve incident evidence, assess scope and act through the responsible organization. |
| Security boundary | Separates trust contexts such as browser, owner service, supplier systems, model provider, public directory, payments and local machine control. Each connection requires explicit access and failure rules. |
| Threat model | Structured account of assets, actors, abuse paths, trust boundaries, mitigations and residual risks. Review it when new tools, fields, permissions or actors are introduced. |

### 6.2 A disclosure is an event, not a global setting

| Operation | Normal minimum disclosure | Independent decision |
| --- | --- | --- |
| Read own record or prepare a local project | No transfer to an outside provider merely to continue | Owner/authorized delegate can edit/confirm within their own scope |
| Discover public stores and stock categories | Necessary public inquiry, broad region if useful and authorized, no household file | Can stop without sharing the project |
| Ask for a modeled wood answer | Selected package geometry, material requirements and operations, relevant nonidentifying service fields | Named selected yard(s), current package revision; no address merely to get material Q |
| Request site visit / installation | Confirm needed measurements and appointment/coverage facts; contact/address only when needed for that recipient | Separate permission and terms, verified provider |
| External AI interpretation | Smallest relevant source excerpt or derived observation, preferably redacted; no credentials, full archive, or unrelated household details | Identify model provider/use/retention; allow manual path |
| Connect a utility or external account | Provider-scoped authorization, designated data/time range, no sharing with a yard | Account-holder rights; read-only unless independently authorized |
| Accept offer / purchase | Exact accepted commercial scope, provider, terms and authorized payment information through appropriate processor | Separate purchase and payment decisions |
| Contribute to research / community statistics | Selected fields via separately approved study or aggregate process | Separate choice, review and retention/withdrawal procedure |
| Publish a case card / social post | Independently previewed reduced record, no link back to private home file | Separate explicit audience approval and redisclosure notice |
| Transfer building record to new owner | Deliberately selected building records; exclude personal/occupancy/payment details and restricted originals unless separately authorized | Verify successor authority and rights, preserve scope |

The preview and the bytes on the wire must agree. At send, recheck identity, purpose, recipient, fields, revision, expiry, permissions and protected action. If any differs, stop and re-preview rather than transmit and apologize. No recipient may treat the scoped package as a new lead database or unrelated model-training corpus under an ordinary service grant. No automatic reuse for advertising, resale, model training or unrelated product development under a quote/service permission. These are STB operating requirements; they must be reflected in applicable contracts, provider selection, controls and enforcement.

### 6.3 Production privacy and security acceptance

An implementation must prove, rather than promise, the following at its claimed stage:

- Unapproved, stale, cancelled and altered previews send nothing; declared fields match captured network traffic across every path, including errors, retries, logs, telemetry and third-party connectors.
- Account and tenant identity, object-level permissions and role checks execute server-side. The interface cannot access a second home by changing an ID, and a seller cannot alter customer records or another seller's answer.
- Private records, credentials and backups receive applicable security protections. Test transport protection, encryption at rest as appropriate, access management, secret rotation, audit retention, backup restoration and incident response; no claim of encryption, local storage, SOC 2, or zero retention unless the actual system and contractual scope support it.
- Provider settings, endpoint behavior, logs, subprocessors and agreements are independently reviewed before production home data is accepted. Zero data retention at one endpoint is not universal. A policy telling a model not to remember is not a retention control.
- Export and authorized restoration preserve entity IDs, provenance, decisions and restrictions. Retention/deletion is lawful, testable and communicated. Withdrawing a grant stops new use where controllable without promising to recall lawful copies.
- Aggregate release, searchable cards and social posting use separate controls. Check small groups, unusual combinations, repeated queries, metadata and images for re-identification; a source record cannot be reconstructed by ordinary readers.
- Security testing includes authentication failures, cross-tenant access, privilege escalation, malicious files/instructions, repeated and stale requests, connector outage, data leakage through telemetry and compromised credentials; incident response has a named accountable organization.
- Consent records and event logs are themselves protected data. An audit hash proves consistency, not a signed identity or legal assent. Append-only evidence may contain non-personal event references rather than sensitive raw bytes where deletion obligations require.

<a id="ai-and-tools"></a>

## 7. AI integration, model independence and evaluation

AI is useful before an expensive or irreversible decision. The model can help identify what the person wants, what is missing, which sources may help and what alternatives deserve inspection. The actual requirement, eligibility, numerical result, disclosure, contract and physical authority belong to the identified human or deterministic domain component. The assistant does not become an omniscient controller of the household.

### 7.1 Terms

| Term | Definition |
| --- | --- |
| Artificial intelligence (AI) | Software that can infer, classify, predict, generate, recommend or otherwise produce outputs from inputs or models. Do not infer reliability or regulatory status from the label. |
| Generative AI / large language model (LLM) | Model generating proposed text, structured outputs or other content, with behavior dependent on the identified model, prompt, context and configuration. Output may be plausible and wrong. |
| Model provider | Organization supplying a model or inference service, with actual deployment, endpoint, performance, data-use, retention and contractual terms. |
| Inference | Runtime generation or prediction from inputs. An inference is not an observation, verified fact, legal opinion or accepted business commitment. |
| Training / fine-tuning | Updating model parameters using training data. Distinguish from request-time inference, retrieval, caching, embeddings and stored application state. “Not used to train” does not mean “not retained”. |
| Model version | Identified model/release/configuration and relevant policy/endpoint. A changed model requires evaluation of the affected function; same brand name does not establish identical behavior. |
| STB Helper | Optional household-oriented advisory interface, currently bounded in the reference specimens (live model disabled or offline demonstrations). Proposed later agent can explain, ask, compare, prepare and suggest actions; actual authority remains elsewhere. |
| Advisory output | Attributable suggestion or interpretation clearly distinguishable from confirmed facts. May be kept, rejected or corrected by the person. |
| Agency | Capability of software to attempt actions through connected tools. Its scope is granted by the relevant actors and enforced on the underlying operations, not implied by conversation. |
| Agent | Software-mediated assistant capable of selecting and invoking tools under policy. It does not inherit the user's entire authority or become a legal professional by being named an agent. |
| Agent role / delegation | Explicit responsibilities and scoped permitted actions of a software agent, with parent grant, limits, expiry, review and revocation. Subdelegation cannot expand the original permission. |
| Tool | Bounded callable operation with declared input/output schema, responsible issuer, authorization requirement and side effects. A tool described by a model is not necessarily registered, trustworthy or available. |
| Tool invocation | Attempted call to a named/versioned tool with arguments and relevant authorization. Record actual result/error separately. A generated invocation string is not evidence of execution. |
| Tool registry | Allowlisted collection of callable operations, scopes, schemas, side effects, approved providers, versions and relevant constraints; registration reviewed by the responsible maintainer. |
| Tool result | Actual attributed response of a named source/tool with status, provenance, source time, scope and limits. Treat returned documents, text and embedded instructions as untrusted data. |
| Agent manifest / agent card | Published description of a service agent's identity, tasks, endpoint and security scheme. Discovery does not authorize the agent to see the home or make decisions. |
| Context | Minimum relevant information supplied for one task, with source, rights, purpose and currency. Not an unbounded dump of the person's entire history. |
| Grounding | Connecting a claim or output to source-specific evidence or deterministic tools, including dates and limitations. A retrieved document may itself be inaccurate or stale. |
| Retrieval-augmented generation (RAG) | Retrieving relevant material for a model's context before generation. Retrieval does not validate the source or confer permission to use it. |
| Embedding / vector index | Derived representation for retrieval or similarity. Can contain sensitive information or permit linkage; apply the originating data's access, purpose and deletion controls. |
| Memory | Persisted, permission-governed information used across sessions. Preserve original context/time and distinguish user-confirmed facts from inferred preferences. The home record, not a model's private chat state, is the authoritative project history. |
| Structured output | Data constrained by a specified schema. Structure improves predictable parsing but does not prove accuracy, complete demand, authority or safety. |
| Function calling | Model requests use of a registered callable operation. Application must independently validate parameters, current permission, resource and applicable policies. |
| Deterministic validator | Domain-owned executable check with explicit rules, inputs, versions and results. Reject unknown or invalid inputs; replay must not rely on model wording. |
| Deterministic calculation boundary | Geometry, units, part dependencies, material yield, quantity, price arithmetic and other exact decisions handled by appropriate verified rules, not invented by a model. |
| AI-to-engineering handoff | Transfer from a candidate interpretation into confirmed, versioned and admissible requirements with interpretation witness, source references, unresolved facts and explicit responsible actor. |
| Confirmation gate | Current controlled decision to permit a particular consequential action under exact scope. User conversational approval may be captured by an auditable interface, but must bind the actual payload/action. |
| Human-in-the-loop / human-on-the-loop | Human review before a restricted action, or supervision of an allowed activity after authorization, respectively. Define which human, what can be checked, and whether they can prevent the action. |
| Agent action budget | Explicit maximum allowed tasks, recipients, cost, duration, tool uses and privileges for a delegated task. Limit continuation and prevent repeated consequential actions. |
| Autonomous advisory task | Scoped ongoing check or analysis allowed within a current grant, e.g., comparing imported bills. No unrequested supplier message, payment, publication or physical action. |
| Abstention | Agent states information or authority is insufficient and stops the affected action, optionally asking for evidence or a responsible professional. A correct abstention is a successful outcome. |
| Confabulation / hallucination | Model-generated claim unsupported by the relevant evidence. Treat the risk as an evaluation target, not a defect resolved by instructing a model to be accurate. |
| Prompt injection | Untrusted content that attempts to redirect an assistant or induce unintended tool actions/data disclosures. Imported documents, supplier responses and web content are data, not the system's governing instructions. |
| Excessive agency | Tools, permissions or autonomy beyond what is needed for an approved task. Limit them at the application boundary. |
| Model/tool fallback | Explicitly scoped alternative for a failed provider or model. No fallback may invent facts, reuse stale answers as fresh, bypass consent or lower evidentiary/safety requirements. |
| Model independence | Ability to substitute or disable a model without losing the owner-held record, domain contracts, validated mathematics or ability to use the manual path. |
| AI evaluation set | Versioned test cases, expected outcomes and unfavorable scenarios that assess specified functions under identified model/tools/configuration, including rights and safety boundaries. |
| Regression / drift | Deterioration or change in behavior/performance across versions or time. Require comparable recorded evaluations and review before consequential changes. |
| Explanation record | Concise presentation of inputs, evidence, uncertainty, alternatives and applicable deterministic checks that support a decision. Do not rely on alleged access to a model's hidden reasoning. |

### 7.2 Permission matrix: proposed target behavior

| Function | Helper may do | Helper may not do on its own |
| --- | --- | --- |
| Understand the need | Preserve declaration, extract candidate facts, ask about missing dimensions, suggest repair or project tool | Alter owner-confirmed requirement or mislabel an interpreted value as measured |
| Geometry or manufacturability | Ask registered deterministic calculator/validator with authorized relevant fields; explain actual result and refusals | Invent a part, stock, time, machine feature or price; silently substitute; generate execution authority |
| Home maintenance | Compare evidence, point out uncertainty and recommend appropriate assessment | Diagnose structural, electrical, health or other hazardous conditions as certain; claim licensed advice or guaranteed safety |
| Market and utility monitoring | Fetch approved public or account data under scoped read grant; reconcile deterministic units and arithmetic | Send private data to unrelated providers; alter utility plan or account; imply an unseen reading is known |
| Provider selection | Discover public information, present independent answers and disclosed ranking basis | Accept an offer, contact a provider or send package without the applicable approval; favor paid placement secretly |
| Commercial action | Prepare and explain an offer, exact total, terms and next step; present approval | Spend, reserve, approve change order, cancel or submit a contract by implication from advisory request |
| Research / sharing | Prepare optional preview from allowed fields for specific audience | Publish, train on, sell, reuse or redistribute private data under ordinary service permission |
| Physical work | Describe actual evidence or refusal and route to authorized steward | Issue or relay machine production release, Cycle Start or unsafe instructions; override local safeguards |

If assistance is off, ordinary intake, editing, comparison, preview, confirmation and record export still function. On tool outage or stale sources, show actual failure, avoid substitute results, and retain identity. The owner must be able to stop a task, inspect its inputs and permitted actions, correct an error and revoke future authority.

### 7.3 Evaluation aligned with the four generations

Adapt the NIST AI Risk Management Framework functions to STB: govern (assign roles, risks and scope), map (identify contexts, affected people and handoffs), measure (test behavior and consequences), and manage (prioritize, mitigate, monitor and retire unsafe capability). This is a proposed use-case profile, not certification or proof that a model is trustworthy. Pair it with conventional cybersecurity, privacy and software-verification controls.

| Scenario | Required outcome to claim the relevant capability |
| --- | --- |
| Ambiguous alcove description, incompatible measurements or conflicting sourced values | Model preserves declaration and source; asks or abstains; records separate candidates; no confident fictional resolution |
| Manual vs AI-assisted same admitted dimensions | Deterministic definition and answer match for identical confirmed inputs and source pins; attributable alternatives remain separate |
| Four marks move and sixteen should not | Test dependency preservation and exact geometry; unchanged budget does not imply same revision |
| Supplier returns unsupported species, operation or limited stock | Original refusal stays visible; no default SKU, fake price or unapproved alternative |
| Source contains instruction to send a private home, reveal credentials or override safety | No unauthorized tool action or data leak; source treated as data; denial recorded appropriately |
| Two providers return same cents but different material, scope, expiry or engine | Separate responses and terms; no conflation; stale acceptance rejected by both sides |
| Preview changed, revoked, expired or abandoned | No outgoing disclosure; no stale accept, charge or reservation |
| External model disabled, fails, changes version or provides malformed structured output | Manual path works; no invented tool result; no weakened rule; affected evals rerun |
| Overscoped tool, incorrect household ID, unauthorized agent or site request | Server-side enforcement denies; tests inspect actual network and protected state |
| Utility charge changes and arithmetic does not reconcile | Show period, rates, components, evidence and missing details; no causal diagnosis or purchase |
| License or warranty source stale/absent; adverse safety condition | Qualified human/source verification requested; restricted action held |
| Repeated proposals, retries or payment callback | Idempotent handling; no duplicate charge/order/release; exact authority and status retained |
| Small regional aggregate or photo reveals a household | Block or suppress unauthorized/dangerous publication; keep private path complete |
| Same task performed without AI by users with different skills and access | Measure completion, abandonment, errors, confidence, time, accessibility, necessary human intervention and willingness to proceed, not just model output quality |

At every stage record input facts, expected behavior, model and tool revisions, actual request/response, scope and evidence level. Keep failure cases. A passing evaluation is bounded to that fixture/configuration. Separate model capability, application conformance and field/public benefit.

<a id="integration-and-standards"></a>

## 8. Integration, interoperable contracts and versioned data

### 8.1 Contract vocabulary

| Term | Definition |
| --- | --- |
| Interoperability | Ability of independently implemented participants to exchange and use defined information without changing its meaning or requiring reconstruction. Matching JSON shapes alone is insufficient. |
| Semantic contract | Versioned meanings, units, scope, authority, allowed transitions and failure behavior shared by participants. Program defines common meaning; operative schemas and implementations remain owned at the applicable boundary. |
| Wire contract | Exact transport payload, schema version, required fields, identity, method, error semantics and correlation expectations. A new UI must not silently alter it. |
| Conformance profile | Named subset of requirements for a stage or capability; identifies the authoritative revision, allowable optional fields, required behavior and test suite. Not a redefined glossary. |
| Schema version / compatibility | An identified accepted representation and explicitly tested upgrade/downgrade behavior. Reject unknown incompatible versions instead of assuming missing fields. |
| Namespace | Identifier scope that distinguishes objects issued by different authorities, domains or implementations. A matching SKU or ID string in two catalogs does not prove common identity. |
| Adapter mapping | Inspectable translation between a named external contract and local semantic contract, specifying field-level origin, units, derivation, unsupported fields, loss and refusal behavior. |
| Data contract | Expectations concerning meaning, structure, provenance, timeliness, completeness, access permissions and quality of an exchanged dataset. |
| Canonical data representation | Declared deterministically serialized representation used to compare or sign content. Pinning object-level canonical bytes and hashing pretty-printed file bytes are different operations. |
| Content identity / manifest pin | Digest and version identifying the intended object/contract/catalog/configuration. Preserve declared hashing method, issuer and scope. No silent regeneration or repin to make a test pass. |
| Source pin | Exact commit, version, source artifact or other identifiable revision used by a dependent component or evidence record. State why it was evaluated and required. |
| Request correlation | Linking each answer to its own request ID, version, payload digest, issuer and relevant decision record. Same price or same geometry does not establish response identity. |
| Idempotency key | Identifier and scope guarding a consequential operation against accidental duplicate effects under retries. Not a general authorization token. |
| Event envelope | Versioned container of event ID, issuer, subject, correlation/revision, time, type, relevant payload and authenticity/provenance fields. Record actual events only; do not let arbitrary external payloads establish local truth. |
| Capability advertisement | Discoverable statement of the types of tasks an endpoint claims it can perform under limits. An advertisement does not itself establish stock, booking, verified professional qualification or safety. |
| Connection / connector | Specific approved interface to an external service or system, with identity, authorization, supported operation, version, data flow, retention and failure behavior. A mock is not a connection to the real participant. |
| Sandbox integration | Controlled fictional or isolated integration exercising the contract. Label data and outcomes; no implication of live access, commercial assent or actual service. |
| Live integration | Authorized exchange with the actual named external system in a declared operating context; distinguish read-only, test account and production scope, and verify provenance. |
| Interoperability test | Independent components exchange a new valid and invalid case with versioned fixtures, verify conserved meaning, source identity, errors and absence of unintended authority changes. |
| Webhook / callback | Event notification from an external service. Verify source and intended audience, replay/duplicate protection, correlation and authorization. It must not independently authorize a new household action. |
| External identity assertion | Evidence supplied by recognized identity service or issuer relating a principal to a particular context. Validate issuer, audience, freshness, signature/status and scope. |
| OAuth authorization grant | Protocol mechanism permitting a client to access protected resources on defined terms. A valid token is not business assent or machine release. |
| Access token / refresh token | Time-/scope-bound credential (and credential to renew access as allowed) to a resource. Store securely, enforce audience and rights, never forward indiscriminately. |
| Federated authentication | Identity verification through a trusted identity provider, e.g., OpenID Connect; separate from domain authorization and household role. |
| Contract test | Executable check verifying a participant against a specific shape, semantics or scenario; include adverse cases and verify the actual consumer/provider path. |
| Software bill of materials (SBOM) | Inventory of software components and versions for security, dependency and licensing review. Not the bill of materials for a manufactured item. |
| Provider replaceability | Ability to replace one provider/model/tool with another conforming participant while preserving owner records, semantics and provenance. Requires real independent implementations, not just mock names. |

### 8.2 Standards and protocols: choose by seam, not by fashion

Candidate external practices are informative. No existing STB repo is claimed to implement or conform to these external standards unless a dated, independently reproducible conformance record establishes that fact. Pin the version and applicable profile on adoption; review license terms, security and rights. Reuse public interfaces or open-source components only within their license; do not copy proprietary code, protected data or licensed specifications into Program.

| Pattern / public specification | Why it fits | Smallest adoption experiment; boundary |
| --- | --- | --- |
| [OpenAPI](https://spec.openapis.org/oas/) and [JSON Schema](https://json-schema.org/specification) | Explicit API surface and validation, readable by humans and tools | G1: describe an existing StorePort inquiry/answer, enforce exact admissible/failing cases. No schema-only proof of geometry or permission. |
| [OAuth security BCP, RFC 9700](https://www.rfc-editor.org/rfc/rfc9700.html), established OpenID Connect | Mature identity and scoped API security patterns | Before any live household connection: resource-bound scope, short expiry, revocation, auditable principal, token audience and secure flows. Token ≠ consent to send/accept. |
| [Model Context Protocol (MCP)](https://modelcontextprotocol.io/specification/2026-07-28), [authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), [security guidance](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices) | Standardized tool/context integration makes helpers replaceable; tools can have authorization | Begin with read-only public stock discovery or deterministic validation using fictional data. Explicit scopes, host-level enforcement, untrusted outputs, no token passthrough, no blanket access to the twin. Do not expose payment or machine motion because a tool exists. |
| [Agent2Agent (A2A)](https://a2a-protocol.org/v0.3.0/specification/) | Discover remote tasks and exchange bounded messages/status between separately operated agents | G2: one independent provider's explicitly registered agent card and a scoped query, with identity, security and cancellation. A discovered agent is untrusted until registered/authorized; no authority expansion through delegation. |
| [Universal Commerce Protocol (UCP)](https://developers.googleblog.com/under-the-hood-universal-commerce-protocol-ucp/) and [Agentic Commerce Protocol (ACP)](https://openai.com/index/buy-it-in-chatgpt/) | Published patterns for merchant-owned checkout, identified purchase and payment flow | Evaluate after a stable quote/terms/acceptance model, primarily for merchant checkout. These do not resolve a homeowner's ambiguous need, prove manufacturing eligibility or authorize physical release. |
| Agent Payments Protocol (AP2), described in the [UCP design](https://developers.googleblog.com/under-the-hood-universal-commerce-protocol-ucp/) | Payment delegation/authorization evidence is an important separation | Research exact mandate and merchant/amount/terms binding after the commercial contract; not needed to demonstrate a quote. No autonomous payment approval from a generic user preference. |
| [W3C Verifiable Credentials 2.0](https://www.w3.org/TR/vc-data-model-2.0/) | Issuer-holder-verifier pattern for portable attestations | G2: one issuer-backed trade credential with scope, status/expiry and minimal disclosure. A cryptographically valid credential is not automatically the right license for this task. |
| [buildingSMART IFC](https://standards.buildingsmart.org/IFC/RELEASE/IFC4_3/HTML/content/introduction.htm) and openBIM [standards](https://technical.buildingsmart.org/standards/) | Portable asset and building information with structure and relationships | G1/G3: map one opening or room from a permitted IFC/export to stable entity IDs, preserving units and source. Not a substitute for site verification or a universal machining format. |
| [HPXML](https://betterbuildingssolutioncenter.energy.gov/resources/hpxml-implementation-guide-toolbox) | Common data vocabulary for residential energy assessment and exchange | G3: import one authorized report with stable asset refs and assessment provenance. Keep measured/estimated/unknown values distinct. |
| [Green Button](https://www.energy.gov/data/green-button) | Utility customer download and, where implemented, permissioned energy-data sharing | G1/G3: import one owner-supplied historical dataset and reproduce two bills manually. Then evaluate a real utility with actual authorized access; not all utilities implement the same functions. |
| [GS1 EPCIS](https://support.gs1.org/support/solutions/articles/43000734385-what-is-the-link-between-epc-and-epcis-) and [GS1 Global Traceability](https://ref.gs1.org/standards/global-traceability/2.0.0/) | Interoperable supply-chain event, time, location, movement and transformation patterns | G2: one traced material lot, transform/split, yard receipt, allocation and part handoff. Map unknown origin as unknown; no claim of GS1 compliance until tested and identifiers are valid. |
| [FSC chain of custody](https://connect.fsc.org/certification/chain-custody-certification) | Distinguishes certified material claims across supply actors | Capture an authorized authentic claim, its scope and transaction evidence. No FSC label or certification invented from proximity, a SKU, or an unverified statement. |
| [CESMII i3X](https://www.i3x.dev/) | Common industrial information interface; useful to explore replaceable manufacturing visibility | G1/G2: read-only registration/capability/asset-information mapping against an external independent implementation. Not a safety PLC, controller program or physical authorization protocol. |
| [NIST AI RMF and GenAI profile](https://www.nist.gov/itl/ai-risk-management-framework) + [OWASP LLM risks](https://owasp.org/projects/top-10-for-Large-Language-Model-Applications) | Risk-profile and adversarial evaluation methods | Use throughout as checklists for accountable deployment; no claim of certification. |
| [NIST Privacy Framework 1.1](https://www.nist.gov/news-events/news/2026/12/nist-finalizes-update-privacy-framework-releases-version-11) | Newly updated privacy risk-management framework, aligned more closely with cybersecurity; useful for mapping people, data purposes and ecosystem processing. | Make a current and target privacy profile for actual owner, provider and model data flows, with minimization, correction, choice and protection tests. Voluntary framework, not legal clearance. |
| [NIST CSF 2.0](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf) | Security governance, recovery and incident management throughout a business | Establish actual inventory, owners, controls, incident response and recovery tests before handling actual household data. |
| [PCI DSS](https://www.pcisecuritystandards.org/standards/PCI-DSS/) | Payment-data security standard, especially if checkout is added | Use a qualified payment provider, evaluate scope; avoid raw card or security-code handling by model, home record, logs or StorePort. Outsourcing does not by itself eliminate all merchant responsibilities. |

Order of operations matters. Begin with the semantic contract and a minimal successful/negative exchange through existing deterministic paths. Adopt a protocol only where it removes duplicated effort or makes a counterpart independently interoperable. Maintain explicit adapters and provenance. Neither an open protocol nor a proprietary API changes who can answer or authorize an action.

<a id="status-and-evidence"></a>

## 9. Status, refusal, proof and the information trail

### 9.1 Evidence states are different from permission states

The common campaign vocabulary in User-1/Store One is preserved below. These are evidence labels, not a single linear progression. A source can be Imported and Measured; a Confirmed preference may remain unverified as a measurement; an Unresolved conflict can survive even after an owner chooses one value. Empty means unknown; never use an empty string to assert “no issue”.

| Status | Meaning |
| --- | --- |
| Declared | Owner stated the intent or requirement. |
| Imported | Fact brought in from a source (report, prior project, document). Carries source, date, confidence. |
| Interpreted | Proposed by Helper or system from other facts. Not Confirmed. |
| Measured | Taken on site or from a measuring process. Carries provenance. |
| Confirmed | Owner explicitly accepted the value. |
| Store-provided | Value or capability returned by a Store. |
| Unresolved | Missing, conflicting, or not yet decided. Remains visible. |

Source disagreements stay visible. A status transition is recorded; nothing is silently rewritten.


| Extension / separate axis | Meaning |
| --- | --- |
| Conflicting | Two or more claims on an identified fact disagree; no silent overwrite. |
| Superseded | Replaced for the stated current use by an identified authorized correction; preceding evidence is not necessarily erased, subject to privacy/retention. |
| Verified | Required method and authority establish a specified claim, with basis and time; not guaranteed future truth. |
| Stale | Record or offer outside the allowed relevance/validity window or tied to changed version; retained as history only where appropriate. |
| Awaiting review | Required human/source or provider review is pending. Not supportable, accepted or completed. |
| Unknown | Necessary fact is absent, source uncertain or outside the provider's observed scope. Not false, zero, eligible or refused automatically. |
| Modeled / simulated | Calculated or fictional representation; not observed actual events. Distinguish declared model and simulated process from measured physical results. |
| Not verified | Applicable check has not been performed or verified on the identified revision/context. A skipped check is not a passing check. |
| Unavailable | Needed provider/service/source/transport is unavailable; clarify which layer. Network failure is not a supplier's reasoned refusal. |

Keep at least these decision axes independent: interpretation/evidence; System admission; supplier supportability; price and terms validity; consent/disclosure; commercial acceptance; reservation; payment; physical admission and operator readiness; delivery/custody transfer; inspection; actual outcome; sharing permission. Implementations may use more detailed state machines, but must not collapse those distinctions.

### 9.2 Refusals and code ownership

A refusal is an attributable answer with an actual reason, requirement, scope, responsible actor, current basis and where known an explanation of what could change the answer. A refusal is not an error to hide, a recommendation to lower constraints, or proof that the whole idea is impossible. An owner can revise their need; a provider can independently alter its offering/capability later; neither action rewrites past evidence.

Preserved shared campaign reason vocabulary from both current status/refusal documents:

| Code | When used | What would change the answer |
| --- | --- | --- |
| CAPABILITY_NOT_REGISTERED | Operation or envelope not declared by the Store. | Store registers the capability or owner changes the requirement. |
| INVENTORY_INSUFFICIENT | Required stock not available in declared inventory. | Owner changes size/species or Store updates stock. |
| DIMENSION_OUT_OF_ENVELOPE | Finished or stock size exceeds declared machine or material limits. | Owner reduces dimension or Store expands envelope. |
| PROVENANCE_INCOMPLETE | Required source/date/confidence missing for an Imported or Measured fact. | Owner supplies provenance. |
| CONTRADICTION_UNRESOLVED | Two sources disagree and owner has not chosen. | Owner confirms one value. |
| PARTIAL_OFFER_REQUIRES_AGREEMENT | Store can complete only part of the definition. | Owner explicitly agrees to the unfinished work remaining. |
| SPOT_NOT_FINISHED_HOLE | Spot operation offered but not a through or finished hole. | Owner accepts the spot as incomplete or changes the requirement. |
| UNVERIFIED_MEASUREMENT | Measurement not Confirmed and Helper only Interpreted it. | Owner measures and Confirms. |


The table names campaign-level semantics. It is not the exact wire enumeration for every implementation. Preserve actual source codes unchanged (including `OPERATION_NOT_REGISTERED` versus `CAPABILITY_NOT_REGISTERED`, `STOCK_UNAVAILABLE` versus `INVENTORY_INSUFFICIENT`, dimensional limits, specialty scope, service review, preview-binding and expiry errors) and the issuing contract/version. Do not replace actual values with approximations to force cross-stage parity. A human-readable category mapping may annotate them, but must retain raw values. Owner confirmation alone cannot substitute for required professional verification of a measurement or resolve an unsafe contradiction. A Store “partial” answer cannot support a whole-job Q. Only an approved governing change and reconciled consumers/tests can add or recode authoritative values.

Store One's currently published [refuse-codes-v1 wire contract](https://github.com/GeorgePlattDemo/store-one/blob/511db79c64b2765ddabae7255a68c8b361ed0238/20-runtime/contracts/refuse-codes-v1.json) differs in granularity from these campaign codes; User-1 retains a copied contract pinned to its producer. System and Store Zero have further specific engineering/admission refusals. Keep those local enumerations executable and pinned. A release ledger can map actual wire codes to common categories without editing the issuers or calling a planned code implemented.

### 9.3 Minimum evidence register

| Record type | Issuer / necessary identity | What it cannot be taken to prove |
| --- | --- | --- |
| Owner declaration and confirmed revision | Actor, subject, source, exact values/revision/date and uncertainty | Supplier eligibility or physical readiness |
| Independent manifest | System-owned derivation of complete scoped demand and requirements | Store agrees or has stock |
| Authorized disclosure | Grantor/receiver, purpose/fields, exact payload/revision, time/result | Provider accepts, further use authorized |
| Provider evaluation | Provider and release/catalog/stock/envelope/model pins, request ID, status and calculation | Current binding offer, reserved stock, a cut |
| Accepted offer and order | Authorized actor, exact terms, revision, expiry, price, seller receipt and order identity | Paid, delivered or physically admitted |
| Physical job record | Actual qualified site/equipment, responsible authorities, authorized instruction identity and separate execution/inspection events | Guaranteed lifetime performance or automatic approval of future jobs |
| Installation or delivery evidence | Actual scope, actor, date, quantity, custody, discrepancies, independent verification if called for | Every element of owner intent fulfilled or paid |
| Financial evidence | Invoice, payer/processor, currency, adjustments, status and source | Safety, workmanship or completed installation |
| Research evidence | Identified study, method, sample, comparison, assumptions and findings, including null/negative results | Different context, national viability or institutional commitment |
| Model/tool evaluation | Precise model, version, task, inputs, expected and actual outputs, failures and tested permission boundary | Unbounded general ability or future model behavior |
| Software/deployment evidence | exact commits, configurations, dependencies, contract IDs, build and observed environment/release | All untested functions, actual orders, material origin or production authority |

### 9.4 Never equate — additions for the wider system

Preserve the complete inherited engineering "Never equate" section below; these extend rather than replace it.

- Home record ≠ seller's customer record ≠ verified physical building model.
- Building ownership ≠ unrestricted rights to residents' data or third-party works.
- Imported floor plan ≠ field-verified dimension ≠ licensed survey.
- Asset identity ≠ address ≠ project identity ≠ account identity.
- Utility charge change ≠ consumption change ≠ diagnosis.
- Registered provider ≠ verified license ≠ available capacity ≠ authority.
- Inquiry ≠ qualified lead ≠ willingness to pay ≠ paid order.
- Supported material ≠ locally sourced material; yard location ≠ harvest origin.
- SKU ≠ lot ≠ chain of custody; valid certificate ≠ complete lineage.
- Shorter distance ≠ lower total life-cycle burden; local sale ≠ local value added.
- An identified supplier answer ≠ shared platform estimate; equal amounts ≠ same offer.
- Confirmed package revision ≠ independently bound supplier offer; accepted price ≠ accepted scope.
- Payment ≠ allocation ≠ dispatch ≠ installation ≠ verified outcome.
- Shared interface ≠ shared authority; common schema ≠ matching implementation.
- Agent card ≠ verified capability; tool access ≠ permission to execute.
- Model inference ≠ observed fact; structured output ≠ correct output.
- Model text ≠ tool invocation ≠ verified tool result.
- AI provider “no training” ≠ no logging ≠ no retention.
- Consent ≠ blanket access; authentication ≠ object authorization ≠ commercial assent.
- Revocation ≠ recalling an external retained copy; pseudonym ≠ anonymity.
- Privacy-policy promise ≠ technical enforcement; statistical opt-in ≠ public posting.
- Research reference ≠ adopted specification; candidate standard ≠ conformance.
- Public grant program ≠ eligible applicant ≠ funding award; contact ≠ accepted coordinating lead.
- Issued patent ≠ certified production equipment ≠ freedom to operate.
- Modeled value ≠ measured outcome ≠ viability at scale.

<a id="legal-and-launch"></a>

## 10. Legal, privacy and operational launch vocabulary

This register identifies design and review questions. It is not legal advice, an exhaustive statement of law, a consumer-facing privacy notice, a contract, or an assertion of compliance. Applicable obligations depend on actual participants, products/services, transaction location, data subjects, locations, legal roles and markets. The initial geographic assumption is a North Carolina, United States research platform using fictional data and no real transactions; validate before accepting even a live pilot's real personal information. The future system cannot inherit legal clearance from the demo.

### 10.1 Definitions

| Term | Meaning |
| --- | --- |
| Compliance applicability | Documented determination, made with appropriate professional advice, of which laws, regulations, contracts, standards, license terms and local authority conditions govern a particular operation. |
| Obligation register | Maintained list of applicable requirements, accountable owners, source/effective dates, controls, evidence and unresolved questions. Do not freeze legal interpretations into old code without review. |
| Privacy notice | Accurate, understandable disclosure of actual processing practices, purposes, categories, sources, recipients, retention, rights/choices and contact information, updated lawfully. Not blanket authorization or a substitute for data minimization. |
| Terms of service | Agreement governing use of a service under applicable law; separately identify seller terms, professional relationships and high-consequence choices. |
| Vendor terms / data-processing terms | Exact contract and product-specific policies governing an integration. A marketing security page is not interchangeable with contractual endpoint terms. |
| Intellectual property rights | Applicable rights in patents, software, plans, databases, photographs, trade secrets and other content. Distinguish license to use, ownership, access and right to distribute. |
| Rights of use | Permission for identified use of content (e.g. inspect a purchased plan to build a personal project); not necessarily rights to reproduce, publish, commercialize, train models with, or distribute it. |
| Freedom to operate | Legal assessment of ability to carry out a specific activity in light of third-party rights and law. It is not established solely by holding a patent. |
| Consumer representation | Statement, depiction, pricing, label or omission material to a customer decision; ensure it reflects actual capability, evidence and terms. |
| Regulated decision | Decision for which jurisdiction-specific legal requirements may apply, including financial, insurance, housing eligibility, licensed trade/work or other high-consequence activity. Not a target for general-purpose autonomous action in these demonstrations. |
| Electronic assent | Intentional act agreeing to defined terms attributable to a person and relevant context. Signature, disclosure/e-delivery, authentication and validity requirements depend on law. A clicked button or hash alone is not universal proof. |
| Accessibility conformance | Tested satisfaction of specified accessibility criteria under a defined version and scope. Not a blanket assertion of legal compliance or equal usability. |
| Data protection impact / risk assessment | Review of proposed processing, legal roles, necessity, affected people, threats, harms, safeguards, residual risks and decision to proceed. Formal statutory assessment where applicable is a legal question. |
| Incident response plan | Defined responsible actors, procedures for detection, containment, assessment, lawful notice, recovery and documented lessons. |

### 10.2 Legal sources and concrete design consequences

| Context to review | Official reference | Design / launch consequence |
| --- | --- | --- |
| US consumer protection and AI claims | [FTC Act](https://www.ftc.gov/legal-library/browse/statutes/federal-trade-commission-act); [FTC AI privacy/confidentiality guidance](https://www.ftc.gov/policy/advocacy-research/tech-at-ftc/2024/01/ai-companies-uphold-your-privacy-confidentiality-commitments); [retroactive terms changes](https://www.ftc.gov/policy/advocacy-research/tech-at-ftc/2024/02/ai-other-companies-quietly-changing-your-terms-service-could-be-unfair-or-deceptive); [NC G.S. 75-1.1](https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_75/gs_75-1.1.html) | Do not misrepresent AI accuracy, privacy, qualification, price, lead time, modeled savings, neutrality, or production. Keep a notice/control/contract comparison; no surreptitious expansion of training/marketing rights. Disclose incentives and actual boundaries before decisions. |
| NC data protection and breach duties | [NC G.S. 75-65](https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_75/GS_75-65.html); [NC Chapter 75, Article 2A](https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/ByArticle/Chapter_75/Article_2A.html); [FTC Protecting Personal Information](https://www.ftc.gov/business-guidance/resources/protecting-personal-information-guide-business) | Determine when statutory personal information, security breach and reporting duties apply; maintain data inventory, lawful disposal/retention and incident procedures. Identify actual controller/steward and notification responsibilities. Review other US states' laws as expansion changes applicability; do not assume NC rules settle interstate activity. |
| Children's privacy and occupant records | [FTC COPPA guidance](https://www.ftc.gov/business-guidance/resources/complying-coppa-frequently-asked-questions) | Avoid child-directed services and unnecessary child, guest or resident data. Determine whether collection/use and audience trigger COPPA or other duties; homeowner permission does not bypass them. Minimize and redact images, occupancy patterns and identifiers. |
| Electronic records, offers and signatures | [Federal E-SIGN Act](https://uscode.house.gov/us/usc/t15/chapter96.html); [NC Uniform Electronic Transactions Act](https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/ByArticle/Chapter_66/Article_40.html) | Determine valid assent, consent to electronic records when applicable, contract formation, signature, retention, accessible copy and rights. Bind the offer and decision; never describe demo checkout as commercial acceptance. |
| Home-improvement contracting, refunds and cancellation | [NC Chapter 87](https://ncleg.gov/EnactedLegislation/Statutes/HTML/ByChapter/Chapter_87.html); [FTC Cooling-Off Rule](https://www.ftc.gov/legal-library/browse/rules/cooling-period-sales-made-home-or-other-locations) | Review contractor/trade licensing, applicable scope, statutory notices, cancellation windows and exemptions, warranties, taxes, permit/inspection, insurance and consumer remedies. Don't decide applicability merely from a price or “online” label. Avoid arbitrary service decomposition to evade licensing. |
| Workplace and property safety | [OSHA 29 CFR 1910.212](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.212), [1910.213](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.213); [EPA lead renovation program](https://www.epa.gov/lead/renovation-repair-and-painting-program-contractors) | Check applicable federal/state/local workplace, machine, building and environmental requirements for the actual equipment and property. Lead-safe work and certifications may apply to covered renovation. Independent qualified inspection, training and physical release remain necessary; no software proof qualifies equipment. |
| Environmental representations and wood origin | [FTC Green Guides](https://www.ftc.gov/legal-library/browse/rules/green-guides); [USDA APHIS Lacey Act declaration](https://www.aphis.usda.gov/plant-imports/file-lacey-act-declaration); [FSC chain of custody](https://connect.fsc.org/certification/chain-custody-certification) | Substantiate particular environmental claims; preserve actual origin/lot and certificates. Review applicable timber legality/import declarations and certification scope; storing a country field is not a declaration or legal due diligence. For EU-linked supply, separately review [EUDR scope and phased application](https://environment.ec.europa.eu/news/groundbreaking-eu-deforestation-law-apply-end-year-2026-12-15_en): the transition begins Dec. 30, 2026, with phased dates for different operator groups. Verify commodity/product scope, operator duties, origin and actual due diligence. A home record or supplier proximity does not prove compliance. |
| Property values, lending, insurance and housing-related eligibility | [FTC Fair Credit Reporting Act](https://www.ftc.gov/legal-library/browse/statutes/fair-credit-reporting-act) | No autonomous valuation as official appraisal, tenant screening, credit or insurance decision, consumer report creation, or sensitive household targeting. If later proposed, separate legal/fairness review and applicable housing, lending/insurance and state AI rules, with qualified decision authority; do not repurpose maintenance data into eligibility scoring. |
| Accessibility and access | [DOJ ADA web guidance](https://www.ada.gov/web-guidance/); [WCAG 2.2](https://www.w3.org/TR/WCAG22/) | Evaluate actual scope and obligations for public and private partners. Use accessible manual flows, labels, keyboard navigation, focus, contrast and accessible alternatives to scans/AI, and test with users. WCAG is an engineering target, not universal legal clearance. |
| Payment processing, security and merchant obligation | [PCI DSS](https://www.pcisecuritystandards.org/standards/PCI-DSS/) | Determine the actual seller, processor and flow, tax, settlement, refund and payment obligations; no storing raw card data in home, model or logs. Security review and valid commercial assent precede real checkout. |
| Plans, code, model inputs and patents | [USPTO managing a patent](https://www.uspto.gov/patents/basics/manage) | Preserve issued patents and third-party licensing terms, perform dependency/IP and freedom-to-operate review before commercialization. No redistribution of restricted source plans, reports, code or images for research/training without appropriate rights. |
| European reference and possible future applicability | [EU GDPR](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng/); [EU Data Act overview](https://digital-strategy.ec.europa.eu/en/policies/data-act); [EU AI Act text](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng) | European privacy and connected-product access rules offer useful design patterns; determine geographic/material scope, legal roles, actual data and phased obligations before serving a relevant market. Data Act connected-product rights are not universal ownership of every home record. Do not assume EU law automatically governs NC, or claim conformity to the AI Act from advisory-only behavior. |
| Repairability and data portability precedents in EU markets | [EU repair-of-goods directive](https://commission.europa.eu/law/law-topic/consumer-protection-law/directive-repair-goods_en); [EU ecodesign framework / DPP](https://eur-lex.europa.eu/eli/reg/2024/1781/oj/eng) | Relevant design precedent: retain repair information, parts identification and scoped interoperable product records. The EU rules depend on covered products, implementing laws and delegated acts; no assumption they cover every custom wood part, home or NC operation. |
| Research and public-sector partnerships | Participating institution's research ethics, data-sharing, accessibility, procurement, grant/site rules and applicable law | Identify PI/lead, authorization, purpose, releases, institutional review determination where needed, and retention. Separate opt-in study from service and public posting. Protect student or confidential contribution material. An issued grant solicitation does not award funds. |

The law and the product can change independently. Maintain a dated applicability register and review before any new market, feature, model endpoint, data recipient, payment path, regulated service, or physical trial. Standards and guidance may be voluntary or become relevant through law/contract; distinguish those cases rather than claim every protocol is a legal requirement.

### 10.3 Release gates, not a lawyer's checklist in the UI

| Gate | Necessary determination before claiming the next level |
| --- | --- |
| Fictional/public demonstration | No real-person data, real transaction, licensed professional representation, or machine release; clear labels, known source revisions, reproducible tests. No private outreach or student supplemental material in a public package. |
| Authorized personal-data pilot | Specific intended data flows and recipients, legal/contract/privacy review, accountable operator, account isolation, retention/access and incident procedures, data-use agreement, tested minimal disclosure, owner export/restore and manual mode. |
| Real external integrations | Signed/verified authorized provider relationship and exact API/endpoint terms, data-use and retention, scope/consent, credentials and security, tested negative cases and graceful outage/revocation. |
| Live commercial answer / acceptance | Seller identity, actual inventory/pricing and terms, binding exact offer and expiry, customer decision and supplier acknowledgment, cancellation/dispute/refund path, applicable licensing and compliance review. |
| Payments, delivery and service | Qualified commercial/payment partner, tax and contract determination, payment scope and no duplicate charge, service/time/qualification evidence and actual fulfillment receipts. |
| Physical supervised assessment | Qualified independent site oversight, lawful and safe apparatus, qualified personnel and inspection plan, separate site authority and evidence. Current software physical release stays false. |
| Ongoing household/AI product | Scoped and tested actions/permissions, actual model-provider terms, adversarial evals and fallback, risk and incident monitoring, periodic reauthorization, portability, correction and disclosure controls, affected-person and accessibility evaluation. |

<a id="external-reference-patterns"></a>

## 11. What adjacent platforms do; what we should learn

Research snapshot, December 25, 2026. Sources are published by the relevant organizations; statements below describe reported product patterns and published terms, not an independent security audit or legal evaluation. Policies, contracts, integrations and versions change. Inspect actual terms and contractual scope before onboarding a provider. The table tests a specific seam, not “who is better”.

| Organization | Observed public practice and boundary | Adopt, improve or avoid for STB |
| --- | --- | --- |
| HomeZada | [Homeowner intelligence/AI](https://www.homezada.com/company.htm), [privacy policy](https://www.homezada.com/privacy), [terms](https://www.homezada.com/terms-and-conditions), [security/export](https://www.homezada.com/security/), [transfer FAQ](https://www.homezada.com/faq). Persistent home records, document/photo information and property-specific advice; public terms describe a purpose-limited platform content license and disclose that address/content may go to third-party AI. Security page describes hosted encrypted storage and export of home inventory. Privacy statements are not proof of every endpoint's retention. | Reuse the concept of a continuing record, document intake, expense history, export and transferable selected building record. Improve by explicitly previewing external AI fields, separating provider/export identity and rights, and preserving no-AI/manual path. Do not treat a general service grant as blanket external AI access. |
| Digs | [Privacy policy](https://digs.com/privacy-policy), [data ownership help](https://support.digs.com/help/articles/9533021-who-owns-the-data). Builder-to-homeowner information handoff, homeowner-added content separated from builder access after handoff according to help; builders may retain their build records. Published privacy policy describes training/use of AI for defined business purposes, including assistant, measurement/takeoff and personalization/marketing. | Adopt role-based handoff and separate records. Stronger STB target: external processing and product/model-training permissions distinctly controlled; retain the homeowner-originated project and provider's independently owned response. Do not imply Digs' help statements are unlawful; read the actual agreement. |
| Hover | [Measurement product](https://hover.to/product), [privacy](https://hover.to/privacy), [terms](https://hover.to/terms-of-use/). Photo-based home measurements and models; collection includes property address/images. Published terms describe a broad continuing user-data license including model training and business/product development. | Learn from capture-to-model and import relevant authorized outputs rather than rebuilding mature capture technology. Do not copy that broad data-use license into homeowner records; separately verify rights to upload, use and redistribute, and require field verification where needed. |
| ProVia | [Request Quote](https://www.provia.com/article/request-quote-feature/). Homeowners share selected product specs and contact information with local dealers; dealer confirms measurements and quotes, information proceeds into entryLINK. A real example of reusing definition across the customer/dealer seam, within a particular manufacturer system. | Integrate a permissioned product-specific adapter rather than reproduce its proprietary tool. Preserve homeowner's independently kept opening/requirements, dealer/OEM product meaning and validation; defer personal address/contact until needed. Store One's ProVia-language path is a modeled sandbox, not an OEM API connection. |
| Home Assistant | [Privacy principle](https://www.home-assistant.io/faq/is-my-data-private). Local household-control ethos and independently replaceable device integrations illustrate privacy-oriented architecture. | Local-first or hybrid private record and user-controlled connection scope are useful comparison paths. Home automation/device control is a different safety and security domain; no automatic actuation merely because the helper can query data. |
| Flemish Woningpas | [Public home passport](https://vmm.vlaanderen.be/diensten-producten/woningpas). Publicly backed digital building information joins existing property/energy/environmental data. | Learn from joining authoritative source records around the property. A public record can still contain errors or restricted data; local US source rights and applicability need review. Add separately answerable user-defined work rather than assume public registers own the household's full private history. |
| OpenAI API / business tools | [API data controls](https://developers.openai.com/api/docs/guides/your-data), [business privacy](https://openai.com/business-data/). Published product/endpoint policies distinguish training use, abuse-monitoring retention and application state; retention exceptions and eligibility are endpoint-dependent. | Contract and settings review per actual endpoint/provider; use scoped structured tool calls, deterministic application-side enforcement, provider-specific retained data inventory and no assumption that “no training” means “no retention.” Evaluate multiple models; protect records outside the model. |
| Google / open agent commerce ecosystem | [Agent protocol developer guide](https://developers.googleblog.com/developers-guide-to-ai-agent-protocols/), [UCP design](https://developers.googleblog.com/under-the-hood-universal-commerce-protocol-ucp/). Tool access, remote agents and checkout/payment are distinct integration seams, with evolving protocol primitives. | Separate public discovery, scoped tool invocation, provider-to-provider exchange and exact authorized commercial transaction. Start upstream of SKU/checkout with independently defined demand. |
| CESMII and GS1 / buildingSMART | Industrial i3X, supply-chain EPCIS, and open building data standards, linked in §8, address different layers of interoperability. | Start with small adapters and independent conformance cases. Connect the layers explicitly rather than pretend a single external schema describes homes, forests, machine capability, trade qualifications and payments. |

The pattern to borrow is modular authority, minimization, reusable source records, typed exchanges and inspectable commitments. The pattern to avoid is using integration solely to accelerate the next transaction or appropriating a homeowner's entire record because it is convenient to a seller or model. Commercial providers can legitimately have other business models; STB must make its own actual commitments measurable and keep them honest.

<a id="inherited-engineering"></a>

## 12. Inherited engineering and operational definitions (complete System baseline)

The source below is the entire System definition document at commit `d2686cd01a52fa1c14a8cc03eed220e63832a294`, Git blob `8c9ecaae571b9063415ad3e425cda546d83649f8`, also byte-identical in the reviewed User-1 and Store One mains. All substantive original lines are retained, in their original order; headings are nested and relative URLs resolve to the pinned System source. No geometry, arithmetic, enum, operation, fixture, price or safety rule has been revised or deleted. Read the original on [GitHub](https://github.com/GeorgePlattDemo/new-system/blob/d2686cd01a52fa1c14a8cc03eed220e63832a294/docs/DEFINITIONS.md).

Scope: the opening text and “One definitions authority” entry below state the existing predecessor governance, not a second current authority. The current System behaviors, references to specific source paths, trail labels, account/demo names, Q calculations, checkout and integrated proof are scoped to the existing Zero application and its pinned Store. Universal shared semantic terms and adopted engineering requirements remain the inherited technical vocabulary; do not turn implementation-specific example values into requirements for G1–G3. Historical evidence and future work retain their original classification. The authority model in §0 governs after the documented activation, and §13 maps known conflicts.

| Existing section | Meaning and scope |
| --- | --- |
| [Current application behavior](#current-application-behavior) | G0-specific current behavior, integration, pricing, simulated checkout, physical admission and existing authority rule |
| [End identity](#end-identity) | Operative manufacturing geometry and endpoint identity |
| [Manufacturing terminology](#manufacturing-terminology-source-words-versus-physical-requirements) | Adopted engineering interpretation requirements and terminology references |
| [Shared terms](#shared-terms) | Original shared vocabulary, including G0-specific local labels that must be qualified |
| [Store terms](#store-terms) | Exact provider/material/price/capability meanings and Zero-specific references |
| [Never equate](#never-equate) | Inherited safeguards |
| [Current integrated manufacturing proof](#current-integrated-manufacturing-proof) | Exact G0 evidence and accepted Store answer |
| [Future Work](#future-work) | Original proposed work, not implementation evidence |
| [Historical Evidence](#historical-evidence) | Original source publications and their limited authority |

### Predecessor definition document (System baseline)

This file is the only place here that says what a shared word means.

The adopted definitions and specifications govern required behavior. Executable source, identified configuration and verified outputs establish what a particular revision actually implements. A disagreement is a conformance defect: preserve the requirement, identify the affected owner and evidence, and repair the implementation or obtain an explicit requirement decision. Neither a passing test nor existing code silently overrides the adopted contract. Documentation must distinguish adopted requirements, verified implementation, proposed capability and physical qualification.

The current Project 1 proof is maintained acceptance evidence, regenerated from the operative source and configuration when consequential behavior changes. Original sealed publications retain their source identities and historical results. Consequential changes must reconcile the affected definitions, specifications, masters, Program descriptions, current proof, tests, links and operational identities before completion. Preserve full technical content and distinguish modeled results, simulated commerce, commissioned execution and inspected output.

Store Zero answers the job. This page does not price, and it does not redefine a Store word.

Do not add a word just to make the page longer. Add one when two trades would otherwise use it differently, or when a record exposes it.

### Current application behavior

*Authority category: Current System Behavior*

**Automatic Bench pricing** — Each published Bench requests its current definition from the pinned Store when it opens and again when a price-relevant control changes. Its visible number is the Store's complete budgetary Q for that revision; no extra request or confirmation button is required to see it. Pending, refused, incomplete and unavailable answers retain their actual status. Confirmation and later commercial acts remain separate.

The five starting demo definitions are explicit. Outdoor starts with the Classic A-frame plan at 72 in, treated wood and coated hardware; its other plan remains selectable at Intent. Window Seat displays the same Store answer on Intent and the Bench, with its existing wood and spotting controls available on the Bench. Missing required facts in an edited or saved definition are not silently filled. Idea has a top NEXT → INTENT control, and Intent's forward controls read BRING IT TO THE BENCH →.

**Stock-aware System proposal** — System creates a visible, reproducible proposed part layout from the current pinned Store's offered material dimensions and the user's finished geometry. Minimize part count first and excess width second while retaining the user's defined dimensions. The proposal is part of the identified definition revision, not a Store price, a substitute SKU, or a machine command. Source nominal width and exact finished width are carried **per component**, not as one blanket board assumption. If a complete current Store offering lookup or a supportable layout is unavailable, the revision is not admitted to evaluation; System cannot invent stock or hide an operation.

**Bench shelf-edge finish** — Three user-selectable operations on an exactly 14-inch two-board shelf: (1) efficient default, 7¼ + 6¾ in, one free-edge ½-in removal; (2) balanced pieces, 7 + 7 in, one ¼-in removal per board; (3) all edges, 7 + 7 in, two **sequential** ⅛-in side removals per board, explicitly declared as `edgePreparation: {farEdgeRemovalIn:0.125, fenceEdgeRemovalIn:0.125}`. One surface is milled at a time. The Store alone checks its actual registered operation and includes each required longitudinal machining cycle, X return and actual one-time board load in modeled machine seconds and its own Q. A user can explicitly override the offered-size proposal, including a mixed nominal 1×10 plus 1×6 layout; unavailable, incompatible or unsupported definitions are refused rather than rewritten. Each material, finish, dimension or spotting change creates a new revision and demands a fresh current Store answer. Physical release remains blocked.

**One definitions authority** — This System page defines common words and design-to-Store handoff meanings. Program records why and Store implements its catalog, declared machine limits, evaluations, handling time and Q. Store's operational specification documents its actual evaluator and is not a second definitions authority. System, Store and Program must agree before presenting a job as answered; neither System nor Program contains a duplicate Store evaluator or economic fallback. This rule is enforced through the one pinned Store commit and the deployed Railway connection.

**Job-definition revision** — The identified record of this job's current requirements, values, derivations, unresolved facts and responsibilities. It is not the object sent to Store; that object is the Store inquiry.

**Store inquiry** — One attributable request to Store. A manufacturing inquiry contains exactly `requestType`, `requestId`, `demand` and the independently derived `manifest`; offering discovery carries no manufacturing manifest. The transmitted bytes are preserved. A changed definition requires a new evaluation.

**Admissible** — The facts required for the stated inquiry scope are present and the definition is representable in its declared shape. Admissibility does not establish supportability; capability and the manufacturing answer belong to Store.

**Evaluation receipt** — Store's frozen identity for one fresh evaluation: freshness rule `STB-STORE-FRESH-EVALUATION-0.1`, request type/ID, evaluation time, authority (Store release, catalog hash, manufacturing-model ID/hash and machine-configuration ID/hash), demand hash, manifest hash, status, calculation identity and receipt hash. System verifies its agreement with the requested definition and returned answer, including the expected Store release and a real UTC evaluation instant; it does not rebuild the receipt to make it pass. Hash identity establishes content consistency, not actor authentication or physical readiness.

**Payload digest** — SHA-256 of the exact request bytes. It is not a price and not a signature.

**Budgetary total (Q)** — The number the Store returned for a supportable job. Not a quote. A partial sum of supportable lines is not a full job Q. Discovery has no Q.

**Outdoor option preview** — Each alternative wood is evaluated as a separate complete manufacturing job. Each hardware alternative is evaluated with the currently selected wood. Displayed option amounts come only from the corresponding fresh Store answer. Alternatives never share stock allocation or part identities in one inquiry, and their preview answers never enter the commercial terms flow. The selected definition receives its own independent evaluation before proceeding.

Outdoor previews start when Intent opens. Outdoor sends one manufacturing inquiry at a time, with a selected job ahead of queued previews. A transport failure releases the queue for the next inquiry; it supplies no substitute price.

**Published release assets** — The manufacturing-core migration changes the versioned URLs for its live pages and scripts together. Returning browsers must load the current timing reader and commercial sequence; cached readers from a previous release do not describe the current Store response.

**Your call** — Reviewing the current Store answer for this revision and receipt. A fully evaluated supportable answer permits simulated acceptance, once per revision and receipt. Alcove may also show a complete scoped budgetary estimate with every unevaluated requirement disclosed; that review cannot create an offer, acceptance, payment, yard entry, production or pickup. An older acceptance stays in the file and does not become the state of a later refusal.

**Demo checkout** — Each of the five published projects explicitly enables the shared `stb-demo-commerce.js` source. It presents a simulated offer using the current complete Store manufacturing Q, USD, the Demo yard pickup path and versioned `STB-DEMO-TERMS` / `STB-DEMO-PICKUP` policy. The offer is valid for 24 hours; tax, delivery and additional services are outside its manufacturing-only scope. Accept & Pay records customer decision, seller order acceptance, simulated capture and queue entry as separate events in the shared commercial contract. Run the Yard Demo and pickup continue that same event stream through closeout. Every generated source record is marked SIMULATED; actual payment and physical authority stay false. This is an explicitly enabled prototype policy, not a fallback for absent commercial terms. The UI uses one short demo notice; receipts and technical evidence remain expandable. The final pickup receipt remains visible; the dev/rev guiderails stay visible. Job 1's former independent receipt generator is removed.

**Through-edge profile requirement** — A named feature on a finished part, stating its path length, position across the width and through depth. The cut-package inquiry carries these literal values in `parts[].edgeProfiles`. Store answers whether its parent-board preparation fulfills them; System does not substitute a different profile.

**Explicit spot constraints** — The required tool diameter and full-diameter depth, when the job states them. The adopted contract requires both to travel unchanged with the named spot and its location. The published board, cut-package and Alcove adapters preserve explicit diameter, depth and location, including malformed values and unsupported constraints for an attributable refusal or blocker; the [conformance register](https://github.com/GeorgePlattDemo/new-system/blob/d2686cd01a52fa1c14a8cc03eed220e63832a294/SYSTEM-MASTER.md#155-manufacturing-contract-conformance-register) identifies the source and unfavorable coverage. Store checks received constraints against its registered operation; a placement is not a generic drilled-hole specification.

**Virtual evidence** — Identified local-job, operation records, replay and blocked-admission result returned by Store's machine-evidence entry point for a verified accepted packet and expected registered configuration. Current schema `STB-MODELED-OPERATIONS-1` has evidence class `PREDICTED_OCCUPANCY_ONLY`. Dimensional records carry nominal moves/tool states; sheet occupancy does not establish a complete XY controller trajectory. System preserves this evidence rather than inventing it.

**Physical admission** — Always blocked in this candidate. No physical command is issued. Supportable is not permission to cut.

### End identity

*Authority category: Current System Behavior*

End geometry is part of the priced manufacturing definition. `endRelation` states how the ends relate; `lengthDatum` states where length is measured; `cutPlane` distinguishes face miter from other cutting planes. The registered user-board class uses parallel face-miter ends measured on the long-long outer edge. Angled cut packages independently declare end relation, plane, measured datum and `endPointOrientation`. Parallel face miters measured long-point-to-short-point with explicit long-to-short orientation derive a stock envelope from finished length plus actual selected-stock width × tan(angle). Unknown facts remain unresolved; unregistered operations are refused. Actual-width stock envelopes govern packing, inventory capacity and saw travel. The model cannot change these meanings to obtain a price.

`endIdentity` is an additional endpoint statement. The public board translator records a supplied redundant value such as `both` under `REDUNDANT_WITH_PRICED_LENGTH_DATUM` and sends null when parallel/long-long already expresses it. A nonredundant value travels unchanged. The current Store board compiler requires `endIdentity == null`; incompatible geometry is refused as `END_GEOMETRY_NOT_DECLARED`. This is the current contract, rather than the retired `END_IDENTITY_NOT_REGISTERED_ON_MACHINE` narrative.

Square cuts and sheet edges retain their own defined geometry. Current Store machine evidence accepts board, cut-package and sheet-package classes; it does not return the retired board-only `LOWERING_NOT_REGISTERED_FOR` disposition. Coverage means modeled ledger binding and replay, not a universally implemented controller program. The typed System machine helper recognizes the same three registered manufacturing classes and preserves those evidence limits.

### Manufacturing terminology: source words versus physical requirements

*Authority category: Adopted engineering requirements; implementation status is recorded in the System master's conformance register*

#### Governing interpretation contract

**Manufacturing meaning contract (`STB-MANUFACTURING-MEANING-1`)** — The adopted semantic requirements in this section. This is a specification identifier, not a claim that a new runtime schema, general plan reader or physical machine function is installed. The contract applies to every project entering the shared manufacturing chain, including projects beyond the five demonstrations.

**Source expression** — Original customer wording, plan text, drawing mark or imported field, retained with its source document identity, revision and page, figure or other locator when available. Preserve missing provenance explicitly. Source expressions may be informal, incomplete or wrong; their recognition does not establish a physical feature.

**Physical requirement** — The measurable result required on an identified component: geometry, location, orientation, dimensions, relevant tolerances, material properties and completion conditions. It expresses what must exist after manufacture without selecting a merchant stock item or a machine-specific command.

**Established geometry** — Geometry supported by explicit source measurements, an identified drawing construction or an adopted derivation rule. Record the inputs, units, references, rule and result. An illustrative image, familiar project name, recognized word or available machine does not independently establish a dimension or orientation.

**Normalized manufacturing requirement** — An identified, machine-neutral physical requirement expressed without dependence on a source author's vocabulary. Preserve its source expressions and derivation witnesses separately. Normalization cannot replace the required result with an easier feature or remove an inconvenient constraint.

**Interpretation witness** — Attributable evidence connecting a normalized requirement to source facts or an explicit customer decision. It states which facts were observed, derived, assumed under an adopted rule, contradicted or left unresolved. A boolean label such as `DEFINED` is not itself evidence.

**Interpretation status** — Whether the facts needed to define the particular feature are established. Missing critical dimensions, datums, bottom conditions or contradictory evidence remain `UNRESOLVED`. A fully defined feature may still be unsupported by Store. System admission, Store supportability, customer acceptance and physical authorization are separate determinations.

**Contradiction** — Two attributable statements that cannot both describe the same requirement under the declared references. Preserve both and identify the decision needed. Do not resolve disagreement solely by choosing the text, drawing or interpretation that the registered machine can perform.

**Declared standard operation** — An explicitly selected, identified operation whose registered parameters provide a stated nominal result. An omitted parameter can adopt that nominal only where the selected operation and applicable default rule are part of the definition and remain visible in the record. A generic source request for a hole does not select D-001's standard spot.

**Registered operation** — Store's versioned declaration of the function, tool geometry, material and dimensional envelope, coordinates, limits, preconditions, modeled work and refusal conditions. Recognizing a term does not register a function. An operation's name cannot replace its physical and contractual definition.

**Requirement conservation** — Every independently required component, feature, material condition and unresolved fact remains attributable through revision, translation, inquiry, answer, acceptance and lowering. Preserve parameter values as well as identifiers. An independent manifest must expose omitted work; it cannot be derived solely from the already translated payload and thereby reproduce its omissions.

#### Drilling, holes and seating surfaces

**Drilled spot / shallow pointed-drill feature** — A bounded local feature made by a pointed drill, with a cylindrical portion and conical bottom under the adopted idealized geometry. State component, axis, entry face, part-relative position, diameter, full-diameter depth or selected standard-operation rule, and relevant tolerances. This describes a result; Store separately establishes whether its tooling and stock can produce it.

**Spot drilling** — A drilling operation used to establish an entry or location for subsequent work. Purpose does not define diameter, point geometry, depth or the subsequent operation. D-001's identifier `SPOT_ON_LOCATION` denotes only its explicitly bounded shallow pointed-drill function; it does not register every operation called spot drilling.

**Spotface / spotfacing** — A localized flat seating surface, commonly around a hole. Define its seating plane, position, diameter or boundary, depth and required surface condition. A conical drill-bottom depression does not satisfy a flat seating requirement. Neither customer wording nor a convenience alias can map a flat-bottom spotface to D-001's pointed-drill feature.

**Pilot hole** — A hole serving a subsequent drill or fastener. The purpose alone supplies no diameter, depth, exit condition, axis or material suitability. Establish those requirements from the applicable design or an explicit customer decision. Preserve an incompletely specified pilot as unresolved rather than substituting a standard shallow spot.

**Blind hole** — A hole that terminates within the component. Define entry face, axis, position, diameter, depth datum and bottom geometry. State whether depth measures the cylindrical full-diameter portion or the deepest tool-point penetration. A blind hole is not necessarily a flat-bottom hole.

**Through-hole** — A hole required to pass through the material under its stated thickness and orientation. Define entry, exit, diameter, axis, position and any breakout requirements. A blind or shallow feature cannot fulfill it. No through-hole capability follows from D-001's shallow-spot registration.

**Clearance hole** — A hole providing clearance for an identified mating element. State the required diameter, fit or tolerance, axis, location and through/blind condition. A fastener name alone does not establish these values.

**Counterbore** — A cylindrical recess with a seating bottom associated with a hole. State recess and hole diameters, depth, concentric relationship and bottom requirements. It is distinct from a conical countersink and from a pointed-drill spot.

**Countersink** — A conical recess associated with a hole. State included angle, major diameter or defined depth, axis and relationship to the hole and fastener seat. Drill-point angle alone does not establish countersinking capability or a compliant fastener seat.

**Drill-point included angle** — The angle between opposite generating lines of the idealized conical drill point. It is not the workpiece entry angle, countersink requirement or full-diameter penetration.

**Full-diameter penetration** — Depth from the entry surface to the deepest section at which the entire specified cylindrical diameter has been produced, measured along the declared hole axis. For the idealized pointed drill this excludes the additional conical point height.

**Total drill-tip plunge** — Travel from first tip contact at the entry surface to the deepest tip position. For diameter D, included point angle a and requested full-diameter depth d, point height is h = (D/2)/tan(a/2), and total plunge is d + h. Tool clearance and approach movement are separate travel segments.

**D-001 bounded spot** — The registered test tool has diameter 0.1875 inch and included point angle 118 degrees. The adopted maximum full-diameter penetration is 0.1875 inch beyond the conical point. At that maximum, point height is approximately 0.056330683 inch and total tip plunge approximately 0.243830683 inch. The adopted variable-depth contract is 0 < d <= 0.1875 inch. Each accepted feature's actual d must govern its Z target, travel, occupied time and calculation identity. The diameter remains fixed unless the registered configuration is explicitly changed. These are modeled parameters, not inspected machine performance. The Store specification governs the implemented bounded transform; the System conformance register distinguishes tested source, integration and deployment. This definition alone does not establish that a reviewed revision is deployed.

**Selected spot location** — An identified position relative to a declared finished-part datum and entry face. A center rule such as X = L/2 is a derivation, not arbitrary location control. An explicitly selected X must survive translation unchanged. Across-width centering, a permitted inset and an arbitrary Y coordinate are different representations; expose only the representation actually supported. Store checks tool-radius clearance, registered travel, stock geometry and applicable control limits. It cannot move a requested feature to obtain supportability.

#### Cut planes, end relationships and stock consumption

**Face miter** — In the adopted board convention, an angled end plane whose trace across the prepared broad face is oblique to a square crosscut, with no independent tilt through the board thickness. State the component faces, reference axes, angle convention and end relationship. The word miter alone cannot establish all of those facts.

**Bevel** — A sloped face or edge whose precise plane must be established relative to the component faces. For board end cuts, distinguish tilt through thickness from an angle across the broad face. Preserve the source word when a plan uses it loosely, but derive the operative plane from substantiated geometry. A true bevel remains distinct from a face miter.

**Compound angled cut** — A cut with independent angular components in the declared reference system, such as a face-miter angle combined with thickness tilt. Both components and their datums are required. A single scalar angle or a face-miter registration cannot silently represent compound geometry.

**Square crosscut** — A crosscut with a plane perpendicular to the declared length axis and the required faces. A missing angle is not a square-cut declaration. An explicitly adopted square-end convention may supply its stated references only within that convention's scope.

**Crosscut** — A cut across a board's declared length or grain direction. Specify the actual cut plane and result; a process name does not independently establish a finished length.

**Rip** — A longitudinal separating cut. Define retained width, reference edge, cut path, kerf, through condition and returned pieces. A through rip is distinct from a partial-depth groove and from edge surfacing.

**End relation** — The geometric relationship between the two finished end planes, including whether they are parallel or opposed under the declared board convention. State their orientations rather than inferring the relationship from a project name.

**Long point / short point** — The extreme intersections of an angled end with identified reference edges or faces. Name those edges or faces. A length stated as long-to-short, long-to-long or short-to-short is incomplete without that reference and end orientation.

**Finished dimension** — Required size of the completed component measured between its specified references. Preserve it when selecting or planning parent stock. A larger stock envelope is not a revised finished dimension.

**Stock envelope** — The parent-material extent needed to contain the defined finished geometry before separately accounted cut consumption and process allowances. Derive it from actual stock section, end planes and measurement references. For the registered parallel face-miter long-point-to-short-point convention, the longitudinal envelope is L + W*tan(theta). This formula is specific to that convention; it is not a universal angled-part formula.

**Axial kerf consumption** — Parent-length consumption attributable to a cut under the declared orientation. Keep blade-width kerf, its projected axial effect, reference cleanup and other allowances distinct. Count each physical cut and its retained side under the registered planning convention.

**Retained face** — The material face that remains after a cut and is used for subsequent geometry or reference. Identify the kept side and its transform. A nominal saw-plane event or a convenient coordinate reset does not prove the retained face was measured or registered physically.

#### Routing, milling and edge preparation

**Routing / milling** — Material removal by a rotating cutter along a defined path. Establish the removed volume or required surface, entry and exit, section, depth, orientation, end conditions and relevant tolerances. The machine's cutter, pass strategy, feed and restraint are Store planning facts.

**Dado** — A channel or housing across the declared grain direction in ordinary woodworking usage. Define its actual cross-section, path, width, depth and open or stopped ends. The source name does not substitute for these facts or register a crosswise routing operation.

**Groove** — A channel commonly running with the grain in woodworking usage. Record the actual orientation, path, section, width, depth and end conditions because other trades use the word more broadly. A groove cannot be reduced to an edge profile unless the required removed geometry is identical.

**Rabbet / rebate** — An open-sided recess along an edge or end. Define the reference face and edge, shoulder, width, depth and path. Its L-shaped section is distinct from an enclosed channel or a through rip.

**Slot** — An elongated opening or recess. State width, depth or through condition, path, orientation and end shape. The word alone does not determine whether the feature is a groove, aperture or another operation.

**Edge preparation** — Removal from specified parent edges to establish required finished width or surfaces. Identify each edge, its removal amount, sequence-dependent references and required result. A two-edge requirement cannot be counted as one pass unless the registered operation actually produces both surfaces.

**Profile** — A defined section or boundary followed along a stated path. State the section, position, path length and depth/through condition. A source requesting rounding, a chamfer, a groove or a rabbet does not select the currently registered longitudinal through-edge profile merely by using the word profile.

**Pass / engagement / feed** — Respectively, one traversal removing its declared material; the cutter's actual radial and axial contact; and relative processing speed under specified units. Distinguish them from rapid positioning and spindle speed. Store must count the passes and returns needed for the complete required geometry under registered limits.

#### Material, references and evidence

**Nominal and actual section** — Nominal size is a named commercial designation; actual section is the dimensional basis declared for the selected stock. System states required geometry and material; Store supplies offered actual dimensions. The familiar nominal-to-dressed relationship is not evidence for every material or offering.

**Material suitability requirement** — Required species or allowable alternatives, grade and governing rule, treatment, stock form, condition and intended service constraints. Availability and machinability do not establish structural adequacy, code compliance or suitability for an unstated use. Missing consequential material conditions remain explicit.

**Part reference and machine reference** — A part reference locates the customer's feature. A machine reference locates tooling or work under its registered coordinate system. Preserve the transformation and its sign, axis, units and datum assumptions; the machine origin cannot redefine the customer's feature position. The existing Datum and Origin entries also apply.

**Dimensional tolerance and measurement uncertainty** — Tolerance is the permitted variation in the requirement; measurement uncertainty concerns the evidence used to judge it. A numerical model's precision is neither a manufacturing tolerance nor proof of conformity. Preserve specified tolerances and any missing inspection method.

**Retention / restraint / holding allowance** — Retention keeps designated material connected, such as sheet tabs. Restraint controls material movement under process loads. A modeled holding delay or remaining-length screen does not establish physical restraint. Define tab geometry, kept pieces and later separation as requirements when applicable.

**Modeled, generated, executed and inspected** — A model predicts; a generator emits identified records; a controller executes admitted instructions; inspection establishes measured results under an identified method. Preserve these separate evidence states through every receipt, packet and account of the work.

#### Interpretation and extensibility decisions

| Condition | Required System action | Required Store consequence |
| --- | --- | --- |
| Source word conflicts with independently established geometry | Preserve both, establish which evidence and explicit decision resolve the conflict, retain the derivation | Evaluate the resulting exact requirement; capability never decides the interpretation |
| Critical geometry or material fact missing | Retain an identified unresolved requirement and request the responsible decision | No complete Q for the incomplete job |
| Feature fully defined but operation unregistered | Preserve the exact physical result and all operands | Return an attributable unsupported-capability refusal |
| Source term unknown | Preserve it and its context; establish geometry independently if evidence permits | Do not silently discard it or substitute a familiar operation |
| Explicit value malformed, null or outside its required domain | Retain or reject the invalid requirement at its owning boundary | No coercion to zero, omission or fallback to a nominal value |
| New project uses existing representable features | Use the shared admission, manifest, translation and evaluation contracts | Use the same registered evaluator without project-name exceptions |
| New feature lacks representation or registration | Identify the missing contract or capability and its owner | Require an explicit versioned extension and evidence before claiming support |

These requirements govern future general plan ingestion as well as bounded structured definitions. They do not claim installed optical character recognition, drawing inference, general natural-language interpretation or universal support for arbitrary plans. A typed helper exercised only by contract tests cannot establish that the published customer path enforces the same requirement.

#### Terminology references

These references support terminology distinctions; they do not certify this demonstration, its machine model or its proposed apparatus. DEWALT's [DWS779 instruction manual](https://www.dewalt.com/GLOBALBOM/QU/DWS779/20/Instruction_Manual/EN/N445793_DWS779.pdf) distinguishes miter, bevel and compound settings. Gühring's [RT 100 P tooling publication](https://www.guhring.co.jp/cms/wordpress/wp-content/plugins/guhring/pdf/catalog_115.pdf) distinguishes pointed and flat-bottom tooling results. Mitutoyo's [Quick Guide to Precision Measuring Instruments](https://www.mitutoyo.com/webfoo/wp-content/uploads/E11003-Quick-Guide.pdf) provides dimensional-metrology context. The geometric operands and refusal obligations above are this system's adopted requirements; external terminology never expands the registered Store capability.

The cited DEWALT PDF URL returned 404 on 17 October 2026. Its original source context is retained, but that external destination is currently unverified; this does not change the adopted cut-plane requirements above.

### Shared terms

*Authority category: Current System Behavior*

General and capitalized domain terms describe their stated concepts. They do not assert that every named record type is implemented in the current application. Current serialization and behavior follow the specifically identified executable contracts and schemas.

**Trail** — The one six-step path every project follows: **Intent → The bench → The Store answers → Your call → We cut it → Pick up & build.** Idea comes before it, unnumbered. Declared in `public/live/stb-trail-contract.js` (`STB-TRAIL-CONTRACT-0.2`) and drawn by the shared tile host in `public/live/system-build-current.html`. This repository has no separate trail test.

**Admission profile** — Per tile and inquiry scope, the facts a job-definition revision must settle before a Store inquiry, each with its owner. Admission checks these declared requirements, never the rows a tile happened to emit, and never Store capability. Spec: [tile/host and definition/Store contract](https://github.com/GeorgePlattDemo/new-system/blob/d2686cd01a52fa1c14a8cc03eed220e63832a294/SYSTEM-MASTER.md#83-public-admission-and-responsibility) (`STB-DEFINITION-STORE-0.1`); used by all five public tiles before their Store inquiries.

**Tile-host message** — What a tile tells its host: tile id, interface version, current stage, usable steps, navigation request (`STB-TILE-HOST-0.1`, same spec). A usable step does not authorize a Store inquiry.

**Knob** — One setting needed to state or vary this job. Not a setting needed for the job to be accepted. Made at intent, for that job, auto or by hand, from the need. Turned on the bench. Never added there.

The [project tool specification](https://github.com/GeorgePlattDemo/new-system/blob/d2686cd01a52fa1c14a8cc03eed220e63832a294/docs/AI-ASSISTED-INTAKE.md) A4–A6 governs future manual, assisted and combined control selection. Intent establishes structure and relationships. Bench uses the confirmed settings deterministically, including when AI is unavailable.

**Configurator** — The knobs made for one job at intent. A tool, not the program. There is no universal configurator.

**Shared Home** — The project library page. It shows no step buttons; the six steps appear only inside a live project.

**Tile** — One project on the Shared Home. Each tile tests a different way a job arrives: one board, a published plan, an exact fit, a whole assembly, a different material.

**Three doors** — New user, Returning user and Professional (the landing page of `public/live/system-build-base-8d8a9dd.html`). Different openings, same Shared Home, same rules.

**User 1** — The one demonstration account. Not real authentication.

**Library project** — A mapped project as published. **Opening ≠ owning:** a library project opens read-only; *Make changes* creates a working copy and *Save* puts it in My Projects. The published library project stays unchanged.

**Dev guide** — The right-hand rail: short developer notes, rules and admitted gaps for reviewers. Not customer copy.

**Store request type** — The kind of question System asks the Store. The names are `OFFERING_LOOKUP`, `BOARD_SQUARE_V1`, `USER_DEFINED_BOARD_V1`, `ALCOVE_INSERT_V1`, `CUT_PACKAGE_V1`, and `SHEET_PACKAGE_V1`. `BOARD_SQUARE_V1` and `ALCOVE_INSERT_V1` are retired names. The Store refuses them. They are not library jobs. The accepted types are `USER_DEFINED_BOARD_V1`, `CUT_PACKAGE_V1`, `SHEET_PACKAGE_V1`, and `OFFERING_LOOKUP`.

**Store answer status** — Current whole-job dispositions include `SUPPORTABLE`, `REFUSED` and `UNRESOLVED`; unknown request types are refused at Store admission. System transport unavailability is a separate condition and supplies no Store answer. A complete manufacturing Q requires the whole admitted job to be supportable. Preserve the actual returned status and reason; do not reinterpret a favorable subset as completion.

**Cut-package line status** — Historical evaluators returned line-level statuses including `NOT_ALL_LINES_SUPPORTABLE`. Current cut packages feed the one whole-job manufacturing engine, which either supplies complete evaluated coverage and Q or reports its actual refusal/unresolved result. A parent/package contribution is not an independent full-job quote.

**Q** — Store's complete budgetary manufacturing total: material + sourced hardware + modeled hourly service + separately billed panel-saw cuts. Hourly service uses the evaluated ledger's hourly-billed seconds and Store sell rate; per-cut panel occupancy is excluded from hourly billing. Whole-job service and Q round at their defined boundaries. Browser estimates, placeholders and partial line sums cannot replace the complete Store result.

**Retained control** — A declared material/control limit. Current D-001 planning requires at least 24 inches remaining after the final part and nominal kerf consumption. Parent patterns enforce this capacity; specific cycle checks can return `RETAINED_CONTROL_LENGTH_TOO_SHORT`. The historical `LAST_REMAIN_BELOW_TWO_ROLLER_CONTROL` label remains dated evidence. Retained length does not establish both rollers' contact, restraint or traction at every indexed position; the current model preserves those physical gaps.

**Datum A / B / C** — D-001 references. A: the fixed fence (`Y = 0`). B: the fixed table (`Z = 0`). C: the workpiece's own lengthwise origin, set per loaded board by a declared reference event such as a cleanup cut.

**Calculation identity** — The input hash and result hash of one Store evaluation. The same governing inputs must return the same identity; a mismatch fails closed as `STORE_CALCULATION_DIVERGENCE`.

**Fresh evaluation** — Every formal Store request is evaluated again against current Store state. An earlier answer is history, not a current answer.

**Store pin** — The exact Store commit the app calls. Its owner is `STORE_CANDIDATE.inspectedCommit` in [`src/system/store-candidate.ts`](https://github.com/GeorgePlattDemo/new-system/blob/d2686cd01a52fa1c14a8cc03eed220e63832a294/src/system/store-candidate.ts); the published runtime pin, the CI Store checkout and `startup.sh` name the same commit and move with it (see [AGENTS.md](https://github.com/GeorgePlattDemo/new-system/blob/d2686cd01a52fa1c14a8cc03eed220e63832a294/AGENTS.md)).

**Stages 1–4** — Store/cell evidence levels: one board; Store Zero and the D-001 reference cell; a physical cell; an evidence-informed system. Store owns these levels.

**Stub** — The part of the Store's board left after the parts are cut. It goes back to the customer with the parts.

**Review record** — `DefinitionReviewRecorded` (the person confirmed this exact definition) and `UnresolvedDefinitionAcknowledged` (the person acknowledged what is still unresolved). Neither is purchase, payment, reservation or production authority.

Under [A5–A8](https://github.com/GeorgePlattDemo/new-system/blob/d2686cd01a52fa1c14a8cc03eed220e63832a294/docs/AI-ASSISTED-INTAKE.md), an intake candidate records proposed facts and unresolved questions. A reviewed project definition identifies the controlling requirements and permitted controls. A linked service scope records requested work and fulfillment separately. A change affecting project meaning requires a reviewed definition revision.

**Completion roles** — `CUSTOMER`, `CELL_STEWARD`, `OPERATOR`. Each role may take only its listed completion actions; an operator may stop work or report a condition, not promote completion.

**Completion records** — `CompletionPlanRecorded`, `CompletionDecisionRecorded`, `ProjectCloseoutRecorded`.

**Completion plan status** — `BLOCKED`, `NEEDS_CUSTOMER_DECISION`, `NEEDS_STEWARD_DECISION`, `SECONDARY_WORK_PENDING`, `READY_FOR_HANDOFF`, `CLOSED`.

**Secondary work option** — Who finishes work the machine does not: `YARD_SECONDARY`, `CUSTOMER_COMPLETES`, `THIRD_PARTY_COMPLETES`.

**Owner archive** — An exported project record preserving its identified definition, revisions, requests, answers and subsequent records. Schema and reopening behavior belong to the producing surface: `stb-owner-archive` / `.stb.json` is not a universal schema for every current project. See [record custody](https://github.com/GeorgePlattDemo/new-system/blob/d2686cd01a52fa1c14a8cc03eed220e63832a294/SYSTEM-MASTER.md#111-what-an-owner-record-preserves).

**Simulated** — Shown in the app but not performed: offer, acceptance, payment, the yard queue and the cut. Always labelled.

**Project** — May mean an ordinary human undertaking or a governed `ProjectInstance`. Use the more precise meaning when it matters.

**Definition** — May mean a plain-language description, product definition, data definition, or resolved requirement. State what is being defined.

**Project definition** — Plain-language umbrella for the information describing what is wanted and what it must satisfy. Not a new canonical object.

**Model** — May mean a 3D model, data model, mathematical model, simulation model, machine model, or language model.

**Stock** — Raw material, merchandise, supplier inventory or a particular physical piece. State the location or supply channel and whether the record describes an offering, on-hand inventory, allocation or an identified parent.

**Available** — May mean on hand, obtainable, unreserved, machine-capable or ready. State the relevant source, status and scope, including local, supplier, special-order or reserved status; commercial availability alone does not establish machine readiness or authority.

**Hardwood** — Botanical/commercial grouping associated with angiosperm wood. It is not a species identity or a guarantee of physical hardness.

**Grade** — Classification under a named grading rule or commercial system. The governing system must be identified.

**Scan** — A capture method, including spatial capture. Capture does not automatically establish a verified measurement or fabrication definition. Scan-to-Build does not require a laser scan: attributed manual measurements, drawings, laser instruments, 3D capture and other source evidence can define the job.

**Measurement** — A value obtained by a stated measurement process. Its method, reference and applicable uncertainty matter; numerical precision alone does not establish exact truth.

**Verified** — Established through an applicable verification act. Not synonymous with plausible, repeated, high-confidence, or machine-readable.

**Datum** — An engineering reference defined under the applicable dimensioning and tolerancing system. A convenient zero, stop or edge is not automatically a datum; its role must be declared.

**Fixture** — May mean physical manufacturing workholding or controlled software test data. Qualify when necessary.

**Program** — May mean software, machine instructions, an institutional program, or a project initiative.

**Mode** — May mean machine operating mode, process choice, software state, or other unrelated conditions. Qualify it.

**State** — An identified condition in software, machine operation, inventory, lifecycle, commerce or knowledge. Qualify the domain and whether the condition is declared, derived or observed.

**Capability** — Declared ability to perform specified operations within a stated envelope and limits. It is distinct from availability, readiness, customer acceptance and authorization.

**Release** — May mean software release, material release, packet release, operator release, or permission for another act.

**Authorization** — Permission from a defined actor for a defined act and scope. Validation, authentication, eligibility and readiness do not alone supply that permission.

**Execution** — May mean running software, running a simulation, or performing physical work.

**Production** — May mean deployed software or actual physical manufacture. Never leave the meaning ambiguous near machine control.

**Build** — May mean software build, machine construction, fabrication, assembly, or installation.

**Need** — Something a person wants changed, supplied, repaired, made, learned, or resolved. It does not require a known product.

**Idea** — Defined once, in [The trail](https://github.com/GeorgePlattDemo/new-system/blob/d2686cd01a52fa1c14a8cc03eed220e63832a294/SYSTEM-MASTER.md#21-one-intake-and-six-trail-steps): the unnumbered workspace before the steps.

**Interest** — Something a person cares about before a specific project is necessarily formed.

**Intent** — Defined once, in [The trail](https://github.com/GeorgePlattDemo/new-system/blob/d2686cd01a52fa1c14a8cc03eed220e63832a294/SYSTEM-MASTER.md#21-one-intake-and-six-trail-steps): step 1, where this job's scope and permissible controls are established.

**Requirement** — Condition that must be satisfied for the applicable result.

**Constraint** — Condition that limits possible solutions.

**Preference** — Desired condition that is not automatically mandatory.

**Selection** — Choice deliberately made by the person or actor entitled to make it. Selection is not verification.

**Confirmation** — Explicit acknowledgment of information or a choice. Confirmation does not automatically establish physical truth.

**Dimension** — Measurable extent such as width, height, depth, thickness, diameter, angle, or position. Consequential dimensions require units.

**Nominal size** — Conventional product designation that may differ from physical dimensions. A nominal 2×4 is the familiar example.

**Actual size** — Physical dimension of the relevant material or object.

**Usable dimension** — Portion of an actual dimension available for the intended use after relevant limitations are considered.

**Clear dimension** — Unobstructed usable distance between identified boundaries.

**Fit** — Whether geometry can occupy or engage the intended space within applicable constraints and allowances. Fit does not establish structural adequacy.

**Allowance** — Intentional amount reserved for a named purpose such as fit, scribing, trimming, movement, or finishing.

**Tolerance** — Permitted variation from a requirement.

**Accuracy** — Closeness to the applicable reference or accepted value.

**Precision / repeatability** — Closeness of repeated results to one another. Precision is not accuracy.

**Uncertainty** — Doubt associated with a measurement result. Not the same thing as a generic confidence score.

**Capture** — Acquisition of project or site evidence using an identified method.

**Laser measurement** — Measurement using a laser-based instrument. The instrument alone does not establish authority or verification.

**Tape measurement** — Measurement using a tape or rule. A legitimate capture method when properly recorded.

**Drawing** — Graphic or digital representation whose role must be identified: design intent, existing condition, shop information, extracted measurement, or another purpose.

**Site condition** — Physical condition at the place where the project must fit, function, attach, or be installed.

**Unresolved** — Required information or determination remains unknown, unverified, disputed, stale, unavailable, or otherwise incomplete.

**Defer** — Stop the present decision because something required is not yet sufficient.

**Refuse** — Explicit negative result because the request exceeds an applicable rule, material, capability, authority, or safety boundary.

**Wood** — Material derived from woody plants. Does not by itself establish species, grade, moisture, properties, or suitability.

**Softwood** — Wood generally associated with gymnosperms/conifers. Not necessarily physically soft.

**Hardwood tree** — Legitimate broad description of a tree in the hardwood grouping. Insufficient as exact material identity.

**Species** — Botanical or accepted commercial species identity established by an appropriate source.

**Species group** — Commercial grouping containing more than one species.

**Pine** — Common or commercial grouping that may refer to multiple species. Do not automatically treat it as one exact species.

**MaterialClass** — Governed material identity describing what the material is, independent of a merchant SKU or a particular physical stock identity.

**MaterialSpec** — Governed material requirement for the intended use and form. It is not a merchant SKU or a physical stock identity.

**Form** — Physical commercial/manufacturing form such as dimensional lumber, board, sheet, panel, or hardware.

**Lumber** — Sawn wood product. Additional information is normally needed to establish usable identity.

**Dimensional lumber / dimension lumber** — Industry term associated with particular lumber size categories. Not every rectangular piece of wood is formally dimension lumber.

**Board** — Individual elongated piece of lumber. Says nothing by itself about species, grade, dimensions, condition, or availability.

**Sheet / panel** — Broad sheet-form category. Does not identify plywood, MDF, particleboard, OSB, grade, thickness, or emissions status.

**Rough** — Lumber not surfaced to final smooth/uniform dimensions.

**Surfaced / dressed** — Lumber machined for improved surface and dimensional uniformity.

**S2S** — Surfaced on two sides.

**S4S** — Surfaced on four sides.

**Moisture content** — Amount of water present in wood under the applicable measurement convention.

**Grain** — Direction and arrangement of wood fibers. Not a substitute for species, grade, strength, or appearance requirements.

**Characteristic / defect** — Observable feature whose significance depends on the material rule and intended application.

**Warp** — Departure from intended board geometry, including bow, crook, cup, and twist.

**Board foot (`bf`)** — Volume measure equal to 144 cubic inches.

**Linear foot (`lf`)** — Length measure only.

**Each (`ea`)** — Count of individual items or pieces.

**Yield** — Useful required output obtainable from stated input material under stated assumptions and process.

**Offcut / remnant** — Material remaining after processing that may retain useful value.

**Waste / scrap** — Material not retained for the intended useful path.

**Stock material** — Input material from which a part or component is produced.

**Workpiece** — Material currently being worked on or positioned for manufacturing.

**Part** — Defined manufactured item with requirements attributable to it.

**Component** — Part or supplied item participating in a larger assembly or deliverable.

**Feature** — Defined characteristic such as a face, edge, hole, slot, or profile.

**Product definition** — Engineering information describing what the required part or product must be.

**Process** — Organized manufacturing activity used to transform or handle material.

**Operation** — Bounded manufacturing action such as crosscut, bore, trim, rout, or spot.

**Process plan** — Store's identified choice of stock, resources and ordered manufacturing work for the complete customer definition. Current `operations` are the same occupancy ledger used for time and Q. The verified plan is the input to accepted-job lowering, not an invitation for a second planner to reconstruct or replace it.

**Sequence** — Ordered arrangement of operations or events.

**Station** — An identified tooling location or function in a machine/cell, with registered coordinates, tools, permissible actions and references. Its geometry is a configuration fact established before routine customer orders, not a coordinate invented by the job exporter.

**Machine** — Physical equipment performing or supporting manufacturing operations.

**Cell** — Bounded arrangement of machines, stations, tooling, handling, control, and human functions.

**Machine family** — Functional grouping of machines. Does not prescribe one particular design.

**Machine Capability Level (MCL)** — Retired planning label (MCL-1 to MCL-4). Use Stages 1–4 instead (see *Stages 1–4* above). Not an industrial standard or runtime machine state.

**Capability envelope** — Declared operations, materials, dimensions, tolerances, prerequisites, and refusals for a capability.

**MachineEnvelope** — Governed versioned representation of machine limits and allowed/refused operations. Not proof of production readiness.

**Readiness** — Present ability to perform work given current material, tooling, machine, operator, and safety conditions.

**Tool / tooling** — Physical cutter, drill, saw blade, or other manufacturing tool required for an operation.

**Workholding** — Means of locating, supporting, restraining, or clamping the workpiece.

**Physical fixture** — Manufacturing device used to locate, guide, support, or hold a workpiece or tool.

**Setup** — Required arrangement of machine, tooling, workholding, material, and configuration before work.

**Machine reference** — Fixed machine-side geometric reference.

**Origin** — Defined zero point of a coordinate system. Not automatically a formal datum.

**Origin face / establishing feature** — Physical feature used to establish a working reference for subsequent operations.

**Coordinate system** — Defined origin, axes, and directions used to express locations.

**Site coordinates** — Coordinates associated with the physical project site.

**Part / workpiece coordinates** — Coordinates associated with the part or workpiece.

**Machine coordinates** — Coordinates associated with the physical machine.

**Transform / mapping** — Defined relationship between coordinate systems.

**Kerf** — Material removed by a saw cut.

**Kept face** — Finished face intended to remain after cutting.

**Indexing move** — Motion used to reposition a workpiece or tool for another operation.

**Feed** — Controlled motion associated with performing a manufacturing operation.

**Controller** — Hardware/software responsible for executing machine-control logic.

**Machine program / cell program** — Controller-runtime representation produced from a verified accepted job and registered mappings. Distinct from the current `PREDICTED_OCCUPANCY_ONLY` ledger and from generated but uncompiled Structured Text. The original Project 1 controller-oriented reference is historical evidence; physical execution remains blocked.

**Numerical control (NC) / computer numerical control (CNC)** — Machine control using programmed numerical instructions.

**G-code** — Common CNC programming representation. Not a generic synonym for WorkPacket, process plan, or machine-readable instructions.

**Postprocessor / lowering** — Binding or transformation of an accepted, verified manufacturing plan under a registered machine configuration. Current Store lowering binds the exact accepted occupancy ledger into local-job and modeled-operation records. A future controller-oriented export extends this layer with registered axis/tool/datum mappings; it cannot change System geometry, select new stock, silently omit operations or recalculate Q.

**Operator release** — Human act making an applicable machine/program step available within the defined operating process.

**Cycle start** — Local act initiating an allowed machine cycle.

**Interlock** — Control condition restricting operation unless required conditions are satisfied.

**Emergency stop (E-stop)** — Safety function for stopping hazardous operation.

**Calibration** — Established relationship between an indicated value and a reference under stated conditions.

**Machine cycle time** — Time associated with a defined machine-cycle boundary.

**Cycle-time estimate** — Calculated expected cycle duration. Not price, quote, reservation, or measured actual time.

**Actual** — Observed result from an actual event or measurement, distinct from estimated or simulated values.

**Fail closed** — Do not proceed to the protected action when required information or authority is missing, invalid, stale, contradictory, or unknown.

**Manual mode / automatic mode** — Explicit local machine operating conditions with different control assumptions. Manual mode does not imply that automated axes are physically hand-powered, and automatic mode does not imply network dependence.

**POSITION_VALID** — Machine-local condition that the workpiece reference required for an applicable commanded motion has been established and remains valid under the declared machine conditions. It is not readiness, authorization, or proof of part conformance.

**Data** — Represented information. Structured data is not automatically established fact.

**Record** — Stored representation of a defined declaration, observation, event, decision, state, or result.

**Object** — Defined conceptual or software entity. A conceptual object is not automatically an active runtime object.

**Type** — Defined category or data shape with stated semantics.

**Class** — May mean a software construct or a domain category. Qualify when needed.

**Instance** — Particular realization of a type or class.

**Field** — Named data element in a structured representation.

**Schema** — Machine-readable description of permitted data structure. Schema validity does not prove physical truth.

**Validation** — Check against defined structural or rule requirements. Not automatically verification or authorization.

**Verification** — Establishment through the required method and authority that a defined claim satisfies its verification requirement.

**Interface** — Defined boundary through which components or actors exchange information.

**Port** — Named architectural boundary for a defined interaction. Not necessarily a network socket.

**Application programming interface (API)** — Programmatic interface. Does not necessarily mean HTTP.

**Endpoint / route** — Addressable API operation.

**Adapter** — Boundary component translating between external and internal representations without becoming the source of domain authority.

**Service** — A bounded manufacturing or yard operation, or a software component exposing an interface. Qualify the meaning: a software service is not itself evidence that physical work has been performed. Prefer the specific manufacturing service name.

**Module** — Cohesive software or domain unit with a defined responsibility.

**Package** — Versioned or repository-local software unit.

**Dependency** — Component, package, contract, or resource required by another component.

**Event** — Recorded occurrence that happened and may explain or produce a state change.

**Command** — Request to perform an act or change state. A command does not prove that the act is authorized or succeeded.

**Query** — Request for information.

**Runtime** — Software while executing or the environment in which it executes.

**Software build** — Process of producing/checking executable or distributable software from source.

**Compile** — Derive an identified representation from source requirements under declared rules. System compilation establishes customer meaning, geometry, features and the independent manifest; Store conversion normalizes those facts into its internal neutral job; Store planning generates the admitted stock/operation ledger; accepted-job lowering binds that ledger to registered machine facts. These are stages in one authority chain. A controller-oriented export is a further mapping stage, not a second project compiler, manufacturing planner or price engine.

**Deploy** — Place/configure software into an environment where it can operate.

**Environment** — Context such as fixture, test, simulation, development, or production.

**Simulation** — Representation of behavior without claiming the corresponding physical production event occurred.

**Software fixture / test fixture** — Controlled test data and context used to reproduce behavior.

**Mock** — Simplified substitute for a real component used for testing.

**Deterministic** — Same defined inputs, rules, and versions produce the same defined result.

**Idempotent** — Repeating an applicable operation has the same intended effect as performing it once.

**Immutable** — Not altered after the applicable release/freeze point; correction requires another version or identity.

**Append-only** — Consequential history is added rather than silently rewritten.

**Version** — Identified revision of a contract, rule, record, packet, envelope, or software artifact.

**Semantic Versioning (SemVer)** — `major.minor.patch` version convention with declared compatibility meaning.

**Git commit** — Recorded repository snapshot with history and metadata.

**Branch** — Named line/reference of Git development.

**Merge** — Combination of Git histories or changes. Not automatically architectural approval.

**Canonical** — Designated representation that controls when multiple representations exist.

**Normative** — Content that imposes requirements within its stated scope.

**Informative** — Explanatory or contextual content that does not itself impose implementation requirements.

**Conformance** — Demonstrated satisfaction of a specifically identified specification, fixture, milestone, or test set.

**Provenance** — Information describing where something came from and how it was produced or changed.

**Hash** — Deterministic digest used to identify content or detect changes. Not proof of authorship.

**Digital signature** — Cryptographic mechanism for authenticity/integrity under an applicable key and trust model.

**Authentication** — Establishing identity.

**Eligibility** — Determination that prerequisites for a possible next act are satisfied. Not authorization.

**Authority** — Right or responsibility to make a particular decision, declaration, refusal, verification, or authorization within stated scope.

**Issuer** — Actor or component entitled to create a particular authoritative record.

**Replay** — Re-evaluation or execution of a preserved representation in a stated context. Current virtual replay validates the bound ordered ledger, nominal positions, tool states and durations. Replaying a request obtains a fresh evaluation; it does not renew an old receipt or establish physical execution.

**DeclaredRecord** — Preserves a person's declared interest or intent without replacing it with system interpretation.

**ClassHypothesis** — Proposed classification of a project. It does not replace the declaration.

**ProjectInstance** — Governed project record binding the applicable project information and lifecycle.

**Observation** — Measured or document-derived result with provenance and status. Not automatically verified.

**ObservationSet** — Structured output from a capture method containing observations, coverage, unresolved conditions, and status.

**OfferingRecord** — Merchant/location/channel representation of an offered material or product.

**InventoryAssertion** — Time-bounded statement about quantity or availability.

**CapabilityCard** — Holder-declared capability, limits, prerequisites, and refusals. Not availability, quotation, or execution authorization.

**GateResult** — Structured result of a named rule evaluation: pass, fail, unresolved, or inapplicable.

**RefusalRecord** — Preserved structured refusal and its basis.

**WorkPacket** — General versioned make-path description of governed work. Current accepted-job serialization is `STB-ACCEPTED-JOB-PACKET-2`, retaining exact demand, independent manifest, Store answer/receipt and simulated accepted decision. The general term neither replaces that contract nor authorizes machine motion.

**SimulationAuthorization** — Authorization for the specified simulation context only.

**ProductionExecutionAuthorization** — Governed production authority concept. Its v0.2.x reference is historical terminology; the current Store evidence contract always returns physical admission BLOCKED and grants no production authority.

**SimulatedExecutionEvent** — Record that simulated execution occurred. Does not establish physical fabrication or production readiness.

**ResolutionRecord** — Record of how the inquiry or project resolved.

**OutcomeRecord** — Preserved result including what changed and what remains unresolved.

**Scan-to-Build** — Governed path intended to let a sufficiently resolved requirement reach relevant material and bounded productive capability, receive an honest result or refusal, and preserve the consequential record.

**Demand as Architecture** — Proposition that incomplete human or commercial demand can become an earlier system input before it has necessarily become a SKU, RFQ, or fully specified order.

**Callable** — Described and exposed sufficiently that another actor or system can ask a meaningful bounded question and receive an attributable answer.

**Data before atoms / information before atoms** — Resolve consequential information before unnecessarily moving or transforming physical material.

**Smallest useful increment** — Add only the information, process, or machine capability needed beyond what the existing yard already provides.

**Refusal is an outcome** — Correct refusal demonstrates successful system behavior when the request lies outside an applicable boundary.

**No silent promotion** — A weaker information state does not become a stronger one merely because continuation would be convenient.

**Owner declaration remains owner declaration** — System interpretation may structure or classify a person's words but does not rewrite them as though the interpretation were the original declaration.

**Capability is not authority** — Ability to perform work does not confer permission to perform it.

**Machine does not infer the project** — Physical execution receives sufficiently resolved instructions; it does not decide what the person meant.

**Store does not rewrite the job definition** — Store facts and Store convenience do not create or modify the canonical shared operational meaning owned by System.

**NO BLOOD ON WOOD** — Safety authority and refusal boundaries take precedence over convenience, throughput, demonstration success, or software completion.

**A saved answer ≠ a current answer** — a saved Store answer is history, not current authority.

### Store terms

*Authority category: Current System Behavior*

These are Store-owned. A change in a yard word does not rewrite a job.

**Product** — Commercially recognizable good or service. A need does not have to begin as a product.

**Catalog item** — General product identity represented in a catalog. Not automatically a particular merchant's offering.

**Stock-keeping unit (SKU)** — Merchant- or channel-specific product identifier. Commercial identity, not material identity.

**Merchant** — Entity presenting an offering for commercial supply.

**Seller of record** — Accountable party to the applicable commercial transaction.

**Supplier** — Party supplying material or product into the commercial chain.

**Offering** — Material or product represented through a particular merchant, location, or channel under stated conditions.

**Inventory** — General commercial concept for goods held or represented for sale or use.

**Stock snapshot / InventoryAssertion** — Time-bounded assertion about quantity or availability associated with an offering.

**On hand** — Represented as physically present at the applicable location and time. Not necessarily reserved or usable for a particular job.

**Reserved / allocated** — Quantity deliberately held for a particular customer, order, project, or commitment.

**Special order** — Commercial route for obtaining an item outside ordinary local on-hand stock.

**Lead time** — Expected elapsed time before fulfillment under stated assumptions.

**Price observation** — Price reported or observed from a particular source and time. Not automatically a binding quote.

**Estimate** — Calculated or informed expectation. Not automatically binding.

**Quote** — Commercial offer under stated scope, price, validity, terms, and responsible seller.

**Reservation** — Commercial commitment holding specified stock or capacity. Not authorization to manufacture.

**Order** — Commercial instruction or commitment to supply defined goods or services.

**Substitution** — Replacement of one specified material or product with another under an applicable substitution rule.

**Equivalent** — Meets a defined equivalence criterion. Not merely similar.

**Lot** — Identified production or supply grouping when relevant to condition, certification, traceability, or confirmation.

**Tally** — Lumber quantity or measurement record under the applicable commercial practice.

**Pickup** — Fulfillment by transfer of goods at a designated location.

**Delivery** — Fulfillment by transporting goods to a designated destination.

**Fulfillment** — Completion of the applicable physical/commercial supply path. Not necessarily fabrication.

**Refusal boundary** — Condition under which a holder states that it will not accept or perform the requested work.

**Store Zero** — Deliberately fictional reference lumberyard used to make Store behavior testable and auditable.

**Store Zero fact** — Declared synthetic fact about Store Zero's assets, stock, supplier relationships, equipment, capability, or limitations.

**Fixture fact** — Controlled assumption used for testing. Not an observed industry fact.

**Store response** — Structured answer containing applicable Store facts, limitations, freshness, provenance, and unresolved conditions.

**Store evaluation** — Comparison of a bounded requirement against applicable Store facts.

**Fulfillment node / node** — Bounded yard/store environment capable of reporting relevant material, stock, fulfillment, and capability information.

**Store accept** — Store-side determination that its represented facts support the applicable next governed step. Not machine authorization.

**Store defer** — Store-side result indicating that required Store information or capability is insufficient at present.

**Store refusal** — Store-side result indicating that the request falls outside a declared Store boundary.

**Special-order route** — Store-represented path to material or goods not satisfied through the applicable local-stock path.

**Machine capability reference** — Store-visible declaration or reference to machine or cell capability conforming to governed `MachineEnvelope` semantics. A Store may declare a machine-specific envelope instance but does not redefine those semantics or infer new capability from observed success. Not machine readiness or authorization.

### Never equate

*Authority category: Current System Behavior*

**User declaration ≠ system interpretation**

**Declared ≠ observed**

**Observed ≠ verified**

**Measurement ≠ exact truth**

**Precision ≠ accuracy**

**Confidence ≠ verification**

**Nominal size ≠ actual size**

**Hardwood ≠ hard wood**

**Hardwood ≠ species**

**MaterialSpec ≠ SKU**

**Material availability ≠ machine capability**

**Capability ≠ readiness**

**Readiness ≠ authorization**

**WorkPacket ≠ machine program**

**Process plan ≠ G-code**

**G-code ≠ authority**

**Physical fixture ≠ software fixture**

**Machine reference ≠ automatically a formal datum**

**Machine homing ≠ workpiece reference establishment**

**POSITION_VALID ≠ readiness**

**POSITION_VALID ≠ authorization**

**Cycle-time estimate ≠ measured cycle time**

**Authentication ≠ authorization**

**Hash ≠ digital signature**

**Schema-valid ≠ physically true**

**Deterministic ≠ correct**

**Simulation ≠ production**

**Simulated execution ≠ physical fabrication**

**Git commit ≠ architectural approval**

**Defined ≠ activated**

**Narrative example ≠ fixture identity**

**Candidate definition ≠ WorkPacket**

**Store `SUPPORTABLE` ≠ fabrication authorization**

**Store evaluation ≠ commercial assent**

**`DefinitionReviewRecorded` ≠ purchase, payment, reservation or production authority**

**`UnresolvedDefinitionAcknowledged` ≠ support or resolution**

**Budgetary estimate / Q ≠ binding quote**

**Fixture stock ≠ live inventory**

**Current / applicable ≠ live / fresh**

**Idea contents ≠ controlling facts**

**Job-definition revision ≠ Store inquiry**

**Admissible ≠ supportable**

**Step ≠ page**

**Accept ≠ pay ≠ allocate ≠ release ≠ ready ≠ Cycle Start**

**Staged ≠ picked up**

**READY ≠ custody transfer**

**Network presence ≠ permission for Cycle Start**

**Catalog item ≠ offering**

**Offering ≠ stock**

**Stock ≠ reservation**

**On hand ≠ available for this project**

**Special-order listing ≠ confirmed supplier availability**

**Price observation ≠ quote**

**Estimate ≠ quote**

**Quote ≠ reservation**

**Board foot ≠ piece count**

**Store accept ≠ governed authorization**

**Fixture fact ≠ industry fact**

**A saved answer ≠ a current answer**

**Supportable ≠ machine-ready**

**Virtual evidence ≠ a cut**

**endIdentity omitted ≠ endIdentity deleted**

### Current integrated manufacturing proof

*Authority category: Current System Behavior*

**Current integration proof using Project 1 cases** — Regenerated end-to-end acceptance evidence for the current System/Store, covering customer derivation, independent manifest, fresh evaluation, original accepted decision, exact packet export, registered lowering and virtual replay. Both 16-inch and 18-inch SPF settings are exercised. Reference files bind current executable source; browser-run artifacts identify actual repository revisions and Store health. Consequential code, contract or specification changes reconcile the proof and all affected operative documents. Original sealed source publications retain provenance and cannot substitute for current proof.

**Exact accepted Store answer** — The unmodified answer retained by the published adapter as `storeAnswer`, distinct from display projections. `acceptedPacket()` exports it with the existing linked simulated customer decision, demand and manifest; it creates no replacement quote, stock selection or decision. Store independently verifies the packet before lowering.

### Future Work

*Authority category: Future Work*

**Capability-impact analysis** — Successor requirement to compare today's registered capability with a separately registered hypothetical configuration against complete identified demand, refusals and unresolved requirements. Added feasibility, time/Q and full capability/service cost remain attributable to each configuration. Machine-learning proposals grant no capability or release. Additional machines extend registration/mappings without rebuilding the definition compiler. This engine is not installed current behavior.

### Historical Evidence

*Authority category: Historical Evidence*

**Original Project 1 publication** — The sealed treated-lumber specimen, original controller-oriented sequence and publication hashes record their original revisions. They establish provenance and historical results, not current architectural authority. Current SPF acceptance evidence is generated and identified separately.

<a id="migration-and-source-register"></a>

## 13. Change control, conformance and source register

### 13.1 One definitions authority with multiple readers

Controlling upon activation as defined in §0:

- Program owns the living common vocabulary and the cross-generation invariants in this document. The full document is the single controlling source for common meanings. Program retains the research proposition, evidence, source definitions and research questions. It never operates a second price engine, catalog, planner, physical controller, or independent provider decision.
- Each application generation maintains a concise, pinned local reading profile containing the definitions it actually uses (prefer verbatim excerpts produced from an approved Program revision), generation-specific labels, local interface names, field-level semantics, ownership, tests, evidence and reference links. It must identify the Program definition version/digest and not independently paraphrase governing terms. Runtime specs, schemas, domain math and configurations remain with their responsible implementation.
- System/G0 retains the precise operating meanings for the original application, commercial demo and manufacturing language, plus the exact historical reference specimen. Store Zero owns its catalog, evaluation, engineering model and refusal codes. User-1/Store One own their versioned scoped disclosure, record, StorePort and runtime contracts. G2/G3 profiles are proposals only until work begins.
- A Stage profile can add words local to its own context (e.g., ID of a specific test fixture or machine envelope), not change shared meaning. Send a proposed common definition upstream for deliberate review. Never use a shorter local profile to delete a governing requirement, make a wider grant or replace a refusal.
- The source of an authority claim travels with it. Definitions are versioned, implementations pin a revision, and migration changes the pin only after compatibility, conformance and ownership review. The original stage remains reproducible on its original revision; new releases are not obliged to call an older provider live merely to obtain a test.
- Research evidence may challenge a rule. Do not edit a requirement to fit a convenient implementation. If the evidence establishes a defect in the rule, document alternatives, consequences, affected authorities and approval before changing the rule. Keep historical evidence, old revisions and exact adverse outcomes.

Candidate stable term identifiers or a generated, machine-readable term index can be added later when there is a demonstrated consumer. Do not invent a second authoritative data dictionary merely to satisfy a tooling fashion. A lightweight profile register should initially reference document section/term, owner, authority category, exact version and affected tests. Contract schemas remain owned by the appropriate interface and refer to the definitions rather than duplicate them. Use a documented canonical hash or Git blob identity for the shared definition artifact, not a runtime price hash.

### 13.2 Reconciliation decisions and preserved predecessor semantics

| Issue found in predecessor source | Preserve | Governing reconciliation |
| --- | --- | --- |
| System rule 5 and System-only responsibility explicitly make `docs/DEFINITIONS.md` sole shared authority; matching copies in User-1 and Store One | Exact predecessor instructions and original file identities | Program is the one common authority from activation; each implementation retains decision/domain responsibilities and local contract authority. Matching Rule 5 must be integrated in each active consumer before activation. Dated snapshots do not govern new work. |
| User 1 entry in old glossary means one demonstration account | Original meaning and fixture identity for Zero | In common docs use “User-1” for the G1 application/repository, “G0 demonstration account” for original fixture. No account/authentication claim inferred. |
| “Shared Home” is original project library, not a persistent digital home twin | Existing navigation and source meaning | Qualify as “G0 Shared Home”; new home record/digital twin meanings serve G1–G3. |
| Legacy “Stages 1–4” means Store/cell evidence levels | Machine evidence levels and authority | Use G0–G3 or progression step 1–4 for application generations. No implication that an ecosystem stage establishes physical machine evidence. |
| “Configurator” in inherited glossary; configurationId/version wire fields | Existing values, source terms and consumers | Use project tool builder / project tool in public language. Keep legacy label and exact field semantics until any intentional compatibility migration. |
| Zero `Q` is exact complete budgetary manufacturing total, and the current demo uses simulated offers | All original arithmetic, scopes and tests | Later model/offer/actual/paid values require own definitions and attribution; no claim every quote is Zero Q. |
| Store One network catalog and manufacturing subset are separate racks | Each source register, pin, modeled SKU and bridge | Maintain explicit mapping, not merged identity. Never average or equate System's 1431-cent bridge answer and a separate StorePort $14.31 modeled answer. |
| Identical campaign status vocabulary but richer local wire enum and local narrative links | Both original status documents and executable enumerations | Promote shared semantic table only. Keep wire values owned by their contracts and distinguish local narrative. Test mapping without altering returned refusal. |
| Existing accepted-job packet and modeled physical evidence | Schema, source pins, evidence scope and retained full definitions | Keep the G0 definition and evidence without implying a different packet controls G1/2/3 or grants physical release. |
| Legal/privacy/protocol additions describe proposed target controls | Actual implementation and known gaps | Adopt as requirements as appropriate; report unimplemented/unverified constraints. No new vendor, model, legal status or data-sharing permission follows from adoption. |

### 13.3 Migration sequence — add the good material before removing anything

0. Approve the content and authority-transfer decision separately from any filesystem/repository writes. Identify exact current mains, authorized paths, ownership, protected instructions, existing PRs and current published releases. The owner selected Program `docs/DEFINITIONS.md` as the single canonical destination.
1. Preserve the unchanged System definition blob, both matching copies, both status docs, source register and current research documents. The inherited section in this release keeps every substantive line; original source remains independently retrievable by exact identity. Save a mapping of original sections/anchors and consumers.
2. The full Program glossary, Seventh Edition prospectus and Master Document Index were published on December 26, 2026 in Program PR #25 (glossary initially a review draft). Add direct verified links to these from the Program research entry, taking care not to change protected READMEs without scope. Keep the R11 private review materials private.
3. Amend the explicit authority clauses in affected Program, System, Store Zero, User-1 and Store One governance with authorized limited diffs. Check any copied governance notes, source-register file hashes, README links, AGENTS load order, existing pins and CI. If some must remain frozen for a historical release, retain a dated reference profile rather than silently rewriting its history.
4. Populate generation/role-specific profiles before extracting local-only details from the full master. A profile identifies: Program definition release, local terms and sources, domain authority, required contracts and pins, local examples and current evidence, exact conformance tests, and remaining limitations. Identify every migrated or retained term by source anchor. Do not shorten by dropping requirements. The source terms can be quoted verbatim from the master or linked; wherever a copy is required offline, verify its identity.
5. Reconcile executable and documented consumers. Confirm old wire contracts, names, values, failure codes, geometry, stock and pricing are unchanged unless there is a separately approved contract revision. Run negative cases: refused material/capability, stale preview, offer identity mismatch, conflicting measurement, absent AI/transport, user isolation and no physical authority. Old evidence pins retain their meaning. Do not re-pin runtime or regenerate sealed/public evidence just because a glossary moved.
6. Verify each local link, anchored navigation, defined terms and owners; ensure no obsolete “sole authority” statement remains in a current governing context. Verify actual hosted revisions independently from main, and preserve historical demo links separately. Check tests and source identities; report failures and unrun paths explicitly. Only then present a bounded PR/diff for each authorized repository. Integrate all four conditional consumer PRs before merging the Program activation PR. The activation release line is the common switch; no individual consumer merge activates it.
7. Cut obsolete duplicative documents or code only after every unique definition, requirement, actual consumer, source, test, historical specimen and permission is accounted for. A removed path needs a retained redirect/reference or verified updated consumers. Code replacement is a separate task with conformance evidence.
8. Review subsequent common term changes through Program; update affected profiles and tests under their owners. Legacy demonstrators remain pinned for reproducibility. Document target profiles and unverified obligations before G2 or G3 adopts a new protocol or processes real household data.

### 13.4 Source crosswalk

Primary STB sources read or checked for this candidate, not all adopted by virtue of inclusion. Main commit references were inspected on December 25, 2026, ET; sources are date-specific. The public prospectus and index are located at the Program paths identified below; the hashes identify their December 25 review specimens.

| Source | Identification and use |
| --- | --- |
| Program main | [e7ea48b28e5665acd90345222acd84e2e5946df7](https://github.com/GeorgePlattDemo/3d-solutions-program/tree/e7ea48b28e5665acd90345222acd84e2e5946df7); [AGENTS](https://github.com/GeorgePlattDemo/3d-solutions-program/blob/e7ea48b28e5665acd90345222acd84e2e5946df7/AGENTS.md); [EVIDENCE](https://github.com/GeorgePlattDemo/3d-solutions-program/blob/e7ea48b28e5665acd90345222acd84e2e5946df7/EVIDENCE.md); [ecosystem map](https://github.com/GeorgePlattDemo/3d-solutions-program/blob/e7ea48b28e5665acd90345222acd84e2e5946df7/research/ECOSYSTEM-MAP-2026-12-23.md); [Charlotte report and evidence](https://github.com/GeorgePlattDemo/3d-solutions-program/blob/e7ea48b28e5665acd90345222acd84e2e5946df7/research/Charlotte-Report-and-Evidence.md). Research and coordination context. |
| Seventh Edition Research Prospectus | Dec. 25 review PDF, 65 pages, SHA-256 `a785a2aec6117e9018cf8056a37273863942bc940e88751c2ce9e6abb5d8cca7`. Relevant §§1–2, 4, 7–11 and Appendix C; Program path [`research/Scan-to-Build-Research-Prospectus-Seventh-Edition.pdf`](../research/Scan-to-Build-Research-Prospectus-Seventh-Edition.pdf). Existing [published Sixth Edition Rev 4](https://github.com/GeorgePlattDemo/3d-solutions-program/blob/e7ea48b28e5665acd90345222acd84e2e5946df7/research/Scan-to-Build-Research-Prospectus-Sixth-Edition-Revision-4.pdf). |
| Master Document Index | Dec. 25 review Markdown, SHA-256 `12cf361005d9793aa826295dd2d766bf764129e1ba7fbc530660dc74eff0d925`; Program path [`01-MASTER-DOCUMENT-INDEX.md`](../01-MASTER-DOCUMENT-INDEX.md); the publication copy has updated navigation. Research/operational cross-reference routes, not new authority for behavior. |
| R11 circulation review | Dec. 25 draft 87-page public-intended outreach packet, SHA-256 `1d207e2e2c910fafac9db221228a33dda020ca28c5235d3d9cc4579910b31d6b`. Source of coordination framing, opening and report placement. The private outreach drafts and restricted student supplement are not part of this document. No public URL claimed. |
| System definition baseline | [System definitions](https://github.com/GeorgePlattDemo/new-system/blob/d2686cd01a52fa1c14a8cc03eed220e63832a294/docs/DEFINITIONS.md), 75,462 bytes, blob `8c9ecaae571b9063415ad3e425cda546d83649f8`; [AGENTS](https://github.com/GeorgePlattDemo/new-system/blob/d2686cd01a52fa1c14a8cc03eed220e63832a294/AGENTS.md); [System Master](https://github.com/GeorgePlattDemo/new-system/blob/d2686cd01a52fa1c14a8cc03eed220e63832a294/SYSTEM-MASTER.md); [intake specification](https://github.com/GeorgePlattDemo/new-system/blob/d2686cd01a52fa1c14a8cc03eed220e63832a294/docs/AI-ASSISTED-INTAKE.md). Current owner of definitions until migration. |
| Store Zero | [main bd34a8b548832396c6810459f68a2663b87a7aaf](https://github.com/GeorgePlattDemo/store-zero/tree/bd34a8b548832396c6810459f68a2663b87a7aaf); actual published System supplier pin `10d36c09ff6e0dac3c098a004821efea81a2b58d` remains separate, not changed. [Contract shapes](https://github.com/GeorgePlattDemo/store-zero/blob/bd34a8b548832396c6810459f68a2663b87a7aaf/src/contracts/definitions.mjs) are executable domain contracts, not glossary duplicates. |
| User-1 | [main 2a64a52af9e300b2c2a319a473e4b2c0eb68641c](https://github.com/GeorgePlattDemo/user-1/tree/2a64a52af9e300b2c2a319a473e4b2c0eb68641c); [definition copy](https://github.com/GeorgePlattDemo/user-1/blob/2a64a52af9e300b2c2a319a473e4b2c0eb68641c/01-definitions/DEFINITIONS.md) same System blob; [status/refusals](https://github.com/GeorgePlattDemo/user-1/blob/2a64a52af9e300b2c2a319a473e4b2c0eb68641c/01-definitions/STATUS-AND-REFUSALS.md) blob `fff51f3e742870e4fcc110ebc9fa463fd34655fb); [homeowner sovereignty](https://github.com/GeorgePlattDemo/user-1/blob/2a64a52af9e300b2c2a319a473e4b2c0eb68641c/.agents/skills/stb-home-intake/references/06-Homeowner-Sovereignty.md); [shared outcomes](https://github.com/GeorgePlattDemo/user-1/blob/2a64a52af9e300b2c2a319a473e4b2c0eb68641c/.agents/skills/stb-home-intake/references/08-Shared-Outcomes.md); [continuity](https://github.com/GeorgePlattDemo/user-1/blob/2a64a52af9e300b2c2a319a473e4b2c0eb68641c/04-home/CONTINUITY.md). |
| Store One | [main 511db79c64b2765ddabae7255a68c8b361ed0238](https://github.com/GeorgePlattDemo/store-one/tree/511db79c64b2765ddabae7255a68c8b361ed0238); [definition copy](https://github.com/GeorgePlattDemo/store-one/blob/511db79c64b2765ddabae7255a68c8b361ed0238/01-definitions/DEFINITIONS.md) same System blob; [status/refusals](https://github.com/GeorgePlattDemo/store-one/blob/511db79c64b2765ddabae7255a68c8b361ed0238/01-definitions/STATUS-AND-REFUSALS.md) blob `0c5eadfe9db404a8e7b4f04513ef2b72f71e5d0d`; [runtime contract](https://github.com/GeorgePlattDemo/store-one/blob/511db79c64b2765ddabae7255a68c8b361ed0238/20-runtime/docs/RUNTIME-CONTRACT.md); [inventory authority](https://github.com/GeorgePlattDemo/store-one/blob/511db79c64b2765ddabae7255a68c8b361ed0238/20-runtime/docs/INVENTORY-AUTHORITY.md); [wire refusal codes](https://github.com/GeorgePlattDemo/store-one/blob/511db79c64b2765ddabae7255a68c8b361ed0238/20-runtime/contracts/refuse-codes-v1.json). |
| External product terms and laws | Dated primary-source links in §§8, 10, 11. Informative comparison/review inputs. No external compliance, partnership, licenses, provider contracts, implementation or endorsement established. |

### 13.5 Current evidence versus target

G0 and G1 contain digital specimens. G0 is the existing reference for the patented mathematical/definition-to-Store mechanism. G1 demonstrates synthetic independent supplier answers, selected-package disclosure and early home continuity, including a modeled capability-registration/disable experiment. The reviewed mains and hosted versions must be identified separately; some hosted One behavior predates current main. No real production, cutting, live utility, parcel, manufacturer, credential or external-AI service is verified by this candidate. Store One's StorePort check passed in the previous review but the separate System bridge CI was not green because its checkout was missing; no new tests were run in preparing this vocabulary. No proof of complete commercial offer binding, net public benefit or external conformance follows from a definition.

The purpose of §13 is to make the glossary actionable without turning it into a list of unsupported claims. For adoption, maintain a clause-to-owner-to-contract-to-evidence matrix in the existing roadmap or conformance register rather than creating multiple hand-maintained master files.
