# governance-kit

Portable governance kit for AI-assisted projects. The equivalent of installing a gem in Rails: one command, and the next agent (opencode, Claude Code, Codex, Gemini) enters the project and loads the way of working without anyone explaining it.

## Principles

- **Short constitution, not a manual.** `AGENTS.md` is the entry; it routes to `docs/process/`. Agents auto-load it.
- **Agent-agnostic.** The canon lives in the repository. Per-agent adapters only point to it.
- **Advisory-first.** Rules guide; hooks warn and only block when `GOVERNANCE_ENFORCE=1`. Nothing fails closed: a broken hook never blocks the developer.
- **The kit is the source.** Changes are made here and reinstalled; installed copies are never edited in place.
- **Declared phase, not assumed.** The agent acts according to the phase in `docs/process/CURRENT_STAGE.md`, not an implicit "MVP mode". (Anti-MVP rule in the constitution.)
- **English everywhere.** All canonical artifacts (code, comments, docs, templates, commits) are written in English. Conversation with the human may be in Spanish.

## What it installs

| Layer | Artifact | Scope |
| ----- | -------- | ----- |
| Constitution | `AGENTS.md` | per project |
| Process operating system | `docs/process/` (DEVELOPMENT_WORKFLOW, PROJECT_MAP, CURRENT_STAGE) | per project |
| Documentation policies | `docs/ADR_POLICY.md`, `docs/documentation_rules.md` (G0–G3 gates + DDR + scoring), `docs/git_hygiene.md`, `docs/good_practices.md`, `docs/session_rituals.md`, `docs/TESTING_STRATEGY.md`, `docs/learning_capture.md`, `docs/instruction-registry.json` | per project |
| Canonical index | `docs/index.md` (pre-indexed; anti ghost-doc rule) | per project |
| Fixed-structure templates | `docs/templates/` (15) | per project |
| Deterministic checks | `scripts/` (governance-audit, doc-health, log-hygiene, comment-hygiene, learning-capture, check-registry, verify-votes) | per project |
| Skills | `decision-expander`, `governance-gatekeeper`, `governance-reviewer`, `useful-comments-reviewer`, `documentation-governance` | vendored to `.opencode/skills/` and `.agents/skills/` per project always; to `.claude/skills/` per project with `--adapter claude\|all` (Claude Code does not read `.agents/skills/`); optional: global per machine (`install.sh global` now also seeds `~/.claude/skills/`) |
| Reviewer agent | `.opencode/agent/reviewer.md`; optional `.codex/agents/reviewer.md` with `--adapter codex` | per project |
| Git hook (optional) | `commit-msg.sh` (Conventional Commits, advisory) | per project, `--with-hooks` |

## Installation — on any new machine

```bash
# 1. Get the kit (git clone once published; meanwhile: copy the repo)
git clone <repo-url> governance-kit
cd governance-kit

# 2. Install into a project — by default touches NOTHING of the machine:
#    skills vendored inside the project for OpenCode and Codex, plus docs, reviewer, scripts
./bin/install.sh /path/to/project

# Optional flags:
./bin/install.sh /path/to/project --with-hooks          # advisory commit-msg hook
./bin/install.sh /path/to/project --profile implementation|production
./bin/install.sh /path/to/project --adapter claude|codex|all
./bin/install.sh global                                  # optional per-machine skills
```

- **If the project is worked with Claude Code, always pass `--adapter claude`
  (or `--adapter all`).** Claude Code reads `AGENTS.md` on its own either way,
  but without the adapter's `.claude/settings.json` there is no
  `SessionStart`/`Stop` hook — the advisory kit-update check and the
  doc-health-on-close check then depend entirely on the agent remembering to
  run the `session_rituals.md` steps by itself every session, which drifts
  silently over a long-running project.

