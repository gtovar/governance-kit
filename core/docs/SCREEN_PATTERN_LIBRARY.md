# Screen Pattern Library

- **Status** Experimental v0.1.
- **Scope** Surface, layout, and component choices for operational web applications. Four surface examples include a fuller walkthrough.
- **Use with** The [screen playbook](SCREEN_DESIGN_PLAYBOOK.md#2-map-the-flow-and-screen-structure) and the project's brief.

## Compare surfaces

Start with the actor's task, starting record, decisions, and expected result. Compare viable surfaces with the same content, states, and viewport sizes. Record what stays in view, how the user returns, and how errors or interruptions are handled. Present task fit to the owner before applying preferences about reuse, time, cost, or effort.

Derive the criteria for the full task before consulting the catalog. In mission
18, inspect the rows for how the person enters, what they need to read or do,
and how they recover or finish. Scan the layout and component indexes for
each of those stages. Record the viable candidates and why they fit or fail.
For a settled or narrow change, cite the existing choice and the part of the
task it covers. If no candidate meets the need, compare an explicit
combination or a new structure and identify the gap it closes.

| Task | Surface pattern | Use and example | Reconsider when |
| --- | --- | --- | --- |
| Find assigned work | [Work queue](#work-queue) | List eligible records with the state and context needed to choose the next one. Example: open the next inspection due. | The person usually arrives with a record ID, or there is no eligibility rule yet. |
| Find a record across categories | Search results | Show query, filters, readable rows, and a route back from the result. Example: locate equipment by ID or location. [USWDS Search](https://designsystem.digital.gov/components/search/) | The set is small and browsable or the work is defined by assignment. |
| Browse available records | Directory or gallery | Scan a collection by labels, attributes, or images. Example: find a tool by its photograph and type. [USWDS Collection](https://designsystem.digital.gov/components/collection/) | Comparing aligned values is central or critical metadata cannot fit in each entry. |
| Monitor and investigate | Dashboard with drill-down | Present scoped measures with links back to underlying records. Example: inspect the list behind the overdue count. [Designing Interfaces, chapter 9](https://www.oreilly.com/library/view/designing-interfaces-3rd/9781492051954/ch09.html) | The first task is to carry out a defined action or the measure has no reliable definition. |
| Review one known record | [Dedicated record page](#dedicated-record-page) | Group the identifier, decision-critical facts, evidence, and history. Example: open an inspection from a notification. | People repeatedly switch between records while keeping list context. |
| Review several records in sequence | List and detail workspace | Keep selection and list position while the detail changes. Example: inspect consecutive requests. [Jira preview panel](https://support.atlassian.com/jira-software-cloud/docs/preview-work-items-in-jira-search-and-the-list-view/) | Evidence needs the full width or narrow layouts hide essential facts. |
| Compare like-for-like information | Comparison view | Align comparable fields across records or versions. Example: compare two justifications and highlight changed passages. [Designing Interfaces, chapter 9](https://www.oreilly.com/library/view/designing-interfaces-3rd/9781492051954/ch09.html) | Repeated fields are sparse or the main task is to inspect a single version. |
| Read contextual information | [Embedded section](#embedded-section) | Attach related facts to the host record. Example: show inspection history on the equipment page. | The related record needs a separate address, navigation, or substantial reading space. |
| Complete a short action in context | [Bounded modal dialog](#bounded-modal-dialog) | Isolate a brief choice and return to its origin. Example: confirm a constrained cancellation. | The person needs to compare evidence, move among records, or resume later. |
| Enter or edit related values | Form page | Group related fields and provide validation and recovery. Example: change equipment location and owner. [GOV.UK Question pages](https://design-system.service.gov.uk/patterns/question-pages/) | Branching questions or long work require separate steps. |
| Complete dependent steps | Guided multi-step form | Reveal the relevant next question based on prior answers. Example: choose equipment type, provide the required evidence, and review the submission. [GOV.UK Question pages](https://design-system.service.gov.uk/patterns/question-pages/) · [USWDS Step indicator](https://designsystem.digital.gov/components/step-indicator/) | People can complete parts in any order or must frequently return to arbitrary sections. |
| Complete independent tasks over time | Task hub and checklist | Group work that can be completed across sessions in a permitted order. Example: collect three independent documents before submitting. [GOV.UK Complete multiple tasks](https://design-system.service.gov.uk/patterns/complete-multiple-tasks/) | The steps are sequential prerequisites or the work fits one short form. |
| Review before committing | Check and confirm | Present proposed values and a way to correct them before submitting. Example: check the access period and recipient before sending a request. [GOV.UK Check answers](https://design-system.service.gov.uk/patterns/check-answers/) | The person is reviewing someone else's changing evidence, or the action lacks a defined outcome. |
| Check an outcome or next step | Receipt or confirmation | Identify the completed operation, record ID, and what happens next. Example: show a submitted request ID and expected follow-up. [GOV.UK Confirmation pages](https://design-system.service.gov.uk/patterns/confirmation-pages/) | Submission failed or the outcome is still uncertain. Explain that state and show a recovery path. |
| Recover at the destination | Resolution or service status page | Identify a missing record, denied access, expired session, or unavailable service and the next permitted action. [ONS Error and status pages](https://service-manual.ons.gov.uk/design-system/patterns/error-status-pages) | Recovery can happen inside the present view while retaining the person's work. |

The patterns can compose. A work queue can open a dedicated record page, which can include an embedded history section. When the task calls for a different structure, such as a guided sequence of questions, include it in the comparison and explain what the familiar surfaces leave uncovered. The parent surface and each region have separate responsibilities.

## Layouts to compare

Choose placement after identifying the task and its regions. For each viable
layout, sketch the same content and meaningful exception at the supported
widths. Compare reading order, what remains visible, and how the person returns.
The [layout discussion by Jenifer Tidwell, Charles Brewer, and Aynne Valencia](https://www.oreilly.com/library/view/designing-interfaces-3rd/9781492051954/ch04.html)
and the [Material layout illustrations](https://developer.android.com/design/ui/mobile/guides/layout-and-content/common-layouts)
are references for composition. Adapt Android examples to the web environment.

| Layout | Use and why | Applied example | Check at a narrow width |
| --- | --- | --- | --- |
| Single reading column | Preserve a deliberate reading or entry sequence with minimal lateral scanning. | Read request identity, current evidence, then decision context. | Headings and controls follow the same order after reflow. |
| Main content with supporting pane | Keep record-specific secondary material near the primary work. | Keep version notes beside the justification they refer to. | Keep required evidence inline and provide labeled access to optional material. |
| Persistent list and detail | Reduce return navigation when people repeatedly switch among known items. | Inspect consecutive assigned requests while keeping the queue visible. | Switch between list and detail and preserve selected row and return position. |
| Separate index and detail page | Give a record more reading space and a shareable direct entry. | Open a full inspection after finding it in a directory. | Keep the record name and a recognizable route back to results. |
| Uniform grid of cards | Give comparable entries similar visual weight when identity matters more than aligned fields. | Browse equipment by type and picture. | Preserve each card's internal hierarchy and the order across cards. |
| Bento grid | Give related modules different visual weights through tile size and placement. Choose it when the page supports scanning rather than a required reading sequence. | Put the highest-priority queue summary in a large tile next to overdue counts and recent events. [Bento examples](https://save.design/elements/bento-grid) | Preserve task priority and meaningful source order when the tiles stack. |
| Masonry grid | Accommodate naturally different item heights when fixed alignment contributes little. | Browse irregular photo previews for an inspection archive. | Verify visual and keyboard order. Choose a predictable grid if order or field alignment is essential. |
| Full-width table with controls | Align comparable fields and retain space for filters and batch actions. | Sort equipment by due date before exporting selected rows. | Keep essential fields and selection accessible, with an equivalent detail where needed. |
| Aligned side-by-side comparison | Reduce the mental work of matching the same fields across versions. | Show old and current justification using identical field labels. | Stack corresponding values and provide a textual change summary. |
| Section navigation with content | Keep dense peer sections separately reachable while retaining the record context. | Switch among overview, evidence, and activity history. | Identify the active section and preserve a meaningful reading order. |
| Step content with progress | Concentrate attention on the next dependent task while communicating position. | Draft a request, attach evidence, then review before sending. | Keep progress and the current action visible and preserve valid answers. |
| Focused overlay or sheet | Make a brief or supporting task available without replacing its host view. | Open contextual notes in a side sheet or confirm a short action in a modal. [Carbon create-flow examples](https://v10.carbondesignsystem.com/community/patterns/create-flows/) | Choose inline content or a dedicated view when the overlay would hide required context. |

Record the named layout, where it applies, and the decision that changes it.
For example, use a single reading column for the routine approval detail, open
an aligned comparison after changed evidence, and keep list-detail available
when frequent switching justifies retaining the queue.

## Dedicated record page

**Purpose and layout.** Give a record a stable place to read, act, and return. Identify the record and its scope in a heading and context line. Put the state and decision-critical values first. Group evidence and related records around the decision they support. Keep actions with the record they affect and make the result traceable in its history.

**Interaction and states.** Verify direct entry, invalid or inaccessible references, return to the preceding task, visible blocked actions, input recovery, and success readback. On narrow screens, preserve the reading order when parallel regions become a vertical sequence. Establish explicitly what survives navigation or reload.

**Illustrative example.** An equipment record can be opened from search, an inspection reminder, or a location inventory. Its heading identifies the asset and its location. The inspection result and the operator's next action sit beside the checklist on a wide screen. A narrow screen puts the current status before the checklist and action. The history identifies which inspection changed the status.

**Reference.** GOV.UK's Check answers pattern gives the review task an explicit hierarchy and a place to check details before submitting. [GOV.UK Check answers](https://design-system.service.gov.uk/patterns/check-answers/)

## Bounded modal dialog

**Purpose and layout.** Temporarily focus attention on a task initiated from a clear origin. Put the purpose and essential context in the title and opening content. Make the decision, relevant state, close and recovery actions reachable without losing track of what was opened.

**Interaction and states.** Keep keyboard focus within the open dialog, set initial focus according to the task, and test Escape and return focus. If the original control disappears, choose a logical return target. Test pointer entry as well as keyboard entry, scrolling at narrow sizes, cancellation, blocked states, and the visibility of the next action.

**Illustrative example.** From a known equipment record, open a dialog to see whether a shared tool is available on a selected date. Distinguish a count of zero from an unavailable lookup. A retry preserves the date. Closing restores focus to the equipment record. A self-contained lookup fits the dialog. Comparing several inspections and their evidence calls for considering a record page.

**Reference.** The WAI-ARIA Authoring Practices Guide describes modal semantics, keyboard containment, initial focus, and focus restoration. Apply these practices to the implemented dialog and verify its actual states. [WAI-ARIA modal dialog pattern](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/)

## Embedded section

**Purpose and layout.** Keep a related task within the host record. Give the section a descriptive heading. Preserve the identity of each item and distinguish status from actions. Place related regions alongside one another when useful for comparison, with a deliberate reading order when they stack.

**Interaction and states.** Verify that the person can find the section, identify a row, open the correct item, and locate it again after a change. Test how absent or empty related records behave. Use a labelled region when the section warrants navigation as a landmark.

**Illustrative example.** A location inventory shows equipment assigned to the room. Each row has an asset identifier, an inspection status, and an action to open the asset. The room provides context, and the asset retains its own history. Test the resulting row status and focus after returning to the room.

**Reference.** The WAI-ARIA guidance explains when to give a significant region a distinct accessible label. [WAI-ARIA region landmark](https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/examples/region.html)

## Work queue

**Purpose and layout.** Help the person find the next eligible item, recognize its context, and see where to continue. Define what a row represents and what makes it visible. Include the fields needed to distinguish and prioritize rows. Decide how the review surface opens and how the person returns to the originating row after a decision.

**Interaction and states.** Check role scope, empty or unavailable results, identity and status on each row, blocked or changed items, preservation of list context, and focus after return. Keep consequential decisions attached to the affected item and show their result in the queue or its history.

**Illustrative example.** An inspector starts with an assigned queue and finds the next item by asset, location, and due date. Review shows the equipment identity and the checklist together. If the checklist changes after review begins, the design must explain which version is current and what the inspector can do next.

Compare the same queue, record, and interruption in two wireflows:

```text
Open a separate record
[ Assigned items ]  →  [ Asset | Checklist | Decision ]  →  [ Assigned items ]
                            room for a longer review           restore row focus

Keep a split view on wide screens
[ Assigned items | Asset and checklist | Decision ]  →  [ Next assigned item ]
        queue stays in view          available review width is smaller
```

Compare the layouts at a narrow width as well. Record whether retaining the queue improves repeated review and whether the evidence remains legible beside it.

**Reference.** Dynamics 365 documents a centralized list of assigned tasks and approvals, with workflow details and history. [Dynamics 365 workflow overview](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/fin-ops/organization-administration/overview-workflow-system)

## Select components for the task

A surface pattern organizes a task. A layout places its regions. A component
presents information or supports an interaction within those regions. A queue
and a dedicated record page can both use the same status label.
Brad Frost describes this relationship between parts and page composition in
[Atomic Design, chapter 2](https://atomicdesign.bradfrost.com/chapter-2/).

1. Identify the information or action the person needs at that point and the states that can change it.
2. Check the destination's design system, inventory, and existing screens for a fit. Cite the component, example, or native element that the project can use.
3. Where the destination lacks a suitable component, use the references below as precedents for a local choice. Record a proposed adaptation or new component and give the reason it is needed.

### Examples and usage

These examples describe roles and states. Use the destination's visual
conventions and confirm product rules with its domain sources.
Use the entries below as a reference for selection. For further variants, see
the [GOV.UK components](https://design-system.service.gov.uk/components/),
[USWDS components](https://designsystem.digital.gov/components/),
[Carbon components](https://www.carbondesignsystem.com/building-blocks/core/components/overview/components),
[shadcn/ui components](https://ui.shadcn.com/docs/components),
and [WAI-ARIA widget patterns](https://www.w3.org/WAI/ARIA/apg/patterns/).

| Need | Component and use | Example and check | Reference |
| --- | --- | --- | --- |
| Recognize a record's key facts | Summary list for named values. Group related facts under headings. Use a table when the user must compare the same fields across records. | Show asset ID, location, and requested access in the request detail. Check the reading order and the longest representative values. | [GOV.UK Summary list](https://design-system.service.gov.uk/components/summary-list/) |
| Tell the current state | Status label with descriptive text. Keep it distinguishable from controls and make the text carry the status. | Show “Awaiting review” by the ID. Check that a reader can identify the status without relying on color. | [GOV.UK Tag](https://design-system.service.gov.uk/components/tag/) · [WCAG 2.2 Use of Color](https://www.w3.org/TR/WCAG22/#use-of-color) |
| Explain an interruption | Visible warning near the evidence or action it affects. Say what changed, the impact, and what the person can do next. | Show “The justification changed. Review version 2 before deciding.” Test that the person can find the current version and recover the task. | [USWDS Alert](https://designsystem.digital.gov/components/alert/) |
| Reveal secondary information | Disclosure with a label that names what it reveals. Keep decision-critical facts and constraints visible outside it. | Expand “Earlier versions” to read history while the current version stays visible. Check the keyboard trigger and expanded state. | [GOV.UK Details](https://design-system.service.gov.uk/components/details/) |
| Open a separate document or record | Link whose label identifies the destination. | “Read the construction record” opens the record for the selected request. Check that it reaches the intended record and that the person can get back. | [WAI-ARIA Link Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/link/) |
| Perform a supported action | Button labeled with the action and placed with its relevant context. Resolve conditions and the observable outcome from the project rules. | “Confirm booking” is available in the permitted state. Test the result and the blocked state. For an unresolved permission, sketch the visible explanation and mark the action pending. | [GOV.UK Button](https://design-system.service.gov.uk/components/button/) |
| Recover from invalid input | Field error with a clear correction. For a form with multiple fields, consider a linked error summary using the destination's conventions. | Explain that the end date must follow the start date. Verify that the person can find the field and retain the valid values. | [GOV.UK Error message](https://design-system.service.gov.uk/components/error-message/) · [GOV.UK Error summary](https://design-system.service.gov.uk/components/error-summary/) |

#### Navigation and discovery

Use the [USWDS component examples](https://designsystem.digital.gov/components/)
and the [WAI-ARIA widget guidance](https://www.w3.org/WAI/ARIA/apg/patterns/).

| Component | Use and example | Check |
| --- | --- | --- |
| Global navigation | Move among primary areas. Example: Requests, Assets, and Settings. | Current area is identifiable and entry works by keyboard. |
| Side navigation | Move among related pages in a hierarchy. Example: review inspection categories. | Current page and expanded groups stay clear when space is limited. |
| Breadcrumbs | Orient the user in a stable hierarchy. Example: Inventory → Area → Asset. | The trail reflects the hierarchy and each parent is reachable. |
| Back link | Return to a known source or previous step. Example: return from a request to its filtered queue. | Selection, filters, or scroll position survive as specified. |
| Search field | Find items from known words or identifiers. Example: search by asset ID. | Retain the query and distinguish empty, no-match, and failure states. |
| Filter controls | Narrow a collection by independent criteria. Example: select location and status. | Applied filters, result count, reset behavior, and return state are discoverable. |
| Pagination | Move predictably through a bounded result set. Example: browse later results with the same filters. | Current page is identified and data changes handle obsolete page numbers. |
| Command palette | Reach known commands or destinations by typing. Example: open a known request from a shortcut. | Provide an equivalent discoverable route and verify keyboard dismissal. |
| Action menu | Group secondary actions for the same item. Example: download evidence or copy its reference. | Check focus, available actions, and a visible alternative for essential controls. |
| Tabs | Switch among closely related sections. Example: overview and history for the open record. | Label, selected state, keyboard behavior, and deep-link needs are addressed. |
| Step indicator | Show position in a defined sequence. Example: stage 2 of a three-stage request. | Current step and meaning of other states are clear. |

#### Data display and selection

Use [USWDS components](https://designsystem.digital.gov/components/) and the
[Carbon data table examples](https://www.carbondesignsystem.com/building-blocks/core/components/data-table/guidelines).

| Component | Use and example | Check |
| --- | --- | --- |
| List or collection row | Scan distinct entries. Example: request title, status, and date. | Row identity and action are clear, including duplicate titles. |
| Data table | Compare shared fields across rows. Example: due date by equipment. | Header associations, sorting, and narrow-width access to fields. |
| Selection checkbox | Select multiple independent records. Example: select two assigned requests. | Selection scope across filters and pages is explicit. |
| Batch action bar | Apply one permitted action to a selection. Example: export selected records. | Show selected count and scope. Cover partial success when it can occur. |
| Card | Group a distinct subject. Example: equipment identity and image. | Link labels distinguish cards and essential facts remain visible. |
| Accordion | Reveal several related sections when necessary. Example: open an audit interval. | Heading levels, expansion state, and critical information visibility. |
| Chart | Show a trend or distribution. Example: overdue work over time. | Units, dates, missing data, and an accessible text alternative. |

#### Forms and actions

Use the [GOV.UK components](https://design-system.service.gov.uk/components/),
[USWDS form controls](https://designsystem.digital.gov/components/form-controls/),
and [Carbon file uploader examples](https://www.carbondesignsystem.com/building-blocks/core/components/file-uploader/guidelines).

| Component | Use and example | Check |
| --- | --- | --- |
| Text input | Collect a short value. Example: request identifier. | Label, format hint, long input, and valid value retained after error. |
| Text area | Collect a longer explanation. Example: reason for requesting access. | Line wrapping, accepted length, and retained draft. |
| Radio group | Choose one visible option. Example: select one access type. | Group label and selected state are clear. |
| Checkbox group | Choose independent options. Example: request multiple permitted areas. | Labels clarify whether none or several can be chosen. |
| Select | Choose one item from a compact known list. Example: select a building. | Selected value, keyboard behavior, and unavailable options. |
| Combobox | Search or select from a long set. Example: find an asset by name. | Keyboard selection, no results, and how free text is handled. |
| Date input or picker | Enter a date with clear semantics. Example: select expiry date. | Format, valid range, and an accessible entry path. |
| File input | Attach evidence. Example: add a justification PDF. | Size and format, upload and failure states, retry, and removal. |
| Switch | Change a binary setting when the result takes effect directly. Example: enable reminders. | Show the effective state and handle save failure if applicable. |
| Sheet or drawer | Reveal supporting work from a view edge. Example: inspect a short related note while retaining record context. | Verify modal or nonmodal behavior, dismissal, focus, and narrow-width reflow. |
| Date range control | Choose a period with explicit boundaries. Example: filter requests received over a week. | Verify empty, reversed, incomplete and locale-sensitive dates. |
| Modal dialog | Keep a brief action in context. Example: confirm an explicit cancellation. | Initial focus, close behavior, keyboard operation, and return focus. |

#### Feedback and recovery

Use [USWDS Alert](https://designsystem.digital.gov/components/alert/),
[Carbon component examples](https://www.carbondesignsystem.com/building-blocks/core/components/overview/components)
and the [ONS error and status pages](https://service-manual.ons.gov.uk/design-system/patterns/error-status-pages).

| Component | Use and example | Check |
| --- | --- | --- |
| Inline status message | Report the result near its cause. Example: a draft was saved. | The update is perceivable without moving focus unnecessarily. |
| Progress indicator | Show that a real operation is underway. Example: uploading attachments. | Announce meaningful progress and provide recovery for interruption. |
| Skeleton or loading placeholder | Preserve the shape of content while its data loads. Example: hold the evidence region open during retrieval. | Distinguish loading from an empty or failed response. Provide an accessible status when useful. |
| Toast or transient notification | Acknowledge a brief, noncritical result. Example: confirm a link was copied. | Ensure a consequential result or sole recovery action remains reachable after the message disappears. |
| Empty or no-results message | Explain why a collection has no rows. Example: no assigned work or no matches for the filter. | Distinguish a true empty set from a service failure and offer the next useful action. |
| Error summary | Give users a route to issues in a form. Example: link to missing dates and attachments. | Focus reaches the summary and each link reaches the field with the same correction. |
| Confirmation panel | Show that a consequential action completed. Example: submission reference and next step. | The result reflects the actual completed state. |

### Worked composition

**Fictional equipment access request.** When a reviewer starts from assigned
work, a queue helps them find the request. A dedicated detail gives the
reviewer room for the identifier, summary, evidence, and anticipated outcome.
With the same request and evidence change, a split layout keeps the queue in
view but gives the detail less reading space. Compare them at the expected
widths. [Jira's documented preview panel](https://support.atlassian.com/jira-software-cloud/docs/preview-work-items-in-jira-search-and-the-list-view/)
illustrates that tradeoff. Whether this equipment project has a queue and who
can approve are decisions for the equipment project.

Use the status label, key facts, and evidence warning in both sketches.
Keep earlier versions in a disclosure and the current version visible.
When the authorization policy is missing, draw the unresolved state and its
effect on the action. The PNG can illustrate the message and its placement.
Use a prototype to check navigation and focus, and use the connected screen
to verify that authorization and recovery follow the owning contract.

**Fictional intake with saved progress.** For questions with prerequisites,
compare a form page with a guided sequence. When the work can be resumed and
completed in any order, also consider a task hub. Use a radio group for a
short exclusive choice, a file input for evidence and a linked error summary
when submission finds missing fields. In the images, show the same
partially completed task and the same validation problem. In the prototype,
verify that valid answers survive the error and that return restores the
expected step. [GOV.UK Question pages](https://design-system.service.gov.uk/patterns/question-pages/) ·
[GOV.UK Complete multiple tasks](https://design-system.service.gov.uk/patterns/complete-multiple-tasks/)

## Evidence and extension

These examples are teaching material. For an actual screen, record the owning project's rules, comparison artifacts, screenshots, and validation in that project. For a reusable contribution to this library, use kit-owned examples or public references and identify what the evidence supports.

When a screen decision adds a recurring case, capture its purpose, layout and limits, compare a viable alternative, cite the reference or domain evidence that informed it, and record what was verified. Start from the [screen brief template](templates/screen_brief_template.md) and record the selected pattern and its tradeoffs in the construction record.
