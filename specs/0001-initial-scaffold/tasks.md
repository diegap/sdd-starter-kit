# Tasks: 0001-initial-scaffold

> Verified against `specs.md` by the reviewer before archiving.

- [ ] T1 Create base config: `opencode.json` (default agent
      `spec-orchestrator`), `AGENTS.md`, `site.manifest.json`, `.gitignore`,
      `requirements.txt`.
- [ ] T2 Define the six agents under `.opencode/agents/` with frontmatter
      (`description`, `mode`, `temperature`, `permission`).
- [ ] T3 Define the three skills under `.opencode/skills/<name>/SKILL.md`
      (spec-lifecycle, git-discipline, publish-site).
- [ ] T4 Define the four commands under `.opencode/command/`
      (propose, apply, review, publish).
- [ ] T5 Add the site: `mkdocs.yml`, `docs/index.md`, `docs/architecture.md`
      (C4 mermaid), `docs/adr/index.md`, `docs/adr/adr-0001-renderer-via-site-manifest.md`,
      `scripts/gen_specs.py`, `docs/javascripts/mermaid-init.js`.
- [ ] T6 Add `.github/workflows/deploy.yml` (setup-python → mkdocs build →
      upload-pages-artifact → deploy-pages).
- [ ] T7 Verify `pip install -r requirements.txt` and
      `mkdocs build --strict` succeed with zero warnings; confirm specs nav
      auto-generates.
- [ ] T8 Write `README.md` (quick start, loop, agents, cost table,
      brownfield guide).
- [ ] T9 Confirm `opencode` starts with the six agents registered (requires
      restarting opencode after config change).