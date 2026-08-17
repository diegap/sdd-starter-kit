# SDD Starter Kit

A **stack-agnostic, multi-agent Spec-Driven Development (SDD) starter kit** for
[opencode](https://opencode.ai), with a self-documenting site published to
[GitHub Pages](https://pages.github.com) for **free**.

Write a spec before you write code. Six opencode agents plan, build, review,
and publish. Every archived spec, architecture decision record (ADR), and
architecture diagram becomes a page on this site — **the project documents
itself**. Costs $0 and depends only on GitHub.

## Why SDD

Spec-Driven Development inverts the usual AI-coding loop. Instead of
_prompt → code → maybe-write-something-down_, you write down **what** you are
building **first**, reach explicit agreement with a human about it, and only
then turn it into code.

The spec becomes the source of truth; the implementation is its shadow. When
someone later asks *"why was this decided?"*, the answer lives in the
repository — not in a lost chat transcript.

## The loop

Every change flows through `specs/NNNN-short-name/` with four Markdown
artifacts and a strict git rule:

| Phases      | Artifact      | Purpose                                          |
|-------------|---------------|--------------------------------------------------|
| propose     | `proposal.md` | What and why, agreed with the human              |
| apply       | `design.md`   | Technical approach, alternatives, trade-offs     |
| apply       | `specs.md`    | Capability deltas: `ADDED` / `MODIFIED` / `REMOVED` |
| apply       | `tasks.md`    | Atomic, testable checklist the builder executes  |

Lifecycle: **propose → apply → archive**. Every phase transition is committed
to `main` before the next phase depends on it, so specs never drift from code
and history stays auditable.

## Agents

| Agent              | Role                                                        |
|--------------------|-------------------------------------------------------------|
| `spec-orchestrator`| Drives the lifecycle, delegates, reports. The default agent |
| `spec-writer`      | Interrogates the human, writes `proposal.md` and `specs.md` |
| `architect`        | Writes `design.md`, ADRs, and C4 diagrams                   |
| `builder`          | Executes `tasks.md` against the spec                        |
| `reviewer`         | Adversarially verifies compliance with `specs.md`           |
| `publisher`        | Builds the site per `site.manifest.json`                    |

## Get started

1. Copy the scaffold into any project:

   ```bash
   cp -r .opencode opencode.json AGENTS.md specs site.manifest.json YOUR_PROJECT/
   ```

2. Enable GitHub Pages once: `Settings → Pages → Source: GitHub Actions`.
3. Restart opencode, then run:

   ```
   /propose "short description of the change"
   ```

## Layout

- [Architecture](architecture.md) — C4 views of this system
- [ADR-0001](adr/adr-0001-renderer-via-site-manifest.md) — renderer isolation
- [Archived specs](specs/index.md) — auto-generated from `specs/`

Source lives on [github.com/diegap/sdd-starter-kit](https://github.com/diegap/sdd-starter-kit).