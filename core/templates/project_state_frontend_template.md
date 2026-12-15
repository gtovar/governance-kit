# PROJECT_STATE — Frontend Extension Template

> Frontend-specific extension for `PROJECT_STATE.md`.
> The base structure and hard rules live in `project_state_fill_guide.md` (the primary contract).
> This file defines ONLY the frontend-specific expectations.

## Frontend-Specific Expectations (PROJECT_STATE section 3)

For a frontend, the "Component-by-Component Technical State" section must cover:

- Application shell and navigation.
- Screens and shared components.
- API client and environment configuration.
- State management approach (if applicable).
- Test status: unit (components) + integration (API client) + E2E (critical flows) when they exist.

## User Story Status (section 4)

Each frontend user story uses exactly the same shared status block
(`Status` / `Evidence` / `Open items` / `Technical risks` / `Recent change`)
defined in `project_state_fill_guide.md`.

## Update Triggers

Update `PROJECT_STATE.md` when one of these is true:

- a frontend user story changes status
- screens, components, routes, or contracts change
- critical frontend test status changes
- environment or runtime assumptions for the frontend change

Never update it for plans, ideas, or speculative notes.
