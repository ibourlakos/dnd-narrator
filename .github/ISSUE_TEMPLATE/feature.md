---
name: Feature
about: New behaviour — used for the Feature path in docs/workflow.md
title: ''
labels: type:feature
assignees: ''
---

## Purpose

<!-- What this delivers and why. If it supports a specific user-facing happy path, describe
     that happy path here rather than jumping straight to schema/implementation details —
     see the "Define initial DB schema" issue (#2) for an example. -->

## Acceptance criteria

<!-- Task list — these drive the tests (docs/workflow.md's Red phase maps 1:1 to these). -->

- [ ]
- [ ]

## Open questions to resolve in this issue, not deferred

<!-- Anything left undecided (tooling choice, naming, etc.) that this issue must pin down
     explicitly rather than default silently. Delete this section if there are none. -->

## Gates triggered

<!-- Check any that apply — see docs/workflow.md's Decision gates section for what each
     requires. Delete this section if none apply. -->

- [ ] Legal gate (new dependency, D&D SRD content)
- [ ] Architecture gate (shared interface, spans >2 modules, or affects the chat/DM pipeline
      end-to-end — remember the data gate's reset-and-reseed requirement and the
      module/interface sub-gate's grep check)
- [ ] Context/prompt schema gate (world-state/session-memory shape, character sheet shape,
      RAG document/chunking shape, or a prompt template that materially shapes DM behaviour)
- [ ] Discovery gate (a question here needs prototyping/research before ACs can be written —
      if so, this probably shouldn't be a Feature issue yet; see the Discovery path instead)
