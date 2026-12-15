# Learning Capture (Canonical)

> **Vehicle**: routed from the constitution (activity: reusable lesson detected) + deterministic script `scripts/learning-capture.sh` (appends to the inbox). The inbox lives at the repo root: `LEARNING_CAPTURE_INBOX.md`.
> **Actual trigger**: it does not depend only on spontaneous mid-session judgment — the close ritual (`docs/session_rituals.md`) checks every "what was learned" bullet against the list below at each session close, so capture happens in a step that is already mandatory.
> **Authority**: normative for deciding what is captured; the format is fixed.

A technical lesson not captured in the moment evaporates when the session closes. This mechanism freezes it before it is lost — even before it is polished into an Anki card, ADR or formal doc.

## What belongs in the inbox

- debugging lessons worth reusing
- framework or tooling gotchas
- architecture lessons discovered during implementation
- contract mistakes found by tests
- command sequences or checks that solved recurring problems

## What does not belong

- long tutorials
- vague reflections without evidence
- full ADR content
- temporary TODO lists

## Entry Template (fixed)

```markdown
### YYYY-MM-DD — Short title
- Repo/scope:
- Trigger:
- Lesson:
- Reusable rule:
- Evidence:
- Follow-up:
- Anki candidate:
```

Writing rules: one lesson per entry; "reusable rule" = an actionable rule, not an essay; "Evidence" = a real file/test/command; "Anki candidate" = yes/no (candidate for spaced repetition).

## Deterministic capture

```bash
scripts/learning-capture.sh "<repo_scope>" "<title>" "<trigger>" "<lesson>" "<reusable_rule>" "<evidence>" "<follow_up>" [yes|no]
```

Appends to the inbox without touching the rest of the file. For captures with more context (an architectural decision), use an ADR/DDR instead.

## Graduation / archiving

The inbox is a transit zone, not a permanent archive. When
`scripts/log-hygiene.sh check` flags more than 20 entries, archive the oldest
with `scripts/log-hygiene.sh archive LEARNING_CAPTURE_INBOX.md` — it moves
entries out of the active inbox into `LEARNING_CAPTURE_INBOX_ARCHIVE.md`
without losing any (the archive file is indexed in `docs/index.md` the first
time it is created). An entry already promoted (to Anki, a formal doc, or an
ADR) can be archived right away even if the inbox has not reached the
threshold — there is no need to wait.
