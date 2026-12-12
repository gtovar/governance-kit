# Screen Design and Engineering — Knowledge Foundation

**Status:** Reviewed for methodology development, 2026-12-04. Owner acceptance remains open.  
**Scope:** Decision-relevant evidence for enterprise web screens and the experimental Governance Kit playbook.  
**Owner:** Governance Kit maintainers.

This report is the source of truth for the evidence assessment behind the experimental screen workflow. The [playbook](../core/docs/SCREEN_DESIGN_PLAYBOOK.md) owns operational instructions. The report examines missions 01–04 using a bounded set of sources. It assesses professional grounding and identifies pilot questions.

## 01 — Scientific foundation

| Source and authority | Finding and limits | Implication to test |
| --- | --- | --- |
| Treisman and Gelade, 1980, original experimental research on visual attention. [Publisher record and abstract](https://www.sciencedirect.com/science/article/pii/0010028580900055) | The studies examined how search and identification vary with stimulus features in controlled tasks. The findings give a rationale for testing visual differentiation. They give no measured result for the project interface. | Make an original record, later correction, and current state distinguishable through grouping and explicit labels. Give an operator a task to find and explain the current state. |
| Cowan, 2001, scholarly review of short-term storage research. [Indexed author abstract](https://pubmed.ncbi.nlm.nih.gov/11515286/) | Capacity estimates depend on experimental conditions and how chunks are defined. The review informs design decisions about recall demands. | Keep the original entry, amount, and proposed result visible during a consequential action. Evaluate whether the operator can complete the task without recalling values from another screen. A fixed field count remains outside the recommendation. |
| Card, Moran, and Newell, 1980, original human-computer interaction study. [ACM paper](https://dl.acm.org/doi/10.1145/358886.358895) | The Keystroke-Level Model estimates execution time for a given task by experienced users. Execution time covers one dimension of task performance. | When comparing two known repeated workflows, record task time and operations alongside errors, recovery, and decision accuracy. Use observation for unfamiliar tasks and evaluate consequential confirmations for their purpose. |

The interface implications above are design hypotheses derived from the research. A pilot can establish whether they help in the selected context.

## 02 — Standards and normative foundation

| Source and authority | Use in the playbook | Evidence and limits |
| --- | --- | --- |
| ISO 9241-210:2019, human-centred design principles and activities. ISO reports confirmation in 2025. [ISO catalogue and public abstract](https://www.iso.org/standard/77520.html) | Record the user, task and context. Evaluate the design during development and use findings to revisit decisions. | Record the research question, observations, resulting decision and remaining limits. The public abstract supports the general framing. Clause-level assessment requires the applicable full standard. |
| ISO 9241-220:2019, organizational human-centred design processes, and ISO 9241-221:2023, process assessment model. [Part 220](https://www.iso.org/standard/63462.html) · [Part 221](https://www.iso.org/standard/81384.html) | Use outcomes and work products to review whether a consuming team can execute the process and show its evidence. | Review process assessment in a later phase if the team wishes to make that claim. This assessment is based on the public descriptions. |
| WCAG 2.2, W3C Recommendation, published version dated December 2024. [W3C specification](https://www.w3.org/TR/WCAG22/) | Use applicable success criteria, such as 1.4.1 Use of Color, 2.1.1 Keyboard, 2.4.3 Focus Order, 2.4.7 Focus Visible and 3.3.1 Error Identification. For changes to financial or user-controlled data, check the applicability of 3.3.4 Error Prevention. | Map checks to actual views and actions. Observe keyboard access, focus and error feedback in the browser. If claiming conformance, account for full pages and complete processes under §§5.2.2–5.2.3. A sample of interactions establishes only the results of those checks. [Conformance requirements](https://www.w3.org/TR/WCAG22/#conformance-reqs) |
| ISO/IEC 25010:2023 and ISO/IEC 25019:2023, SQuaRE product quality and quality-in-use models. [Product quality](https://www.iso.org/standard/78176.html) · [Quality in use](https://www.iso.org/standard/78177.html) | Describe software behavior and outcomes for people in a specified context as distinct evaluation targets. | Record acceptance-test results and user-task observations separately. The public abstracts support that distinction. |

## 03 — Professional knowledge

| Source and type | Practice supported | Application boundary |
| --- | --- | --- |
| Design Council's Double Diamond, professional design framework. [Official framework](https://www.designcouncil.org.uk/resources/framework-for-innovation/) | Explore problems and solutions, then narrow decisions using evidence. Reopen decisions when new findings matter. | Use a bounded exploration for material uncertainty. The phase order and approval points are Governance Kit decisions. |
| Jesse James Garrett, practitioner model. [Publisher contents](https://www.pearson.com/en-us/subject-catalog/p/Garrett-Elements-of-User-Experience-The-User-Centered-Design-for-the-Web-and-Beyond-2nd-Edition/P200000000272?view=educator) | Link product objectives and scope to information architecture, interaction, layout and visual design. | Use the planes as review perspectives. The project still owns implementation, acceptance, and iteration. |
| Nielsen Norman Group, professional method. [Wireflows](https://www.nngroup.com/articles/wireflows/) | Combine layout and interaction flow when user actions alter content or state within a view. | Use a wireflow when it answers an unresolved design question. For a narrow change, the state table and existing UI can suffice. |
| React and Storybook, technology-specific practice guides. [Thinking in React](https://react.dev/learn/thinking-in-react) · [Storybook component example](https://storybook.js.org/tutorials/intro-to-storybook/react/en/simple-component) | Decompose interfaces, name states, and exercise component variants with controlled data. | The target project owns the framework and component conventions. Exercise full wiring and interaction when the risk crosses component boundaries. |
| GOV.UK Service Manual, practitioner guidance. [Moderated usability testing](https://www.gov.uk/service-manual/user-research/using-moderated-usability-testing) | Observe actual or likely users attempting realistic tasks and record difficulties. | Choose the participants and task according to the claim. A browser pass with fixtures provides technical evidence for the observed paths. |
| GitHub Spec Kit, implementation workflow and tooling. [Agentic SDD](https://github.github.com/spec-kit/reference/agentic-sdd.html) | Reuse specifications, plans, tasks, and consistency checks when a consuming project already uses them. | Keep screen behavior traceable to the owning specification. Gather accessibility and usability evidence through the appropriate checks. |

## 04 — Evidence consolidation

Use these dispositions when transferring evidence to the [playbook](../core/docs/SCREEN_DESIGN_PLAYBOOK.md). This review uses original research records, official publications, and practitioner guidance. The ISO assessment is limited to the public abstracts and catalogue information. The research entries are scoped to the reported phenomena, without a systematic review or a quantitative generalization to enterprise screens.

| Playbook decision | Disposition | Evidence needed in a consuming project |
| --- | --- | --- |
| Define one actor, task, context, and observable result | Adopt the principles and use the brief as a kit-specific representation | Source locator and a task the project owner recognizes |
| Map information, actions, states, and exceptions before implementation | Adapt the layout and workflow methods to the task | A reviewer can trace the main path and explain what happens when an action is blocked or fails |
| Keep decisive information visible where a consequential action occurs | Test the design hypothesis | A participant can locate and explain the relevant state and anticipated result before confirming |
| Select applicable accessibility criteria and checks early | Apply the relevant standard criteria to the declared scope | Browser evidence for covered actions, including manual keyboard and focus checks where relevant |
| Reuse existing interface patterns, contracts, and specs | Adopt project conventions and integrate with the installed workflow | A source-linked brief an independent implementer can apply using only the destination repository |
| Distinguish implemented, technically verified, and validated with users | Adopt separate evaluation targets and evidence records | Verification reports identify build, environment and data mode. Usability findings identify tasks, participants and limits. |

### Decisions reserved for pilot evidence

- The five playbook steps, the structure of the brief, and the exit conditions are Governance Kit decisions. Verify whether the brief gives an independent agent enough information without duplicating the product specification.
- For a record correction, evaluate whether a person can identify the original entry, the correction, and the effective result. Validate domain behavior against the source specification. Validate demo behavior and operator comprehension with their respective checks.
- Compare with a contrasting screen before promoting a reusable pattern or adding new automation. The pending gate concerns the adequacy of the source-to-practice mapping and the scope of these pilot questions.

### Gate review for missions 01–04

| Playbook step | Grounds established for evaluation | Evidence still needed |
| --- | --- | --- |
| 1. Establish the task | ISO 9241-210 and Double Diamond inform context and discovery. A source-linked brief is a kit decision. | Confirm the actor, problem, and permitted actions against project sources and the intended audience. |
| 2. Map the flow | Garrett and NN/g inform information architecture, layout and workflow representation. Choosing a surface is a local design decision. | Review the critical paths and exceptions against source examples and the proposed surface. |
| 3. Specify and hand off | Garrett informs the link from scope to structure. WCAG supplies applicable acceptance criteria. The traceable handoff structure is a kit decision. | Check that an independent implementer can derive the expected behavior without asking for rules already in scope. |
| 4. Build | React and Storybook support decomposition and state examples where relevant. The kit directs engineers to the destination conventions and its [testing strategy](../core/docs/TESTING_STRATEGY.md). | Verify the integrated behavior in the destination. Component examples establish covered local states. |
| 5. Verify and validate | WCAG supplies accessibility criteria, SQuaRE distinguishes product quality and quality in use, and GOV.UK describes task observation. | Exercise credited technical scenarios and sample representative users before making usability claims. |

The review found a traceable basis for all five steps and documented the scope of standards and research claims. This is a bounded documentation review. Comparative workflow evidence, full standards assessment, and user results remain future work. Owner acceptance of this foundation remains open. [Knowledge architecture](screen-design-body-of-knowledge.md) uses these findings as inputs.
