# Screen Visual Treatments

Use this reference in [mission 26](SCREEN_MISSIONS.json) when specifying and
sketching the presentation of a screen. The [screen playbook](SCREEN_DESIGN_PLAYBOOK.md)
owns the workflow. The destination owns its visual language and tokens.

## Choose a treatment

1. Identify the surface role, emphasis, reading conditions, brand constraints, and any destination tokens or components. Record what already matches the task and what warrants a comparison.
2. Compare plausible treatments using the same content, layout, and states. Show a typical state and a consequential one, such as invalid input, changed evidence, or disabled access. Give each treatment a name and reason in the brief.
3. Check text and control contrast, visible focus, state labels without color, and appearance against representative content. A PNG supports visual inspection. Check behavior, themes, and system preferences in an implementation or prototype where relevant.

A layout describes where regions are placed. A treatment describes how those
regions and components are rendered. Dark mode and high-contrast modes are
presentation conditions. Spatial interfaces have their own input, viewing,
and placement requirements. [Designing Interfaces, chapter 5, by Tidwell, Brewer, and Valencia](https://www.oreilly.com/library/view/designing-interfaces-3rd/9781492051954/ch05.html) ·
[Apple Spatial layout](https://developer.apple.com/design/human-interface-guidelines/spatial-layout)

## Reference treatments

| Treatment | Use and example | Check or reconsider | Source |
| --- | --- | --- | --- |
| Flat, opaque surfaces | Support dense reading with stable backgrounds, text hierarchy, spacing, and borders. Example: review evidence in clearly separated panels. | Verify boundaries and actionable controls remain recognizable across states. | [USWDS design principles](https://designsystem.digital.gov/design-principles/) |
| Semantic accent color | Draw attention to an outcome or interruption. Example: an amber warning with a heading and explicit next step. | Keep an understandable label without color and distinguish warnings from links. | [WCAG 2.2 Use of Color](https://www.w3.org/TR/WCAG22/#use-of-color) · [USWDS Alert](https://designsystem.digital.gov/components/alert/) |
| Layered elevation | Communicate that a temporary panel or dialog sits above its trigger. Example: identify a menu layer above record content. | Keep background and active layer distinguishable and verify the actual focus and dismissal behavior. | [Material elevation](https://m3.material.io/styles/elevation/overview) · [WAI-ARIA dialog](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/) |
| Editorial hierarchy | Use typography and spacing to support long-form reading. Example: a construction record with excerpts and references. | Test long headings and dense or translated content. Maintain visibility of consequential status. | [Designing Interfaces, chapter 5](https://www.oreilly.com/library/view/designing-interfaces-3rd/9781492051954/ch05.html) |
| High-contrast or outlined treatment | Create clear visual boundaries and input affordances. Example: distinguish a focused control against a plain background. | Verify actual contrast and focus across supported states. | [WCAG 2.2 Non-text Contrast](https://www.w3.org/TR/WCAG22/#non-text-contrast) · [Focus Visible](https://www.w3.org/TR/WCAG22/#focus-visible) |
| Glassmorphism | Use translucency for a layer that benefits from retaining background context. Example: a toolbar over noncritical background content. | Check text and controls over the least favorable background. Consider an opaque variant for dense evidence or accessibility. | [Megan Brown, Glassmorphism](https://www.nngroup.com/articles/glassmorphism/) · [Apple Materials](https://developer.apple.com/design/human-interface-guidelines/materials) |
| Neumorphism | Suggest raised or recessed forms with soft lights and shadows. Example: a decorative treatment for a summary card. | Verify focus, active state, and boundaries without depending on a subtle shadow. | [Michał Malewicz, Accessibility vs Design Trends](https://uxdesign.cc/accessibility-vs-design-trends-aeb24a45ef4) |
| Claymorphism | Use rounded, softly shaded shapes to suggest a molded surface. Example: supporting illustration on an empty state. | Keep the task, action, and state readable independently of the illustration. | [Michał Malewicz, Claymorphism in User Interfaces](https://uxdesign.cc/claymorphism-in-user-interfaces-1757fabaa377) |

### Worked choice

For an approval detail that must expose a changed attachment, compare opaque
panels with a translucent overlay using the same content. Opaque panels make
the background stable while reading dense evidence. A translucent overlay is
a candidate when the underlying record must remain visible for context. An
in-context warning needs a text label, the changed version, and the next step
in both treatments. Verify readable warning and version labels in the
sketch and inspect color contrast in the implemented states.
