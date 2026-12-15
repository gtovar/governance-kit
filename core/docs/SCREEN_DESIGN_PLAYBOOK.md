# Screen Design and Engineering Playbook

**Status:** Experimental v0.1  
**Scope:** New web screens and material changes to user-facing flows in projects using Governance Kit.  
**Owner:** Governance Kit. The consuming project owns its product decisions, screen brief, and verification evidence.

This document is the source of truth for the reusable screen workflow. Other documents link to it. The project constitution and current phase determine which steps can be executed. A design review can return work to discovery, specification, or implementation when the evidence warrants it.

## Start a screen task

Ask the agent to prepare, continue, build, or review a named screen or user task using this playbook. Provide the project or repository that owns the requirements and the intended destination if they differ.

Start with the [32 original screen missions](SCREEN_MISSIONS.json). Open or reuse the
request's [local record](#inspect-a-request-across-agents). Before selecting a
layout or building, review all 32 missions for this request. Record the intended
work, existing evidence, pending dependencies, or a reason for exclusion. A
mission can adapt an existing artifact when it answers the same question.
Keep the original mission number. Work on the applicable missions in dependency
order within the authorized phase and update their entries as evidence changes.

Use the five activities below to carry out the missions. Use the pattern library
for mission 18, the [interaction index](SCREEN_INTERACTION_PATTERNS.md) for
mission 14, the brief or owning specification for mission 17, and the
[visual treatment catalog](SCREEN_VISUAL_TREATMENTS.md) and comparable sketches
for mission 26. Kit distribution and release
missions apply when the request covers those outcomes. Independent review and
evaluation keep their actual status until the required evidence exists.

Use the [screen brief template](templates/screen_brief_template.md), or add the
relevant sections to the owning specification. Keep one authoritative
description of each rule. For narrow changes, record the mission dispositions
in the existing work item or trace. Reuse the existing specification for work
already covered by its evidence. A typography or spacing change may need only
a focused visual and interaction check.

When the owner supplies a screen-construction brief or program, treat it as an explicit input alongside this playbook. Before implementation, identify its applicable activities and required evidence in the work record. Cite the artifacts or sources available to execute them. For any required activity that cannot be executed, tell the owner which instruction is affected, what evidence or capability is missing, and what consequence that has for the result. Keep the affected work pending if continuing would require a change to the agreed scope. Record actual use and its evidence at handoff. Explain any incomplete activities and any scope-based exclusions.

## 1. Establish the task and its sources

- Read the current phase and scope, applicable requirements and decisions, the existing route or prototype, and the destination design system. Review representative data and the applicable contracts when they exist.
- Describe who is acting, what brings them to the screen, which decision or action it serves, and what observable result makes the task complete.
- Map the domain records and their relationships where they affect the task. Identify which record the person starts from, which record they inspect, which record changes or is created, and which evidence drives the decision. Use those relationships to propose information groups and determine the order in which the person needs them.
- For consequential behavior, record a source identifier and location, whether the rule is confirmed, and whether it carries over to the destination. Mark proposed choices and open decisions explicitly.
- When a material flow or placement decision is open, inspect how comparable products handle the same user problem. Cite the exact screen, state, or official example and attach a shareable capture when available. Record what was observed, what transfers to this project, and which differences affect the comparison. Identify missing references or user evidence.
- Ask for information only after checking the available sources. For each material question, state the missing fact, its effect on the workflow, and a recommendation when the evidence supports one. Draft unaffected parts while an answer is pending. Keep a material uncertainty about a permission, state change, or business rule out of implementation until resolved or excluded from the approved scope.

**Ready to map the flow when** the actor, task, outcome, scope, and missing material decisions can be identified from the brief.

## 2. Map the flow and screen structure

