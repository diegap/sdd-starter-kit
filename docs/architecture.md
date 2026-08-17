# Architecture

This page describes the SDD Starter Kit itself — a self-documenting system,
so its own architecture is published here.

## System context

```mermaid
C4Context
  title System Context — SDD Starter Kit

  Person(dev, "Developer", "Writes specs and runs /propose in opencode")
  Person(reviewer, "Reviewer", "Approves changes before archive")

  System(sdd, "SDD Starter Kit", "Spec-driven engine: 6 agents, skills, commands, git discipline")
  System_Ext(gh, "GitHub", "Hosts the repository, runs Actions, serves GitHub Pages")

  Rel(dev, sdd, "propose, apply, archive")
  Rel(reviewer, sdd, "reviews specs", "via the reviewer agent")
  Rel(sdd, gh, "pushes commits, builds site, deploys to Pages")
```

## Pipeline (container view)

```mermaid
flowchart LR
    subgraph Engine["SDD Engine (stack agnostic)"]
        O["spec-orchestrator"]
        W["spec-writer"]
        A["architect"]
        B["builder"]
        R["reviewer"]
        P["publisher"]
    end
    subgraph Artifacts["Markdown source of truth"]
        S["specs/NNNN-short-name/"]
        D["docs/ (index, architecture, ADRs)"]
    end
    subgraph Site["GitHub Pages site"]
        M["MkDocs renderer"]
    end

    O --> W --> A --> B --> R --> P
    S -. design input .-> A
    R -. verifies against .-> S
    D --> M
    P --> M
    M --> |actions/deploy-pages| Site
```

## Component view

| Component                    | Responsibility                                            |
|------------------------------|-----------------------------------------------------------|
| `opencode.json`              | Registers `spec-orchestrator` as default agent, permissions |
| `AGENTS.md`                  | Global SDD rules every agent follows                     |
| `.opencode/agents/*`         | Six specialty agents                                     |
| `.opencode/skills/*`         | `spec-lifecycle`, `git-discipline`, `publish-site`       |
| `.opencode/command/*`        | `/propose`, `/apply`, `/review`, `/publish`              |
| `site.manifest.json`         | Renderer contract; swap MkDocs/docsify/structurizr       |
| `.github/workflows/deploy.yml`| Build site in CI, deploy to Pages via OIDC              |

## Decisions

- Renderer is isolated behind `site.manifest.json` — see
  [ADR-0001](adr/adr-0001-renderer-via-site-manifest.md).
- English-only content.
- GitHub-only, $0 hosting: no external services, servers, or databases.