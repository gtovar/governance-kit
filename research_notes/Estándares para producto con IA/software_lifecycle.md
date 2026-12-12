# Software lifecycle and requirements engineering

## Source version check

Checked against NASA's NODIS library on 2026-11-20: NPR 7123.1D is effective
2023-07-05 through 2028-07-05. NASA marks 7123.1C as obsolete. The findings
below now cite D and were checked against its current chapters and definitions;
they remain NASA program/project guidance, not a requirement for this product.
ISO/IEC/IEEE 12207:2026 was published in April 2026 and replaced the 2017
edition. ISO/IEC/IEEE 29148:2018 remains published and current while a DIS
revision is under development. These version labels were checked against ISO's
standard pages on the same date.

## What established lifecycle guidance covers

### Takeaway

Public NASA systems/software guidance provides a useful, concrete reference for the case: lifecycle responsibilities can span need/concept, requirements, design, implementation, verification, validation, transition, operations, maintenance, and retirement, with feedback and iteration inside that lifecycle. These are mission-oriented NASA policies and handbooks, not a universal method for a solo entrepreneur; they show recognizable responsibilities and work products, not a requirement to reproduce NASA's gates or document set.

### Cited Findings

- NASA lists NPR 7150.2D as its software-engineering procedural requirements and describes its scope as acquisition, development, maintenance, retirement, operations, and management. NASA's Software Engineering Handbook is guidance for implementing those requirements and serves people involved in acquisition, management, development, assurance, maintenance, and operations. [NASA software requirements and resources](https://www.nasa.gov/intelligent-systems-division/software-management-office/nasa-software-engineering-procedural-requirements-standards-and-related-resources/)
- NASA SWE-019 states that a NASA project must select and document its software lifecycle/model and phase-transition criteria. Its generic software lifecycle groups concepts and requirements in formulation and design, code/test, release, and maintenance in implementation; it says requirements development begins after customer needs/concepts are defined and can continue into later implementation. It names a Software Development Plan, Software Requirements Specification, and Requirements Traceability Matrix as typical requirements-phase work products. [NASA SWE-019: Software Life Cycle](https://swehb.nasa.gov/spaces/7150/pages/16449735/SWE-019%2B-%2BSoftware%2BLife%2BCycle)
- NASA's NPR 7123.1D defines systems engineering as systematic, disciplined, quantifiable, recursive, iterative, and repeatable across development, operation, maintenance, and disposal. The NASA Systems Engineering Handbook illustrates successive refinement from recognizing a need/opportunity through goals, concepts, trade studies, selection, implementation, and increasing resolution. [NPR 7123.1D, Chapter 1](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7123_001D_&page_name=Chapter1), [NASA Systems Engineering Handbook](https://science.nasa.gov/wp-content/uploads/2023/04/nasa_systems_engineering_handbook_0.pdf)
- NASA's systems engineering handbook describes a full project lifecycle that includes concept studies, concept/technology development, preliminary design, final design/fabrication, integration/test, operations/sustainment, and closeout for the cited spaceflight example. It explicitly locates the governing lifecycle in project-type documents; those phases and reviews are not a generic software team's default. [NASA Systems Engineering Handbook — project lifecycle](https://science.nasa.gov/wp-content/uploads/2023/04/nasa_systems_engineering_handbook_0.pdf)
- NASA NPR 7123.1D says projects are expected to tailor and customize review criteria and products to the size, complexity, and unique needs of their activities, with tailoring documented. [NPR 7123.1D, Chapter 5](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7123_001D_&page_name=Chapter5)
- ISO/IEC/IEEE 12207:2026 establishes a common framework of software life-cycle processes. The ISO abstract says the processes can be applied concurrently, iteratively and recursively, and that the standard does not require a specific life-cycle model, development methodology, method, modelling approach or technique for selecting a model. This directly supports consulting an established standard without inventing one universal workflow for the proposed system. [ISO/IEC/IEEE 12207:2026](https://www.iso.org/standard/90219.html)
- ISO/IEC/IEEE 29148:2018 remains the published requirements-engineering standard while its revision, ISO/IEC/IEEE DIS 29148, is in the enquiry phase. The draft is not the published standard. [Published 29148:2018](https://www.iso.org/standard/72089.html), [DIS 29148](https://www.iso.org/standard/94091.html)

### Inferences

- The user's wish for flows that can iterate or branch has a close counterpart in systems engineering's recursive and iterative processes; iteration does not require eliminating decision points or lifecycle responsibilities.
- Established lifecycle guidance describes responsibilities and evidence across a lifecycle. It does not imply that one application, service, team, or module must own each responsibility.
- Governance-kit resembles a portable source of project rules and selected process/evidence controls. Umbral currently resembles a conversation-and-context workspace. The case suggests both could participate in a broader lifecycle, but no cited source establishes that they must be integrated.

### Gaps

- NASA's procedural requirements are written for NASA programs/projects and can be much heavier than a small independent software project. This research does not establish a right-sized subset for this user.
- The full normative ISO/IEC/IEEE standards text was not reviewed here; no clause-level conformance claim is made. The cited public materials are NASA and NIST guidance.

### Requirements, decisions, and change control

#### Takeaway

The reference process is more explicit than “idea → tasks”: it connects stakeholder needs and expectations to requirements, product/system decomposition, decisions and controlled changes, then carries traceability into verification and validation. This gives Umbral a useful comparison for what it currently lacks, without making NASA's artifacts mandatory for the product.

#### Cited Findings

- NASA's stakeholder-expectations process elicits and defines use cases, scenarios, a concept of operations, and stakeholder expectations. The handbook says stakeholder goals/objectives require identifying needs, constraints, assumptions, interfaces, and capabilities; it treats stakeholder participation as feedback through the project. [NASA Systems Engineering Handbook — stakeholder expectations](https://science.nasa.gov/wp-content/uploads/2023/04/nasa_systems_engineering_handbook_0.pdf)
- NPR 7123.1D requires a tailored requirements-management process to manage baselined product requirements, provide bidirectional traceability to higher-level requirements, and manage changes to the baseline across the system lifecycle. It defines a baseline as an agreed-to set of requirements, designs or documents whose changes are controlled through formal approval and monitoring. [NPR 7123.1D, Chapter 3](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7123_001D_&page_name=Chapter3), [Appendix A](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7123_001D_&page_name=AppendixA)
- NASA describes validation of requirements as checking that requirements are clear, complete against customer/stakeholder needs, consistent, verifiable, and traceable to a higher-level requirement or goal. It distinguishes this from product verification, which demonstrates compliance with requirements/specifications. [NPR 7123.1D — definitions](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7123_001D_&page_name=Chapter3)
- NASA's NPR requires an ETA-approved requirements-management process and states that it manages changes to established requirement baselines. This illustrates formal change control within NASA's authority structure; it does not specify an authority model for this product. [NPR 7123.1D, Chapter 3](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7123_001D_&page_name=Chapter3)
- NASA SWE-019 identifies work products such as the Software Development Plan, Software Requirements Specification, and Requirements Traceability Matrix. NASA's NPR 7123.1D also describes requirements, architecture, allocated requirements, verification/validation plans and results as products at specified reviews for NASA programs. [NASA SWE-019](https://swehb.nasa.gov/spaces/7150/pages/16449735/SWE-019%2B-%2BSoftware%2BLife%2BCycle), [NPR 7123.1D](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7123_001D_&page_name=Chapter3)

#### Inferences

- If a second idea arises during a first project's work, an established requirements-management lens suggests recording the new need and its links separately, then assessing whether it changes the current goal/baseline or should become another project. It does not dictate which outcome to choose; that depends on authority, impact, and product intent.
- Umbral's current records for ideas, evidence, decisions, and tasks provide partial places to hold this information, but they do not implement requirements, acceptance criteria, baselines, bidirectional traceability, impact analysis, or change approval as explicit relationships.
- The missing bridge is not necessarily a separate “requirements product.” It is the ability to preserve a traceable relationship from a human need or goal to a chosen outcome, implementation work, verification/validation evidence, and any change to that intent.

#### Gaps

- The NASA work products and approval structures are examples from an institutional systems-engineering environment. This research does not show which artifacts are appropriate for this user's scale, nor whether a lightweight linked record model can satisfy the same intent.
- No source in this subtopic establishes a specific AI-agent role model, such as which decisions agents may make autonomously. Human authority must be defined by the user's product and operating context.

## Quality, security, verification, validation, and outcomes

### Takeaway

Established guidance distinguishes “built to specification” from “right for intended use” and treats security as an ongoing overlay on the selected SDLC. It makes acceptance and stakeholder validation explicit; it does not equate passing tests or security practices with market success or realized user value.

### Cited Findings

- NPR 7123.1D separates verification against design requirements from validation against stakeholder expectations and intended use in the intended environment; it also treats transition to the customer/user as a distinct process following a verified and validated product. [NPR 7123.1D — verification, validation, transition](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7123_001D_&page_name=Chapter3)
- NASA's product-realization guidance names validation inputs including the end product, a validation plan, and baselined stakeholder expectations; it describes testing under realistic or simulated conditions to evaluate suitability for intended use. [NASA Product Realization](https://www.nasa.gov/reference/5-0-product-realization/)
- NASA's validation-plan outline lists stakeholder evaluation and feedback, peer review, simulations, tests, demonstrations, and human-involved or end-to-end evaluations as possible evidence forms. [NASA Systems Engineering Handbook Appendix](https://www.nasa.gov/reference/system-engineering-handbook-appendix/)
- NIST SP 800-218 SSDF 1.1 groups secure software development practices into Prepare the Organization, Protect the Software, Produce Well-Secured Software, and Respond to Vulnerabilities. NIST says the practices are outcome-based, intended to be tailored and evolved, and are a starting point for risk-based prioritization rather than a checklist. [NIST SSDF project](https://csrc.nist.gov/Projects/ssdf), [NIST SP 800-218](https://csrc.nist.gov/pubs/sp/800/218/final)
- NIST explains that few SDLC models describe security in detail, so secure practices need to be integrated into whichever SDLC is used; the SSDF describes practices but does not prescribe their implementation. [NIST SP 800-218](https://csrc.nist.gov/pubs/sp/800/218/final)
- NASA's software assurance resource describes assurance, safety, and independent verification/validation activities as covering software conception through operations/maintenance and retirement. [NASA software requirements and resources](https://www.nasa.gov/intelligent-systems-division/software-management-office/nasa-software-engineering-procedural-requirements-standards-and-related-resources/)

### Inferences

- In the case trace, running automated tests could supply verification evidence for specified behaviors; it would not alone show that a software change met a person's real need. Validation requires intended-use context and stakeholder/user feedback.
- Security should be considered across the lifecycle regardless of whether the working pattern is linear, iterative, or continuous. NIST's SSDF is a security practice overlay, not a product discovery or project-management framework.
- The user's goal of learning from released software extends beyond the cited engineering assurance examples. The reviewed sources support operations, incident/vulnerability response, stakeholder expectation updates, and maintenance, but they do not prescribe a universal product-analytics model for entrepreneurial outcomes.

### Gaps

- The sources reviewed do not define how AI agents should prove their own work, how independent agent verification should be isolated, or what tool permission model is appropriate. These remain product/system design questions.
- The sources distinguish engineering quality, verification, validation, and security. They do not by themselves determine whether a market opportunity is desirable, viable, or worth continued investment.

## What the findings mean for the illustrative case

### Takeaway

The case maps to existing disciplines without forcing Scrum or a new methodology: product discovery/management owns the choice of opportunity and priorities; requirements engineering carries stakeholder intent into controllable requirements; software/system lifecycle engineering coordinates implementation, integration, verification, transition, and operation; security and assurance add cross-cutting evidence; governance assigns authority and change rules. The exact mapping is an analytical comparison, not a standard-mandated architecture.

### Cited Findings

- NASA SWE-019 says the project selects and documents a software lifecycle and transition criteria, and allows multiple types of software lifecycle model within one project for different software development activities. [NASA SWE-019](https://swehb.nasa.gov/spaces/7150/pages/16449735/SWE-019%2B-%2BSoftware%2BLife%2BCycle)
- NASA's systems-engineering handbook describes need/opportunity recognition, goals, concepts, trade studies, selection, and implementation as a recursive successive-refinement loop; its operational lifecycle includes use, sustainment, and closeout. [NASA Systems Engineering Handbook](https://science.nasa.gov/wp-content/uploads/2023/04/nasa_systems_engineering_handbook_0.pdf)
- In the user's case, Umbral already supports a free-form conversation, product goal, editable records, ordered tasks, and a second project. The current interface does not model explicit requirements traceability, baseline change impact, acceptance plans, independent verification, deployment/operations telemetry, or cross-project portfolio priority. [Repository case trace and current-state comparison](../../product-studio/README.md#illustrative-end-to-end-case)
- In the same case, governance-kit provides process and governance artifacts; its current README describes phases, gates, documentation controls, and scripts, while its repository contains no integrated portfolio/work-management or deployment/operations product. [governance-kit README](../../README.md), [repository current evidence map](../../product-studio/system-model.json)

### Inferences

- A promising product boundary is the *system of responsibilities and relationships* rather than a one-to-one list of modules for standards, disciplines, or the 16 historical capability labels. The present evidence does not decide whether that system should be one product, multiple integrated tools, or a workflow across existing tools.
- The next useful design step is to take one real product change through the traceable chain need/goal → decision/requirements → work → implementation → verification → validation/acceptance → operation/learning, then compare the human/agent/tool ownership and evidence at each handoff. Keep this as an evidence-gathering case, not a prescribed linear method.

### Gaps

- This research covers systems/software engineering and secure development. It does not yet compare formal product-management, user-research, service-design, or portfolio-management disciplines; those are separate research angles.
- No standard reviewed here establishes whether the broad AI-assisted product development idea is itself a recognized product category or whether Umbral is the right implementation boundary.
- This is not a complete review of every relevant lifecycle or quality standard, and it is not a conformance assessment.
