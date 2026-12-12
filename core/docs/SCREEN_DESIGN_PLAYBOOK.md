# Screen Design and Engineering Playbook

**Status:** Experimental v0.1  
**Scope:** New web screens and material changes to user-facing flows in projects using Governance Kit.  
**Owner:** Governance Kit. The consuming project owns its product decisions, screen brief, and verification evidence.

This document is the source of truth for the reusable screen workflow. Other documents link to it. The project constitution and current phase determine which steps can be executed. A design review can return work to discovery, specification, or implementation when the evidence warrants it.

## Start a screen task

Ask the agent to prepare, continue, build, or review a named screen or user task using this playbook. Provide the project or repository that owns the requirements and the intended destination if they differ.

Start with [the screen brief template](templates/screen_brief_template.md), or add the missing screen-specific sections to the project's existing specification. Keep one authoritative description of each rule. Link to the original when permitted. For a narrow change, record the affected task, constraints, changed states, and applicable checks in the existing work item. A change limited to typography or spacing can use the existing screen specification and a focused visual and interaction check.

When the owner supplies a screen-construction brief or program, treat it as an explicit input alongside this playbook. Before implementation, identify its applicable activities and required evidence in the work record. Cite the artifacts or sources available to execute them. For any required activity that cannot be executed, tell the owner which instruction is affected, what evidence or capability is missing, and what consequence that has for the result. Keep the affected work pending if continuing would require a change to the agreed scope. Record actual use and its evidence at handoff. Explain any incomplete activities and any scope-based exclusions.

## 1. Establish the task and its sources

- Read the current phase and scope, applicable requirements and decisions, the existing route or prototype, and the destination design system. Review representative data and the applicable contracts when they exist.
- Describe who is acting, what brings them to the screen, which decision or action it serves, and what observable result makes the task complete.
- Map the domain records and their relationships where they affect the task. Identify which record the person starts from, which record they inspect, which record changes or is created, and which evidence drives the decision. Use those relationships to propose information groups and determine the order in which the person needs them.
- For consequential behavior, record a source identifier and location, whether the rule is confirmed, and whether it carries over to the destination. Mark proposed choices and open decisions explicitly.
- When a material flow or placement decision is open, inspect how comparable products handle the same user problem. Record the pattern observed, the difference in operating context or domain rules, and what the example supports for this project. Mark missing references or user evidence as such.
- Ask for information only after checking the available sources. For each material question, state the missing fact, its effect on the workflow, and a recommendation when the evidence supports one. Draft unaffected parts while an answer is pending. Keep a material uncertainty about a permission, state change, or business rule out of implementation until resolved or excluded from the approved scope.

**Ready to map the flow when** the actor, task, outcome, scope, and missing material decisions can be identified from the brief.

## 2. Map the flow and screen structure

- Trace the happy path and the relevant exception paths from entry to exit. For each step, identify the actor, information needed to decide, available action, and resulting visible state.
- Propose surfaces and flows that fit the task evidence. When placement or grouping is materially open, show the viable alternatives, including a new surface when it serves an evidenced need. Compare them against the same representative scenarios, content, viewport sizes, and domain rules. Explain how each supports entry, information hierarchy, decisions, recovery, and return to work.
- Derive the task criteria before consulting the [screen pattern library](SCREEN_PATTERN_LIBRARY.md). Evaluate the entry surface and the task surface separately when people first need to identify a record. Carry forward relevant fit criteria and evidence limits. Add project-specific alternatives or combinations where the task warrants them.
- Sketch only enough to resolve placement, hierarchy, and navigation. Use a wireflow when actions change the content or layout within a view. Use an interactive prototype when the main uncertainty depends on trying an interaction.
- Map applicable states such as loading, empty, disabled, insufficient access, validation error, success, and recoverable failure. For material transitions, describe which state is preserved, how the user can recover, and how repeats behave when they matter.
- Present the options that satisfy the task and explain their merits and evidence limits before applying preferences about reuse, time, cost, or effort. Keep options visible if they require new work or components. Apply those preferences only when the owner elects to use them, after seeing the task-fit comparison. Record the selected option, the deciding criteria, and what the owner trades away. An evidence-backed recommendation can accompany the options while the decision is open.

