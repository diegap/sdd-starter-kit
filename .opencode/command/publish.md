---
description: Builds and deploys the self-documenting site per site.manifest.json.
agent: spec-orchestrator
---

Publish the site: **$ARGUMENTS**

Delegate to the `publisher` agent, which invokes the `publish-site` skill and
honors `site.manifest.json`. Build locally with `--strict`, confirm the specs
navigation and Mermaid diagrams render, verify the CI workflow will upload the
declared artifact, and remind me of the one-time manual step to enable Pages
(Settings → Pages → Source: GitHub Actions).