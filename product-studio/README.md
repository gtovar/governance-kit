# Umbral

Umbral is a local, exploratory implementation of an AI-assisted product
workspace. It brings conversation, project context, decisions, evidence and
work together. It is a standalone proposal; it does not install or modify
`governance-kit` in another repository.

## Current proposal and re-entry

**Objective:** understand what system has been conceived and what really
exists—what it does, which responsibilities it covers, how it relates to
established disciplines, and what boundaries the evidence reveals—before
deciding what it should become or what to build.

**Review checkpoint (2026-11-20):** the user reports completing the three-part
summary in the browser and provisionally approving the composed-system proposal
as a basis for continued exploration. This does not approve the web interface,
the current architecture, or a final product boundary.

**Architecture exploration checkpoint (2026-11-21):** the user agrees that a
direct MCP integration is the preferred candidate to explore for AI-client
access to project context and workflows without browser-driven form filling.
The user wants the Umbral web interface to remain available alongside MCP, with
both paths using the same project state. This does not approve the final storage
architecture or privilege reusing Umbral's existing internals.

**Working proposal:** a human-directed, AI-assisted product-development system.
The AI interprets a request in its project context and may draw on several
relevant disciplines; people retain consequential decisions. Work can move
between discovery, product direction, engineering, assurance and learning
without imposing one lifecycle. Six responsibilities are a useful map, not a
claim that each needs its own product. See [the full case and boundary analysis](#continuation-and-product-direction).
The concise product brief is in [`PRODUCT.md`](PRODUCT.md); it separates
proposed capabilities, the current prototype boundary and unresolved questions.

**What exists:** Umbral is a local prototype for conversation, project context,
decisions, evidence, work, relationships and continuity. It now saves a dated
checkpoint and shows it in project context, handoffs and the cross-project
overview. By default the AI receives only the active project's context. In
conversation mode the person can explicitly select up to 12 other projects and
share only their names, goals, checkpoints and checkpoint dates, up to three
idea titles and up to three open work items; no conversations, decisions,
evidence or folder paths are included. `governance-kit` remains a separate portable engineering-governance
kit; repository, verification, release and outcome tools remain external.

**What the evidence does not establish:** reliable AI conflict handling,
usefulness with real people, whether the responsibilities should be integrated
or split, or that the prototype covers the full product-development system.
Manual API checks cover checkpoint persistence and the portfolio response; the
browser host is unavailable, so the current screens have not been visually
verified.

## Resume a project from Codex

The local MCP server exposes the continuity workflow for one explicitly selected Umbral project. Codex launches Python over stdio. The web server can be offline. Both entry points use the same SQLite database. When using a custom database, use the same absolute `STUDIO_DB` path for both processes.

From the kit root, find the project and register its ID once. Replace PROJECT_ID with the selected ID. Use a distinct MCP registration name for each additional project.

```sh
sqlite3 product-studio/.local/studio.sqlite3 'SELECT id, name FROM projects'
codex mcp add umbral -- python3 "$PWD/product-studio/umbral_mcp.py" --project PROJECT_ID
```

In a fresh Codex session ask “Use Umbral to resume my project and suggest what to do next.” The registration selects the starting project for each new session. Ask to open an existing project by name or explicitly create a new one with its background and goal. The selected project applies to subsequent calls in that session. The client calls `resume_project`, interprets the same perspective catalogue and context that the web uses, and can call `draft_checkpoint` to preview an update. Review the project name and text. After your approval the client calls `save_checkpoint` with the draft ID. Reload the project in the web UI to read the saved checkpoint.

Drafts live in the running MCP process. Reconnect or edit project data and the client must prepare a new draft. The server binds each save to the exact preview and checks the project revision. The client is responsible for collecting the person's approval.

### Implementation handoff

Entry point: `umbral_mcp.py`. Shared context and web reader: `server.py` functions `assistant_prompt` and `project_data`. The MCP runtime uses the Python standard library. A walkthrough using the MCP SDK client installed in Email Cleaner negotiated stdio, discovered the tools, read context, drafted and saved on a temporary copy of the database. The web application's project reader returned the saved text. The next product decision is which additional web workflow merits CLI access. The host can open or create a named project, read shared domain guidance for a natural-language request, save a discussion turn on request, and manage its checkpoint.

## Run

```bash
python3 product-studio/server.py
```

Open <http://127.0.0.1:8765>. The server binds to loopback only. Project data is
stored in `product-studio/.local/studio.sqlite3`. Use `--port` to choose another
local port, and `STUDIO_DB` to choose an alternate SQLite file.

## Synthetic examples

Two optional importable projects make the prototype's product and continuity
ideas easier to inspect:

- [`turnos-sin-incertidumbre.json`](examples/turnos-sin-incertidumbre.json)
  connects a product goal, uncertain evidence, a decision, open work and a
  saved conversation.
- [`agenda-de-talleres.json`](examples/agenda-de-talleres.json) is a separate
  project for inspecting the multi-project overview and opt-in summary sharing.

Both are explicitly fictional. The interview counts and assistant messages are
invented, not customer research, model output, or evidence that the proposed
workflow is useful. In Umbral choose “Compartir o respaldar” → “Importar
respaldo” for each file. Import creates separate projects and preserves existing
local projects. Do not treat either example as a validated product decision.

### Suggested review path

1. Open **Visión propuesta** and use its three short screens to orient yourself.
   They explain the proposal, distinguish Umbral from governance-kit and
   external tools, and name what remains undecided. Open the long analysis only
   if you want the discipline map and detailed examples. This view requires no
   AI request.
2. Open **Proyectos** to see the two projects summarized side by side; open
   each separately to inspect its records and saved conversation.
3. In **Turnos sin incertidumbre · ejemplo**, open **Conversación** and expand
   **Incluir contexto de otros proyectos**. Select **Agenda de talleres ·
   ejemplo** and expand **Ver datos incluidos** to inspect the proposed sharing
   boundary without sending a request.
4. The expanded preview uses the latest portfolio summary loaded by the app.
   The server recomputes the selected summary if a chat request is sent; that
   request sends the active project context and selected summary to Codex, which
   may use a remote model. You can inspect the proposal without sending it.

This is a source-based walkthrough. The browser host has not been available to
confirm its rendered screens or navigation.

Each project can record an optional product goal. Work items can be reordered
explicitly; their order is a working choice by the person, not a claim that the
priority is validated or that a Scrum Product Backlog exists. The goal and
ordering are included in the AI context, handoff and backups. A project can also
keep an editable continuity checkpoint: what is in progress, what is understood,
and one next action. It is a human-authored snapshot, not an enforced workflow;
it has a last-updated timestamp. The checkpoint date and timestamps for included
records and recent messages are passed to the AI. Prompt guidance tells the
model how to handle later explicit user direction and unresolved record
conflicts; that behavior has not been verified. A timestamp does not establish
truth, and the AI cannot save or replace the checkpoint itself.

“Compartir o respaldar” exports a Markdown handoff for another person or agent,
or a JSON backup with the complete saved conversation, records and links when
the project is within the supported limits: 5 MB, 1,000 records, 2,000 messages
and 4,000 links. Export refuses to download a partial backup when a limit is
exceeded. Import accepts the same limits and creates a separate project without
overwriting existing projects. Local folder paths and governance-kit settings
are omitted from exports and reset on import. The Markdown handoff contains only
the last 12 messages, shows update timestamps for the checkpoint, included
records and messages, and labels model outputs as unverified; review it before
sharing. Imported content remains untrusted data.

“Proyectos e ideas” is a read-only overview of project goals, recent activity,
the saved checkpoint and its date, up to three saved ideas, and up to three open
work items in each project's person-chosen order. It does not expose
conversation excerpts, connect records between projects, or recommend
priorities. It currently loads every project and has no pagination. “Visión propuesta” describes the larger system hypothesis
and distinguishes current pieces from capabilities that remain outside this
prototype. Neither screen is a validated product specification.

## AI conversation

The conversation invokes the locally installed `codex` CLI using the signed-in
account. The project name, description, folder path, up to 80 records, the last
30 messages, up to six older messages selected by keyword overlap, and the new
message are sent to Codex. Matching records and up to 20 ordered work items are
considered ahead of other recent records. Keyword matching is not semantic search
and can miss relevant context.
This may use a remote model. If an existing project folder is configured,
Codex can inspect its files and may send relevant content to the model. In
conversation mode the sandbox is read-only. In work mode, explicitly selected
before sending a request, Codex uses a workspace-write sandbox and can modify
the configured folder. The model does not automatically turn suggestions into
saved records or links. “Encontrar lo importante” asks the model for up to six
proposed context items, decisions, evidence items or tasks, and up to twelve
relationships between those proposals or existing project records. The person
reviews each record and relationship separately, including its rationale, and
selects what to save. Invalid or unselected proposals are never saved. A saved
link rationale is carried into backups and handoffs; it records why the AI
proposed the link, not proof that the relationship is true. The model sees at
most the same recent conversation and record window as normal chat.
The project record is saved locally even if the AI request fails. Existing local
Codex authentication and network access are required.

The “Mapa del sistema” view exposes the recovered 16-capability inventory, the
six-domain responsibility proposal, and per-capability file evidence from
governance-kit HEAD `4579a49`. The assistant receives the same map as explicitly
non-binding context, with instructions not to force a classification or infer
modules from it. File evidence is a static inspection, not proof of behavior in
every consumer project. “Visión propuesta” is a separate, non-binding concept
for a product-development system that composes product work, governance-kit,
and specialist tools; it does not assert that those pieces are integrated.

Each project can optionally enable governance-kit as a reference. When enabled,
the current contents of this checkout's `core/AGENTS.md` are sent to Codex with
each request as explicitly selected guidance. This does not install the kit,
run its scripts, enforce its controls, or verify that the model followed it.
The configured project can have its own instructions, so conflicts require
human judgment. The reference is off by default and can be turned off again.

“Buscar” searches saved messages and records within the selected project using
case- and accent-insensitive word matching. It does not search files or the web.

Records in the same project can be linked as related, supported by, implements,
or verifies. Both sides display the relationship; removing a link preserves both
records. The AI receives links between records included in its context and may
receive a linked record when its counterpart matches the current message. A
person can create a link directly or approve an AI proposal. A link and its
rationale are recorded relationships, not proof that the evidence is true.

Only one AI request for a project or its configured folder can run at a time
inside one Umbral server process. This is not a cross-process or cross-machine
lock; other tools can still change the same files. If an agent request in work
mode fails after it starts, it may have already changed files. Review them
before retrying.

In conversation mode the user may explicitly enable live web search per message.
Codex can then send search queries related to the request to its search provider.
Search is disabled in work mode. The references catalogue contains pointers, not
automatically downloaded documents; the assistant is instructed not to claim
it consulted a source without doing so.

The app does not presently install the governance kit, orchestrate multiple
agents, automatically research external sources without the search option, or
verify real-world outcomes. Its domain categories are working
labels, not a claim to implement complete professional disciplines or Scrum.
The local service is designed for one person on a trusted computer, not for
public hosting or multi-user access.

## Validation

```bash
python3 -m unittest discover -s product-studio/tests -v
node --test product-studio/tests/test_handoff.cjs
```

## Continuation and product direction

### User's stated objective

> “Queremos entender qué sistema hemos concebido y qué parte existe realmente: qué hace, qué responsabilidades abarca, cómo se relaciona con disciplinas conocidas y qué límites o posibles separaciones revela la evidencia, antes de decidir qué debería ser o qué construir.”

The user later asked to explore a hypothetical **AI-assisted product development
system**: a person can start with an idea and get help across product direction,
discovery, design, planning, software development, quality and ongoing learning.
The conversation also describes a solo builder losing context or decisions,
skipping relevant work, and struggling to keep consistent practices across
projects and collaborators. Treat that as the user's problem hypothesis, not a
validated user need or permanent product requirement.
The work need not follow one fixed linear process. AI should use context to
recognize what kind of help is relevant, while established disciplines and
methods provide reference points. Governance-kit is one possible supporting
component, not the assumed whole product. The user explicitly described these
thoughts as exploratory, not permanent requirements or a constitution.

The conversation export has now been recovered. It identifies 16 historical
capabilities and separately proposes six overlapping responsibility domains;
it does not identify 16 domains. The capability inventory came from multiple
projects. The map now points each capability at files in governance-kit HEAD
`4579a49`; this is a static evidence map, not proof that every installed
consumer executes those mechanisms. The six-domain kit-presence ratings remain
the conversation's point-in-time analysis. Neither list is an approved
architecture, and neither implies one product/module per capability.

### Current interpretation

Umbral is a working local experiment used to make the product idea concrete.
It combines a flexible conversation with persistent, editable project context
and leaves consequential persistence of AI-suggested records to the person.
The prototype currently covers a portion of continuity, context management,
lightweight work organization, explicit research, and optional governance
guidance. These are implemented capabilities, not proof that the overall
problem or product definition is correct.

Keep these distinctions explicit in future work:

- **Fact:** implementation claims below are tied to code inspection or named
  checks. Passing source or data-path checks do not establish user value or
  consistent model behavior.
- **Hypothesis:** a conversational workspace with records and AI-mediated
  routing could support work across several product-development disciplines.
- **Pending discovery:** the user's intended end-to-end outcome, the actual
  domain taxonomy (including the “16”), the external standards or sources to
  use, and whether Umbral should remain one workspace or be divided into
  products/modules.
- **Risk:** broadening the prototype before those boundaries are understood
  could turn a useful product-level problem into an arbitrary feature list.

Treat the app as an experiment and keep the portable governance kit separate
unless the user decides on a relationship. Nothing in this description
advances a governance-kit roadmap phase.

### What is implemented and what is evidenced

- **Project continuity:** locally saved conversations, editable typed records,
  project goal, record relationships, keyword search, Markdown handoff, and
  JSON backup/import. Automated integration coverage includes isolation,
  editing, relationships, search, handoff-related behavior and import round
  trips. A cross-project overview shows each project's goal, recent activity,
  saved ideas and open work while retaining separate project contexts.
- **AI assistance:** actual Codex CLI invocation in read-only conversation mode
  and explicitly selected workspace-write mode; bounded project context;
  optional live search in conversation mode; optional governance-kit guidance;
  and model-proposed records that are saved only after a person selects them.
  Automated tests check mode selection, context delivery, failure handling,
  opt-in behavior and proposal persistence rules. Proposed record relationships
  display endpoints and rationale and are saved only after human selection.
  Prompt guidance asks the assistant to explain relevant perspectives and
  material uncertainty when useful; this behavior is not guaranteed or
  independently verified.
- **Work ordering:** the person can set a project goal and reorder tasks; both
  enter AI context and handoffs. This is not evidence of Scrum or a validated
  prioritization method.
- **Continuity checkpoint:** a human-authored project snapshot now has a
  dedicated field, appears in the project context panel, enters AI context, and
  travels through Markdown handoff and JSON backup/import. The prompt instructs
  the assistant to treat it as potentially stale and surface unresolved
  conflicts; it may suggest a refresh but cannot save one. Model behavior is
  unverified. A manual API check with a
  disposable database confirmed create → save → reopen → backup/import
  preserves the checkpoint text and timestamp. Browser presentation and actual
  AI conflict handling remain unverified.
- **System model:** Umbral displays and passes the recovered capability and
  responsibility map to the assistant with provenance and non-binding limits.
  Its separate “Visión propuesta” view presents a provisional composed-system
  concept and a non-linear interaction pattern, distinguishing Umbral,
  governance-kit and external tools. It does not validate the old inventory or
  choose the product boundary.
- **Product-system proposal:** the interface describes a composed system in
  which Umbral carries product context, governance-kit supplies portable
  engineering guidance, and external tools support execution and outcomes.
  The interaction points are unnumbered and explicitly non-sequential, so the
  visual model does not suggest a new mandated process.
  A six-part discipline map now links each responsibility to established
  practices, current pieces and observed limits; its sources remain pointers,
  not claims of automatic consultation. Its lifecycle card uses ISO/IEC/IEEE
  12207:2026's explicit non-prescription of one life-cycle model, marks
  29148:2018 as current while its revision is in development, and cites NASA's
  active NPR 7123.1D rather than the obsolete C edition.
  It now also describes continuity across sessions and agents, distinguishing
  the saved checkpoint from prompt-only conflict guidance, and traces the
  second-idea decision without claiming that Umbral implements cross-project
  impact records. This is a provisional concept, not implemented coordination
  or an approved architecture.
- **Parallel projects:** a bounded, read-only overview summarizes goals, recent
  activity, checkpoints with their update dates, saved ideas and open work. It
  preserves each project's chosen task order and does not rank projects or route
  ideas. A manual API check confirmed the portfolio bootstrap includes the
  saved checkpoint and timestamp; card rendering and navigation have not been
  exercised in a browser.
- **Selected cross-project context:** in conversation mode, the person can
  explicitly choose up to 12 projects; the prompt receives only name, goal,
  checkpoint and bounded idea/open-work summaries. Each choice expands to show
  those exact fields before sending. The server recomputes summaries when the
  request arrives; the preview reflects the most recently loaded portfolio and
  can lag changes made outside this app session. Work mode rejects this
  context. The server and interface now contain this path, but it has not been
  runtime-verified; the rendered explanation and any model comparison remain
  unverified.
- **Local safeguards:** loopback-only service, project/folder request
  serialization within one server process, and mutation checks. These do not
  constitute multi-user security, cross-process locking or independent
  verification of model behavior.
- **Evidence from the current checkout:** relationship proposals and project
  trace view were covered by 27 passing Python integration tests and 8 passing
  Node UI and handoff tests in the prior slice. The cross-project overview,
  conceptual-view screen and continuity checkpoint were implemented afterward.
  Manual API checks with disposable databases confirmed checkpoint text and
  timestamp survive save, reopen and backup/import, and the portfolio bootstrap
  returns those fields. The UI and model conflict behavior have not been
  verified. The latest source checks
  confirm JavaScript/Python syntax, JSON validity, document health, and a clean
  whitespace diff; they do not exercise the runtime. No usefulness with real
  users has been established.

### Illustrative end-to-end case

This case comes from the person's description: an individual starts developing
a software product with AI, and another product idea appears while the first
one is still underway. It is not a real customer case, and it does not assert
that a particular product opportunity has been validated. The case reveals
crossing responsibilities; it does not prescribe a sequence that every request
must follow.

| Transition and actors | Input → decision → output/evidence | governance-kit today | Umbral today | Gap and relevant reference |
| --- | --- | --- | --- | --- |
| **1. Express a need** — person and AI | Person describes a problem or idea. AI helps clarify who has the problem, what is known, and which assumptions need evidence. Person decides whether to continue exploring. Output: a need statement and evidence or explicit unknowns. | Its development phases and instructions can guide a consumer project; the kit does not discover product needs or choose opportunities. | Conversation, product-goal field, and idea/evidence records exist. The app does not distinguish a user need from a proposed solution or require research. | No validated user outcome exists in this case. GOV.UK discovery guidance is a reference for researching needs and assumptions, not a universal mandate. ([User needs](https://www.gov.uk/service-manual/service-standard/point-1-understand-user-needs), [discovery](https://www.gov.uk/service-manual/agile-delivery/how-the-discovery-phase-works)) |
| **2. Choose a product outcome** — person decides; AI analyzes | Need and evidence → person chooses an outcome and a boundary for the current product goal. Output: goal, decision, alternatives considered, and evidence or rationale. | Decision authority, ADR/DDR policy, and decision-expander support decision governance. They do not supply product strategy or portfolio prioritization. | Product goal and decision records can be saved and linked manually. The app does not require an evidence-backed approval or compare goals across projects. | Direction belongs to a product decision; governance can define who decides and how the decision is recorded. Scrum's Product Goal is one framework-specific reference, not an implied Umbral requirement. ([Scrum Guide](https://scrumguides.org/docs/scrumguide/v2020/2020-Scrum-Guide-US.pdf)) |
| **3. Define a change** — person owns acceptance; AI drafts | Chosen outcome → identify a product change and observable acceptance conditions → requirement/change record linked to the goal and supporting evidence. Person approves the intended behavior. | The kit has process and story templates plus requirements to record certain decisions; it does not establish a single, enforced need-to-requirement trace for all consumer work. | Ideas, evidence, decisions, and tasks can be related. There is no distinct requirement or acceptance-criteria type. | A verifiable link from outcome to change is missing. NASA lifecycle guidance illustrates requirements traceability, change control, and separate verification/validation; its project artifacts are not imposed here. ([SWE-019](https://swehb.nasa.gov/spaces/7150/pages/16449735/SWE-019%2B-%2BSoftware%2BLife%2BCycle), [NPR 7123.1D](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7123_001D_&page_name=Chapter3)) |
| **4. Organize current work** — person chooses policy; AI helps assess | Approved change, available context, dependencies, and other work → person chooses what to do now and how to manage flow → ordered work with ownership and any explicit policy. | F0–F11 phases, state templates, and work/story templates support a consumer's process. The kit is not a shared backlog or multi-product portfolio. | Person creates and reorders tasks. The overview now shows open work across projects and preserves each project's chosen task order; there are still no owners, dependencies, work-in-progress limits, or shared capacity view. | Work ordering alone is not Scrum or Kanban. Scrum describes a Product Backlog and commitments; Kanban describes visualizing and managing flow. Neither defines what the second idea is worth. ([Scrum Guide](https://scrumguides.org/docs/scrumguide/v2020/2020-Scrum-Guide-US.pdf), [Kanban Guide](https://kanban.university/wp-content/uploads/2026/11/The-Official-Guide-to-the-Kanban-Method-v2.1-11.26.pdf)) |
| **5. Change software** — person authorizes; AI/engineer executes | Selected task, accepted change description, repository state, and permissions → person explicitly authorizes work; agent edits within its actual sandbox → source change and reviewable diff. | Once installed, instructions, skills, adapters, hooks, and scripts guide and check some repository work. The kit does not itself edit or coordinate code. | Person can select Codex work mode and configure a folder. Umbral does not show a Git diff or independently guarantee the agent's full filesystem boundary. | Execution authority, file access, and change provenance need direct evidence. NIST SSDF supplies secure-development practices that can overlay different lifecycles; it does not choose the product or agent. ([NIST SP 800-218](https://csrc.nist.gov/pubs/sp/800/218/final)) |
| **6. Verify and accept** — agent produces evidence; person accepts | Source change and criteria → checks establish whether specified behavior works; person judges whether the change addresses the need and accepts or returns it. Output: test/review evidence, acceptance decision, unresolved risks. | Test strategy, audits, reviewer definitions, and hooks exist. Their activation and blocking behavior vary by consumer and do not establish user validation. | Codex can report work and checks. Umbral neither runs checks independently nor requires evidence before a task can be marked done. | Verification (meets specification) and validation (serves intended use) are different. Neither project's current evidence proves both for this example. ([NASA NPR 7123.1D](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7123_001D_&page_name=Chapter3)) |
| **7. Release and observe use** — person/team operates; users provide signals | Accepted change → release through an external process → observe service behavior and user feedback against the chosen outcome. Output: release reference, measures, feedback, incidents, or an explicit absence of evidence. | Git hygiene, close rituals, and learning capture support project practice. The kit has no integrated deployment or product analytics. | Conversation and evidence records persist locally. Umbral has no deployment, telemetry, or user-outcome measurement. | A completed code change does not prove a useful product result. DORA distinguishes delivery performance and stability from customer feedback; both are needed to understand different parts of the result. ([DORA metrics](https://dora.dev/guides/dora-metrics/), [customer feedback](https://dora.dev/capabilities/customer-feedback/)) |
| **8. Handle the second idea** — person decides; AI compares impact | New idea and current goal/work/evidence → person decides whether it is discovery for the current product, another candidate in the same product, or a separate product/project. Output: a recorded decision and explicit effect on current commitments. | A consumer project can record scope and phases; the kit does not compare portfolios or decide whether to stop, defer, or split work. | A second project can be created. The overview shows goals, activity, ideas and open work together, but has no cross-project links, dependency map, shared capacity or recorded impact decision. By default the AI sees only the active project; the person can explicitly share compact summaries of selected other projects in conversation mode. | Visibility improves, but the app cannot decide where an idea belongs or protect commitments through a recorded trade-off. The opt-in summary-sharing path is implemented in conversation mode, but it does not decide where an idea belongs, create a cross-project link, or record resulting commitment changes; runtime and usefulness remain unverified. Scrum's Product Goal rule applies within Scrum; Kanban's flow policies help manage WIP. Neither determines which product idea should win. ([Scrum Guide](https://scrumguides.org/docs/scrumguide/v2020/2020-Scrum-Guide-US.pdf), [Kanban Guide](https://kanban.university/wp-content/uploads/2026/11/The-Official-Guide-to-the-Kanban-Method-v2.1-11.26.pdf)) |
| **9. Feed evidence back** — person and AI revisit discovery | Observed use, outcomes, and new idea decisions → update assumptions, goals, risks, or work → revised evidence and next decision. The loop can reopen earlier questions; it is not restricted to moving forward. | Learning capture can preserve lessons; it does not link operational measures to a product goal automatically. | Person can add evidence and continue a conversation, but there is no structured goal-to-outcome measure or automatic feedback ingestion. | The trace ends at a gap: there is no verified chain from need → goal → change → verification/acceptance → released outcome → learning in either piece. The broader system would need to preserve this relationship somehow; whether it does that in one app, multiple tools, or human practice remains undecided. |

**Continuity across interruptions:** the conversation export repeatedly surfaced
the risk of losing the current objective and next move across sessions or agents.
The kit's close-session convention uses a factual snapshot and one next action;
Umbral now has an optional, human-authored project checkpoint that travels in
AI context and handoffs. This makes the state visible without enforcing a
session ritual. It is timestamped; the assistant receives timestamps for the
checkpoint, recent messages and saved records. It is instructed to follow a
later explicit user direction in the current response, but to expose unresolved
record conflicts instead of choosing by date alone. Dates cannot resolve whether
a newer statement is true, and model behavior is not verified.
Whether the checkpoint stays accurate in actual use, and whether it needs
structured fields or can remain a short note, has not been observed.

**Illustrative re-entry case (hypothesis):** a checkpoint says the current goal
is to assess need A and the next action is to validate assumption A1. In a later
message, the person explicitly decides to stop exploring need A and investigate
need B. On resumption, the assistant should follow the person's latest explicit
direction for the current response and point out that the saved checkpoint is
older and may need a human update. If a recent record merely disagrees without a
clear superseding decision, it should show both claims and leave the conflict
open. This behavior is specified in prompt guidance only; it has not been
verified in runtime use.

**Cross-project AI-context boundary (verified in source):** by default,
`assistant_prompt` builds its payload from the active project only. In
conversation mode, the person can explicitly select up to twelve other projects;
the server then adds only their names, goals, checkpoints with dates, up to
three idea titles and up to three open work items. Each choice can be expanded
to preview those fields. The server recomputes summaries on send; the preview
reflects the most recently loaded portfolio and may lag changes outside this
app session. It omits conversations, decisions, evidence, descriptions and
workspace paths. The UI makes this opt-in; work mode rejects this context. This
gives the AI limited material for comparing ideas, but does not let it determine
whether projects belong together or write a cross-project decision. Source-level
implementation is present; this feature's runtime behavior, privacy usefulness
and model output remain unverified.

**Trace result:** governance-kit contributes portable rules, process guidance,
and partial execution and assurance. Umbral contributes a local human–AI
workspace with memory, decisions, task ordering, and optional code work. Neither
currently coordinates the full chain. The second idea exposes a separate
portfolio/change-of-direction responsibility. Umbral now makes parallel goals
and open work visible, but neither piece records the cross-project decision or
its effect on commitments. These are observed boundaries of the two current
pieces, not a conclusion that they must become separate products.

**Nonlinear behavior:** new evidence can return the work to need discovery;
acceptance can send a change back to implementation; and a new idea can trigger
a direction decision while existing work remains open. The case does not turn
these loops into mandatory stages or adopt a single framework. Any routing of
one request across several disciplines remains an AI judgment supported by
context and visible human decisions.

### Responsibility and system-boundary synthesis

| Responsibility | Established perspective | What exists in the current pieces | Evidence-based boundary |
| --- | --- | --- | --- |
| Product direction and discovery | GOV.UK user-needs and discovery guidance; Scrum Product Goal as one framework-specific example | Umbral supports conversation, a person-authored product goal, decisions and evidence records. governance-kit governs project work but does not choose product opportunities. | Product outcomes and opportunity choices belong to a product decision. The tools can preserve analysis and evidence; neither can validate demand from this example. ([GOV.UK user needs](https://www.gov.uk/service-manual/service-standard/point-1-understand-user-needs), [Scrum Guide](https://scrumguides.org/docs/scrumguide/v2020/2020-Scrum-Guide-US.pdf)) |
| Work and flow management | Scrum product/backlog accountabilities and Kanban flow management | Umbral stores ordered tasks per project and now shows open work across projects. The kit describes lifecycle phases and work records for consumer projects. | Neither task ordering nor a project overview means Scrum, Kanban, shared capacity management, or portfolio governance. Those remain choices for a real context. ([Scrum Guide](https://scrumguides.org/docs/scrumguide/v2020/2020-Scrum-Guide-US.pdf), [Kanban Guide](https://kanban.university/wp-content/uploads/2026/11/The-Official-Guide-to-the-Kanban-Method-v2.1-11.26.pdf)) |
| Requirements, change and lifecycle | NASA software lifecycle and traceability practices | The kit supplies phases, templates, and instructions for consumer repositories. Umbral links general records but has no distinct requirement or acceptance contract. | Lifecycle-specific engineering controls may be applied by the engineering environment; Umbral currently preserves intent and conversation but does not control the change lifecycle. ([NASA software lifecycle](https://swehb.nasa.gov/spaces/7150/pages/16449735/SWE-019%2B-%2BSoftware%2BLife%2BCycle)) |
| Governance and authority | ISO/IEC 38500 governance concepts | governance-kit is the clearest current carrier: portable authority rules, precedence, process, and checks. Umbral can optionally pass the kit constitution as guidance. | Governance can be a reusable layer across product work. Optional prompt guidance does not enforce governance, and the full ISO normative text was not reviewed. ([ISO public summary](https://www.iso.org/standard/62816.html)) |
| Software and AI risk | NIST SSDF and NIST AI RMF | The kit has partial software-development controls. Umbral uses Codex with explicit conversation/work modes and bounded, local project context. | Security and AI-risk practices cross product and engineering work; the current pieces do not provide a complete risk-management system or independent enforcement. ([NIST SSDF](https://csrc.nist.gov/pubs/sp/800/218/final), [NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework)) |
| Assurance, release and learning | NASA verification/validation; DORA delivery and customer-feedback capabilities | The kit has test/review guidance and learning capture. Umbral can store evidence and relationships. Neither observes real deployment or product outcomes here. | Verification, acceptance, release operation and user-outcome learning are distinct responsibilities. The system needs connections to the relevant external tools and people; the current prototype does not supply them. ([NASA lifecycle](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7123_001D_&page_name=Chapter3), [DORA metrics](https://dora.dev/guides/dora-metrics/), [DORA customer feedback](https://dora.dev/capabilities/customer-feedback/)) |

**Inference from these boundaries:** these disciplines describe complementary
responsibilities and controls, not a single replacement methodology. A system
can interpret a request across them without forcing every request through the
same steps. The AI can explain which perspectives appear relevant and what is
uncertain; the person retains product goals, priority, scope, and authorization
for consequential work. This is a proposed operating principle, not verified
behavior of the current prototype.

**Boundary options:** one integrated product application could reduce context
switching but risks swallowing specialist work and turning one workflow into a
new methodology. Separate applications per responsibility could preserve
specialization but fragment the product thread and repeat context. The current
evidence best supports a composed system: a product workspace for conversation,
context, decisions, work, and traceability; governance-kit as an optional,
portable set of engineering rules and controls; and external tools and people
for repository execution, verification, release, and outcome observation. Keep
the proposed workspace and kit distinct until evidence shows a concrete
integration need. This is a reversible recommendation, not an approved product
architecture.

### Proposed operating concept

The proposal is a **system for developing software products with AI support**.
It coordinates the person, an AI collaborator, durable project context, and
specialist tools. It does not claim to replace Scrum, Kanban, software
engineering lifecycle practices, product discovery, governance, or assurance.

```mermaid
flowchart LR
    P[Person: goals, scope, priority, authorization, acceptance]
    AI[AI collaborator: interpret requests, combine relevant perspectives, explain uncertainty]
    C[Project context: needs, goals, decisions, evidence, work, links]
    S[Established disciplines and standards: relevant guidance, not a fixed route]
    T[Specialist tools: repository, tests, security, release, product signals]
    G[Portable governance-kit: project rules and checks]
    P <--> AI
    AI <--> C
    AI <--> S
    P -->|authorizes selected action| T
    G -. guides selected engineering work .-> T
    T -->|changes and observed evidence| C
    C -->|history and open questions| AI
```

The AI's role is interpretive rather than a deterministic domain router: a
request can draw on several perspectives, and the prompt now asks the assistant
to briefly explain relevant perspectives and material uncertainty when that
helps. This prompt guidance does not guarantee consistent behavior. The person
can correct the assistant's reading. Conversation
can branch or return to earlier decisions. Persistent records, priority
changes, code edits, and acceptance remain explicit human choices. Standards
are consulted when relevant and their use is disclosed; listing a reference is
not evidence that its source was read or followed.

**Proposed authority boundary:** the AI interprets, compares, and drafts; the
person chooses product direction, scope, priority, persistence, authorization,
and acceptance; specialist tools execute authorized changes or produce
verification and operational evidence. An AI answer is not itself research,
saved context, a verified code change, or proof of a product outcome. This is a
design hypothesis. The current prompt distinguishes these roles in some cases,
but the prototype does not enforce a complete authority model.

**What this concept does not yet establish:** whether users need this product,
which responsibilities should share a product boundary, what context must be
retained, how much routing explanation is useful, or what evidence should be
required for an action. Those remain discovery questions. The current app is
only a partial embodiment of the concept.

The sourced comparison of product discovery, Scrum, Kanban, software lifecycle,
security, governance and assurance is in
[`reports/Estándares para producto con IA.md`](../reports/Est%C3%A1ndares%20para%20producto%20con%20IA.md).
It distinguishes source claims, inference, current implementation and open
product decisions. The public ISO summary was available; the complete
normative ISO text was not reviewed.

### Cross-project overview decision expansion

This follows the prior discovery of a second idea arriving while work on one
product is underway. It is an experiment in keeping threads visible, not a
decision to adopt portfolio management.

1. **Context omitted:** the person needs to see goals and recent work together,
   while each project's conversation and records remain independent.
2. **Real constraints:** Umbral stores projects separately and lists them in a
   selector. No cross-project relationships, shared capacity or portfolio
   policy exist.
3. **Unverified assumptions:** an overview may help the person remember and
   revisit a second idea; it has not been tested with the person or multiple
   real projects.
4. **Native capabilities:** the current project list and stored project goals
   already support separate workspaces and direct navigation.
5. **Composition:** read-only summaries of goals, ideas, open work and recent
   activity can be composed from existing records without merging contexts.
6. **Real limits:** the app cannot tell whether two ideas belong to one product,
   compare their value, or determine what should be paused or prioritized.
7. **Alternatives:** keep only the selector; add a portfolio method and shared
   priorities; or show a neutral overview that links to separate projects.
8. **Cost of not exploring:** a new idea can remain out of sight or silently
   displace existing work. **Cost of overestimating:** a summary could appear to
   recommend a priority or imply a relationship that was never recorded.
9. **Minimum check:** with two projects, confirm the overview shows each goal,
   recent activity, open work and saved ideas, and that opening either project
   preserves its existing conversation and context.
10. **Recommendation:** implement the neutral, read-only overview using current
    project data. Show no cross-project links, scores or priority ordering;
    preserve the existing per-project work order. Treat usefulness and the
    correct boundary between projects as unvalidated hypotheses.

- **Status:** implemented in the local experiment; runtime and visual behavior
  remain unverified.
- **Out of scope:** project merging, idea routing, portfolio prioritization,
  shared capacity planning or an imposed lifecycle.

The **Proyectos e ideas** view shows goal, recent activity, saved ideas and
open work for each project. The service keeps per-project data separate and
returns a bounded summary; the view links into the chosen project's existing
conversation. Open work is listed in its saved task order. The feature does not
connect ideas across projects, recommend where an idea belongs, or compare
project value. Runtime and visual behavior have not been verified.

### Decision record: AI-proposed relationships

This is a reversible prototype decision, not a permanent product requirement.

1. **What exists:** conversations can produce candidate records; people can
   manually link saved records using four relations; links accompany selected
   context to the assistant.
2. **Interpretation:** the system should help recognize relationships across
   disciplines and preserve useful context without turning every request into a
   fixed sequence.
3. **Potentially wrong assumption:** the history may not contain enough
   evidence to justify a relationship; an AI rationale is not proof.
4. **Omitted variable:** whether a relationship belongs between two existing
   records, a new proposed record and existing context, or two proposals from
   one conversation.
5. **Available capability:** the model already proposes typed records for
   human review, and the database already stores user-approved typed links.
6. **Real limit:** model-suggested relationships can be incomplete or wrong;
   automatic persistence would blur inference and fact.
7. **Alternatives:** keep link creation manual; add optional AI-proposed links
   to the existing review; or introduce a first-class mandatory lifecycle with
   states and gates.
8. **Risk:** the mandatory lifecycle could invent a workflow before the
   product boundaries are understood. Optional links could still make weak
   connections look authoritative if their provenance is hidden.
9. **Smallest useful check:** exercise a conversation that yields an idea or
   decision, supporting evidence, and a work item; check the proposed links,
   inspect their rationale, and ensure nothing persists until selected.
10. **Recommendation:** implement optional, AI-proposed relationships inside
    the existing “Encontrar lo importante” review. Preserve the current
    relation vocabulary and database model. Save the link's proposal rationale
    with it; let the person accept or reject each link independently. Do not
    require a lifecycle stage, change project's priorities, or create a new
    product boundary.

**Prototype acceptance:** the assistant may propose no links; any proposal must
refer only to existing records or records it proposed in this conversation,
show both endpoints, relation type and rationale, and remain unsaved until the
person selects it. Invalid, duplicate, cross-project or unselected endpoints
must create no link. Export/import and handoff must preserve accepted link
rationales. This tests this local interaction; it does not establish that the
broader product-system boundary is correct.

**Implementation status:** this relationship-proposal slice is implemented.
Current checks cover explicit selection, existing and proposed endpoints,
atomic rejection, rationale persistence, migration and import round trips.
The project trace view is also implemented: it shows directed relationships,
their rationale, and records without links. The current interface has not been
visually checked in a browser in this environment.

### Next frontier

- **Action:** define the read/propose/approve/save boundary for a direct MCP
  continuity flow and compare local stdio with remote HTTP, and project-local
  with multi-project access. Use the Trama restart and cross-session
  continuity scenarios to check whether that candidate fits. Review the deeper
  web screens only if they provide evidence relevant to those requirements.
- **Target:** `product-studio/static/app.js`, `product-studio/static/index.html`,
  `product-studio/static/style.css`, and the chat-context assembly in
  `product-studio/server.py`.
- **Done when:** both views display at desktop and mobile widths; project
  navigation preserves separate conversations and records; the optional
  selector is off by default, works only in conversation mode, shows the fields
  that will be shared, and sends only those summary fields for selected
  projects. Confirm the preview's latest-loaded caveat is understandable.
- **Reason:** the user has provisionally approved direct MCP as the candidate
  to explore, but host compatibility, data ownership, tool permissions and
  multi-project boundaries remain open. This does not settle whether MCP is
  sufficient or whether web/CLI/IDE interfaces are also needed. The guided
  proposal entry and deeper web screens have not been fully reviewed in a
  browser or exercised in a live AI conversation.
  Automated checks from the earlier
  slice do not prove their current
  runtime or visual behavior. The current session's
  browser host reports unavailable on repeated checks; source review found and
  corrected a project-selector synchronization defect, added navigation state
  for assistive technology, and expanded the proposed interaction pattern, but
  none of these changes is visually verified.

### Known limits and unanswered work

- Context is bounded (up to 80 records, 30 recent messages, and 6 older
  keyword-matched messages); keyword retrieval can miss relevant context.
- The perspective catalogue is pointers and working labels, not a researched,
  sourced, validated map of professional domains.
- There is no automatic cross-agent collaboration, semantic retrieval,
  automatic background research, source-quality assessment, or verification
  that work achieved a real-world outcome.
- There is no Git review/commit workflow or independent enforcement of the
  model's instruction to limit its changes to the configured workspace.
- The app is single-person and local; no public deployment, multiple users, or
  production security assessment has been established.
- The cross-project overview has no pagination; it summarizes every stored
  project and shows no more than three idea titles and three open work titles
  per project.
- Markdown handoff contains only the last 12 messages. JSON export refuses
  projects above the import limits (5 MB, 1,000 records, 2,000 messages, and
  4,000 links), so it does not offer a partial backup. Projects beyond those
  limits cannot use this JSON backup/import path.
- Browser-host access is unavailable in this session. The checkpoint's API
  save/reopen/backup-import path and portfolio-summary response have been
  manually verified against disposable databases; the rendered UI, navigation,
  Markdown handoff as displayed, and model conflict behavior remain **not
  verified**.

### Broader discovery still ahead

The following are questions to investigate, not a committed roadmap or a list
of user-approved requirements:

1. Reconcile the recovered 16-capability inventory and six-domain proposal
   against the current checkout. **Done for static file evidence** in
   `system-model.json`; this does not establish behavior in installed consumer
   projects.
2. Identify the concrete user problem and outcomes the proposed system is
   meant to improve, with real examples from idea through delivered product
   and subsequent change.
3. Compare relevant established disciplines, standards and tools using
   authoritative sources; a preliminary comparison is recorded in the linked
   report. Full ISO normative texts and other discipline mappings remain open.
4. The illustrative nine-stage case is documented. The prototype supports some
   information handling stages; validation, release observation, and verified
   product outcomes remain absent.
5. Reconcile the case with established disciplines and current evidence to
   compare one integrated workspace, composed tools, and separable products.
   Do not assume that one domain equals one product.
6. Only after that discovery, decide what product/system to pursue and which
   prototype capabilities, if any, support it. Preserve reversibility and
   keep the kit's own roadmap separate.

### Re-entry instructions

1. Read the root `README.md` Roadmap entry, `PRODUCT.md` (hypothesis versus
   current boundary), and this section before relying on chat memory.
2. Confirm the current checkout and local edits with `git status --short`; do
   not stage, commit, discard or switch the user's Git state without explicit
   authorization.
3. Continue with the single next frontier above. Use the linked comparison
   report and the checked-in capability evidence; do not decide the product
   boundary before completing the case trace.
4. Keep verified facts, hypotheses, open questions and risks labeled. The
   repository's canonical artifacts are English; communicate with the user in
   Spanish.
