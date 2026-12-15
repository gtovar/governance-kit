# Prisma V3 screen inventory

**Owning project:** Prisma V3. The delivery map records completed specification work on 2026-11-28.  
**Destination:** Prisma V3 internal web app and its technical operations surface.  
**Status:** Document-based UX recommendation for owner review.  
**Owner:** Prisma V3 product owner. Each domain owner retains authority over its rules.

## Task and scope

**Recommendation: 46 screen types for the documented scope**, including one conditional ChatGPT connection screen. That is **45 screen types if the F44 implementation gate fails**. The technical dashboard is included as one surface. An external monitoring tool can supply it, yielding 45 Prisma-hosted screen types with F44, or 44 without F44.

A screen type is a full-page task or record template with a distinct reason to enter or return. Count each template once across records, actors, and device sizes. Tabs, filters, sections, drawers, confirmations, in-place editing, print output, and navigation chrome belong to their parent screen. The offline fallback counts because it replaces the page at an independent entry state. The proposed navigation merges some documented paths into sections and shares templates across roles where their permissions allow it. The count is a UX proposal and a planning unit. Engineering can choose URLs and estimate work after the owner reviews the task boundaries.

The scope follows the [delivery map](../../prisma-v3/specs/mapa-entrega.md) and [scope decisions](../../prisma-v3/specs/alcance.md): 37 functions enter fully, 10 enter in reduced form, and four are deferred (F21, F22, F50 and F51). Billing is outside V3. The review covers all 17 specifications, including the shared experience and technical operations. The deliverable is the screen inventory and documented task walkthroughs. Source review, design recommendation, and owner acceptance are distinct stages.

## Sources and adaptation

