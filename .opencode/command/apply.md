---
description: Advances a proposed change into design, spec deltas, tasks, and implementation.
agent: spec-orchestrator
---

Apply the change **$ARGUMENTS**

Delegating the apply phase of the `spec-lifecycle` skill: `architect` writes
`design.md` and any ADR/C4 diagrams, `builder` implements `tasks.md`, and
`reviewer` independently verifies compliance with `specs.md`. Commit each
phase transition to main following `git-discipline`. Report the reviewer's
verdict and request my approval before archiving.