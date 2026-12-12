# Screen Design and Engineering — Body of Knowledge v0.1

**Status:** Draft for pilot use, 2026-12-04.  
**Scope:** Disciplines, abilities, and concepts used to describe and deliver enterprise web screens.  
**Owner:** Governance Kit maintainers.

This report owns the knowledge map for the screen workflow. The [foundations report](screen-design-knowledge-foundation.md) evaluates source authority and limits. The [playbook](../core/docs/SCREEN_DESIGN_PLAYBOOK.md) owns operating steps, and the consuming project owns business rules, visual choices, and implementation decisions. The role groupings, concept definitions, and dependency map below are Governance Kit conventions for the pilot.

## 05 — Disciplines and responsibilities

The responsibilities identify decisions and their reviewers. A contributor can cover several responsibilities when the project permits it.

| Discipline or responsibility | Decisions it contributes | Review or boundary |
| --- | --- | --- |
| Product and domain | Actor, business goal, authoritative terms, status changes, permission policy, acceptance and exclusions | The requirement owner confirms material business behavior. An unresolved permission or state change remains a decision item. |
| User research and service design | Real task, circumstances, prior and next touchpoints, observed needs, and operator evidence | Review whether the product resolves the observed task. Use representative participants to support usability claims. |
| Information architecture and interaction design | Information hierarchy, entry and exit, flow, surface, feedback, and recovery | Review with domain and engineering owners. State who can do what and how the user identifies the result. |
| Content and visual design | Labels, consequential language, grouping, hierarchy, layout and responsive variants | Review terminology with the domain owner and use the destination design system. |
| Accessibility | Applicable criteria, input and assistive-technology behavior, manual and automated evaluation | Consider the entire task. The project records criteria, tested conditions and claim scope. |
| Software engineering and system ownership | Component architecture, state ownership, data and authorization contracts, failure and repeat behavior | The service owns authoritative rules and persistence. The interface communicates permission and result. Review across layers when responsibility crosses them. |
| Quality assurance and operations | Requirement coverage, verification evidence, regression boundaries, monitoring or support when applicable | Verify the integrated behavior in the relevant environment. Record what fixtures, simulated data or a limited browser sample establish. |

