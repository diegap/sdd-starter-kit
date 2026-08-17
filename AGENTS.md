# AGENTS.md

These rules govern every agent working in this repository. They exist to keep
the Spec-Driven Development (SDD) loop honest, auditable, and stack-agnostic.

## What this repository is

`sdd-starter-kit` is a **stack-agnostic, multi-agent Spec-Driven Development
starter kit**. The SDD engine (specs, agents, skills, commands, git discipline,
GitHub Actions) does not depend on the user's application stack. The only
stack-coupled component is the static-site renderer, which is isolated behind
`site.manifest.json` and replaceable.

## Core workflow

Every change to this project flows through a spec. A change is a folder under
`specs/` named `NNNN-short-name/` containing exactly four Markdown artifacts:

| Artifact        | Purpose                                                              | Kept after archive |
|-----------------|----------------------------------------------------------------------|--------------------|
| `proposal.md`   | What we want to change and why. Written after interrogating the user. | No                 |
| `design.md`     | Technical approach, alternatives, trade-offs.                        | No                 |
| `specs.md`      | Capability deltas: `ADDED`, `MODIFIED`, `REMOVED`.                   | Yes                |
| `tasks.md`      | Atomic, testable checklist executed by the builder.                  | No                 |

The lifecycle of a change is **propose -> apply -> archive**:

1. `propose`: elicit requirements from the human, write `proposal.md`.
2. `apply`: write `design.md`, `specs.md`, `tasks.md`; the builder implements
   the tasks; the reviewer verifies spec compliance.
3. `archive`: fold `specs.md` back into the living specification and commit.

## Non-negotiable rules

1. **Every phase transition must be committed to `main`** before the next phase
   depends on it. No in-flight state that a future session could "forget".
2. **Specs are the source of truth.** Code is the shadow of the spec, never the
   reverse. The reviewer rejects work that drifts from `specs.md`.
3. **All written content is English.**
4. **Never rewrite legacy code to satisfy a spec.** Specs describe new work.
5. **The renderer is swappable.** To change site generation, edit
   `site.manifest.json`, never the SDD engine.
6. **Do not touch secrets.** Never log, print, or commit API keys or tokens.
7. **Specs and docs live beside the code they describe** in the consuming repo
   (single repo, additive integration).

## Branching

Work on `main` with small, reviewed commits. Each lifecycle phase is its own
commit with a message prefixed by the change id, e.g.
`0001 apply: add publish-site skill`.
