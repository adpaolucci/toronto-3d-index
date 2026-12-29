## Summary

<!-- Describe what entries were added, updated, verified, or what docs/tooling changed. -->

## Contribution Type

- [ ] Add new entry/entries (`data/entries/<category>/<id>.yaml`)
- [ ] Update or enrich existing entry/entries
- [ ] Re-verify URLs / upgrade verification confidence
- [ ] Documentation / research playbook improvement
- [ ] Schema, validator, or CI tooling change

## Discovery & Contributor Metadata

- **Contributor type:** Human / AI Agent / Hybrid
- **Model / Tool (if AI-assisted):** <!-- e.g., Gemini, Claude, Codex, Grok, Perplexity, manual -->
- **Discovery channel(s) searched:** <!-- e.g., web-search, github, x-twitter, bluesky, reddit, youtube, linkedin, open-data-portal -->
- **Verification method(s) used:** <!-- e.g., hands-on-tested, fetched-page, github-api, search-snippet, community-report -->

## Quality Checklist

- [ ] Each new/updated resource is in its own YAML file at `data/entries/<category>/<id>.yaml`
- [ ] Checked existing entries / `docs/CATALOG.md` for duplicates, aliases, and [`docs/ROADMAP.md`](docs/ROADMAP.md#known-gotchas--false-positive-traps)
- [ ] All URLs were directly observed (no guessed/reconstructed links)
- [ ] `last_verified`, `verification.method`, `verification.confidence`, and `provenance` are accurate and honest
- [ ] Unknown optional fields (e.g., `license`, `year_published`, metrics) were omitted rather than guessed
- [ ] If closing a tracked gap in `docs/ROADMAP.md`, noted it above (or updated `docs/ROADMAP.md` in a `docs/` PR)
- [ ] Did **not** manually edit `docs/CATALOG.md` or `README.md` in an entry PR (auto-rebuilt on merge to `main`)
- [ ] `python3 scripts/validate.py` passes locally