- Trace the happy path and the relevant exception paths from entry to exit. For each step, identify the actor, information needed to decide, available action, and resulting visible state.
- Propose surfaces and flows that fit the task evidence. When placement or grouping is materially open, show the viable alternatives, including a new surface when it serves an evidenced need. Compare them against the same representative scenarios, content, viewport sizes, and domain rules. Explain how each supports entry, information hierarchy, decisions, recovery, and return to work.
- Derive task criteria before using the [screen pattern library](SCREEN_PATTERN_LIBRARY.md). For mission 18, scan the applicable options for entry, task, recovery, and outcome in its surface, layout, and component indexes. Record the viable candidates, deciding criteria, and why options fit or fail. Consider a combination or new structure when the indexed options leave a documented gap. For a narrow change, cite the existing choice and the affected part of the task.
- Before sketching, name the layout candidates, visual treatments, components, and planned interactions to compare. Link the resulting choices to missions 18, 26, and 14 respectively. In the handoff, put the proposed or approved layout and its reason before the comparison. Use labeled callouts and a text key to locate the components, placement, treatment, and interactions in the images.
- For each decision-critical region, identify the information or action it must support, then select the components and states to show. Start with the destination's design system or existing screens. If no documented component fits, consult the [component selection guide](SCREEN_PATTERN_LIBRARY.md#select-components-for-the-task) and identify the adaptation or new component as a proposal. Confirm consequential rules with the project owner or an authoritative project source.
- Start with static image sketches when a decision concerns visual placement, grouping, or hierarchy. Use the same representative content, states, viewport sizes, and component definitions across layout options. Vary a component when it is the decision under comparison. Specify labels, contents, and visible states before sketching, then inspect the result against those choices. Attach the images with readable labels and the decisions they support.
- Use a wireflow to show how actions change the content or layout. Use an interactive prototype when the decision depends on trying behavior such as navigation, focus, recovery, or responsive reflow. Verify implemented screens in their intended environment.
- Map applicable states such as loading, empty, disabled, insufficient access, validation error, success, and recoverable failure. For material transitions, describe which state is preserved, how the user can recover, and how repeats behave when they matter.
- Present the options that satisfy the task and explain their merits and evidence limits before applying preferences about reuse, time, cost, or effort. Keep options visible if they require new work or components. Apply those preferences only when the owner elects to use them, after seeing the task-fit comparison. Record the selected option, the deciding criteria, and what the owner trades away. An evidence-backed recommendation can accompany the options while the decision is open.

**Ready to specify when** a reviewer can walk through the task and its meaningful exceptions, identify where a decision or action belongs, and trace any material surface choice to the evidence and the owner's decision.

## 3. Specify the interface and prepare the handoff

