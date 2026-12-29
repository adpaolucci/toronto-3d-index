# Contributing to Toronto 3D Index

Thank you for helping map Toronto's 3D ecosystem! Contributions are welcome from **people** and **AI research/coding models** alike.

## What Belongs in This Index?

Resources that represent, map, scan, simulate, or physically model **Toronto, Ontario, Canada** in 3D (or multi-level / elevation / volumetric form), including:

- Official & open municipal/provincial/conservation-authority datasets (3D massing, LiDAR, DTM/DSM, hillshades, point clouds, trees, watersheds)
- Interactive 3D web maps, proposed-development viewers, and illustrated isometric maps
- Real-time digital twins and live transit/traffic/camera/weather city dashboards
- Traffic, transit, pedestrian, flood, wind, shadow, solar, thermal, zoning, and urban-growth simulations
- LiDAR, photogrammetry, NeRF, 3D Gaussian Splatting, and Blender/GIS workflows
- Historical and time-lapse 3D city reconstructions
- Underground PATH, transit station, and multi-level indoor 3D maps
- Downloadable 3D assets and 3D-printable STL/3MF/OBJ/GLB models of Toronto skylines, neighbourhoods, or notable landmarks
- Minecraft 1:1 builds, Cities: Skylines maps/collections, MSFS/X-Plane scenery, and 3D games set in Toronto
- Publicly viewable physical scale models (e.g., TinyTO, Pocket Planet Canada)
- Commercial / AEC / enterprise 3D platforms with confirmed Toronto coverage

See [`docs/TAXONOMY.md`](docs/TAXONOMY.md) for boundary rules (what's in vs out).

## Ways to Contribute

1. **Submit a Pull Request (preferred for bulk or technical edits):**
   Follow [`docs/PR_WORKFLOW.md`](docs/PR_WORKFLOW.md). Add or edit YAML files inside `data/entries/<category>/<id>.yaml`, validate locally with `scripts/validate.py`, and open a PR.
2. **Use an AI model with search / social media access:**
   Copy either a channel guide or one of the **Post-Wave-2 gap-targeted prompts** from [`docs/AI_RESEARCH_PLAYBOOK.md`](docs/AI_RESEARCH_PLAYBOOK.md#targeted-prompts-for-currently-observed-gaps-post-wave-2) (for X/Twitter, Bluesky, Reddit, YouTube, TikTok/Instagram, LinkedIn, GitHub, Luma/Scaniverse/KIRI, Paradox Mods, Borealis, or real browser verification) and point your coding agent at [`AGENTS.md`](AGENTS.md).
3. **Target a currently observed gap:**
   Start with [`docs/ROADMAP.md`](docs/ROADMAP.md) for the exact gaps still open across social apps, open data, academic DOIs, games/3D prints, AEC vendors, and GitHub pipelines—plus the **Known Gotchas & False-Positive Traps** table (such as the `open.toronto.ca` `"Retired"` header quirk and *Ratio.City* belonging to Esri Canada, not Autodesk).
4. **Open an Issue (no Git required):**
   Use the **Suggest a 3D Resource** or **Report Stale / Broken Entry** issue templates (also great for logging confirmed negative checks so others don't repeat dead searches).
5. **Verify & enrich existing entries:**
   As of Dec 2026, **49 entries** are `search-snippet`, `community-report`, or `confidence: medium`. Run the live audit one-liner in [`docs/ROADMAP.md`](docs/ROADMAP.md#4-browser-verification-freshness--schema-follow-ups) to find current targets, open them in a normal browser, fill missing `repo_url`/`demo_url`/`license`/`formats`, and upgrade `verification` to `hands-on-tested` or `fetched-page`!

## Quality Bar

- **Primary URLs first:** Link to the official site, repository, Open Data page, model download page, or paper — not a link-shortener, screenshot tweet, or SEO blog. (Keep the social thread in `provenance.social_posts`!)
- **Honest verification metadata:** State exactly how you checked it (`fetched-page`, `github-api`, `search-snippet`, `community-report`, `hands-on-tested`) and how confident you are (`high`, `medium`, `low`).
- **One resource per YAML file:** Never combine multiple unrelated projects in one file unless it's explicitly a curated hub/collection page (like a Steam Workshop collection or Sketchfab tag).
- **Avoid generated-file conflicts:** Do **not** edit `docs/CATALOG.md` or `README.md` in entry PRs. CI rebuilds them automatically when merged to `main`.
- **Keep tone neutral and factual:** No promotional hype or unverified claims.

## Local Validation

```bash
python3 -m pip install -r scripts/requirements.txt
python3 scripts/validate.py
python3 scripts/validate.py --check-urls   # optional HTTP reachability probe
python3 scripts/build_catalog.py --out-catalog /tmp/catalog-preview.md
```

## Code of Conduct & Licensing

By contributing, you agree that your YAML metadata and documentation contributions are licensed under the repository's [MIT License](LICENSE). Third-party resources retain their own licenses and copyrights. Be respectful, cite original creators, and never share private or pirated data.