The groupings synthesize the sources evaluated in the foundations report. Garrett informs the separation of product scope, structure and surface. ISO 9241 informs context and human-centred evaluation. WCAG, SQuaRE, and GOV.UK inform accessibility, product quality and observed use. [Evaluation of standards and professional sources](screen-design-knowledge-foundation.md#02--standards-and-normative-foundation)

## 06 — Capabilities and evidence

| Capability | Input that matters | Minimum reviewable evidence | Playbook step |
| --- | --- | --- | --- |
| Identify and scope the task | Domain source, actor, current workflow | One task and observable outcome with scope and unresolved consequential questions | 1 |
| Extract rules and trace sources | Requirements, policy, existing behavior, destination constraints | Trace source → approved, proposed, excluded or adapted behavior. Disclose which contracts or data are simulated. | 1–3 |
| Map information and actions | Decisions made by each actor and existing navigation | Flow and states covering entry, success, relevant exceptions, permission and recovery | 2 |
| Choose and structure a surface | Need for persistence, return, sharing, context or modal interaction | Surface decision and a wireflow or state table where it clarifies placement and transitions | 2 |
| Specify UI and accessible interaction | Design system, content, supported devices and input methods | Regions, components, language and behavior. Include supported sizes, focus, keyboard and error handling where relevant. | 3 |
| Design state and contracts | Source data, lifecycles, policy, service boundaries | State transitions with observable result and actor, authoritative or simulated owner, failure and retry semantics where applicable | 3–4 |
| Handoff and build | Scoped brief, existing components, contracts and fixtures | An independent implementer can locate the intended entry point, derive the behavior and build an executable task path | 3–4 |
| Verify and validate | Acceptance scenarios and claim scope | Recorded build, environment, data mode, checks and limits. User validation requires an observation record when claimed. | 5 |
| Maintain and reuse | Observed differences across workflows | An approved shared pattern or regression check with a named second consumer, or a local decision preserved as such | 5 |

Narrow changes can record only impacted capabilities in the existing work item. A consequence that crosses roles, changes business state, or requires recovery warrants a trace through the affected capabilities.

## 07 — Screen ontology

These are working definitions for handoff. The consuming project maps them to its own routes, components and contract names.

| Term | Working definition | Drawing the boundary |
| --- | --- | --- |
| Task | An actor's intended outcome in a given context | A task can span surfaces, channels and systems. |
| Flow | A set of task paths through actions and state changes | Include conditions and branches when users must find a decision, recover, stop or continue. |
| Screen or surface | A coherent interface location where a task or part of it happens | Specify its entry point and its reason for being a page, an embedded section, an overlay or another established surface. |
| View | A presentation within a surface for a particular mode or scope | A single route can show several views. The routing decision remains a separate implementation detail. |
| Layout | The spatial organization and ordering of regions across presentation conditions | Describe what moves, wraps or persists rather than using a single viewport as the whole design. |
| Region | A named, purpose-based grouping of information or actions within a surface | A visual grouping and a programmatic landmark serve different purposes. Use semantic regions according to the platform and the applicable guidance. |
| Component | An implemented UI building block that renders information or enables interaction | Domain-specific components can implement reusable patterns. Visual similarity alone gives no reason to share implementation. |
| State | A relevant condition of the domain, task, view or component that affects allowed actions or visible information | Identify which layer owns the condition. A failed request state and a persisted business outcome can differ. |
| Transition | An event and applicable conditions that lead from one state to another or leave the state unchanged | Identify input, permission, effect, feedback and recovery for consequential actions. |
| Pattern | A documented solution to a recurring problem, including when it fits and how to evaluate use | A pattern can prescribe behavior across several components. Promote after there is evidence of repeated need. |
| Fixture | Controlled data that makes a scenario repeatable | Use synthetic or approved data as appropriate. A simulation demonstrates only the behavior it exercises. |

NN/g wireflows inform the relationship between layout and paths. The W3C ARIA Authoring Practices Guide distinguishes semantic landmarks and gives interaction guidance for modal dialogs. Use it for the applicable implemented semantics. WCAG remains the normative accessibility source. [Wireflows](https://www.nngroup.com/articles/wireflows/) · [Landmark pattern](https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/) · [Modal dialog pattern](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/) · [WCAG 2.2](https://www.w3.org/TR/WCAG22/)

## 08 — Dependencies and application

1. Start from **actor and task → source rule → permitted action**. Permission and business-state changes depend on an authoritative project decision.
2. Map **flow step → surface and view → region and component**. Pick a surface based on the task's needs and the destination's conventions. Layout organizes the regions across presentation conditions.
3. Specify **initial state + event + condition → effect and visible feedback**. Connect each consequential transition to a source rule. Coordinate interface and authoritative state ownership when they differ.
4. Attach **acceptance scenario → implemented behavior → observed evidence**. Scope the claim to the environment, data mode, participants, and criteria verified.
5. Feed new evidence back to its first affected decision. For example, an operator unable to find an action can reopen information architecture. A failed persistence check can reopen the contract or implementation. Both update the scenario or evidence where appropriate.

### Applying the map to a brief

For a hypothetical approved correction action in an existing list, the task is to inspect an original entry and confirm a corrected result. Place the original and proposed result where the person approves the change. A contextual detail and a dedicated page are candidate surfaces. The need to resume by link or inspect neighboring records helps decide. An actionable brief records permitted actor, original and resulting states, transition conditions, confirmation, failure/recovery and an acceptance scenario. A simulated fixture can verify visible behavior. Actual authorization, persistence, and operator comprehension call for their respective evidence.

**Gate for missions 05–08.** Review whether an implementer and a project owner can use the same terms for one real task, map each consequential transition to a rule and an owner, and identify the verification evidence and remaining decisions. This map supplies the role, ability, concept and dependency references for that trial. The pilot must still demonstrate consistent use.