**Ready to specify when** a reviewer can walk through the task and its meaningful exceptions, identify where a decision or action belongs, and trace any material surface choice to the evidence and the owner's decision.

## 3. Specify the interface and prepare the handoff

- Map each region and interaction to the target project's components, tokens, layout, and copy conventions. Justify any gap that calls for a new component or pattern.
- Specify observable behavior. Include conditional content, behavior at supported viewport sizes, keyboard order and focus transitions, error feedback, and motion preferences where applicable. Identify the accessibility criteria relevant to the task.
- Identify the applicable data source, permissions, and calls or state changes. Keep design artifacts, fixtures, simulations, and live system behavior identifiable. For a cross-project handoff, label which requirements carry over, which are adapted, and which are outside the target scope. Include only information and assets the destination can retain. Use synthetic fixtures for a shareable demo.
- For date-sensitive tasks, distinguish the effective or selected date from the time the operation is recorded or evaluated. Cite the source's timezone and boundary rules when they change the result. For calculated results, distinguish a known zero from an unavailable answer.
- Write acceptance scenarios with an initial state, an action, and an observable outcome. Link consequential scenarios to the originating requirement and list any evidence the build must produce.

**Ready for implementation when** an agent using the destination repository and brief can locate the existing patterns, explain what to build, resolve each in-scope consequential state from the evidence, and identify the intended checks. Record excluded branches explicitly. Keep implementation within the authorized project phase.

For an independent handoff, give the receiving agent the destination and the brief, including any source references it is authorized to access. Ask the agent to state material questions before implementation and report the entry point, changed behavior, and observed checks. Record which questions needed missing context. If the implementer needs the original conversation to resolve a consequential rule, repair the brief or its links.

## 4. Build in the destination

- Build the selected design with the destination's design tokens and contracts. Use existing components where they support the selected interaction and implement the approved extensions where the design calls for them. Preserve the behavior of unaffected routes and surrounding flows.
- Connect the agreed behavior to the required data and services. Keep simulation and production paths clearly identified. Cover the agreed permissions, failure and recovery cases, and repeat behavior at the layer that owns them.
- When implementation reveals a product or design gap, link it to the affected scenario and revisit the corresponding decision before introducing a new rule.
- Apply the [testing strategy](TESTING_STRATEGY.md) to choose checks that can detect the failure at issue. Exercise real wiring when a relevant contract or user-visible sequence crosses layers.

**Ready to verify when** the target route or surface works in its intended environment, with the agreed fixtures or services and applicable checks available.

## 5. Verify, review, and hand off the result

- Run the agreed scenarios through the relevant entry point. Record the revision or build, environment and data mode, observed outcomes, and evidence locations. For visual and interaction acceptance, inspect the rendered screen at the agreed sizes and test relevant keyboard and focus paths.
- Assess accessibility against the selected criteria. Use manual checks for behavior such as focus and recovery that needs interaction. Report the criteria and coverage observed.
- When claiming usability validation, observe a representative user attempting the agreed task and record what they could complete, where they needed help, and any remaining questions.
- Record implementation status, technical verification, and user validation as separate outcomes. State the limits of the evidence, including checks run with fixtures or only in a subset of browsers, themes, or viewports. Link the result from the project's existing work record.
- Deliver a screen construction record for each new screen or material flow change. Keep it in the brief, verification record, or existing work item and link it in the handoff. Trace the applied playbook steps and key decisions to their sources. Include the domain and vocabulary, comparable workflows used, alternatives considered, and how the selected grouping, visual hierarchy, controls, and interaction follow from the evidence. Identify project conventions, adaptations and assumptions, and attach rendered before/after evidence where an earlier screen exists and useful captures of the new work. Mark unperformed checks and open decisions explicitly. For a narrow change, a short entry with the relevant evidence is sufficient.

