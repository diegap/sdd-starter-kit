---
name: publish-site
description: Builds and publishes the self-documenting static site honoring site.manifest.json. Use when rendering or deploying the site, or when a change touches site generation.
---

# Publish Site

The site is the self-documentation of the repository: specs, ADRs, and
architecture rendered to static HTML and served by GitHub Pages. **Site
generation is renderer-agnostic and driven entirely by `site.manifest.json`.**

## Read the manifest first

`site.manifest.json` declares:

```json
{
  "renderer": "mkdocs",
  "build": { "command": "mkdocs build --strict", "output": "site" },
  "publish": { "method": "github-pages", "artifact": "site" }
}
```

- `build.command` — the exact command that produces the static site.
- `build.output` — where the rendered site goes.
- `publish.artifact` — the folder CI uploads via `actions/upload-pages-artifact`.

Swap renderers by changing these fields, never the SDD engine.

## MkDocs default

1. `mkdocs.yml` uses **Material for MkDocs** with Mermaid (via
   `pymdownx.superfences`) and `mkdocs-gen-files` to build navigation from
   `specs/` automatically.
2. Build: `mkdocs build --strict` → output in `site/`.
3. Content lives in `docs/` (`index.md`, `architecture.md`, `adr/`) plus
   specs under `specs/`.

## Alternative renderers

- **docsify** (zero build): publish copies the Markdown + `index.html`; the
  browser renders it. Fix the `build.command` to a copy step and point the
  artifact at the publish folder.
- **structurizr-site-generatr** (JVM): render a Structurizr DSL workspace to
  static HTML; set `build.command` to the generator and point the artifact at
  its output.

## Before/after deploy

- Build locally and confirm: navigation includes archived specs, Mermaid C4
  renders, and `--strict` (no warnings).
- Ensure `.github/workflows/deploy.yml` uploads `publish.artifact` and deploys
  with `actions/deploy-pages`.
- The human must enable Pages once: `Settings → Pages → Source: GitHub Actions`.
- Content is English.