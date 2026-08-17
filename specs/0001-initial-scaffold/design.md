# Design: 0001-initial-scaffold

## Problem

Standing up a Spec-Driven Development workflow in opencode is ad-hoc. We want
a reusable, stack-agnostic kit that is also its own demo site, with zero cost
and GitHub-only hosting.

## Proposed approach

- **Engine**: Markdown specs under `specs/` + opencode configuration under
  `.opencode/` (agents, skills, commands) + `AGENTS.md` as the rulebook.
- **Multi-agent**: six agents (`spec-orchestrator`, `spec-writer`,
  `architect`, `builder`, `reviewer`, `publisher`) as individual files in
  `.opencode/agents/` with frontmatter (`description`, `mode`,
  `temperature`, `permission`).
- **Site**: Material for MkDocs, `mkdocs-gen-files` for automatic specs
  navigation, Mermaid for C4 diagrams rendered client-side.
- **Publish**: GitHub Actions with `actions/deploy-pages` (OIDC, no token).

## Alternatives considered

- **docsify (zero build)**: lowest friction, but weaker SEO and no server-side
  HTML; chosen as a documented alternative, not the default.
- **structurizr-site-generatr (JVM)**: best model-as-code fit for Java teams,
  but heavier CI; exposed via `site.manifest.json` without coupling the engine.
- **Single monolithic agent**: simpler but weaker separation of concerns and
  no independent verification.

## Trade-offs

| Choice               | Benefit                            | Cost                          |
|----------------------|------------------------------------|-------------------------------|
| MkDocs default       | HTML/SEO, auto-nav, Python in CI only | ~1-2 min CI build           |
| Renderer in manifest | Stack-neutral, swappable           | Extra artifact to keep in sync|
| Six agents           | Role specialization, honest review  | More files to maintain        |

## Design decisions summary

1. Renderer isolated in `site.manifest.json` (see ADR-0001).
2. Git discipline: one commit per phase transition on `main`.
3. Content model fixed across renderers: Markdown specs + ADRs + diagrams.