# Spec Kit Integration

> **Vehicle**: installed by `bin/install.sh` and `install.sh update` only when the project has a `.specify/` directory (GitHub Spec Kit). Routed from the constitution's activity matrix.
> **Authority**: normative for how governance-kit and Spec Kit share the project.

GitHub Spec Kit and governance-kit answer different questions. Spec Kit decides **what** is built: principles, specifications, plans and tasks. governance-kit decides **how** people and agents work: sessions, truth labels, scope, commits, documentation hygiene and review. Neither overrides the other inside its own domain.

## Which source governs what

| Question | Governing source |
| -------- | ---------------- |
| Product principles and architecture | `.specify/memory/constitution.md` |
| What each feature does, its plan and its tasks | The feature folders created by Spec Kit (usually `specs/`) and the Spec Kit commands or skills (`specify`, `clarify`, `plan`, `tasks`, `analyze`, `implement`) |
| Templates for specs, plans, tasks and checklists | `.specify/templates/` — not the kit's story or design templates in `docs/templates/` |
| How agents and people work | `AGENTS.md` (governance-kit constitution) |

The constitution's own precedence list applies only inside the governance-kit domain. If a kit rule would change product scope, architecture or a Spec Kit artifact, the Spec Kit source wins and the conflict is recorded as an open decision in `docs/process/CURRENT_STAGE.md`.

## Adopting the kit in a Spec Kit project

1. **Keep one constitution per domain.** If the project already had an `AGENTS.md` with its own instructions, the installer kept it and the kit constitution is not active. Move those instructions to a separate document under `docs/`, reinstall, and route to that document from the constitution's activity matrix.
2. **Write the precedence down.** Add a short section to `AGENTS.md` (under "Rule precedence") naming the project's real paths for each row of the table above, including the project's language rule if specs are written in another language.
3. **Do not duplicate progress.** Spec Kit projects usually keep a progress record (for example, a delivery map in `specs/`). `docs/process/CURRENT_STAGE.md` stays short: the phase, one next action, and a pointer to that record. `PROJECT_STATE.md` describes only the code that exists.
4. **Neutralize instead of deleting.** `install.sh update` restores kit files that are missing. Kit documents the project does not use (for example `README_REENTRY.md` or the kit's story templates) stay in place with a one-line note that says what replaces them.
5. **Map the phases.** Record in `docs/process/PROJECT_MAP.md` which base phases Spec Kit covers (usually specification and technical design) and which the project actually runs.
6. **Index the Spec Kit artifacts.** `scripts/doc-health.sh` requires every Markdown document to be named in `docs/index.md`. Name `.specify/memory/constitution.md` and each artifact name the feature folders use (`spec.md`, `plan.md`, `tasks.md`, and so on). `.specify/templates/` needs no entry.
7. **Let Spec Kit tasks own construction tooling.** If the project's tasks already plan Git setup, pre-commit hooks or CI, follow those tasks and fold the kit's checks into them instead of installing a competing profile.

Done when: `python3 scripts/governance-audit.py` reports no blockers, `bash scripts/doc-health.sh` is clean, and `AGENTS.md` names the governing source for each row of the table.
