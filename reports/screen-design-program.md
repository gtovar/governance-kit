# Screen Design and Engineering Program

**Status:** Experimental. This program tracks work toward acceptance of a reusable screen workflow.  
**Scope:** The 32 missions that build and evaluate the capability. The installed [playbook](../core/docs/SCREEN_DESIGN_PLAYBOOK.md) governs individual screen tasks.  
**Owner:** Governance Kit maintainers.

This report records the owner's program and the evidence produced by the experimental implementation. A consuming project's own phase and approvals continue to govern its work.

## Owner's 32-mission program

This is the work program supplied by the owner for the screen-construction capability. The experimental record below uses a different numbering for some activities. Use mission names and deliverables to reconcile the two, with evidence for each claimed match.

| Phase | Owner's missions | Phase deliverable |
| --- | --- | --- |
| 01 · Knowledge Foundation | 01 Scientific Foundation, 02 Standards & Normative Foundation, 03 Professional Knowledge, 04 Evidence Consolidation | Knowledge Foundation Report |
| 02 · Knowledge Architecture | 05 Discipline Mapping, 06 Capability Mapping, 07 Screen Ontology, 08 Knowledge Integration | Screen Design & Engineering Body of Knowledge v0.1 |
| 03 · Methodology Analysis | 09 Design Methodologies, 10 Engineering Methodologies, 11 Industry Frameworks, 12 Comparative & Gap Analysis | Methodology Benchmark & Gap Analysis |
| 04 · Methodology Engineering | 13 Methodology Architecture, 14 Activity & Dependency Design, 15 Deliverable Engineering, 16 Quality Gates | Screen Design & Engineering Methodology v0.1 |
| 05 · Operational Framework | 17 Templates & Artifacts, 18 Screen Pattern Library, 19 Agent Architecture, 20 Workflow Integration | Screen Design & Engineering Toolkit |
| 06 · Expert Review | 21 Blind Expert Review, 22 Contextual Expert Review, 23 Cross-Disciplinary Audit, 24 Methodology Refinement | Expert Review & Audit Report |
| 07 · Empirical Validation | 25 Pilot Design, 26 Reference Screen Design, 27 Reference Implementation, 28 Empirical Evaluation | Reference Implementation & Validation Report |
| 08 · Standardization & Delivery | 29 Methodology Consolidation, 30 Documentation & Playbook, 31 Distribution Package, 32 Final Acceptance & Release | Accepted version 1.0 |

The requested product includes a Body of Knowledge, Methodology, Playbook, Templates, Screen Architecture Library, UI Engineering Framework, Agent Kit, Workflow Integrations, Quality Framework, and evaluated Reference Implementation.

## Mission-to-evidence audit

**Date:** 2026-12-05.  
**Scope:** The original 32 missions and 10 deliverables, evaluated against the kit working tree, local release tags, and project-owned pilot evidence at the time of the audit. This repository retains the methodological findings and the limits of the original checks.

**Status definitions:** **Supported** means a concrete artifact covers the original activity at the stated scope. **Partial** means a meaningful part exists and a material requirement or evidence gap remains. **No dedicated evidence** means no matching artifact or activity record was found in the inspected scope. **Pending** means the program records an unfinished acceptance decision. These labels describe evidence and scope rather than program approval.

The phase table below the audit preserves the experimental numbering. The audit uses the owner's original titles and does not infer completion from matching numbers.