| Source and locator | Consequential rule or constraint | Evidence and treatment |
| --- | --- | --- |
| [001 Offers](../../prisma-v3/specs/001-gestionar-ofertas/spec.md), FR-001–009 and T010/T015/T022 in [tasks](../../prisma-v3/specs/001-gestionar-ofertas/tasks.md) | Draft, issuance, communication, response registration and recognition are distinct acts. Evidence and balance belong to the original revision and line. | Preserve the acts. Compare the documented history and response routes with one issued-offer detail. |
| [002 Access](../../prisma-v3/specs/002-gestionar-acceso/spec.md), FR-001–015 and D04 | Check current authority and record scope at each action. Apply segregation to people even when they hold several roles. | Carry over across all screens. A common queue or template provides navigation under those checks. |
| [003 Directory](../../prisma-v3/specs/003-gestionar-directorio/spec.md), FR-002 and FR-004–013, and the [glossary](../../prisma-v3/specs/glosario.md) | The customer record is the entry to authorized account information and module summaries. Contacts and establishments have identity and history. | Use a customer record with sections and links. Keep record access checks on all outgoing paths. |
| [004 Pricing](../../prisma-v3/specs/004-gestionar-precios/spec.md), FR-001–014, and [005 Exceptions](../../prisma-v3/specs/005-gestionar-excepciones/spec.md), FR-001–010 | Sales needs the price source and readiness in the draft. Maintainers and approvers act under different authority. | Put the assessment in the draft. Give maintenance and exception decisions their own work surfaces. |
| [006 Commitment](../../prisma-v3/specs/006-compromiso-eficacia/spec.md) and [007 Collections](../../prisma-v3/specs/007-gestionar-cobros/spec.md), D03 and both sets of scenarios | Commitment, effectiveness, debt, payment, application and execution have different evidence and effects. | Link records across roles. Preserve the original line, remaining units and separate acts. |
| [008 Opportunities](../../prisma-v3/specs/008-gestionar-oportunidades/spec.md), FR-001–008 | Sales tracks the next action. Closing Won requires a linked recognized commitment. | Provide a Sales worklist and an opportunity record with contextual history. |
| [009 Memberships](../../prisma-v3/specs/009-gestionar-membresias/spec.md), FR-001–011 and T012/T017/T022/T024 in [tasks](../../prisma-v3/specs/009-gestionar-membresias/tasks.md) | Preparation, file decision, activation, rights and SIEM have different scopes. An SIEM outcome leaves membership validity unchanged. | Anchor preparation to the customer, documents to the case, and rights to the membership. Place SIEM by establishment inside the membership area with its own state and permissions. |
| [010 Registry and management](../../prisma-v3/specs/010-gestionar-padron/spec.md), FR-001–010 | Registry is an as-of explanation. Management needs scoped indicators and links to the source. | Give them distinct entry points. Distinguish unavailable from zero and keep amounts by currency. |
| [011 Service desk](../../prisma-v3/specs/011-gestionar-atencion/spec.md), FR-001–015, and [012 Events](../../prisma-v3/specs/012-gestionar-eventos/spec.md), FR-001–11 | Service delivery and event confirmation consume authorized effective units under their respective rules. Reception, specialists and allies have different visibility. | Keep the service delivery record distinct from the folio. Keep attendance and certificates in a focused roster. |
| [013 Institutional work](../../prisma-v3/specs/013-gestionar-vinculacion/spec.md), FR-001–015 | A synthesis transfers authorized text. An issue, commission, authorization and source folio retain their own scope. Reports cite exact measurement versions. | Keep distinct task entry points for networking, representation and CIEC. Link the related records through filtered views. |
| [014 Assistant](../../prisma-v3/specs/014-asistencia-conversacional/spec.md), FR-001–013, and [015 Email](../../prisma-v3/specs/015-gestionar-correo/spec.md), FR-001–010 | Lía operates within explicit authority. ChatGPT has an implementation gate. Every email has its own confirmation and communication evidence. | Keep persistent conversation and conditional connection surfaces. Reuse one contextual composer with a review state and show outcomes on source records. |
| [016 Shared experience](../../prisma-v3/specs/016-experiencia-transversal/spec.md), FR-001–010, and [Prisma design instructions](../../prisma-v3/AGENTS.md) | Keyboard, focus, states with reason and next action, 390 px, contextual language, and visible demo boundaries. Offline gets its own page. | Apply to every included surface. Brand and layout treatment remain for the next design step. |
| [017 Operations](../../prisma-v3/specs/017-operacion-calidad/spec.md), story 2 and FR-005–015 | Technical operations investigates service health, alerts, and verified backups. Retention and privacy have distinct controls. | Count the technical dashboard separately from management reporting. Put authorized settings in administration and privacy text at data capture. |

### Comparable workflows

