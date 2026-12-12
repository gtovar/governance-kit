# Direct MCP access: exploratory proposal

Implementation update: the local continuity workflow now runs over stdio.
See [setup and handoff](README.md#resume-a-project-from-codex) for implemented behavior.
The alternatives below record the earlier design exploration.


**Status:** preferred candidate for exploration, not an approved architecture.
The user wants to keep Umbral web available and add interaction from a
project-focused AI client without opening the browser to fill forms. The web
and MCP clients should operate on the same project state. Reusing Umbral's
current API or database remains open; existing implementation is not a reason
by itself to preserve its internals.

## Intended interaction

The person can speak naturally in either Umbral web or a compatible AI client,
for example:

> Resume this project. Here is the latest update. Tell me what changed, what is
> still uncertain, and propose a checkpoint update.

In CLI/IDE use, the AI client connects to an MCP server. The server provides
bounded project context and explicitly described operations. Umbral web and
the MCP path should share the same project state and application rules; they
are two ways to interact with the same system, not separate project stores.

The intended relationship is two separate entry paths into the same project
service and state:

```text
Browser user ──> Umbral web UI ──────────────> Umbral app/service ──> project store

CLI user ──> AI host <──MCP──> MCP adapter ──> same app/service ──> same project store
              ↕
           AI model
```

The AI host calls MCP tools and receives their results; the MCP adapter then
uses the Umbral project operations. The model reasons in the AI host in this
candidate path. The current web prototype instead builds a prompt in its Python
server and invokes Codex CLI. Whether both paths should use a common AI
orchestration service remains open.

The AI model supplies reasoning. MCP does not identify domains by itself. To
keep domain interpretation aligned, both paths need access to canonical
instructions, the project context, and any maintained discipline/reference
map. Two execution choices remain open: each AI host reasons with shared
instructions (simpler, but behavior may vary by host/model), or both paths call
a common AI orchestration service (more consistent, but requires provider
credentials, cost, privacy and service-operation decisions).

Thus “MCP at the same level as the browser” is a useful view of the entry
channels. The MCP server is the adapter used by the AI host; it is not itself
the AI or the application service. The current web path invokes Codex from its
Python server, while an MCP client could use the model configured in its host.
Whether to preserve one shared model/orchestrator or allow host-specific models
is an explicit open decision.

The AI should infer which professional perspectives are relevant from the
request and available project context, explain its reasoning, identify missing
information, and offer a tailored next action. It must not require the person
to name a domain list or imply deterministic classification. The person decides
whether the interpretation is accurate and whether any proposed information is
saved.

## Initial MCP contract to examine

| MCP primitive | Candidate capability | Initial authority |
| --- | --- | --- |
| Resource | Read project profile, goal, checkpoint, selected records, and applicable project instructions | Read-only; only the explicitly selected project |
| Resource | Read the current project's declared references and their provenance | Read-only; pointers are not represented as sources already consulted |
| Prompt | `resume_project`: ask the AI to summarize current state, distinguish facts and assumptions, surface conflicts, and propose a next action | Invoked by the person |
| Prompt | `start_product_discovery`: help identify the user, need, evidence, outcome, and open questions before recommending implementation | Invoked by the person |
| Tool | Search bounded project context | Read-only |
| Tool | Draft a checkpoint or project-record update | Returns a draft; does not persist it |
| Tool | Save an exact, person-approved checkpoint or record | Write only the confirmed content; reject stale versions and retain source/provenance metadata |

The first flow should cover **read → interpret → draft → person review → save**.
The server should not expose arbitrary repository writes, commits, releases, or
external actions in this first contract. Code execution can remain a separately
authorized capability of the chosen AI client and project tools.

The web surface should remain available for visual project overview and
editing. MCP should expose the same core context and approved project-record
operations to compatible AI clients. It need not imitate every web screen or
perform browser automation.

## Where the project state could live

This is an open choice, not a reason to reuse Umbral's SQLite database:

- **Project-local files:** portable with a repository and visible in Git;
  requires conventions for structured data, edits, merge conflicts, and what
  should not be committed.
- **Local multi-project store:** one MCP process can serve an explicit local
  allowlist of project roots and preserve context outside individual repos;
  needs backup, migration, and source-of-truth rules.
- **Remote shared store:** supports multiple machines or people; requires
  identity, authorization, tenant boundaries, retention, and service operation.

## Access and deployment candidates

- **Local stdio:** a compatible AI client launches the MCP server process. This
  can avoid opening the Umbral browser or manually running its web server. It
  still requires one-time client configuration and a defined project scope.
- **Remote Streamable HTTP:** a client connects to a hosted MCP endpoint. This
  may fit shared multi-user access, but brings authentication, authorization,
  privacy, and operating costs.
- **Browser-driving MCP:** a tool controls Umbral's web UI. It reuses visible
  forms but couples the agent to page state, navigation, and server availability.
  The user prefers keeping the web interface; that does not require automating
  it. Direct operations over shared application state are the preferred path to
  explore.

MCP defines tools, resources, and prompts as server capabilities, and supports
local stdio and remote Streamable HTTP transports. That makes the transport
choice separate from the interaction model and from data storage. See the
[MCP Python SDK overview](https://py.sdk.modelcontextprotocol.io/get-started/first-steps/)
and [MCP server transports](https://ts.sdk.modelcontextprotocol.io/server).

## Risks and safeguards to resolve

- The model may fail to call a relevant tool or may misinterpret its result;
  tool descriptions and prompts guide behavior but do not guarantee it.
- A write tool could save the wrong project's context. Every operation must
  identify the project explicitly and confirm the target before persistence.
- Cross-project context must be opt-in and visibly scoped; a single global
  server must not imply permission to read every project.
- The data source of truth must be explicit to avoid divergent copies between
  MCP storage, repository files, issue trackers, and any retained web view.
- A local MCP server avoids a browser server process, but does not remove the
  need for client configuration, process management, AI authentication, or
  project permissions.

## Smallest useful real-use walkthrough

In a compatible project AI client, ask to resume one real project. Inspect the
context the MCP provides, the AI's explanation of relevant perspectives, the
checkpoint draft, and the exact confirmation required before saving. This is a
bounded workflow walkthrough, not a code-test suite. It should answer whether
the direct MCP path removes browser form-filling while preserving the person's
control of project state.

## Open decisions

- Which AI client is the first host, and what MCP transports it supports.
- Whether domain reasoning runs in each AI host using shared guidance or in a
  common AI orchestration service.
- Whether project state belongs in repo-local files, a local multi-project
  store, or a remote service.
- How the web and MCP clients share that state without creating duplicate
  sources of truth.
- Whether the initial scope is one project per server or an explicit local
  registry of multiple projects.
- Which human confirmation mechanism is available in the host before a write.
- Whether the web interface remains useful as an optional review surface.
