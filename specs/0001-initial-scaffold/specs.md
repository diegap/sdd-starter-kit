# Spec: 0001-initial-scaffold

## ADDED

- A stack-agnostic Spec-Driven Development engine with a `propose → apply →
  archive` lifecycle over four Markdown artifacts
  (`proposal.md`, `design.md`, `specs.md`, `tasks.md`).
- Six opencode agents: `spec-orchestrator` (primary/default), `spec-writer`,
  `architect`, `builder`, `reviewer`, `publisher` (subagents).
- Three skills: `spec-lifecycle`, `git-discipline`, `publish-site`.
- Four slash commands: `/propose`, `/apply`, `/review`, `/publish`.
- `AGENTS.md` defining global, non-negotiable workflow rules (English-only
  content, $0/GitHub-only constraint, renderer isolation).
- A self-documenting static site: Material for MkDocs with automatic specs
  navigation via `mkdocs-gen-files` and Mermaid C4 diagrams.
- `site.manifest.json` declaring the renderer contract
  (`renderer`, `build.command`, `build.output`, `publish.artifact`).
- A GitHub Actions workflow that builds the site on `ubuntu-latest` and
  deploys it to GitHub Pages via OIDC (`actions/deploy-pages`), requiring no
  tokens.
- A README documenting quick start, the SDD loop, agents, renderer swap, and
  brownfield adoption.
- An ADR registry under `docs/adr/` with ADR-0001 (renderer isolation) and an
  architecture page under `docs/architecture.md`.

## MODIFIED

- (none)

## REMOVED

- (none)