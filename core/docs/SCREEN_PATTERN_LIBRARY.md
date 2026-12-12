# Screen Pattern Library

**Status** Experimental v0.1.  
**Scope** Four surface patterns for operational web applications, illustrated with a fictional equipment service desk.  
**Use with** The [screen playbook](SCREEN_DESIGN_PLAYBOOK.md#2-map-the-flow-and-screen-structure) and the project's brief.

## Compare surfaces

Start with the actor's task, starting record, decisions, and expected result. Compare viable surfaces with the same content, states, and viewport sizes. Record what stays in view, how the user returns, and how errors or interruptions are handled. Present task fit to the owner before applying preferences about reuse, time, cost, or effort.

Derive the criteria for the full task before consulting the catalog. Check what happens when the person arrives without a record identifier. Evaluate a new surface or a combination when the current patterns leave part of the task unsupported.

| Pattern | Use when | Reconsider when |
| --- | --- | --- |
| [Dedicated record page](#dedicated-record-page) | An identifiable record has several related facts, actions, evidence, or history. People may reach it from different places or return to it later. | The task requires continuous interaction with the surrounding view, or the decision and context are contained in a single bounded action. |
| [Bounded modal dialog](#bounded-modal-dialog) | The person needs a focused action or short inquiry from a known starting point, followed by a clear return to their prior context. | The person must inspect multiple records, navigate independently, resume lengthy work, or repeatedly scroll between evidence and the action. |
| [Embedded section](#embedded-section) | Related information or actions support the host record's task while keeping its context visible. | The related item needs its own navigation, longer review, history, or shareable identity. A section can link to that item's detail. |
| [Work queue](#work-queue) | The person arrives to find eligible work across records or accounts and continue through more than one item. | People reliably start from a known record, or the source has no rule for what qualifies as work. Confirm the entry and visibility rules before proposing a queue. |

The patterns can compose. A record page may have an embedded history section, and a dialog may contain a short related-record list. The parent surface and each region have separate responsibilities.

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

## Evidence and extension

These examples are teaching material. For an actual screen, record the owning project's rules, comparison artifacts, screenshots, and validation in that project. For a reusable contribution to this library, use kit-owned examples or public references and identify what the evidence supports.

When a screen decision adds a recurring case, capture its purpose, layout and limits, compare a viable alternative, cite the reference or domain evidence that informed it, and record what was verified. Start from the [screen brief template](templates/screen_brief_template.md) and record the selected pattern and its tradeoffs in the construction record.