- Dynamics 365's **Centralized work list** brings assigned tasks and approvals together, and its expense example identifies separate review and approval actors. Apply that entry pattern to Prisma's Approval worklist. Every item still opens the correct domain record and must pass its own permissions and segregation checks. [Dynamics 365 workflow overview](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/fin-ops/organization-administration/overview-workflow-system#benefits-of-using-the-workflow-system)
- Jira's **work item preview** retains the list and opens the selected record alongside it. This is a candidate for rapid triage. The offer's version history, line balances and evidence warrant a full-width detail as the initial proposal, especially at 390 px. The official documentation illustrates the preview interaction. [Jira work item preview](https://support.atlassian.com/jira-software-cloud/docs/preview-work-items-in-jira-search-and-the-list-view/)
- GOV.UK's **Check answers** example gathers values with links to change them before submission. Apply a contextual review step before sending mail or issuing an offer. Prisma also needs version and permission revalidation at confirmation. The official page includes a rendered example. [GOV.UK Check answers](https://design-system.service.gov.uk/patterns/check-answers/)

These examples support candidate patterns. Their applicability to Prisma's operators remains to be evaluated.

## Flow, regions, and states

| Actor and entry | Cross-module task | Completion and recovery |
| --- | --- | --- |
| Sales starts from a customer, opportunity or service request. | **08/09 → 10/11 → 12 → 13**. Maintain next action, resolve price source or request exception, issue and record communication, then register a response. Recognize under appropriate authority. | Issued document is fixed by folio and revision. Failed delivery leaves its own evidence. Late response shows original version, effective time, accepted and remaining units. Return to the opportunity only with a linked recognized commitment when marking Won. |
| Prices or authorized fee holder enters price administration. Approval enters a pending decision. | **14/15/16 → 12 → 17 → 18 or 13 or 20**. Maintain price policy or quote-specific source. Review exception, dispute or withdrawal with domain evidence. | Changed evidence refreshes the basis and explains why a previous decision cannot be submitted. A rejection or denial leaves the source record intact. Return to the same filtered queue. |
| Operations or Finance starts from recognized units. | **13 → 19/20 → 21/22/23 → 20 → 26/29/32**. Create debt, confirm and apply payment, determine effectiveness, and proceed to a permitted execution. | Each authority and evidence stays visible. Reversal reopens the financial or effectiveness state as applicable. Prior execution remains in history. Unavailable or disputed units remain unavailable for new execution. |
| Sales prepares affiliation. Memberships receives a request for review or activation. | **09 → 12/13 → 24/25 → 20/22 → 26 → 42**. Capture missing business data, approve versioned evidence, activate only when eligible, then record rights and uses. Process SIEM by establishment from **26**, linked to **09**. | Missing evidence or unpaid balance explains the applicable blocker. A membership reversal opens an incident. A negative SIEM outcome preserves membership dates. Registry explains validity at the selected date. |
| Reception captures a request. Specialist receives a folio. | **27 → 28 → 10/12 → 20 → 29**. Assign the folio, request a specialized service, obtain quote and usable units, and record dated delivery. Alternatively, send an authorized synthesis **28 → 36 → 37**. | Reception sees its scoped projection. A stale update prompts reload. Folio closure preserves ongoing services. A synthesis refused for missing consent leaves the folio unchanged. |
| Events starts with an edition or an attendance roster. | **31 → 32 → 13/20/22 → 32 → 33**. Publish, reserve, verify eligibility and effectiveness, confirm, record attendance and issue a certificate. | A full edition reports no capacity. A correction retains the prior attendance event. Cancelled reservations release capacity under 012, while the underlying receivable remains in Finance. |
| Networking, Representation or CIEC starts in its own area. | **34 → 35** for consent, two acceptances and outcome. **36 → 37 ↔ 38** for synthesis, commission agreement, mandate, response and closure. **39 → 40 → 41** for measurement version, independent approval, report and distribution record. | Missing consent or mandate blocks its act. Closing an issue leaves source folios intact. Published reports retain cited values and show that a later version exists. |
| Management opens a decision or follows a source indicator. | **42/43 → scoped domain record**, optionally via **44**. Registry explains the count at a date. The dashboard routes an indicator to the records behind it. | A source failure displays unavailable. Filters and permission scope remain clear on drill-down. |
| Staff starts a session, resumes conversation, writes mail, or opens a record. Administration and Technical Operations enter their own tools. | **01 → domain entry**, **02** for personal access, **03–06** for authorized administration and audit, **07** on disconnect, **44/45** for assistance, **46** for operations. Mail opens from **09/13/32/35** or another authorized record. | Expired access requires revalidation. Repeated confirmation has one effect. Keep prepared, sent, and delivered evidence distinct. Lía offers a direct link to staff for acts outside its authority. |

### Recommended screen inventory

| ID | Screen type | Primary actor and reason for a separate entry | Spec |
| --- | --- | --- | --- |
| 01 | Sign in | Staff enters or reauthenticates through a public boundary. | 002 |
| 02 | My account and sessions | Staff independently reviews or revokes sessions and changes credentials. | 002 |
| 03 | Staff accounts | Administration finds, creates, updates, suspends or resets a particular person's account. | 002 |
| 04 | Roles, authority and delegations | Administration or an authorized grantor manages scopes, validity and limits across people and roles. | 002, 014 |
| 05 | Parameters and integrations | Authorized maintainers open versioned settings for their areas, including policy, effective-date rules, privacy copy, email and AI. Keep grants and restrictions per section. | 002, 005, 006, 009, 011, 012, 014, 015, 017 |
| 06 | Audit search | Authorized auditors investigate across records, actors, events and periods independently of any business detail. | 002 |
| 07 | Offline | A public fallback gives staff a recovery path when the application cannot reach the server. | 016 |
| 08 | Customer directory | Customer-account operators find the right account across name and identifier collisions, or start registration. | 003 |
| 09 | Customer record | Staff works from a known customer. Contacts, establishments, affiliation preparation, activity, correspondence and authorized summaries fit sections of that record. | 003, 008, 009, 015 |
| 10 | Sales worklist | Sales chooses a next action across opportunities, follow-ups and incoming service requests. Include handoff states and links to the responsible record. | 001, 008, 011 |
| 11 | Opportunity record | Sales resumes and explains one pursuit, its activities, related offers and outcome. | 008, 001, 006 |
| 12 | Offer draft | Sales enters a resumable editor with lines, price source, readiness, review and a contextual exception request. | 001, 003, 004, 005 |
| 13 | Issued offer | Sales, Operations and Approval return by folio for the exact revision, evidence, communication, response and dispute. Give each authorized action its own confirmation. Print the fixed document from here. | 001, 006, 015 |
| 14 | Concept catalog | Prices or an authorized maintainer changes shared concepts across offers. | 004 |
| 15 | Price lists and adjustments | Prices maintains cross-account tariffs, quantity bands, scopes and effective adjustments. The working unit is a list and its rules. | 004 |
| 16 | Authorized fees | A fee holder finds customer–concept authorizations and manages evidence and validity under dedicated authority. Link from affiliation and drafts. | 004, 009 |
| 17 | Approval worklist | Approval finds permitted exceptions, disputes and withdrawals across records through filtered views. Each item links to its owning detail. | 005, 001, 006 |
| 18 | Price exception review | An authorized reviewer examines a line's separately versioned basis and can decide or revoke with evidence and validity. | 005 |
| 19 | Commitments worklist | Operations or Finance independently finds units to inspect, qualify or route to execution. | 006, 007 |
| 20 | Commitment record | Authorized staff decides effectiveness or withdrawal with original recognition, conditions, current balance and execution history. | 006, 007, 009, 011, 012 |
| 21 | Collections workspace | Finance finds open receivables or recorded payments across accounts before choosing a record or starting payment capture. | 007 |
| 22 | Receivable record | Finance investigates a specific debt, disputed status, applications and cancellation eligibility. | 007, 006 |
| 23 | Payment record | Finance verifies independently captured evidence, applies one payment to eligible debts, or follows reversals, voiding and returns. | 007 |
| 24 | Membership worklist | Memberships prioritizes cases, renewals and incidents across companies while keeping the task type visible. | 009 |
| 25 | Affiliation case | Reviewers reopen a specific scoped case for its fixed checklist, document versions, review and decision. | 009, 002 |
| 26 | Membership record | Memberships opens a company relationship for activation, periods, rights, uses, incidents and establishment-level SIEM sections. | 009 |
| 27 | Service desk queue | Reception or a specialist chooses, finds or starts a permitted folio. | 011 |
| 28 | Service desk folio | Staff returns to one case for assignment, activity, closure, service request and authorized synthesis. Use role-specific projections. | 011, 013 |
| 29 | Specialized service delivery | An authorized area staff member resumes an independent engagement and records dated delivery evidence after folio closure, including evidence received from an ally. Allies have no account. | 011, 006 |
| 30 | Specialized service catalog | Its maintainers manage providers and delivery eligibility across cases, linked to the commercial concept. | 011, 004 |
| 31 | Events and editions | Events or Formation finds the right edition by activity, date, status and capacity. | 012 |
| 32 | Edition and registrations | Events administers one edition's publication, fixed terms, reservations, confirmations, substitutions and cancellations. | 012, 006, 007, 015 |
| 33 | Attendance and certificates | At an edition, Formation repeatedly processes attendee rows and corrections in a time-bound roster. | 012 |
| 34 | Networking list | Vinculación finds or starts appointments across pairs of companies and follows pending acceptances. | 013 |
| 35 | Networking appointment | Vinculación returns to a specific pair, their consent, separate acceptances, outcome and notices. | 013, 003, 015 |
| 36 | Representation intake and issues | Representation chooses unlinked syntheses or open issues across folios without giving source-folio access. | 013, 011 |
| 37 | Representation issue | Authorized staff manages a scoped issue, linked syntheses, agreements, mandate, external acts and closure. | 013 |
| 38 | Commission record | Representation manages membership and commission information independently of any single issue. | 013 |
| 39 | CIEC publishing worklist | Analysts and reviewers find drafts, approvals and published versions across measurements and reports. | 013 |
| 40 | Measurement record | CIEC records, independently approves and corrects the method, source and version of one published fact. | 013 |
| 41 | Report record | CIEC reviews a publication with pinned citations, version notice, audience and recorded distribution. | 013 |
| 42 | Membership registry | Gerencia or an authorized user enters with an as-of date and explains three distinct counts using source rows. | 010, 009, 003 |
| 43 | Management dashboard | Gerencia starts with scoped indicators, currency and date, and drills to the records that explain them. | 010 |
| 44 | Lía conversations | Staff returns to a persistent conversation, attachments and own history, with links to authorized work. | 014, 017 |
| 45 | Connect ChatGPT | Staff opens a persistent connection entry to follow instructions, review identity or disconnect if F44 passes. | 014 |
| 46 | Technical operations dashboard | Technical Operations investigates service health, performance, alerts, mail dispatch and backup or restore check results. | 017, 002 |

## Design alternatives and decision

| Scenario and criterion | Options compared | Recommendation and count effect |
| --- | --- | --- |
| Late A response after B was delivered. See revision, effective time, original evidence, remaining units and permitted decision before committing. | Separate History and Responses routes preserve focused destinations but create a return trip to recover evidence. A full-width offer record keeps the decision-critical history and balance next to the response. A persistent list with preview helps triage and limits space for line comparison. | Use a dedicated offer record with a compact decision summary, chronological evidence and an optional comparison region. Keep the upstream Approval worklist. A separate response screen would add **1** if it proves necessary on narrow screens. |
| Same establishment appears in customer upkeep and SIEM. Recover a previously rejected request and preserve valid membership dates. | Standalone SIEM as proposed in T024 gives the workflow a direct entry. A named section on Memberships keeps account and eligibility context beside establishment requests. Placing it on Directory would mix upkeep with a separate permitted procedure. | Use a Memberships section and deep link for the documented per-company flow. A proven cross-account SIEM worklist could add **1**. |
| Send an issued offer and a cancellation notice. Review recipient, source and consequence, then recover from a provider rejection. | A standalone composer follows the documented new-mail route and frees space for long content. A contextual composer from the source record reuses the same review states while keeping the originating task visible. | Use a shared contextual composer and preserve the source link on the prepared message. A dedicated persistent drafting or outbox task would add **1** if users need to resume mail independently of its source. |
| A dispute or withdrawal arrives from another record. Find the next permitted case and inspect its evidence. | Separate entry lists preserve domain-specific filtering. A shared worklist with typed items provides one return point and sends the reviewer to the correct record. A single generic decision form would lose domain evidence. | Use a shared Approval entry with domain-specific details and live filtering. A separate queue should have a demonstrated operating reason, such as distinct ownership or a materially different triage rhythm. |
| A membership is pending even after an offer is accepted. Staff must explain which act is still missing. | A large unified screen would show the sequence together, while each actor still needs a different permission and source of truth. Linked records with status and reason preserve entry points and ownership. | Keep offer, commitment, receivable, payment and membership distinct. Share a small status summary and authorized deep links rather than duplicate the acts. |
| A technician investigates an error spike. Gerencia explains a membership indicator. | A shared generic dashboard mixes different metrics, actors and access. A technical dashboard in a monitoring tool can satisfy the technical workflow. | Count both surfaces. Hosting the technical dashboard externally reduces the count of Prisma-hosted screens by **1**. |

Pattern choices use the [work queue, dedicated record page, dashboard, supporting panel and component guidance](../core/docs/SCREEN_PATTERN_LIBRARY.md). For the principal offer comparison, put revision, status, decision evidence and primary action in the reading order on desktop and at 390 px. On narrow screens, present the sequence as a single column with named anchors. Put secondary revisions behind a labeled disclosure and keep the evidence needed for the current decision visible. Preserve filters and focus when returning to a queue. If evidence changes, keep the previously seen revision identifiable and take the user to the updated decision basis. These are proposed interactions for a later wireflow and prototype. [Interaction patterns](../core/docs/SCREEN_INTERACTION_PATTERNS.md)

## Design and engineering requirements

- Use the case, line or version named in the source when recording each transition. Check live permission, segregation, eligible state and evidence at confirmation. Track actor and effective or recorded time where the business rule distinguishes them.
- Start with 016 components for states, empty results, help, notices and confirmations. For the offer decision use an evidence timeline, a line-balance comparison and a scoped action region. For money and capacity show the unit or currency. Preserve the last safe state and explain what can be retried.
- Proposed verification uses synthetic Prisma scenarios at desktop and 390 px, including keyboard-only review. Visual hierarchy, brand assets, focus order and rendered comparisons belong to design and validation after review of the inventory.

## Acceptance and verification

| Scenario and source | Given and action | Expected observable result and next check |
| --- | --- | --- |
| Offer A/B/C, 001 FR-007–009 | Record a prior valid acceptance of four under A after B was recorded, then inspect remaining units and the dispute. | Locate the original evidence, four recognized under A and six remaining. Where the intermediate B recognition occurred, show its disputed ten outside execution. Prototype both arrangements with the same timeline and content. |
| Payment and activation, 006/007/009 | Confirm a payment without applying it and try to activate. Apply it, proceed through effectiveness and activate once. | The attempted early activation explains its blocker. Each authorized act has its own result and the valid repetition creates only one period. |
| Folio and synthesis, 011/013 | The assigned specialist attempts to transfer the permitted summary, first without consent, then with it. Representation opens and links the accepted summary. | First attempt is denied. Second preserves the authorized summary and provenance without exposing notes or altering the folio's state. |
| Edition, 012 | Two people attempt the last place. A permitted person then records attendance and corrects an error. | One place is consumed. The roster visibly retains the original and correction, and certificates use the effective state. |
| Email, 001/015 | Confirm an offer email. Provider accepts with no delivery callback. Later record separate communication evidence. | Email shows Sent. Offer communication remains pending until accredited. The later evidence changes the offer communication state while mail keeps its actual state. |
| Registry and assistant, 010/014/017 | A source is unavailable and a user without institutional aggregates asks for totals. Attempt a restricted assistant act. | Expose unavailable or the applicable authorized scope. Operations remain available through the appropriate role and direct workflow. |

Source-level walkthroughs were performed against the specification scenarios and selected task routes. The screen inventory count and coverage references were checked mechanically. Browser behavior, keyboard focus, field density, elapsed task time, and usability with representative staff remain unverified. This inventory is a proposal for review.

## Screen construction record

- Native workflow evidence is in the [screen trace](../.screen-trace/index.html#request-cbdc42d3cf8d46a28afd5c5d36fb060a). The kit supplies discovery, alternatives, a pattern library and trace checks. The agent reads the external sources and applies judgment. The advertised runtime capture and check record controls and evidence. Inspect [the trace tool](../scripts/screen_trace.py) and [the installed workflow](../core/docs/SCREEN_DESIGN_PLAYBOOK.md) for the mechanics.
- The screen inventory applied task definition, domain mapping, accessibility constraints, comparisons and an initial acceptance matrix. Source route references act as documented design evidence. Material layouts remain provisional pending desktop and mobile wireflows and stakeholder review.
- The owner of business rules is Prisma V3. Product design weighs the proposed screen grouping and Engineering owns implementation and verification. Domain reviewers and representative staff are needed to validate the cases where a shared surface could hide a decision or change someone's daily entry point.

### Issued offer study

The [local viewer](../.screen-trace/index.html#request-05672958a83a4e16971c4a9953c71477)
originally showed three static designs using synthetic data. The Sales image shows A's
response after capture and before evaluation. The Approval images use the
same state at 1440 px and 390 px, after A's four units are recognized and the
previous recognition of ten under B has been put in dispute. Six remain
acceptable under A. C appears as a prospective revision contingent on an
applicable price. The authorization rule, distinct registration and
evaluation acts, and event order come from FR-007–009 and [the intermediate
recognition variant of the validation guide](../../prisma-v3/specs/001-gestionar-ofertas/quickstart.md).

The layout places revisions and history beside the authorized action on
desktop. The mobile view brings the balances and decision ahead of the full
chronology. Opaque surfaces and a labeled alert apply the proposed Prisma
brand references. The projected form and decisions are visual elements in
the images. They represent a design study without operational behavior.
Chrome rendered all three files, and the two widths and displayed counts
were checked. Interaction, keyboard behavior, and representative staff
review remain open. The revised [review guide](../.screen-trace/prisma-offer/guide.html) pairs annotated
1440 px and 390 px captures. Compare the integrated record and stepped review
with the same dispute, then compare card and document treatments on the integrated
record. The [local simulation](../.screen-trace/prisma-offer/offer.html) supports
cancelling or confirming recognition, switching roles, requiring a reason for
discarding B, and inspecting the changed balances and history. The simulated
role selector serves the exercise. Production authorization and persistence
remain outside this study. The [Spanish catalog](../.screen-trace/prisma-offer/inventory.html)
provides the 46 entries, scope assumptions, area filters and a link from entry
13 to the simulation. The next review asks an Approval operator to explain the
evidence order and resolve the dispute at 390 px in each layout.

The [retrospective design review](../.screen-trace/prisma-offer/evaluation.html) records all 12 layouts and eight visual treatments against OF-001. It distinguishes pictured alternatives from documentary judgments and was added after the initial delivery. The [combination shortlist](../.screen-trace/prisma-offer/evaluation.html#combinaciones) compares aligned revision comparison and editorial hierarchy with the supporting-pane design. The [six paired visual studies](../.screen-trace/prisma-offer/combinaciones/index.html) show the same dispute at 1440 px and 390 px with component names.

## Open decisions

| Question | Effect on the recommendation | Owner and disposition |
| --- | --- | --- |
| Can Sales and Approval complete the 001 late-response scenario from one record at 390 px? | A separate response view can add one screen if the proposed record cannot preserve both context and clarity. | Product and Approval. Compare two wireflows on the same A/B/C scenario as the next design frontier. |
| Does a role process SIEM or independently resume outgoing mail across accounts? | An independently owned worklist or composer could add a screen per justified flow. | Memberships and sending staff. Confirm the real entry and handoff before changing the count. |
| Does the F44 technical check pass, and where will Technical Operations work? | F44 changes one screen. Monitoring host changes the count inside the web app by one. | Prisma product and technical owners. Carry the documented F44 gate forward and select a monitoring host when designing operations. |