- **Portability**: the default mode vendors the same skills to `.opencode/skills/` and Codex's repo-local `.agents/skills/` path → everything travels with the project repo, zero machine-state dependency. `global` is an optional per-machine shortcut, not a requirement.
- **Idempotent**: never overwrites a project's existing files.
- Codex and OpenCode discover project skills from their native paths. Restart the agent if newly installed skills do not appear.
- For Codex startup notices, use `--adapter codex` (or `all`). This installs
  `.codex/hooks.json` and `.codex/hooks/governance-update.py`. Review and trust
  the hook in Codex before it runs (CLI: `/hooks`); project configuration must
  also be trusted and hooks enabled. On startup/resume, the hook calls the
  installed checker and surfaces its result through `systemMessage`: a newer
  published release, no newer publication, or an unavailable/unconfigured check.
  It never applies an update. Existing hook configurations are preserved and
  require an explicit merge with `adapters/codex/hooks.json` when they differ.
  The command requires Git and Python 3 and resolves the project from the Git
  root, including when Codex starts in a subdirectory. See the
  [Codex hook contract](https://learn.chatgpt.com/docs/hooks).
- For new empty projects, additionally: `git init`, personalize `docs/process/CURRENT_STAGE.md` (project name, real phase), and write `README.md`.

## Distribution model (where governance lives and runs)

```text
governance-kit (public repository, single source)
   │  install.sh
   └─→ <project>/                       (installed per-project snapshot, autonomous)
         AGENTS.md         ← auto-loaded every session (opencode/Codex/Claude Code)
         docs/             ← policies + templates routed by the matrix
         scripts/          ← deterministic checks (governance-audit, doc-health, ...)
         .opencode/        ← vendored skills + OpenCode reviewer subagent
         .agents/          ← vendored repo-local skills discovered by Codex
         .codex/           ← optional Codex reviewer subagent (`--adapter codex`)
         .git/hooks/       ← commit-msg (optional)
         .governance-kit/  ← installation manifest (enables safe updates)
```

- **During project work, governance runs INSIDE the project**: everything is
  local, autonomous, and fail-open. The kit is used only to install or update
  that snapshot; no server is required.
- **The kit is the source.** Changes are made here; an installed project receives a snapshot.
- **Process state is not duplicated authority.** `core/docs/process/` contains
  source templates in this kit; installation seeds `<project>/docs/process/`,
  whose files then become project-owned state and are never overwritten by an
  update.
- **Updates**: new installations record `gtovar/governance-kit` as their release source and check it advisory at re-entry. When an update exists, the agent asks once before applying safe files. A fork or private distribution overrides the source with `--github-repo OWNER/REPO`. Existing snapshots without a configured source can be configured by their installed update checker after explicit approval; snapshots without that checker require one bootstrap update.

### Publishing an update

The `VERSION` file is the release version. Publish only immutable SemVer tags
that match it, then create the GitHub Release with notes that explain behavior,
migration work, and compatibility impact:

```bash
git tag v0.1.0
git push origin v0.1.0
gh release create v0.1.0 --generate-notes
```

New installations record the source with
`gtovar/governance-kit` by default; `--github-repo OWNER/REPO` overrides it.
Existing installations with the update checker can configure their source from
inside the consumer repository; snapshots without it need one bootstrap update.
- **Post-update audit**: the trusted kit copy of `governance-audit.py` reports
  missing canonical entry files, exact unresolved template markers, missing
  README navigation references, non-actionable or circular frontiers, duplicate frontier
  owners, and untracked canonical entry files. Warnings remain non-blocking;
  the updater stays fail-open and semantic consistency stays with agent review.
- **Vehicles**: every rule declares how it fires — auto-load (constitution), router (if-I-touch-X matrix), skill (per task), hook/script (deterministic), subagent (audit). What has no vehicle is pure reference and is not meant to be enforced.

### Release readiness

When an approved checkpoint changes a source file that `scripts/update.py`
installs into consumer repositories, activate `release-readiness` before the
release commit. Determine the SemVer version, update `VERSION`, include the
consumer migration notes, and validate the kit. A tag, push, and GitHub Release
remain separate human-authorized actions. Kit-internal-only changes do not
create a release requirement.

## Structure

```text
core/                  what gets installed per project (constitution + process templates)
skills/                standard SKILL.md skills (work in opencode, Claude Code, Codex)
adapters/opencode/     reviewer agent for opencode
adapters/claude/       thin CLAUDE.md adapter + session hooks
adapters/codex/        reviewer agent for Codex
hooks/                 git hooks (advisory by default)
profiles/              phase profiles (implementation, production)
scripts/               deterministic checks + kit-internal tools (update, skills-lock)
tests/                 installer, updater, and governance-audit integration tests
bin/install.sh         idempotent installer (+ update subcommand)
```

## Daily use

- **Before closing a session**: run a `reviewer` pass (read-only subagent). Reports BLOCKER / WARNING / ADVISORY with evidence.
- **Hard decisions**: invoke the `decision-expander` skill.
- **Canonical documentation changes**: `documentation-governance` skill (one owner per topic, DDR for non-trivial decisions).
- **Session start/close**: `governance-gatekeeper` routes intents and applies the rituals in `docs/session_rituals.md`.
- **Experimental phase/gate reconciliation**: re-entry runs the mechanical
  governance audit automatically. The gatekeeper reports warnings, routes
  blockers into reconciliation, requests one bounded authorization for
  compatible mechanical batches, and isolates independent judgment findings
  into one decision frontier at a time.
- **Hooks**: enable enforce mode with `GOVERNANCE_ENFORCE=1` when the project decides explicitly.

To request reconciliation without starting a new session, use the optional
manual trigger:

```text
Reconcile governance findings.
```

## Roadmap

**EXPERIMENT (Screen Design & Engineering)**: the installed
[playbook](core/docs/SCREEN_DESIGN_PLAYBOOK.md) and
[screen brief template](core/templates/screen_brief_template.md) provide a
workflow for screen design, handoff, implementation, and verification. All
project profiles receive both documents. The shipped constitution routes
screen work to the [32 original missions](core/docs/SCREEN_MISSIONS.json).
Each request starts by assessing those missions. The playbook, brief, and
pattern library support applicable work. Projects with a customized
constitution can adopt that routing entry through their governance process.
The design rubric evaluates viable options against task and domain evidence
before the owner elects to weigh reuse, time, cost, or effort.
The playbook starts visual comparisons with static image sketches and calls for
interactive prototypes when the choice depends on trying behavior.
The handoff includes a screen construction record linking design decisions
and the applicable playbook steps to their sources and rendered evidence.
The draft [Knowledge Foundation report](reports/screen-design-knowledge-foundation.md)
maps the proposed practices to research, standards, and professional guidance.
The [program audit](reports/screen-design-program.md#mission-to-evidence-audit)
matches the owner's 32 missions and 10 deliverables against current evidence.
The current tree supports 21 missions at their documented scope, with eight
partial, two without dedicated evidence, and final acceptance pending.
The installable [screen pattern library](core/docs/SCREEN_PATTERN_LIBRARY.md)
provides task-based indexes of surfaces, layouts, and components with
practical examples and checks. Mission 18 uses those indexes to compare
candidates before sketching. Mission 14 uses the [interaction index](core/docs/SCREEN_INTERACTION_PATTERNS.md),
and mission 26 uses the [visual treatment reference](core/docs/SCREEN_VISUAL_TREATMENTS.md).
The brief records the named layout, tradeoffs, and verification. The
[transfer findings](reports/screen-design-program.md#transfer-test-on-exception-approvals)
explain why the method separates the entry surface from the review surface.
The kit owns the methodology, templates, and reusable examples. Consumer
projects own their code, domain decisions, and rendered evidence. The
[distribution decision](reports/screen-design-program.md#distribution-boundary-decision)
records this boundary. Open decisions include a portable reference implementation,
representative user observation, screen-specialist agent architecture, blind
review, and final release acceptance. Evaluate Spec Kit automation after
repeated use. This experiment does not advance a kit roadmap phase.

The experimental portable screen trace records per-request control history and provides a
local viewer shared with Umbral. The agent handling an ordinary screen request records the
brief and generates the viewer in the same conversation. The viewer shows each request's
mission dispositions and supporting evidence before the recorded work history.
The playbook controls remain available as a checklist. The pre-build check
reports unassessed or blocked missions for new requests. The system check and
human review have separate labels.
The viewer illustrates four worked surface examples from the library and supports named
links to project-local design artifacts. The approval pilot's redesign compares
three layouts as static images at desktop and mobile widths using the same
evidence-change scenario. The proposal keeps a dedicated detail and opens
version comparison when the evidence changes. Approval authority is unresolved.
The redesign annotates all six sketches with layout, visual treatment,
named components and their roles, and proposed interactions. Clean PNGs remain accessible.
The approval pilot also compares two visual treatments of the same evidence-review
state at desktop and mobile widths. The local viewer links the annotated PNGs and
the supporting rationale. The visual direction remains open for owner review.
After feedback reopened the layout choice, the case compared a change-first detail
with a step-based review. Its local record identifies UX and UI evidence and
keeps the layout choice, independent review, and approval authority open.
The local viewer keeps current design material visible and folds superseded
artifacts into previous versions. The approval case links its current design
and version-comparison simulation from the active material.
Its local construction record links playbook activities to the case decisions,
source material, and verification limits.
The approval case carries its prior 32-mission review into the viewer and links
an interactive evidence-change exercise. The record identifies case evidence,
the work that remains, and missions owned by the kit program.
The viewer redesign record compares a persistent request list with a dedicated
detail and separate index. The prototype favors the persistent list. Selection
of the production layout remains open.
The approval-screen pilot verified the local viewer in Chrome at desktop and mobile widths,
separate request histories, and a failed pre-build check when approval authority was missing.
The pilot used agent-led logging and the recorded CLI check. Full-turn automatic capture
in interactive Codex and Claude, a live Umbral conversation through to the viewer, and
independent usability evaluation remain open.
See the [usage and controls](core/docs/SCREEN_DESIGN_PLAYBOOK.md#inspect-a-request-across-agents).

The [Prisma V3 screen inventory](reports/prisma-v3-screen-inventory.md) applies
the agent-led method to a separate project's specifications. It records a
document-based screen count, cross-role flows, and alternatives. The
[issued-offer case](reports/prisma-v3-screen-inventory.md#issued-offer-study)
includes a local role-based prototype and annotated desktop and mobile views.
The local viewer opens the Spanish screen catalog and compares two layouts and
two visual treatments for the same dispute. A retrospective catalog review records the rationale for each of the 12 layouts and eight reference treatments. The viewer now pairs six layout and treatment combinations at both widths. Product-owner and usability review remain open.

**EXPERIMENT (Umbral product workspace)**: `product-studio/` is a standalone
local implementation of an AI-assisted product workspace, created to make the
broader product-development vision concrete. It is not installed by the kit and
does not advance a kit roadmap phase. It stores project context locally and can
invoke the existing Codex CLI for conversation or explicitly selected work in
a configured folder. Its product direction, evidence, limitations and pending
discovery are recorded in
[`product-studio/README.md`](product-studio/README.md#continuation-and-product-direction).
[`product-studio/PRODUCT.md`](product-studio/PRODUCT.md) separates the proposed
product capabilities from the local prototype boundary and unresolved questions.
Two explicitly synthetic, importable projects in `product-studio/examples/`
make the prototype's continuity and cross-project boundaries inspectable;
their invented evidence is not user research. The product README gives a
source-based inspection path that stops before sending anything to Codex; its
screens remain unverified in a browser.
The supplied conversation export identified 16 historical capabilities and a
separate six-domain proposal; Umbral now presents both as non-binding context.
The inventory mixes projects and has not been reconciled with this checkout.
The user's wider product idea remains exploratory, and no product boundary
has been decided.
This experiment does not advance a kit roadmap phase.
The workspace can also propose conversation-derived records and links for human review
and serializes AI requests per project or configured folder within the server.
Optional per-message web search is available for read-only conversations;
the reference catalogue is not treated as automatically consulted source text.
Project-scoped keyword search and bounded retrieval of older relevant messages
support continuity; retrieval can miss context expressed in different words.
User-created or explicitly accepted AI-proposed links between project records
make decisions, supporting evidence, and work relationships available to both
the person and the AI collaborator; each proposed link carries its rationale.
The project trace view shows connected records, relationship direction and
rationale, plus records with no links; it does not assert that recorded
relationships are true or require a development lifecycle.
The cross-project overview summarizes each project's goal, recent activity,
checkpoint and its date, saved ideas and open work while preserving separate
contexts and each project's chosen work order; it does not compare project
value or recommend priorities. Checkpoint visibility there has source-level
implementation; a manual API check confirmed the portfolio response includes
checkpoint text and date. The rendered cards have not been browser-verified.
By default, the AI receives only the active project's context. In conversation
mode, the person can explicitly select up to 12 other projects to share minimal
summaries; conversations, decisions, evidence and folder paths are omitted.
Each selection can be expanded to preview the shared fields; the server
recomputes its summary when sending. The preview may lag changes made outside
the current app session. This path is in source but has not been
runtime-verified. It does not determine whether ideas belong together or record
cross-project impact.
The “Visión propuesta” screen shows a provisional composed-system concept,
distinguishes Umbral, governance-kit and external tools, and labels the user's
problem framing as a hypothesis rather than an approved requirement. It now
states a proposed authority boundary between AI interpretation, human choices
and external execution/evidence; this is not a verified or enforced model. Its
interaction points are unnumbered and explicitly non-sequential. A new
six-part screen maps responsibilities to disciplines, current pieces and
boundaries while treating source links as pointers, not automatic consultation.
The proposal now opens with a three-part guided summary before exposing its
long analysis, so a reviewer can understand the system, existing pieces and
open boundaries without starting in a wall of text. This summary is a review
aid, not a product decision.
The user reports completing that summary and provisionally approving the
composed-system hypothesis for continued exploration. This does not approve
the web interface or settle where the system should live. Umbral now exposes the continuity workflow through local MCP and the same
project store as its web interface. Setup, implementation scope, and the next
decision are recorded in [the studio handoff](product-studio/README.md#resume-a-project-from-codex).
It cites the 2026 ISO life-cycle standard's statement that no single model or
method is required, distinguishes the published 29148 standard from its draft
revision, and replaces the obsolete NASA 7123.1C citation with active 7123.1D.
The separate perspectives catalogue now exposes those multiple lifecycle and
requirements references without saying the assistant has read them.
Individual projects can opt in to sending the kit constitution as guidance;
this reference does not install the kit or enforce its controls.
Markdown handoff and JSON backup/import support continuity with another agent;
imports create separate projects and reset local access settings.
An optional product goal and person-controlled work ordering are included in
conversation context and restored from backups; they do not imply Scrum adoption.
An editable, human-authored continuity checkpoint is now persisted per project,
included in AI context, Markdown handoff and JSON backup/import. The assistant
receives timestamps for the checkpoint, included records and recent messages so
it can surface conflicts, but cannot save or replace the checkpoint. This
guidance and runtime conflict handling remain unverified. A manual API check
using a disposable database confirmed that checkpoint text and timestamp
survive saving, reopening and backup/import.
Open decision: whether and how this experiment relates to the portable kit; no
integration or product-boundary decision has been made.

**DONE (v0.6.0 — visible Codex update checks and safe archive retirement)**:
the opt-in Codex adapter
now connects the installed release checker to `SessionStart` and emits a UI
warning from the real result. Tests cover version comparisons, failed checks,
command execution from paths with spaces, safe reinstall, and opt-in updates.
Adding an adapter preserves the previous recorded installed version; an
additive reinstall is not an upgrade. Hook trust and an observed notice in
the user's Codex interface remain the activation acceptance step. The release
was published on 2026-10-16; no roadmap phase was advanced.
The same release adds a verified local-bundle procedure for retiring an
explicitly named, non-integrated local branch without discarding its recoverable
history. It does not permit publishing sensitive archive contents.
The adapter was installed additively in Pulso on 2026-10-15: existing managed
file contents and recorded version `0.1.1` were preserved. Its installed hook
queried GitHub and emitted `0.1.1 -> v0.3.0`. The first live run exposed a
project-root resolution error; the corrected installed-entrypoint regression
requires a successful release notice, not merely a generic failure message.

**UNRELEASED — Spec Kit coexistence and English-only artifacts** (found while
installing the kit into Prisma v3, a GitHub Spec Kit project):
- `bin/install.sh` detects `.specify/` and installs
  `docs/SPEC_KIT_INTEGRATION.md` (source `core/integrations/`), which says which
  framework governs what and how to adopt the kit. `install.sh update` adds or
  refreshes it only while `.specify/` exists. The constitution routes Spec Kit
  projects to it.
- The installer warns when an existing `AGENTS.md` it did not install keeps the
  kit constitution inactive; before, the skip was silent and the install inert.
- `doc-health.sh` checks absolute links as absolute paths (they were reported
  broken even when the file existed) and exempts `.specify/templates/`.
- English-only rule: `doc-health.sh` and `log-hygiene.sh` messages, the Claude
  adapter, policy headers and sections, reviewer lens names, two templates, the
  `PROJECT_STATE.md` placeholders and the pre-commit comments were in Spanish.
  Tests that matched the old messages were updated.
- Standard-first rule (`good_practices.md`, Part 3; reviewer check #7 in the
  skill and both adapters; registry `STANDARD_FIRST_TOOLING`, warn): before
  building own tooling, name the standard tool and why it does not fit, even
  when a spec names the custom tool, and verify claimed limits by running the
  tool. Found in Prisma v3: a spec task asked for a custom `scripts/db.sh`, the
  agent built it and claimed Docker Compose lacked features it has; neither the
  kit nor Spec Kit asked whether a standard tool existed.
- Left open: `decision-expander` is still written in Spanish and declares Spanish
  output by design; the constitution keeps the Spanish truth labels (`HECHO`,
  `HIPÓTESIS`…) and the "si toco X" heading; template file names such as
  `cerrar_historia.md` stay, because renaming them breaks installed manifests;
  the agreed trigger phrase "revisa lógica" is kept verbatim. Version bump and
  release are pending the owner's decision.

**v0.6.4 — Git LFS in the branch retirement procedure**:
`docs/git_hygiene.md` now tells agents to check for Git LFS files before retiring
a non-integrated branch: a bundle holds only their pointers, so their contents
must be archived and verified separately, or the branch is kept. It changes the
behavior of agents that follow the installed procedure; no script or hook
changes. Whether it is published is shown by the GitHub Releases page, not by
this file. Found by the Codex review of the original procedure (PR 1), whose
thread had stayed unresolved.

**v0.6.3 — definition of done in the close ritual**:
`docs/session_rituals.md` adds a whole-system definition of done to the close
ritual (step 9): eight checks that each map to a failure seen in a consumer
repository, plus three working rules (one pull request per slice that carries
its own state documents, one pull request awaiting integration per repository by
default, and a repeated defect class means fixing the root cause). It changes
the behavior of agents that follow the installed close ritual; no script or hook
changes. Whether it is published is shown by the GitHub Releases page, not by
this file.

**PUBLISHED (v0.6.2 — doc-health.sh ignore handling and scan failures)**:
`.doc-health-ignore` entries with spaces are no longer split into several `find`
arguments, repository-relative entries now match in the kit's source layout, and
a failed scan exits 2 instead of reporting a clean run. `tests/test_doc_health.py`
covers each case. Found by the Codex review of the Pulso consumer repository
(gtovar/Pulso#5).

**PUBLISHED (v0.6.1 — preserve local safety guards when retiring a branch)**:
the archive retirement procedure now requires checking whether local hooks or
scripts rely on the branch ref and preserving/testing those protections before
the ref is removed.

**DONE (v1)**: universal layer + opencode + installer + full harvest (constitution, docs with declared vehicles, 15 templates, 5 skills, reviewer, hooks, doc-health, comment-hygiene, precedence, operating policy, portable distribution).

**DONE (S2)**: `governance-gatekeeper` skill (executable intent router, 8 modes, interruption format), `session_rituals.md` (start/close rituals, mini-block, "revisa lógica", truth hierarchy), `learning_capture.md` + script, `TESTING_STRATEGY.md`.

**DONE (2026-10-08 — testing evidence guidance)**: extended the existing
`core/docs/TESTING_STRATEGY.md` with risk-relevant evidence questions
(independence, behavioral fidelity, oracle strength, and defect sensitivity),
regression-test evaluation at the lowest suitable level, a documented
exception path, and limits on claims from passing runs. The questions guide
judgment; they do not mandate four tests or a testing tool. The change is
grounded in the Matina testing case and keeps the existing strategy as owner;
no new process, skill, agent, or infrastructure was added.

**DONE (S3)**: `instruction-registry.json` + schema (14 typed rules with severity and vehicle) + deterministic validator `check-registry.py`; adversarial verification `verify_votes.py` (3-voter panel, ≥2/3 quorum, "the model never self-declares verified"); PII hygiene + "5 dimensions of repo health" lens in the reviewer (check #12).

**DONE (S4)**: phase profiles in the installer (`--profile foundation|implementation|production` — deterministic pre-commit with detect-secrets, CodeQL/governance/dependabot workflows) + Claude Code adapter (`CLAUDE.md` thin adapter + advisory session hooks), Codex adapter (`reviewer.md`), and repo-local Codex skill discovery through `.agents/skills/`.

**DONE (v5)**: `install.sh update <project>` — safe update via `.governance-kit/manifest.json`; `skills-lock.json` (SHA-256 per skill file) + `check-skills-lock.py` (drift and integrity verification). Both stdlib-only, fixture-tested.

**DONE (commit boundary)**: proactive `commit-readiness` interrupts scope
expansion only after strong logical-slice signals. The gatekeeper inspects Git
state read-only, proposes checkpoint, separation, or handoff, and requires
explicit human authorization for every Git state change.

**DONE (local branch lifecycle hygiene)**: an explicit, read-only Git hygiene
procedure reports safe local cleanup candidates after integration. The
gatekeeper invokes the review only during post-merge review or close-session,
and every ref deletion still requires a separate human instruction.

**DONE (circular frontier guard)**: the `CURRENT_STAGE.md` template and
workflow distinguish process references from executable frontiers. The advisory
governance audit blocks the mechanically verifiable cycle where a Next action
only consults `PROJECT_MAP.md` while that map declares `CURRENT_STAGE.md`
authoritative.

**DONE (v0.4.0 — field feedback from a multi-day real install)**: reviewed a
production consumer repository (foundation-profile install, several days of
real sessions) for what the kit's own rituals actually produced versus what
sat unused, and fixed what the evidence supported:
- Backported the "Completion and decision protocol" (`AGENTS.md`) and its
  "Completion and decision loop" (`session_rituals.md`) — both were
  independently hand-patched into the consumer repo and never flowed back.
- Added `docs/templates/pending_work_template.md`, generalizing a
  locally-invented deferred-work ledger the kit had no template for.
- `scripts/doc-health.sh` now reads an optional repo-root
  `.doc-health-ignore` file instead of requiring a hand-patched script copy
  per project to exclude generated-doc paths.
- Routed `docs/instruction-registry.json` changes to `check-registry.py` in
  the constitution's activity matrix — previously reachable only through the
  production-profile CI workflow, so a foundation/implementation install
  never validated it.
- Gave `verify_votes.py` a real caller: an "Adversarial verification"
  procedure in the reviewer skill/agents (`findings.json`/`votes.json` →
  panel verdict) for disputed or release-blocking BLOCKER findings —
  previously shipped with zero producer anywhere in the kit.
- Tied the `learning_capture.md` trigger to the close ritual's mandatory
  "what was learned" bullet instead of leaving it to spontaneous mid-session
  judgment, which measurably never fired in the reviewed repo.
- `bin/install.sh` and the README now flag explicitly when `--adapter claude`
  is skipped: without it, Claude Code has no `SessionStart`/`Stop` hooks, so
  the advisory kit-update check and doc-health-on-close depend entirely on
  the agent remembering the ritual by itself — the reviewed repo had silently
  run three minor versions behind for exactly this reason.
**DONE (v0.5.0 — accumulation-without-pruning fix, decision-expander-gated)**:
matina's real data showed the kit's canonical logs grow without bound —
`Sprint_Log.md` reached 1.2MB/21k lines in ~1 week (76% of commits touch it),
`PROJECT_STATE.md` reached 112KB despite being defined as a rewritten
snapshot. Investigated through a full decision-expander expansion + two
evaluated plan iterations (see the session record) before implementing, since
the first-draft fix (cap individual Sprint_Log entries at ~20 lines) was
directly contradicted by real data: median entry is 50 lines, and
`PENDING_WORK.md` actively points *into* Sprint_Log.md for full technical
detail — Sprint_Log is the canonical record by design, not a pointer-only
ledger, so shrinking entries would have fought a working information
architecture. Shipped instead:
- `scripts/log-hygiene.sh check` — advisory size thresholds for
  `PROJECT_STATE.md`/`README_REENTRY.md` (400/300 lines — these should be
  rewritten as compact snapshots, not accumulated), `docs/PENDING_WORK.md`
  (300 lines), `Sprint_Log.md` (1500 lines/100KB), `LEARNING_CAPTURE_INBOX.md`
  (20 entries). No per-entry length check.
- `scripts/log-hygiene.sh archive <file> [--keep N]` — moves all but the last
  N dated (`## `/`### YYYY-MM-DD`) entries of `Sprint_Log.md` or
  `LEARNING_CAPTURE_INBOX.md` to `<stem>_ARCHIVE.<ext>`, write-before-truncate,
  leaves a one-line pointer, reminds to index the archive file if new.
  Verified byte-for-byte lossless against a real 1.2MB production
  `Sprint_Log.md` copy, including a `--keep 0` edge case that was found broken
  (corrupted `sed` ranges) during that same real-data test and fixed before
  shipping. `docs/PENDING_WORK.md` gets a manual archival rule instead (its
  entries are grouped by area, not date — not safe to automate).
- Documented, not automated, an inherent limit: archiving can orphan a prose
  cross-reference from `PENDING_WORK.md`/`CURRENT_STAGE.md` into the archived
  range (`doc-health.sh` only catches broken markdown links, not prose).
  `archive` prints a mandatory pre-check reminder instead of pretending to
  detect this reliably.
- Wired into `adapters/claude/settings.json`'s `Stop` hook alongside
  `doc-health.sh`, and into the close ritual (advisory, not blocking) —
  otherwise this would repeat the exact "shipped but never triggered" pattern
  found in `verify_votes.py`/`check-registry.py`/`.claude/skills` earlier in
  the same review.
- `sprint_log_template.md` reframed: Sprint_Log is the canonical detail
  store, size is controlled by archiving old entries, not by writing thinner
  ones. 42 tests total (15 new for `log-hygiene.sh`, covering real and
  synthetic data, edge cases, and the `--keep 0` regression).

**DONE (v0.5.1 — honest fresh-install handoff, decision-expander-gated)**:
a clean installation necessarily leaves project-owned bootstrap templates
unresolved. The installer previously ended by claiming that a new agent could
already know how to work, while `governance-audit.py` correctly reported the
unresolved README and current-stage fields as blockers. The decision record
kept the templates and blocker semantics intact because the kit cannot infer a
project's purpose or frontier. Plan 1 changed only the handoff, added a
regression test, and prepared the patch release; its evaluation found no
material objection because the audit remains the independent completion check.
`bin/install.sh` now names the exact bootstrap action (`README.md` and
`docs/process/CURRENT_STAGE.md`) and its observable completion condition (the
audit has no template blockers). Existing projects need no migration:
re-running the installer remains additive and never overwrites their state.

**FIXED (v0.4.1 — found while applying v0.4.0 to the reviewed project)**:
`bin/install.sh`'s final manifest step used to unconditionally rehash every
kit-managed file against its current on-disk content, including on a re-run
that only adds an adapter or profile to an *already-installed* project. That
silently reset a customized file's tracked baseline to its own customized
content, so the next `update` treated it as unmodified since install and
overwrote it with the kit's current generic version — destroying real project
content. Observed live: re-running `install.sh <project> --adapter claude` on
an already-customized project, then `install.sh update <project>`, silently
overwrote `AGENTS.md`, `README.md`, `docs/index.md`, and
`docs/instruction-registry.json` with generic kit versions before the loss was
caught and reverted from git. `scripts/update.py`'s manifest step now only
adds entries for files it has not seen before; it never rewrites the tracked
hash of a file already in the manifest. Regression-tested
(`test_reinstall_for_an_adapter_does_not_reset_customized_file_baselines`).
**If your project ever re-ran `install.sh` with a new `--adapter`/`--profile`
flag on an existing install before this fix, treat any file `update` reports
as "safe to update" with suspicion — verify it against your own git history
before trusting it.**

**FIXED (v0.4.2 — found by asking "what else did that bug-hunting miss?")**:
`update.py`'s `collect_pairs()` never listed `.claude/skills/*`, `CLAUDE.md`,
or `.claude/settings.json` (nor the Codex reviewer agent) at all — not
"protected," just entirely absent from what the updater tracks. A project
that opted into `--adapter claude` would never receive future kit
improvements to those files through `install.sh update` or
`governance-kit-update.py apply`; they'd stay frozen at whatever the kit
shipped on the day `--adapter claude` was first run, with no report even
mentioning them as stale. Fixed by making adapter pairs conditional on the
adapter's own marker file already existing in the target (`CLAUDE.md` for
Claude, `.codex/agents/reviewer.md` for Codex) — synced automatically once
opted in, never silently created for a project that skipped the adapter.
Regression-tested (`test_update_syncs_claude_adapter_only_when_already_installed`).

- Fixed the real reason `governance-reviewer`, `governance-gatekeeper`,
  `useful-comments-reviewer`, and `documentation-governance` never fired in
  the reviewed repo: the installer only ever wrote skills to
  `.opencode/skills/` and `.agents/skills/` — never `.claude/skills/`, which
  is where Claude Code actually discovers project skills. `decision-expander`
  worked there only because that one machine happened to have it separately
  under `~/.claude/skills/` already; the other four were never discoverable
  by Claude Code at all. `--adapter claude|all` now also vendors into
  `.claude/skills/`, and `install.sh global` now seeds `~/.claude/skills/`.

**Migration limits for existing installs updating to v0.4.0:** `install.sh
update` never overwrites a file you have hand-edited (verified: it reports
`customized — kept`). If your project independently patched in something this
release now ships upstream — a "Completion and decision protocol" section in
`AGENTS.md`/`session_rituals.md`, a hardcoded `doc-health.sh` path exclusion —
`update` will report that file as customized and leave your version in place;
it will not merge the two. Diff your version against the new kit source by
hand and reconcile deliberately, especially for `doc-health.sh`, since the
kit's new mechanism (an optional `.doc-health-ignore` file) is not the same
shape as a hand-added `-path` exclusion. Existing projects without `--adapter
claude` will not retroactively get `.claude/skills/`; re-run `install.sh
<project> --adapter claude` to add it (idempotent, additive only).

**Migration limit for existing installs updating to v0.6.0:** the safe updater
replaces `docs/git_hygiene.md` only when its installed contents still match the
recorded kit baseline. Customized copies are kept and must be reconciled with
the new non-integrated-branch retirement procedure manually. Project-owned
`docs/process/` state remains protected from kit updates.

**DONE (v0.3.0 release)**: circular-frontier guard, release readiness, default official-source
discovery for new installations, and agent-guided source and integration-target
configuration were published as `v0.3.0` on 2026-09-03.

**EXPERIMENTAL (release discovery)**: installed projects check their configured
GitHub Releases source advisory at re-entry, preview a released snapshot, and
apply only safe files after explicit approval. New installations use the
official source by default; legacy snapshots retain a one-time bootstrap limit.

**EXPERIMENTAL (governed reconciliation)**: `governance-gatekeeper` composes the
read-only reviewer and documentation routing into an audit → classification →
single authorization → mechanical batches → validation loop. The advisory
`governance-audit.py` supplies only mechanically verifiable findings. Pulso
field use exposed a recursive frontier ("review the remaining findings") that
had no canonical inventory or closure condition. The kit now requires one
action, exact target, and observable done condition; warnings cannot become
phase work implicitly. The flow remains experimental until this convergence
contract is validated after rollout in a fresh project session.

**DISCARDED (recorded decision)**: optional state MCP — the kit works serverless and fail-open; a server would add operational dependency against portability.

## Recorded decisions

- **Screen workflow ownership (DDR):** the workflow phase list and frontend
  state template establish where screen work fits but own different concerns.
  The recurring design-to-build handoff merits a separate installed playbook
  (G0: source workflow and frontend template; G1: related owners retained;
  G2: reusable operational workflow; G3: indexed playbook and output template,
  linked from the constitution). Keep project-specific briefs with their
  consuming projects.
- **Codex update notice ownership (DDR):** extend the existing Codex adapter;
  its hook delegates to the installed checker instead of adding a second
  release client or an MCP server. README owns setup and migration guidance
  (G0: implementation/tests; G1: existing owner; G2: no split; G3: no new doc).
  The visible notice reflects a check against the recorded installation
  version, not a full integrity audit. An unavailable check never means current.

- **Reconciliation ownership:** extend `governance-gatekeeper` instead of adding
  another skill. `governance-reviewer` audits, `documentation-governance` routes
  owner documents, and the gatekeeper executes only authorized remediation.
- **Convergence before completeness (DDR):** re-entry and reconciliation stop
  after one evidence pass. An undefined findings collection is one state defect,
  not authorization to manufacture an exhaustive inventory. Warnings and
  non-blocking debt do not delay a gate decision.
- **Commit-boundary ownership:** use the constitution and gatekeeper instead of
  a state MCP or Git watcher. This preserves portability and fail-open behavior;
  the human retains authority over every Git state change.
- **Local branch lifecycle ownership:** extend Git hygiene and the existing
  close-session route rather than adding a watcher, script, or new skill. The
  review is read-only and advisory; the human retains deletion authority.
- **Circular-frontier ownership:** extend the current-state template, workflow,
  and advisory governance audit rather than introduce another process document
  or agent. The detector is limited to an observable mutual-reference pattern;
  agents retain judgment for all other frontier quality.
- **Release readiness ownership:** extend `governance-gatekeeper` and the
  source README instead of publishing every commit or adding a release watcher.
  Only approved changes to installed artifacts become release candidates.
- **Update ownership:** GitHub Releases are the authoritative update source.
  Checks are read-only and fail-open; applying a release uses file hashes to
  update unchanged files and report customized files for review.

## Open decisions

- **Codex notice activation:** review/trust the installed hook and observe a
  fresh startup/resume notice in Codex. Script/contract tests alone do not
  establish rendering in the user's desktop interface.

- **Legacy global skill migration:** `install.sh global` remains fail-safe and
  does not overwrite an existing user-level skill. Decide whether a future
  explicit migration command should replace or archive stale global copies;
  project-local `.agents/skills/` plus post-update reconciliation is the current
  mitigation.
- **Plugin packaging:** direct repo-local skills are sufficient for the current
  portable snapshot model. Revisit a Codex plugin only when distribution
  outside checked-in project snapshots has a concrete consumer.
- **Structured state format:** reconciliation currently combines deterministic
  invariant checks with agent judgment over Markdown owner documents. Consider
  machine-readable phase metadata only after field evidence shows recurring
  ambiguity that the current protocol cannot resolve reliably.
- **Agent compatibility evidence:** define what evidence justifies the workflow's
  broad "any new agent" Gate F0 wording before narrowing or claiming it. The
  observed Pulso handoff covers Codex only and does not settle that policy.

## v0.6.4 Release Notes

- `docs/git_hygiene.md`, "Retiring a non-integrated local branch": step 1 adds a
  check for Git LFS files across the full history of the named branch (the Git LFS
  manual says `git lfs ls-files` without a reference scans only the checked-out
  branch, and `--deleted` covers the full history), step 2 requires archiving every
  object found separately (or keeping the branch), and step 3 adds a SHA-256 check
  against the pointer `oid`.
  A bundle alone does not preserve LFS contents, because Git stores only pointer
  files for them; this was reported by the Codex review and not reproduced here.
- Behavior change for agents: an agent following the installed procedure now has
  to run that check and archive or keep, before it can propose deleting a branch.
  Deletion still needs the owner's explicit approval; nothing is enforced by a
  script or hook.
- Migration: none for project-owned files. A consumer that customized
  `docs/git_hygiene.md` keeps its version and must merge the three additions by hand.

## v0.6.3 Release Notes

- `docs/session_rituals.md` gains step 9 of the close ritual and a "Definition of
  done (whole-system check)" section: eight checks (shipped equals said, right CI,
  review of the final commit, a repository-wide sweep before pushing, verified
  replies, reporting what was left open, saying where things stand, saying what was
  not verified) and three working rules.
- Behavior change for agents: after the safe update, an uncustomized consumer's
  session-close routing runs the new checks. Closing work now requires stating
  which of the eight checks were run and which were not, and the three working
  rules apply as written (the one-pull-request-awaiting-integration limit is a
  default the owner can change). The checks are guidance for the agent; no script
  or hook enforces them.
- No script or hook changes.
- Migration: none for project-owned files. The updated ritual reaches consumer
  repositories through the safe update; a consumer that customized
  `docs/session_rituals.md` keeps its version and must merge the new section by hand.

## v0.6.2 Release Notes

- `scripts/doc-health.sh`: a `.doc-health-ignore` entry containing spaces stays
  one path. Before, it was split into several `find` arguments, `find` failed,
  and the script reported "limpio" with exit 0 while skipping every check.
- Repository-root-relative entries now match when the script scans the kit's
  `core/` source layout.
- Compatibility: when the documentation tree cannot be scanned, the script now
  exits 2 (documented next to the existing 0 = clean and 1 = findings). A caller
  that treats any non-zero status as a failed check keeps working.
- Migration: none for project-owned files. The updated script reaches consumer
  repositories through the safe update; a consumer that edited its copy locally
  keeps its version and must merge the change by hand.

## v0.6.1 Release Notes

- The non-integrated branch retirement procedure now requires checking local
  hooks and scripts that depend on the ref, and preserving/testing those guards
  before branch removal.
- Existing customized `docs/git_hygiene.md` files remain protected by safe
  update and require a manual merge of the added guard-dependency guidance.
- No new hook, script, or process is installed by this documentation update.

## v0.6.0 Release Notes

- Git hygiene now documents how to retire an owner-named, non-integrated local
  branch after its history is verified in a private local bundle. It does not
  authorize remote deletion or publication of archived sensitive material.
- Opt-in Codex startup/resume hooks surface the installed checker's result as
  a visible advisory warning. No update is applied automatically.
- Migration: run `bin/install.sh <project> --adapter codex`, review/trust the
  hook, and start or resume a session. Existing Codex adapters receive the new
  files through safe update; existing custom hook configurations need a manual
  merge. Hook trust is required after changes to the hook definition.
- Additive reinstalls retain the recorded installed version and file baselines;
  legacy manifests without a version retain an unknown `0.0.0` baseline.
- Requires a Codex version supporting `SessionStart` and `systemMessage`, a
  trusted project configuration, Git, Python 3, and the installed checker.
  Local Codex CLI `0.162.1` exposes hooks enabled; desktop rendering acceptance
  remains pending user hook trust and a fresh session.
- Existing customized `docs/git_hygiene.md` files are retained by safe update;
  reconcile the new local-bundle retirement guidance manually. Project-owned
  process state is not overwritten.

## v0.5.1 Release Notes

- Fresh installs now state that they contain bootstrap templates and identify
  the required personalization and audit criterion before governed work begins.
- No project-owned file is changed by an update; existing installations require
  no migration.

## v0.3.0 Release Notes

- Adds an advisory governance-audit blocker for a mechanically verifiable
  circular frontier: a Next action only consults `PROJECT_MAP.md` while that
  map declares `CURRENT_STAGE.md` authoritative.
- New installations receive template and workflow guidance that process
  references are context, not an executable frontier.
- Existing installations receive the audit update only when their managed
  `scripts/governance-audit.py` remains uncustomized; project-owned process
  state files remain protected and are not overwritten.

## v0.2.0 Release Notes

- Adds advisory local branch lifecycle hygiene after successful integration.
- New installations discover releases from `gtovar/governance-kit` without
  requiring a user-supplied source argument.
- Agents can configure a missing consumer release source or integration target
  after a single explicit user answer.
- A consumer snapshot without the installed update checker cannot discover this
  release by itself and requires one bootstrap update.

## Origin

Content harvested from the user's projects: email-cleaner (constitution, capabilities, useful-comments, intent_map/flows), ai-governance (R1-R9, fail-open, onboarding), rrhh (quality matrix, doc-health), cfdi_suite (security CI, determinism), claude-obsidian (skills, session hooks), Pulso (F0-F11 workflow, G0-G3 gates, templates). Foundational research: "IA Gobernanza Cognitiva y Cumplimiento de Reglas" (Pulso).
