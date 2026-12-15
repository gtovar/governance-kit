# Screen brief — <screen or task name>

**Owning project:** <requirements owner and source revision, when available>  
**Destination:** <project, intended entry point, and data mode>  
**Status:** <draft, ready for implementation, or implemented>  
**Owner:** <person or role accountable for scope and decisions>

Use `docs/SCREEN_DESIGN_PLAYBOOK.md` to fill this template.
Use the sections in the existing specification if it already owns the screen.

## Task and scope

- Actor and situation: <role, trigger, and need>
- Task and outcome: <action or decision and observable completion>
- In scope: <surface and behaviors>
- Out of scope: <excluded branches or integrations and where they belong>

## Sources and adaptation

| Source and locator | Consequential rule or constraint | Evidence status | Destination treatment |
| --- | --- | --- | --- |
| <spec, requirement, decision, code, or observation> | <rule> | <confirmed, proposed, or open> | <carry over, adapt with reason, or exclude> |

- Domain relationships and decision evidence: <records and their roles in the task, dependencies, and the order in which the actor needs them>
- Comparable workflows, when relevant: <specific screen or state, source and capture, what was observed, what transfers, and what differs>

## Flow, regions, and states

| Entry or prior state | Information and permitted action | Surface or region | Result and recovery |
| --- | --- | --- | --- |
| <entry or trigger> | <what the actor sees and can do> | <existing route, region, or proposed surface> | <visible result, preserved state, and next action> |

## Design alternatives and decision

- Task-fit comparison, when material: <applicable pattern, composition, or new structure compared on the same scenarios, states, content, and viewport sizes>
- Catalog review for mission 18: <applicable surface, layout, and component options for entry, task, recovery, and outcome, with fit or reasons for exclusion. Cite the catalog entries or local precedents>
- Named layout proposal or choice, mission 18: <name, where it applies, when it changes, and why it fits>
- Visual treatment, mission 26: <selected treatment and alternatives, destination tokens or visible cues, and planned contrast, focus, and state checks>
- Interactions, mission 14: <trigger, conditions, visible result, focus, recovery, and verification for material actions>
- Owner decision: <selected option or pending, reasons, and any reuse, time, cost, or effort criteria the owner chose after reviewing the options>

## Design and engineering requirements

- Existing patterns and references: <components, tokens, examples, and proposed extensions>
- Decision-critical components: <region and need → component name, source, and its role in this screen → visible content and states, interaction, and check. Identify adaptations and proposals. Use this mapping for sketches and implementation>
- Layout and interaction: <hierarchy, supported sizes, keyboard, focus, feedback, and motion where relevant>
- Data and permissions: <contracts, state changes, authorization responsibilities, and handling of retries if applicable>
- Fixtures and evidence: <synthetic scenario identifiers or approved data mode, plus where results will be recorded>

## Acceptance and verification

| ID and source | Given | When | Then | Check and evidence |
| --- | --- | --- | --- | --- |
| <scenario and requirement> | <initial state, actor, and fixture> | <action> | <visible or persisted result> | <planned check or recorded observation> |

- Verification: <revision, environment, result, and evidence limits>
- User validation: <observed participants and tasks, outcome, or pending>

## Screen construction record

- Mission record: <link to the request's assessment and outcomes for the 32 original missions>
- Owner's construction instructions and coverage: <applicable activities, evidence used, and any missing requirement with its reason and effect>
- Playbook steps and evidence: <source locations, domain and vocabulary, relevant references and alternatives, decisions they informed, conventions used, and adaptations or assumptions>
- Material decision rationale: <domain source, book and chapter, method, or observed screen → criterion → alternatives and tradeoff → decision → artifact and verification status. Link to the relevant entries above>
- Annotated design evidence: <layout, visual treatment, selected components, and interactions located on the sketches. Identify static versus exercised behavior>
- Rendered comparisons and checks: <links to captures, previous view when applicable, observed outcomes, limits, and open choices>

## Open decisions

| Question | Effect if unresolved | Owner and disposition |
| --- | --- | --- |
| <missing fact or decision> | <affected flow or scenario> | <resolve before implementation, exclude from scope, or handle as an explicit demo assumption> |