- Map each region and interaction to the target project's components, tokens, layout, and copy conventions. For a new or adapted component, record the role, source or local precedent, applicable variants, interaction, and acceptance check. A native element can serve as the project implementation when it meets those requirements.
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
- Deliver a screen construction record for each new screen or material flow change. Keep it in the brief, verification record, or existing work item and link it in the handoff. For material choices, show the source, criterion, alternatives or tradeoff, decision, artifact, and verification status. Give books and professional methods a locator such as author and chapter or section. Distinguish domain rules, design precedents, and verification evidence. Explain the adaptation and its limits. Attach useful rendered captures, including before and after evidence when an earlier screen exists. Mark unperformed checks and open decisions explicitly. For a narrow change, a short entry with the relevant evidence is sufficient.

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
- Information architecture and wireflows inform screen structure, hierarchy, and dynamic interactions. [Jesse James Garrett, The Elements of User Experience, chapters 5–6](https://www.pearson.com/en-us/subject-catalog/p/Garrett-Elements-of-User-Experience-The-User-Centered-Design-for-the-Web-and-Beyond-2nd-Edition/P200000000272?view=educator) · [Page Laubheimer, Wireflows](https://www.nngroup.com/articles/wireflows/)
- Reusable parts and page composition inform component selection and implementation. The destination owns its technology and component choices. [Brad Frost, Atomic Design, chapter 2](https://atomicdesign.bradfrost.com/chapter-2/) · [GOV.UK component guidance and examples](https://design-system.service.gov.uk/components/) · [Thinking in React](https://react.dev/learn/thinking-in-react) · [Storybook component-driven example](https://storybook.js.org/tutorials/intro-to-storybook/react/en/simple-component)
- Accessibility criteria and task observation inform verification and usability validation. Conformance and usability claims depend on the actual evaluation scope and results. [WCAG 2.2](https://www.w3.org/TR/WCAG22/) · [GOV.UK moderated usability testing](https://www.gov.uk/service-manual/user-research/using-moderated-usability-testing)

## Inspect a request across agents

Recognize a request to design, build, or review a screen from the person's ordinary
message. As part of handling that request, reuse its host-supplied trace ID or start
a local record with `python3 scripts/screen_trace.py start "Title" --request "Plain-language task"`.
Keep the request in the person's language and omit private details. Start a separate
record for a different task. Continue with the same ID when revising the original task.
This workflow belongs to the agent handling the conversation. Update the controls as
work proceeds. Before handoff run
`python3 scripts/screen_trace.py summary ID "What was requested, what happened, and what remains open"`
in the reader's language, generate the view, and share its absolute path with
`#request-ID` to open that request directly. Runtime instrumentation adds independently
observed events when available.

Run `python3 scripts/screen_trace.py missions ID` at the start to inspect the
32 missions for that request. Record each disposition with
`python3 scripts/screen_trace.py mission ID 18 pending "Compare the applicable patterns"`.
Use `pending` for planned work, `in-progress` for work underway, `completed` for
applied work, `partial` for limited evidence, `not-applicable` with a reason,
and `blocked` for a mission whose unmet prerequisite stops progress.
Applied and partial entries require evidence. For a batch, pass
`missions ID --record-from PATH` with a JSON list of objects containing
`mission`, `state`, `note`, and `evidence`. Use mission numbers such as `"18"`.
Use the same record for subsequent findings. Reserve human review status for explicit review.

The experimental adapter path for testing hook capture uses the `screen-trace ` prefix
in an installed Git project with enabled, trusted hooks. Customized hook files require
an explicit merge. When a hook supplies an ID without a task description, use
`start "Title" --id ID --request "Plain-language task"` to describe it without creating another record.
Umbral's host capture currently uses the same prefix in work mode
with a configured project folder. The agent-led workflow applies to ordinary prompts
with or without those adapters.

Record changes as they occur with
`python3 scripts/screen_trace.py mark ID CONTROL STATE "Finding or reason" --evidence "relative/path#section"`.
Use pending, in-progress, blocked, completed or not-applicable. Reserve --reviewed for an explicit human review.
Use a short reference that another person can locate. Do not put private content in titles or notes.

| Control | Question and expected evidence |
| --- | --- |
| task | Who needs what outcome? Reuse current research or investigate the unknown context before specifying the screen. |
| rules | Which source authorizes the behavior? Record consequential unresolved decisions as blocked. |
| flow | How does the actor enter, decide, recover and exit? Link the scenario or wireflow. |
| alternatives | Is placement materially open? Compare viable surfaces on the same task or explain the existing decision. |
| brief | Can a receiver find the behavior and owning sources? Link the destination brief. |
| acceptance | What observable outcomes distinguish success, denial and recovery? Link the scenarios. |
| implementation | Which revision or artifact implements the agreed behavior? |
| checks | Which scenarios actually passed in which environment? Link the verification record. |
| user-observation | What happened when a representative person tried it? If outside scope, record the reason and limit the usability claim. |

Run `python3 scripts/screen_trace.py view` and open the printed local HTML file.
Regenerate it after new events. Umbral reads the same project history on page load.
The viewer opens on one saved request. Its activity list follows the recorded
entries for that request. The playbook checklist shows current coverage, including
controls with no recorded work.
Use the pattern library and the visual treatment and interaction references
to assess relevant options. When a layout decision is material, attach labeled comparisons and source
captures with `python3 scripts/screen_trace.py artifact ID "Label" "local/path#section"`.
Compare the same fixture and interruption at the relevant widths. Record why the
proposed layout fits the task and the circumstances that would favor another.
Identify which captures document external examples and which show the project's
own work. The local viewer links to artifacts inside the project.
When a screen decision changes, reconcile the links and artifacts for that
request before handoff. Keep the current design, specification, and
verification limits consistent. Give superseded artifacts a clear historical
label and move them to previous versions with
`python3 scripts/screen_trace.py artifact ID "Label" "local/path#section" --archive`.
Keep their evidence references available to the work and mission history.
Each request retains its own history when a decision reopens. A completed entry records a claim
and a reference. Runtime events only establish the observed action. Events without a stable
session and turn pair are left unattributed after prompt submission. Raw prompts, tool arguments
and output are omitted by hooks. The local ledger is editable by the project's user.

For a CLI run with direct runtime capture, use
`python3 scripts/screen_trace.py run-codex "Short title" "Screen task"` from an installed Git project.
The local reader records turn and command lifecycle events with exit codes. It prints the agent's
messages to the terminal. Generate the viewer with the view command after the run.

Before declaring a brief ready, run `python3 scripts/screen_trace.py check ID --before-build --record`.
New requests report unassessed or blocked missions alongside unresolved design
controls. Planned post-build work can remain visible without blocking the
pre-build check. A consequential prerequisite must be recorded as blocked.
The recorded result is a system observation. Identify any unresolved prerequisite
and explain its effect in the viewer. Continue draft work that the missing information
does not affect.
At delivery run `python3 scripts/screen_trace.py check ID`. A nonzero exit lists unresolved
controls. The check validates recorded coverage. Review the cited evidence for adequacy.