| Original mission | Status | Evidence and remaining boundary |
| --- | --- | --- |
| 01 · Scientific Foundation | Supported | The [scientific foundation](screen-design-knowledge-foundation.md#01--scientific-foundation) connects a bounded set of HCI and perception sources to screen decisions and records limits on transfer. |
| 02 · Standards & Normative Foundation | Supported | The [normative foundation](screen-design-knowledge-foundation.md#02--standards-and-normative-foundation) covers ISO, W3C accessibility and quality. Its ISO analysis uses public summaries and its scope is foundation research. |
| 03 · Professional Knowledge | Supported | The [professional references](screen-design-knowledge-foundation.md#03--professional-knowledge) connect selected authors and practices to design decisions. |
| 04 · Evidence Consolidation | Supported | The [consolidation](screen-design-knowledge-foundation.md#04--evidence-consolidation) evaluates applicability and records what depends on pilot evidence. |
| 05 · Discipline Mapping | Supported | The [discipline map](screen-design-body-of-knowledge.md#05--disciplines-and-responsibilities) assigns responsibilities and identifies boundaries between domain, research, design, engineering, accessibility and quality. |
| 06 · Capability Mapping | Supported | The [capability map](screen-design-body-of-knowledge.md#06--capabilities-and-evidence) links screen work to inputs, minimum evidence and playbook steps for the pilot scope. |
| 07 · Screen Ontology | Supported | The [ontology](screen-design-body-of-knowledge.md#07--screen-ontology) defines screen, view, layout, region, component, state and pattern, including distinctions relevant to handoff. |
| 08 · Knowledge Integration | Supported | The [dependency map](screen-design-body-of-knowledge.md#08--dependencies-and-application) connects actor, source rule, state, interaction and evidence and applies the map to a brief. |
| 09 · Design Methodologies | Supported | [Human-centred design](screen-design-methodology-analysis.md#09--human-centred-design-and-discovery) and [flow work](screen-design-methodology-analysis.md#10--flow-prototypes-and-screen-patterns) cover HCD, Double Diamond, Garrett, prototypes and task observation. |
| 10 · Engineering Methodologies | Partial | [Engineering and verification](screen-design-methodology-analysis.md#11--engineering-and-verification) covers React decomposition, Storybook, accessibility and test depth. [Spec Kit analysis](screen-design-methodology-analysis.md#12--github-spec-kit-handoff) covers specification-driven handoff. A method-level comparison of SDD, CDD, and frontend engineering across screen work remains open. |
| 11 · Industry Frameworks | Partial | The [comparison](screen-design-methodology-analysis.md) examines Spec Kit, GOV.UK patterns and component testing. The planned comparative coverage of design systems and enterprise practices remains incomplete. |
| 12 · Comparative & Gap Analysis | Supported | The [methodology comparison](screen-design-methodology-analysis.md) records adopt, adapt, and exclude decisions, applicability boundaries, and unresolved integration questions for the experiment. |
| 13 · Methodology Architecture | Supported | The [playbook](../core/docs/SCREEN_DESIGN_PLAYBOOK.md) records a five-step lifecycle with return paths when findings invalidate a decision. |
| 14 · Activity & Dependency Design | Supported | The [playbook](../core/docs/SCREEN_DESIGN_PLAYBOOK.md) gives ordered activities and advancement criteria. The [dependency map](screen-design-body-of-knowledge.md#08--dependencies-and-application) states the inputs that feed them. |
| 15 · Deliverable Engineering | Supported | The [screen brief](../core/templates/screen_brief_template.md) and [playbook](../core/docs/SCREEN_DESIGN_PLAYBOOK.md) define sources, design evidence, acceptance scenarios and the construction record. |
| 16 · Quality Gates | Supported | The [playbook](../core/docs/SCREEN_DESIGN_PLAYBOOK.md#review-a-screen-brief-or-implementation) defines readiness, completion and review criteria. Applying these design criteria depends on agent and reviewer judgment today. |
| 17 · Templates & Artifacts | Supported | The [brief template](../core/templates/screen_brief_template.md) was used in two contrasting pilot handoffs. The completed briefs are project-owned evidence. |
| 18 · Screen Pattern Library | Supported | The [pattern library](../core/docs/SCREEN_PATTERN_LIBRARY.md) compares a dedicated record page, a bounded dialog, an embedded section, and a work queue. It records layout, fit, states, sources and independent examples. The [transfer test](#transfer-test-on-exception-approvals) drove the addition of the fourth pattern. Representative use remains open. |
| 19 · Agent Architecture | No dedicated evidence | The discipline map and the [generic Codex reviewer](../adapters/codex/agents/reviewer.md) provide roles and a general review lens. No dedicated screen-specialist definitions, orchestration, or responsibility contracts were found. |
| 20 · Workflow Integration | Partial | [AGENTS routing](../core/AGENTS.md), the [installer](../bin/install.sh), and the [Spec Kit guidance](../core/docs/SCREEN_DESIGN_PLAYBOOK.md#projects-using-github-spec-kit) exist. The audit verified file delivery with Codex and Claude Code adapters. Runtime screen-specific workflows across those clients and a Spec Kit workflow execution were not verified. [Umbral MCP](../product-studio/umbral_mcp.py) exposes project continuity tools. |
| 21 · Blind Expert Review | No dedicated evidence | Two implementers worked independently with bounded briefs. A separate blinded expert assessment with its own protocol and findings remains open. |
| 22 · Contextual Expert Review | Partial | Pilot peer review used project code and source specifications. Independent human expert or domain-owner review remains open. |
| 23 · Cross-Disciplinary Audit | Partial | Pilot review covered product and UX, engineering, and accessibility. An audit of the complete original toolkit and cross-project operation remains open. |
| 24 · Methodology Refinement | Supported | Pilot findings led to timezone and zero/unavailable rules, narrow-width coverage, and explicit tests at the decision boundary. The playbook now also records alternatives and rendered construction evidence. |
| 25 · Pilot Design | Supported | Two contrasting tasks used scoped scenarios and success criteria from their owning specifications. One changed a record and one interpreted a dated result. |
| 26 · Reference Screen Design | Supported | The pilots compared entry, page versus dialog, and recovery. Their screen designs and comparisons remain with the owning projects or their private evidence records. |
| 27 · Reference Implementation | Supported | Two frontend simulations were exercised in isolated copies. A portable reference implementation for distribution remains open. |
| 28 · Empirical Evaluation | Partial | Browser checks recorded behavior and defects. The mobile pointer-entry path in the read-only pilot and representative user observation remained open at audit time. |
| 29 · Methodology Consolidation | Partial | The [playbook](../core/docs/SCREEN_DESIGN_PLAYBOOK.md) incorporates pilot findings and design and handoff corrections. Consolidation against the complete original toolkit and its pending user evidence remains open. |
| 30 · Documentation & Playbook | Supported | The [indexed playbook](../core/docs/index.md#process), template and rubric make the current experimental workflow operational. |
| 31 · Distribution Package | Partial | The [installer](../bin/install.sh) and [install tests](../tests/test_install_update.py) cover the playbook and brief template in the current tree. The original toolkit package includes additional work. The local `v0.6.4` tag contains neither screen file, so working-tree installation is the demonstrated delivery scope. |
| 32 · Final Acceptance & Release | Pending | The current program remains experimental. Local tags go through `v0.6.4`. No local screen-methodology 1.0 release or final owner acceptance is evidenced. |

**Totals for the original missions:** 21 supported at their stated scope, 8 partial, 2 without dedicated evidence, and 1 pending acceptance.

## Deliverable-to-evidence audit

| Requested deliverable | Status | Concrete evidence or gap |
| --- | --- | --- |
| Body of Knowledge | Supported | [Body of Knowledge v0.1](screen-design-body-of-knowledge.md) and its linked [foundations](screen-design-knowledge-foundation.md), scoped to pilot use. |
| Methodology | Supported | The [five-step method](../core/docs/SCREEN_DESIGN_PLAYBOOK.md) and [adoption decisions](screen-design-methodology-analysis.md) cover the experimental lifecycle, dependencies and review criteria. |
| Playbook | Supported | The [installable playbook](../core/docs/SCREEN_DESIGN_PLAYBOOK.md) includes the review rubric and requires a construction record. |
| Templates | Supported | The [screen brief template](../core/templates/screen_brief_template.md) was exercised in two handoffs. |
| Screen Architecture Library | Supported | The installable [library](../core/docs/SCREEN_PATTERN_LIBRARY.md) covers four patterns and includes independent teaching examples. |
| UI Engineering Framework | No dedicated evidence | The playbook gives guidance on components, states and engineering checks. A kit-owned framework for composition and behavior remains open. |
| Agent Kit | No dedicated evidence | General skills and reviewer adapters are available. A screen-specialist package with documented coordination and examples was not found. |
| Workflow Integrations | Partial | Constitution routing, adapters, installer and documented Spec Kit handoff exist. Screen-specific workflow execution across Codex, Claude Code and Spec Kit remains unverified. |
| Quality Framework | Partial | The [rubric](../core/docs/SCREEN_DESIGN_PLAYBOOK.md#review-a-screen-brief-or-implementation), [testing strategy](../core/docs/TESTING_STRATEGY.md), peer review and pilot checks exist. There is no demonstrated automated screen-evidence gate. An independent full-toolkit audit and representative use remain open. |
| Reference Implementation | Partial | The pilot simulations provide technical evidence within their own scope. A portable reference implementation and representative user evaluation remain open. |

**Totals for requested deliverables:** 5 supported at experimental scope, 3 partial, and 2 without dedicated evidence.

## Verification and next decision

The original audit installed the experimental workflow on all three profiles, verified file delivery and manifests, and exercised an update and a customized reinstall. These checks establish distribution behavior. The [transfer test](#transfer-test-on-exception-approvals) explains why the pattern catalog added work queues.

## Experimental work recorded to date

| Phase | Missions and current outputs | Gate and remaining evidence |
| --- | --- | --- |
| 01 · Knowledge Foundation | 01 scientific basis, 02 standards, 03 professional practice, 04 evidence consolidation. [Foundation report](screen-design-knowledge-foundation.md) | Operational choices are traceable to sources or explicit kit decisions. Keep the claim limits in the report. |
| 02 · Knowledge Architecture | 05 disciplines, 06 capabilities, 07 vocabulary, 08 dependencies. [Body of Knowledge](screen-design-body-of-knowledge.md) | The map explains responsibilities, dependencies and application to a cross-project screen. |
| 03 · Methodology Analysis | 09 human-centred design, 10 flows and prototypes, 11 engineering and quality, 12 Spec Kit. [Methodology comparison](screen-design-methodology-analysis.md) | The comparison identifies what to adopt, adapt, or leave optional, with source and applicability. |
| 04 · Methodology Engineering | 13 screen lifecycle, 14 inputs and deliverables, 15 completion criteria, 16 dry run. [Installed playbook](../core/docs/SCREEN_DESIGN_PLAYBOOK.md) | The dry run traced rules to states and identified decision gaps before implementation. |
| 05 · Operational Framework | 17 playbook, 18 template, 19 review rubric, 20 destination handoff. [Rubric](../core/docs/SCREEN_DESIGN_PLAYBOOK.md#review-a-screen-brief-or-implementation) · [Template](../core/templates/screen_brief_template.md) | Independent agents used the briefs in isolated workspaces. |
| 06 · Multidisciplinary Review | 21 product and UX, 22 engineering, 23 accessibility, 24 independent handoff. | Agent peer review and delivery trials were recorded. Human domain review and task observation remain open. |
| 07 · Empirical Validation | 25 reference implementation, 26 browser verification, 27 representative use, 28 contrasting case. | Both scenarios were exercised in isolated implementations. Representative use remains pending. |
| 08 · Standardization and Delivery | 29 consolidate evidence, 30 operational documentation, 31 package and distribution, 32 final acceptance and release. The installer distributes the experimental core documents. | The experimental package and handoff are usable now. Acceptance and publication of 1.0 require their own release decision, after the outstanding validation. |

## Acceptance evidence for a release candidate

- **Installation:** record profiles tested, whether updated projects retain customized files, and how agents discover the playbook.
- **Primary transfer:** record what the receiving agent could infer from destination plus brief, material questions, requested corrections, and the revision or snapshot tested. Record which UI paths, data modes, viewports, and interaction modes were exercised.
- **Usability:** have representative users attempt realistic tasks without giving away their solution. Record completion, assistance, interpretation, and unmet needs. Store only the evidence necessary to support the claim.
- **Transfer to a contrasting workflow:** apply the same brief and review rubric to a materially different task. Record which sections still work, local decisions, and changes to the playbook. Identify whether the comparison is a paper review, implementation, or participant observation.

An installation test, implementation check, and user observation establish different outcomes. Report each with the date, setup and scope.

## Transfer test on exception approvals

A design test on 2026-12-05 compared a queue followed by a dedicated detail with a queue that stays visible beside a review panel. The task started without a known record. A changed evidence version interrupted the attempted decision and required renewed review. The test used the same tasks and inputs in both layouts.

| Design question | Transferable finding |
| --- | --- |
| Where does the work start? | A rule for finding eligible work can justify a queue independently of whether the review is a page, panel, or dialog. Starting with a detail assumes the record is already known. |
| What comparison matters? | A dedicated review gives the record and evidence more space. A split view retains the queue on wide screens and can use sequential navigation at narrow widths. Compare the same content and interruptions before adding owner preferences. |
| What did technical verification establish? | Both simulated layouts exercised entry, review, stale-evidence recovery, a recorded outcome, and focus restoration on return. The fixture scope and single-author browser test establish interaction coverage. Representative effectiveness and production authorization remain open. |

The [work queue pattern](../core/docs/SCREEN_PATTERN_LIBRARY.md#work-queue) incorporates these findings. Testing whether users benefit from keeping the queue in view during repeated reviews remains the design uncertainty.

## Distribution boundary decision

- **Finding:** A clean installation copied product-specific pilot images alongside the reusable catalog. The original research is evidence for the kit's method and is preserved privately.
- **Plan P0:** Separate the original briefs, review, prototype, and captures from the kit. Retain generalized findings, public methodology sources, and the complete mission map. Verify the source tree and fresh installs.
- **Plan P1:** Retain visual comparison in the catalog through a kit-owned wireflow and fictional examples. This preserves instructional value without distribution of project screenshots. Keep independent usability validation and a portable reference implementation open.
- **Acceptance:** The library and playbook remain installable. Fresh installations contain independent examples and neither the original pilot files nor private project references. Existing installations and any previously distributed copies require separate inventory.

**Verification, 2026-12-05.** Fresh installs of foundation, implementation, and production with both adapters delivered the playbook, library, and template byte-for-byte. The installed trees had no pilot images, reports directory, or matching project references. Document health passed in each install. The repository suite passed 84 tests and 3 subtests. The displaced originals were verified byte-for-byte in the private archive before removal from the working tree.

## Decision review for screen composition and component selection

- **Verified context and limits.** The kit ships four screen-level examples, a
  brief, and an evidence viewer. A consuming project can already own a design
  system, an inventory of native elements, or both. The kit has no cross-project
  component implementation. A static image can illustrate wording and state
  but cannot establish focus, authorization, or recovery behavior.
- **Inference and variables.** The recurring gap is choosing a component and
  knowing why it fits. The decision depends on task priority, existing
  components, applicable states, and whether the expected outcome is visible
  in an image or requires an interaction. A useful hypothesis is that the
  handoff can retain this choice in the existing brief.
- **Options and risks.** A shared implementation library would add coupling
  before a cross-project consumer has been demonstrated. A larger structural
  catalog would provide examples while leaving control behavior unresolved.
  Starting with destination components and a small reference guide lets
  projects compose known patterns or compare a new one. The cost of leaving
  selection implicit is inconsistent mockups. The cost of overpromising is
  treating a drawing or an external example as proof of product behavior.
- **Plan P0.** Update the installed playbook, pattern library, and brief.
  Use the approval and design-record cases to check that a reader can find the
  source, select a component, specify the image state and behavior, and retain
  domain questions without adding a new implementation dependency.
- **Evaluation of P0.** The cases exercise different needs: an unresolved
  consequential action and an optional explanation in a read-only record.
  They can establish documentation coverage. A separate supervised
  handoff with a new project would be needed before promoting the guidance to
  a shared framework.

**Documentation walkthrough.** The [component selection guide](../core/docs/SCREEN_PATTERN_LIBRARY.md#select-components-for-the-task)
was applied to two existing prototypes using the [playbook](../core/docs/SCREEN_DESIGN_PLAYBOOK.md)
and [brief template](../core/templates/screen_brief_template.md).

| Case | Source and criterion | Decision and observable result | Limit |
| --- | --- | --- | --- |
| Approval review with changed evidence | Garrett, *The Elements of User Experience*, chapters 5–6, connects the task to information structure. USWDS Alert guidance gives an interruption a next step. Jira documents a split preview that can expand for more detail. [Publisher contents](https://www.pearson.com/en-us/subject-catalog/p/Garrett-Elements-of-User-Experience-The-User-Centered-Design-for-the-Web-and-Beyond-2nd-Edition/P200000000272?view=educator) · [USWDS Alert](https://designsystem.digital.gov/components/alert/) · [Jira preview](https://support.atlassian.com/jira-software-cloud/docs/preview-work-items-in-jira-search-and-the-list-view/) | The dedicated and split sketches retain the same record identifier, current evidence version, visible update warning, and unresolved approval state. The review proposal favors the dedicated layout for reading evidence. | The evidence and policy states are synthetic. The visual example supports comparison, while permission and recovery require project sources and integrated checks. |
| Open a construction record in the viewer | GOV.UK Details places secondary content behind a disclosure. The WAI-ARIA link pattern defines a navigable reference to a resource. [GOV.UK Details](https://design-system.service.gov.uk/components/details/) · [WAI-ARIA Link Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/link/) | Both prototypes put the record link and the pending decision in view. References and technical events can be revealed separately. A second request with no construction record explains the missing artifact. | This walkthrough checks the documented choices against the prototype markup. Layout selection, integrated behavior, and observation with another project remain open. |

### Follow-up decision on catalog coverage

- **Verified gap.** Mission 18 already asks for comparison and component
  selection. The kit gave four worked surface examples and seven component
  examples. It lacked a separate layout index and an explicit way to gather
  candidates by task before choosing.
- **Inference and context.** The relevance of an option depends on entry,
  frequency of switching, information density, required interaction states, and
  available components. A longer unstructured list can still hide a relevant
  alternative. A catalog imported wholesale from one design system can bias
  choices toward its services or implementation.
- **Capabilities and limits.** The project inventory gives implementable
  components. GOV.UK and USWDS give public-service examples, Carbon covers
  dense operational data, and W3C describes widget behavior. A local index can
  connect these sources while retaining project ownership. Coverage in a
  reference document does not establish that an agent actually considered it.
- **Plan P1.** Expand the existing library for operational web applications.
  Index surface patterns, layouts, and component roles by task. Have mission
  18 record the relevant entries considered, the comparison result, and any
  combination or new proposal. Keep provider-specific variants in their
  upstream catalogs and detailed implementations in the destination.
- **Evaluation of P1.** Check the index against two tasks with different
  needs: approval with revised evidence, and a guided intake flow with saved
  progress and validation. The result can show whether the index offers
  distinct candidates. Whether agents use it consistently still requires an
  independent handoff in a consuming project.

**Coverage walkthrough.** The index provided a queue, dedicated detail, split
layout, and comparison view for approval with revised evidence. A visible
warning and a disclosure support different parts of that task. For a guided
intake with saved progress, a form page, guided sequence, and task hub give
distinct entry and completion alternatives. A radio group, file input, and
linked error summary cover the selected input and recovery needs. This check
evaluated the catalog entries and their suitability for those two scenarios.
It did not measure application by an independent agent.
