---
description: Reviews a change for spec compliance before archiving.
agent: spec-orchestrator
---

Review the change **$ARGUMENTS**

Delegate an independent compliance review to the `reviewer` agent per the
`git-discipline` skill. Check that every delta in `specs.md` is demonstrably
satisfied, there is no scope creep, and no invariant (secrets, GitHub-only,
English, renderer isolation) is violated. Return a verdict of APPROVED or
CHANGES REQUIRED with numbered, specific findings.