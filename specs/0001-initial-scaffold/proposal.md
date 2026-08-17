# Proposal: 0001-initial-scaffold

## What

Bootstrap the sdd-starter-kit repository: the stack-agnostic SPEC-driven
engine, its six opencode agents, three skills, four slash commands, and a
self-documenting static site published to GitHub Pages.

## Why

This repository is a portfolio piece and a reusable template. It must:

- Let anyone adopt Spec-Driven Development regardless of application stack.
- Cost $0 and depend only on GitHub (Actions + Pages).
- Demonstrate the whole loop dogfooded: the framework documents itself.

## Acceptance criteria

1. `opencode` starts with `spec-orchestrator` as the default agent.
2. `/propose`, `/apply`, `/review`, `/publish` commands are available.
3. `mkdocs build --strict` succeeds with zero warnings.
4. The site's specs navigation is generated automatically from `specs/`.
5. A GitHub Actions workflow builds and deploys the site to GitHub Pages
   using OIDC (no tokens).
6. All written content is English.

## Out of scope

- Runtime application code for any specific consuming stack.
- The brownfield (Java) adoption flow beyond a README guide.
- Custom domains, search, or authentication on the site.