# ADR-0001: Renderer isolated behind site.manifest.json

- **Status**: Accepted
- **Date**: 2026-08-16
- **Deciders**: sdd-starter-kit maintainers

## Context

The SDD engine (specs, agents, skills, commands, git discipline, CI) must be
**stack-agnostic** so the kit works for projects in any language. The one
component that inevitably carries a stack footprint is the static-site
renderer: MkDocs (Python), docsify (zero build), or structurizr-site-generatr
(JVM) have very different build toolchains. Coupling the engine to a hardcoded
renderer would force a Python toolchain on a Java or Node team.

Additionally, most features of "self-documentation" only need a renderer swap
— the content (Markdown specs, ADRs, diagrams) is stable across all of them.

## Decision

- All site-generation behavior is delegated to a single contract,
  `site.manifest.json`, with fields: `renderer`, `build.command`,
  `build.output`, and `publish.artifact`.
- The `publish-site` skill reads the manifest and drives whatever renderer it
  declares. The `publisher` agent invokes only that skill.
- `mkdocs` (Material for MkDocs) ships as the default renderer because
  `ubuntu-latest` runners include Python preinstalled, so CI builds the site
  for users of any stack with zero setup.
- To change renderers, edit the manifest — never the SDD engine.

## Consequences

- **Positive**: stack neutrality; a Java team can plug in
  structurizr-site-generatr without forking the kit.
- **Positive**: the site is self-consistent with the engine; content format
  (Markdown) is renderer-proof.
- **Negative**: default output depends on a small Python step in CI (up to
  ~1-2 min per build).
- **Negative**: the manifest is a third artifact to keep in sync with the
  `publish-site` skill; mitigated by keeping the contract tiny.