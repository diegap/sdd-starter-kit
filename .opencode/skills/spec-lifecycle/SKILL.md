---
name: spec-lifecycle
description: Governs the propose -> apply -> archive lifecycle for a change under specs/NNNN-short-name/. Use when starting, advancing, or completing any spec-driven change (proposal, design, specs, tasks, archive).
---

# Spec Lifecycle

Every change in this repository obeys a fixed lifecycle over a folder
`specs/NNNN-short-name/` with four Markdown artifacts:

| Phase    | Artifact      | Purpose                                                    | Kept after archive |
|----------|---------------|------------------------------------------------------------|--------------------|
| propose  | `proposal.md` | What and why, agreed with the human                        | No                 |
| apply    | `design.md`   | Technical approach, alternatives, trade-offs               | No                 |
| apply    | `specs.md`    | Capability deltas: `ADDED`, `MODIFIED`, `REMOVED`          | Yes                |
| apply    | `tasks.md`    | Atomic, testable checklist for the builder                 | No                 |
| archive  | (none)        | Fold `specs.md` into the living spec; commit state         | Yes                |

## Propose

1. Check `specs/` for the next free change number.
2. Interrogate the human for intent, acceptance criteria, scope, constraints.
   Do not guess.
3. Write `specs/NNNN-short-name/proposal.md`.

## Apply

1. `design.md` — approach, alternatives, trade-offs. Add an ADR under
   `docs/adr/` when the decision matters.
2. `specs.md` — deltas. Use only `ADDED`, `MODIFIED`, `REMOVED`. Each delta
   must be testable.
3. `tasks.md` — one task per atomic unit, each with a verification step.
4. Execute tasks (builder), then verify independently (reviewer).

## Archive

1. Fold `specs.md` into the living specification.
2. Move the change folder or mark it archived; keep `specs.md` referenced by
   the site navigation.
3. Commit the archived state before any new lifecycle phase depends on it.

## Rules

- Content is English.
- Legacy code is never rewritten to satisfy a spec.
- Site changes respect `site.manifest.json` and the `publish-site` skill.