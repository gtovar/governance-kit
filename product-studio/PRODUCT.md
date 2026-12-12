# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Stack

Delegated: local Python standard library server, SQLite, and browser-native JavaScript.
An installed Codex CLI supplies the optional AI conversation.

## Users

**User hypothesis:** an individual entrepreneur developing software with AI.
Small-team use is possible but not represented by the current single-person,
local prototype and has not been validated.

## Product Purpose

**Purpose hypothesis:** help people carry an idea through product discovery,
design, engineering, delivery, and learning with continuity between
conversations. This prototype is an independently authored interpretation,
not an approved product definition.

## Capabilities and Constraints

**Proposed system capabilities:**

- Interpret requests in project context and draw on relevant disciplines without
  imposing a prescribed linear workflow.
- Keep project knowledge, decisions, work and conversation visible and editable.
- Treat governance and verification as supporting responsibilities, not as the
  product's entire purpose.
- Preserve the person's control of product direction, consequential choices,
  persistence and acceptance.

**Current prototype boundary:**

- Umbral is a local, single-person web app with project conversation, editable
  records, decisions, evidence, tasks, relationships, handoffs, backups and a
  read-only multi-project overview. These features do not establish user value.
- An installed Codex CLI supplies optional AI conversation. The user submits
  each request. Work mode can edit an explicitly configured folder; Umbral
  does not independently prove the full filesystem boundary or verify outcomes.
- Cross-project summaries are opt-in per conversation request. The prototype
  has no multi-user access, shared capacity, project dependencies, product
  portfolio policy, deployment, telemetry or user-outcome measurement.
- `governance-kit` remains a separate portable engineering-governance kit. Its
  optional use as prompt guidance does not install or enforce its controls.
- Repository hosting, independent verification, release, operations and
  observed product outcomes remain external tools and human practices.

**Proposed authority boundary:** the AI interprets and drafts; the person
chooses product direction, scope, priority, persistence, authorization and
acceptance; specialist tools execute authorized changes or produce technical
and operational evidence. This is a system hypothesis, not an enforced or
validated behavior model.

**Constraints:** do not claim a model response verifies implementation or user
research. Do not claim a listed reference was consulted unless its content was
actually read. Do not infer that each named responsibility needs a separate
product or module.

## Evidence on Hand

The brief comes from the conversation about governance-kit and its scope. Two
optional importable demonstration projects exist in `examples/`; their
conversations and interview counts are synthetic, not user research, model
output or validation. The prototype's source and documented checks establish
that features exist at specific levels; they do not establish usefulness with
real people, consistent model behavior or the right product boundary.

## Open Product Questions

- Does the proposed system solve a real, recurring problem for its intended
  user?
- Which responsibilities should be one workspace, separate tools or human
  practice connected by context?
- How should an AI explain which perspectives it used and what remains
  uncertain without producing boilerplate?
- What evidence is sufficient for a person to accept a product change or claim
  an outcome?
- What is the appropriate context-sharing boundary across projects, people and
  external tools?

## Working Design Hypotheses (Not Approved Requirements)

- The user's goal may be a more useful guide than a prescribed process.
- Keeping evidence, ideas, decisions and work distinct may help people reason
  about what is known and what remains uncertain.
- Durable context may make it easier to revisit decisions across sessions.
- Explicit human control over consequential choices may support appropriate
  trust in AI-assisted work.
