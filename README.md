# Spec-Driven Development (SDD) Starter Kit

A **stack-agnostic, multi-agent Spec-Driven Development starter kit** for
[opencode](https://opencode.ai), with a **self-documenting site published to
GitHub Pages** for free.

Write a spec before you write code. Six opencode agents plan, build, review,
and publish. Every spec, architecture decision record (ADR), and task you
archive becomes a page on a live site — the project documents itself. Costs
**$0** and depends only on GitHub.

## What is Spec-Driven Development?

Spec-Driven Development inverts the usual AI-coding loop. Instead of
_prompt → code → maybe-write-something-down_, you write down **what** you are
building **first**, reach explicit agreement with the human about it, and only
then turn it into code.

The spec becomes the source of truth. The implementation is its shadow. When a
week later someone asks "why was this decided?", the answer lives in the
repository — not in a chat transcript.

This kit implements a minimal, opinionated SDD loop you can own and extend.

## Architecture

```mermaid
flowchart LR
    subgraph Engine[SDD Engine - stack agnostic]
        O[spec-orchestrator]
        W[spec-writer]
        A[architect]
        B[builder]
        R[reviewer]
        P[publisher]
    end
    subgraph Artifacts[Specs / docs / ADRs as Markdown]
        S[specs/NNNN-name/]
    end
    subgraph Site[Self-documenting GitHub Pages site]
        M[MkDocs renderer]
    end
    O --> W --> A --> B --> R --> P
    P --> |github-pages artifact| M
    S -. source of truth .-> A
    R -. verifies against .-> S
```

The renderer is the only component with a stack footprint. It is isolated
behind `site.manifest.json`, so you can swap MkDocs, docsify, or a JVM-based
renderer without touching the SDD engine.

## How it works

Every change flows through `specs/NNNN-short-name/` with four Markdown
artifacts:

| Artifact      | Purpose                                                    | Kept after archive |
|---------------|------------------------------------------------------------|--------------------|
| `proposal.md` | What we want to change and why                             | No                 |
| `design.md`   | Technical approach, alternatives, trade-offs               | No                 |
| `specs.md`    | Capability deltas: `ADDED`, `MODIFIED`, `REMOVED`          | Yes                |
| `tasks.md`    | Atomic, testable checklist the builder executes            | No                 |

Lifecycle: **propose → apply → archive**. Every phase transition is committed
to `main` before the next phase depends on it, so specs never drift from code
and the history is auditable.

## Agents

| Agent             | Mode     | Role                                                        |
|-------------------|----------|-------------------------------------------------------------|
| `spec-orchestrator` | primary  | Drives the lifecycle, delegates, reports. Default agent.    |
| `spec-writer`     | subagent | Interrogates the user and writes `proposal.md`, `specs.md`. |
| `architect`       | subagent | Writes `design.md`, ADRs, C4 diagrams.                      |
| `builder`         | subagent | Executes `tasks.md` against the spec.                       |
| `reviewer`        | subagent | Adversarially verifies compliance with `specs.md`.          |
| `publisher`       | subagent | Builds the static site per `site.manifest.json`.            |

## Quick start

1. **Copy the scaffold** into your project (this kit is designed to be
   copied, not installed):

   ```bash
   cp -r .opencode opencode.json AGENTS.md specs site.manifest.json YOUR_PROJECT/
   ```

2. **Enable GitHub Pages** (once, manually): `Settings → Pages → Source:
   GitHub Actions`.

3. **Restart opencode** so the new agents, skills, and commands load.

4. **Run the loop**:

   ```
   /propose "short description of the change"
   ```

   or, from inside the conversation, ask the `spec-orchestrator` to start a
   change. It will interrogate you, write the proposal, then delegate apply
   and archive.

## The self-documenting site

- Built with **MkDocs Material** (Python) in CI on `ubuntu-latest`, which has
  Python preinstalled — no local toolchain needed regardless of your stack.
- `mkdocs-gen-files` generates the navigation from `specs/` automatically, so
  archiving a spec publishes a page with no extra step.
- C4 diagrams are written as **Mermaid** under `docs/architecture.md`.

### Renderer swap

Edit `site.manifest.json` to point at another generator. The `publish-site`
skill reads it and drives any renderer:

- **MkDocs** (default): HTML, SEO, auto-nav. Python in CI only.
- **docsify**: zero build, zero dependencies; the site is your Markdown.
- **structurizr-site-generatr** (JVM): render a Structurizr DSL workspace to a
  static architecture site — a natural fit for Java teams doing model-as-code.

## Adopting in a brownfield project

The engine is purely additive. In any existing repo (e.g. Java):

1. Copy the scaffold folders: `.opencode/`, `opencode.json`, `AGENTS.md`,
   `specs/`, `site.manifest.json`. Adjust `.gitignore`.
2. Point MkDocs at a dedicated folder (`docs_dir: docs-site`,
   `site_dir: site`) to avoid colliding with existing `docs/`.
3. Add a GitHub Actions workflow that only publishes the site (it coexists
   with your existing Maven/Gradle CI).
4. Write your first specs about the system you already have:
   - `0001-document-existing-architecture` with ADRs for past decisions.
   - `0002-add-spec-site` to publish the site.
5. Route only **new work** through `/propose`. Never rewrite legacy code to
   satisfy a spec.
6. Upgrade the renderer later via `site.manifest.json` if model-as-code
   becomes worthwhile.

## Cost

| Item                          | Cost                                    |
|-------------------------------|-----------------------------------------|
| opencode + default agents     | $0 (session / free model inheritance)   |
| GitHub Actions (public repo)  | $0 (unlimited minutes)                  |
| GitHub Pages + HTTPS          | $0                                      |
| External hosting              | none — GitHub only                      |

Optional: assign a paid model to agents in `opencode.json`
(`agent.<name>.model`) at your discretion.

## Roadmap / Contributing

- Idea backlog is kept as specs. See [`specs/`](specs/).
- Contributions follow the SDD loop: propose, apply, archive.
- License: MIT.