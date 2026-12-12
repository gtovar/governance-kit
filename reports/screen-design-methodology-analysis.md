# Screen Design and Engineering — Methodology Analysis

- **Status:** Comparative analysis for missions 09–12, 2026-12-04.
- **Scope:** Selecting practices for enterprise web-screen tasks and the first source-to-destination handoff.
- **Owner:** Governance Kit maintainers.

This report records adoption decisions and trade-offs for the experimental [screen design playbook](../core/docs/SCREEN_DESIGN_PLAYBOOK.md). The [Knowledge Foundation](screen-design-knowledge-foundation.md) owns the broader source assessment. The playbook owns instructions. Adoption below means the practice is recommended for this experiment. Its effectiveness and repeatability require pilot evidence.

## 09 — Human-centred design and discovery

| Approach | What it resolves | Disposition for the playbook | Boundary |
| --- | --- | --- | --- |
| ISO 9241-210:2019 | Human-centred design throughout an interactive system's life cycle. | **Adopt the principle in steps 1 and 5.** Establish who is acting, their task and context, then evaluate the result in that context. | The public ISO abstract supports the framing. Clause-level compliance and organizational process assessment are different scopes. [ISO 9241-210](https://www.iso.org/standard/77520.html) |
| Design Council Double Diamond | Alternate between exploring and narrowing the problem and the solution. Early testing can expose a wrong assumption and return work to discovery. | **Adapt in steps 1–3 and 5.** Use the smallest exploration needed to resolve a material unknown. Reopen the assumption when observation contradicts it. | The five playbook steps and their evidence checks are kit decisions. A bounded change can reuse evidence from the owning project. [Design Council](https://www.designcouncil.org.uk/resources/framework-for-innovation/) |
| GOV.UK moderated usability testing | Observe actual or likely users attempting tasks with a prototype or a service. | **Adopt in step 5 for usability claims.** Use a realistic task with success evidence and record where the participant needs help. Run it earlier when a consequential interaction remains uncertain. | Agent walkthroughs and browser automation inform inspection and technical verification. User observations support a claim about use by the participants in the tested context. [GOV.UK Service Manual](https://www.gov.uk/service-manual/user-research/using-moderated-usability-testing) |

## 10 — Flow, prototypes, and screen patterns

| Approach | What it resolves | Disposition for the playbook | Boundary |
| --- | --- | --- | --- |
| Garrett's planes | Relate product objectives and needs to scope, structure, interface layout, and visual surface. | **Adapt in steps 1–3.** Review the task, information order, and available decisions before polishing the screen. | Use the planes as review perspectives. The material decision and its evidence determine which artifact is needed. [Publisher outline](https://www.pearson.com/en-us/subject-catalog/p/Garrett-Elements-of-User-Experience-The-User-Centered-Design-for-the-Web-and-Beyond-2nd-Edition/P200000000272?view=educator) |
| NN/g wireflows and GOV.UK prototype guidance | Attach screen layout to changes during a task. Choose fidelity according to what the team needs to try. | **Adapt in step 2.** Use a wireflow if a layout or state change is hard to infer from a table. Use an interactive prototype if a meaningful choice requires trying the interaction. | A state table and the existing view can be enough for narrow work. Prototype behavior remains prototype evidence. [NN/g wireflows](https://www.nngroup.com/articles/wireflows/) · [GOV.UK prototypes](https://www.gov.uk/service-manual/design/making-prototypes) |
| GOV.UK Check answers and WAI-ARIA APG dialog guidance | Review consequential details before submission and define keyboard and focus behavior for an actual modal. | **Adapt in step 3.** Prefer the target project's existing pattern. When a consequential action merits review, expose the action and its proposed result with the underlying details. If the chosen pattern is modal, include keyboard entry, operation, exit, and focus handling in the checks. | Choose the pattern based on the information, navigation, and recovery the task requires. [Check answers](https://design-system.service.gov.uk/patterns/check-answers/) · [WAI-ARIA APG modal dialog](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/) |

## 11 — Engineering and verification

| Approach | What it resolves | Disposition for the playbook | Boundary |
| --- | --- | --- | --- |
| Thinking in React and Storybook testing | Decompose a UI, describe its significant states, and exercise components against controlled inputs. | **Adopt the practice in steps 3–4.** Reuse components and name state transitions explicitly. Exercise local behavior with the destination's tools. | **Exclude required tool adoption.** The kit retains framework and runner independence. Component checks cover the exercised variant. Route and service behavior require checks at those entry points. [React](https://react.dev/learn/thinking-in-react) · [Storybook](https://storybook.js.org/docs/writing-tests/index) |
| WCAG 2.2 and WCAG-EM | WCAG specifies scoped success criteria. WCAG-EM gives an evaluation method for an explicitly scoped conformance assessment. | **Adopt relevant criteria in steps 3 and 5.** Map each included criterion to the task and record the check and result. Exercise keyboard and focus manually when interaction is needed. | **Exclude a general conformance claim from the pilot.** A measured set of scenarios and criteria supports a statement scoped to those observations. [WCAG 2.2](https://www.w3.org/TR/WCAG22/) · [WAI evaluation methodology](https://www.w3.org/WAI/test-evaluate/conformance/wcag-em/) |
| Existing kit testing strategy | Match test layer and environment to the failure the team needs to catch. | **Adopt in steps 4 and 5.** Assert consequence and recovery through the real route or contract when wiring matters. Use an isolated component or fixture where that is the object of the check. | Fixture results cover simulated behavior. Production persistence, permissions, concurrent retries, and auditing need evidence in their owning systems. [Testing strategy](../core/docs/TESTING_STRATEGY.md) |

## 12 — GitHub Spec Kit handoff

The experiment inspected a configured consumer using Specify CLI 1.0.12 and workflow 1.0.1. The bundled workflow steps aligned with the tagged upstream file. Analyze, checklist, and converge were available as skills alongside that workflow. The provider guide treats quality checks and post-implementation convergence as separate activities. This was configuration and documentation inspection. [Spec Kit release 1.0.12](https://github.com/github/spec-kit/releases/tag/v1.0.12) · [Tagged workflow](https://raw.githubusercontent.com/github/spec-kit/v1.0.12/workflows/speckit/workflow.yml) · [Agentic SDD guide](https://github.github.com/spec-kit/reference/agentic-sdd.html)

| Handoff question | Reusable practice |
| --- | --- |
| Which specification owns the change? | Identify the feature directory and source rule explicitly. The active feature can point to a different task. Read the owning artifacts without changing selection metadata. |
| Who acts, what qualifies, and what changes? | Trace the actor, prerequisites, effect, and history to the owning specification, model, and contract. Capture the visible result and blocked branches in the brief. |
| What evidence is available? | Carry existing acceptance scenarios into the brief. Separate fixture outcomes from service authorization, persistence, concurrency, and auditing. |
| Where are decisions tracked? | Keep domain rules with their owner. Keep the implementation plan, screen decisions, and verification in the destination. Link approved requirements to its existing plan and tasks where supported. |

**Disposition.** Adopt linked artifacts and explicit review for projects with or without Spec Kit. Defer automatic workflow registration until repeated handoffs show a recurring error or need. This comparison established file and documentation coverage. Workflow execution across clients remains open.

## Inputs for missions 13–15

| Mission | Proposed method decision | Observable result |
| --- | --- | --- |
| 13 — Cycle per screen | Keep the five-step playbook, with return paths for invalid assumptions and a short path for changes with evidence already owned by the project. | A reviewer can name the next step from the available evidence and the phase permitted by the project. |
| 14 — Inputs and deliverables | Preserve one domain owner, one destination brief or equivalent owning artifact, and linked verification evidence. Require a source locator, task outcome, significant states, and acceptance checks. | An independent implementer can recover the material expectations from the destination and the authorized source references without chat history. |
| 15 — Criteria for advancement | Review the task and exception paths before specification, material ambiguity and checkability before implementation, and observed outcomes before technical acceptance. Track usability validation independently. | Every material scenario has a source and a planned check. The final record distinguishes implemented, technically verified, and validated with users. |

**Open decision.** Record whether the clarification and acceptance checks can be applied consistently by a second project with a contrasting workflow. That evidence governs changes to the reusable template and the value of any Spec Kit automation.