Keep source rules with the domain owner and the screen's code, construction record, and rendered evidence with the project delivering it. For kit examples, use independently authored content or cite public references with their scope. Generalize pilot findings before incorporating them into shared methodology.

**Complete for the agreed scope when** the screen construction record and acceptance results are available, material failures are addressed or explicitly accepted by the project owner, and outstanding validation is visible.

## Review a screen brief or implementation

Record `pass`, `fail`, `pending`, or `not applicable` for each relevant check. Attach the source, observation, or reason. Use `pending` for a check that has yet to run. Resolve or explicitly exclude material failures before moving forward. A reviewer can apply this rubric without the original conversation.

| Review | Check | Evidence |
| --- | --- | --- |
| Handoff | The task, actor, entry and expected outcome are explicit. Consequential rules have source coordinates and any adaptations are named. | The receiving agent can restate the task and link each consequential decision to the brief. |
| Design | The information groups and decision order follow the task and domain relationships. The surface supports the main and exception paths, recovery, and return to work. Compare materially different viable designs on task fit. | A walkthrough and, where the choice is materially open, comparable sketches or prototypes using the same scenarios. Cite the evidence for the hierarchy, placement, and behavior. |
| Design selection | The owner saw viable options before any preferences about reuse, time, cost, or effort were applied. Any such preferences used in the decision were selected by the owner. | The options shown, their task-fit evidence, the owner's decision, and any deciding tradeoffs. For a settled or narrow change, cite the existing decision or explain why the comparison is inapplicable. |
| Implementation | The supported outcomes, blocked cases and repeat behavior match the specification at the relevant layer. | Observable check results for the affected path. Evidence from fixtures carries the simulation scope. |
| Accessibility | The applicable interactions can be completed at the agreed sizes and with the specified keyboard and focus behavior. | Browser, viewport and observed results, plus the scope of any automated checks. |
| Usability | A representative participant attempts the intended task and explains or demonstrates the outcome. | Task, participant context, completion, assistance, difficulties and unresolved questions. |
| Construction record | A reviewer can trace the delivered design and its limits from the task, the owner's instructions, and applicable playbook steps to evidence in the built screen. Required activities left incomplete have a stated reason and effect. | Linked instructions and sources, key decisions and adaptations, rendered evidence, and verification status in the project work record. |

## Projects using GitHub Spec Kit

Read existing specifications, clarifications, contracts, and plans as inputs. Identify the owner by explicit path, especially when the active Spec Kit feature differs from the screen's source feature. Put screen-specific behavior or references in the owning specification. Use the destination's plan and tasks for implementation. Carry the brief's acceptance scenarios into verification and use Spec Kit's consistency checks where the project already uses them. Retain browser and user-observation evidence in the project's verification record. [Spec Kit documentation](https://github.github.com/spec-kit/reference/agentic-sdd.html)

## Basis for the workflow

- Human-centred design and iterative evaluation inform task discovery and review. The ordering and exit conditions in this playbook are Governance Kit decisions. [ISO 9241-210 overview](https://www.iso.org/standard/77520.html) · [Design Council Double Diamond](https://www.designcouncil.org.uk/resources/framework-for-innovation/)
- Information architecture and wireflows inform screen structure, hierarchy, and dynamic interactions. [The Elements of User Experience](https://www.pearson.com/en-us/subject-catalog/p/Garrett-Elements-of-User-Experience-The-User-Centered-Design-for-the-Web-and-Beyond-2nd-Edition/P200000000272?view=educator) · [NN/g wireflows](https://www.nngroup.com/articles/wireflows/)
- Component decomposition and explicit states inform implementation. The destination owns its technology and component choices. [Thinking in React](https://react.dev/learn/thinking-in-react) · [Storybook component-driven example](https://storybook.js.org/tutorials/intro-to-storybook/react/en/simple-component)
- Accessibility criteria and task observation inform verification and usability validation. Conformance and usability claims depend on the actual evaluation scope and results. [WCAG 2.2](https://www.w3.org/TR/WCAG22/) · [GOV.UK moderated usability testing](https://www.gov.uk/service-manual/user-research/using-moderated-usability-testing)
