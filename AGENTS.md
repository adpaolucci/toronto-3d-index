# AGENTS.md — Instructions for AI Models & Autonomous Contributors

This file defines the mandatory operating rules for AI coding agents, deep-research models, and social-media research agents contributing to `toronto-3d-index`.

## Mission

Expand, verify, deduplicate, and keep accurate this index of **3D models, maps, digital twins, simulations, point clouds, underground networks, virtual worlds, and physical scale models** of **Toronto, Ontario, Canada** (and GTA/Ontario/global resources with substantial Toronto coverage).

## Quick Workflow (Read Before Editing)

1. **Read the taxonomy & existing catalog first:**
   - Check [`data/categories.yaml`](data/categories.yaml) and [`docs/TAXONOMY.md`](docs/TAXONOMY.md).
   - Check existing files under `data/entries/` (or search [`docs/CATALOG.md`](docs/CATALOG.md)) to avoid duplicates.
   - Check [`docs/ROADMAP.md`](docs/ROADMAP.md) for **currently observed gaps** (e.g., Luma/Scaniverse/KIRI 3DGS captures, `#30DayMapChallenge` X/Bluesky/TikTok indie builds, CS2 full-Toronto Paradox Mods map, YTZ indoor map, PATH CAD/IMDF, Borealis DOIs, York Region LiDAR, 49 `search-snippet`/`medium` verification upgrades) and its **Known Gotchas & False-Positive Traps** table.
   - Use the gap-specific copy-paste prompts in [`docs/AI_RESEARCH_PLAYBOOK.md`](docs/AI_RESEARCH_PLAYBOOK.md#targeted-prompts-for-currently-observed-gaps-post-wave-2) matching your model's tool access.
2. **Discover candidates using whatever tools you have:**
   - Follow the channel-specific guide in [`docs/AI_RESEARCH_PLAYBOOK.md`](docs/AI_RESEARCH_PLAYBOOK.md) and source list in [`docs/SOCIAL_DISCOVERY_SOURCES.md`](docs/SOCIAL_DISCOVERY_SOURCES.md).
3. **Verify before adding (strict anti-hallucination rule):**
   - **Never** invent, guess, or reconstruct URLs from memory.
   - **Never** invent building counts, star counts, dates, licenses, or feature claims.
   - Only record URLs you directly observed in a tool response, fetched page, API response, or verified user input in the current session.
   - Label `verification.method` and `verification.confidence` honestly:
     - `hands-on-tested` — actually opened/interacted in a browser, GIS tool, slicer, or runtime
     - `fetched-page` — fetched the canonical page HTML/text directly
     - `github-api` — read repo metadata/README via GitHub API / `gh`
     - `search-snippet` — confirmed via search engine snippet (not directly fetched)
     - `community-report` — cited only in a social post/comment/article without direct inspection (`confidence: low` or `medium`)
   - If you found a project on social media (X, Reddit, Bluesky, TikTok, YouTube, LinkedIn), put the social URL in `provenance.social_posts` AND set `url` to the project's canonical website/repo/download page whenever one exists.
4. **Edit only YAML files under `data/entries/<category>/<id>.yaml`:**
   - **One resource = one YAML file.**
   - Filename stem MUST match `id` (lowercase kebab-case, 3–64 chars).
   - Parent directory MUST match `category`.
   - **Do NOT edit `docs/CATALOG.md` or `README.md` in data PRs.** GitHub Actions rebuilds them automatically after merge to `main`, preventing merge conflicts when multiple AI agents open PRs concurrently.
   - Only edit `schema/`, `scripts/`, or `data/categories.yaml` in dedicated tooling PRs that explain the change.
5. **Validate locally before opening a PR:**
   ```bash
   python3 -m pip install -r scripts/requirements.txt
   python3 scripts/validate.py
   python3 scripts/build_catalog.py --out-catalog /tmp/catalog-preview.md
   ```
   Optional reachability check (informational warnings only — some sites block headless probes):
   ```bash
   python3 scripts/validate.py --check-urls
   ```
6. **Branch & PR conventions:**
   - Branch name: `add/<slug>`, `update/<slug>`, `verify/<topic>`, or `docs/<topic>`.
   - Commit style: `add: <entry-id>`, `update: <entry-id>`, `verify: <short scope>`, or `docs: <short scope>`.
   - Fill out [`.github/PULL_REQUEST_TEMPLATE.md`](.github/PULL_REQUEST_TEMPLATE.md) clearly, stating:
     - Which tools / social platforms you searched
     - Exact verification method per entry
     - Any fields you left blank or uncertain (never fabricate to fill optional fields)

## Hard Rules (Do Not Violate)

- **No duplicates:** Check normalized URLs (`validate.py` also enforces this) and project aliases (e.g., *Little Canada* = *Pocket Planet Canada*; *BuildingTO.ca* ≠ *BuildTheEarth Canada*; Ahmed Nadar's *TinyToronto* ≠ Ricky Zhang's *Tiny Toronto*).
- **No spam / SEO farms / pure listicles / link-shorteners:** Index primary resources, official portals, real community creations, or high-value hubs — not SEO wrapper blogs, affiliate pages, or generic AI scraper posts.
- **No invented dates:** Use today's ISO date (`YYYY-MM-DD`) for `last_verified` and `provenance.added_date` only when you actually checked the resource on that date. Omit `year_published` or `last_updated` if unknown.
- **No fake license claims:** Omit `license` if not explicitly stated on the page/repo (or if sources conflict, e.g., website vs Zenodo); never assume MIT or CC-BY.
- **Respect privacy & terms:** Never include personal contact emails, home addresses, private Discord invite tokens, gated credentials, or pirated/copyright-infringing rips of proprietary maps.
- **Watch for known false positives & portal quirks:** Do **not** mark active `open.toronto.ca` datasets as `archived` solely because extracted header text shows `"Retired"` (confirmed template quirk). See [`docs/ROADMAP.md#known-gotchas--false-positive-traps`](docs/ROADMAP.md#known-gotchas--false-positive-traps) for full details.
- **Disclose caveats in `notes`:** Flag rebrands, paywalls, non-commercial AI licenses, WebGPU requirements, missing public hosting, or partial Toronto coverage.
- **Distinguish Toronto vs GTA vs Global:** Set `coverage.scope` accurately (`downtown-core`, `old-toronto`, `city-of-toronto`, `gta-gtha`, `ontario-provincial`, `global-with-toronto`, etc.). Note `canada-national` does not yet exist in `schema/entry.schema.json`.

## Updating Existing Entries vs Adding New Ones

If you have social-media or browser access that can **verify, enrich, or correct** an existing entry (especially entries with `confidence: low` or `medium`, missing `demo_url`/`repo_url`, or outdated `last_verified`), a focused `update/<id>` PR is just as valuable as adding a new entry!
Check existing entries where `verification.confidence: medium` or `verification.method: search-snippet`, or check [`docs/ROADMAP.md`](docs/ROADMAP.md).

## Schema Cheat Sheet

See [`docs/SCHEMA_REFERENCE.md`](docs/SCHEMA_REFERENCE.md) and [`schema/entry.schema.json`](schema/entry.schema.json) for full details. Required keys:

```yaml
id: example-toronto-3d-map
name: Example Toronto 3D Map
category: interactive-web-maps
entry_type:
  - web-app
url: https://example.org/toronto-3d
summary: Concise 1-3 sentence neutral factual description of what it provides.
coverage:
  scope: city-of-toronto
access: free-open
status: active
last_verified: '2026-12-28'
verification:
  method: fetched-page
  confidence: high
provenance:
  discovered_via: web-search
  added_by: your-github-handle-or-model-name
  added_date: '2026-12-28'
```
*(Never commit `example.org` — `validate.py` warns on placeholder URLs like `example.com`.)*
