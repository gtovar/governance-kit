# Screen Interaction Patterns

Use this index in [mission 14](SCREEN_MISSIONS.json) to choose what happens
when a person acts or a system condition changes. Use the
[screen pattern library](SCREEN_PATTERN_LIBRARY.md) to choose the surface,
layout, and controls that support that behavior.

For each consequential interaction, record the actor, trigger, prior state,
conditions, feedback, result, and recovery. Include where focus goes and what
state survives a return, cancellation, or repeat. A wireflow can show the
sequence. Use an interactive check when the intended outcome depends on
navigation, keyboard, focus, timing, or preservation of state.
[Page Laubheimer, Wireflows](https://www.nngroup.com/articles/wireflows/) ·
[W3C WAI-ARIA widget patterns](https://www.w3.org/WAI/ARIA/apg/patterns/)

## Index by task

| Interaction | Use and example | Check the behavior | Reference |
| --- | --- | --- | --- |
| Open a dedicated view and return | Read a record with its own address. Example: open S-024 from results and go back to the filtered list. | Deep entry opens the right record. Return restores the agreed selection and position. | [WAI-ARIA Link](https://www.w3.org/WAI/ARIA/apg/patterns/link/) · [GOV.UK Back link](https://design-system.service.gov.uk/components/back-link/) |
| Switch selection in place | Inspect several records with persistent list context. Example: show a new detail when the selected queue row changes. | Selection stays identifiable, including on mobile. The previous record's evidence clears appropriately. | [Jira preview panel](https://support.atlassian.com/jira-software-cloud/docs/preview-work-items-in-jira-search-and-the-list-view/) |
| Reveal and collapse optional content | Read secondary detail on demand. Example: expand earlier evidence versions. | The control is labeled, keyboard-operable, and exposes its expanded state. | [WAI-ARIA Disclosure](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/) |
| Switch among peer sections | Read related sections in the same record. Example: alternate between evidence and history. | Keyboard, selected state, and content visibility follow the chosen widget. | [WAI-ARIA Tabs](https://www.w3.org/WAI/ARIA/apg/patterns/tabs/) |
| Open a supporting panel | Consult secondary material without leaving the primary context. Example: open notes beside the evidence. | Define whether the background stays available and whether closing returns focus. | [Material supporting layout](https://developer.android.com/develop/adaptive-apps/guides/canonical-layouts) · [shadcn/ui Sheet](https://ui.shadcn.com/docs/components/sheet) |
| Open a modal and dismiss | Finish a brief task that needs isolated focus. Example: confirm cancellation of a draft. | Initial focus, Escape, accessible name, background behavior, and return focus. | [WAI-ARIA Modal Dialog](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/) |
| Edit in place | Change a small part of a record while keeping nearby context. Example: amend a label and cancel or save. | Separate the draft from the saved value. Validate without losing valid input. | [Carbon common actions, Edit](https://www.carbondesignsystem.com/building-blocks/core/patterns/common-actions#edit) |
| Review and confirm | Re-read key facts before a consequential submission. Example: verify the scope before sending a request. | Confirm the visible input and result. Provide a way back to correct information. | [GOV.UK Check answers](https://design-system.service.gov.uk/patterns/check-answers/) |
| Step, resume, and return | Complete a task across steps or sessions. Example: return to the remaining intake task after uploading evidence. | Keep valid answers and re-evaluate affected dependencies when earlier input changes. | [GOV.UK Question pages](https://design-system.service.gov.uk/patterns/question-pages/) · [Complete multiple tasks](https://design-system.service.gov.uk/patterns/complete-multiple-tasks/) |
| Search, filter, and reset | Locate items by terms and facets. Example: find requests pending review. | Distinguish an empty query, no matches, and failed retrieval. Preserve or reset filters as specified. | [USWDS Search](https://designsystem.digital.gov/components/search/) |
| Compare and resume after a change | Show what changed before a decision. Example: compare previous and current justification, then return to review. | Version labels remain unambiguous. Returning shows the current version and its review state. | [GitHub Desktop diff views](https://docs.github.com/en/desktop/making-changes-in-a-branch/committing-and-reviewing-changes-to-your-project-in-github-desktop#choosing-how-to-display-diffs) · [Wireflows](https://www.nngroup.com/articles/wireflows/) |
| Validate and correct input | Recover from invalid input without restarting. Example: move from an error summary to a missing date. | Link to the affected field, preserve valid entries, and make corrections clear. | [GOV.UK Recover from validation errors](https://design-system.service.gov.uk/patterns/validation/) |
| Wait, retry, and report an outcome | Handle asynchronous work. Example: upload a document, recover from failure, and see saved state. | Pending status and result are perceivable. Retry behavior follows the owning contract. | [Carbon file uploader](https://www.carbondesignsystem.com/building-blocks/core/components/file-uploader/guidelines) · [WCAG Status Messages](https://www.w3.org/TR/WCAG22/#status-messages) |
| Undo a reversible change | Recover after a permitted action with a bounded reversal. Example: undo an archive during the offered interval. | Give the person a reachable action and confirm the restoration. Verify the project actually supports reversal. | [Nielsen Norman Group, User Control and Freedom](https://www.nngroup.com/articles/user-control-and-freedom/) |
| Select and operate on multiple records | Apply one supported action to a clear selection. Example: export selected queue items. | Show scope and count, and report full or partial results. | [Carbon data table](https://www.carbondesignsystem.com/building-blocks/core/components/data-table/guidelines) |

## Components and motion

Component inventories provide implementations and variants. Consult the
destination inventory first, then references such as [shadcn/ui](https://ui.shadcn.com/docs/components),
[USWDS](https://designsystem.digital.gov/components/), or [Carbon](https://www.carbondesignsystem.com/building-blocks/core/components/overview/components).
Evaluate interaction and accessibility even when an existing component has a matching name.

Motion can communicate an interaction. Give a transition a job, such as
showing that the comparison panel opens from the evidence alert. Preserve
meaning, feedback, and focus in a reduced-motion variant. Browser-native
behavior or CSS can cover many transitions. In a project that already uses
Motion, its [reduced-motion guidance](https://motion.dev/docs/react-use-reduced-motion)
shows how to honor system preferences.
