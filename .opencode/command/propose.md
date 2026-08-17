---
description: Starts a new spec-driven change. Drafts proposal.md after interrogating you.
agent: spec-orchestrator
---

Start a new Spec-Driven Development change: **$ARGUMENTS**

Run the propose phase of the `spec-lifecycle` skill. Before writing anything,
ask me the questions you need (intent, acceptance criteria, scope, out-of-
scope, constraints). Then create `specs/NNNN-short-name/proposal.md` and
commit it to main following `git-discipline`.

Handle any UI/UX feedback with brevity, and action the user's request: if you
need clarification, ask one or two sharp questions at a time.