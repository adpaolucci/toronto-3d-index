# AI Research Playbook

This playbook helps **different AI models and agents**—each with different search, browsing, API, or social-media access—systematically discover, verify, and submit pull requests to `toronto-3d-index`.

## The Golden Rule Across All Models

Every discovery must pass a **two-stage pipeline**:

1. **Discover** candidates using your model's strongest channel (X/Twitter, Reddit, Bluesky, YouTube, TikTok/IG, LinkedIn, GitHub, academic search, open data portals, or general web search).
2. **Verify & structure** each candidate into `data/entries/<category>/<id>.yaml` with honest `verification.method` and `verification.confidence`. If your model only sees a social post and **cannot** open the linked website, **do not guess** the site's license, metrics, or feature list—label `verification.method: community-report` and `confidence: low`, include the social post in `provenance.social_posts`, and explain in `verification.notes` what still needs checking.

> **Handoff workflow for non-Git research models:** If you are using a chat/research model without GitHub push access (e.g., a mobile app with X or web search), ask it to output **validated YAML blocks** (matching `docs/SCHEMA_REFERENCE.md`) plus its source list, then pass that output to a coding agent or paste it into a PR / GitHub Issue.

---

## Copy-Paste Master Prompt (Any Model)

```text
You are contributing to https://github.com/adpaolucci/toronto-3d-index.
First inspect data/entries/ (or docs/CATALOG.md), docs/TAXONOMY.md, docs/ROADMAP.md, and AGENTS.md so you avoid duplicates and follow the exact schema.

Goal: Find 5–15 real, verified 3D models, interactive maps, digital twins, simulations, point clouds, underground/PATH maps, printable 3D files, game worlds, or physical scale models of Toronto, Ontario, Canada that are NOT already indexed.

Strict rules:
- NEVER invent or guess URLs, building counts, star counts, dates, or licenses.
- Only include resources whose URL appeared verbatim in your search/API/browse output.
- Prefer the canonical project/dataset/download URL for `url`, and put Reddit/X/Bluesky/YouTube/LinkedIn discovery posts in `provenance.social_posts`.
- Set `verification.method` honestly: hands-on-tested | fetched-page | github-api | search-snippet | community-report.
- Set `provenance.discovered_via` to the channel where you found each item.
- Skip SEO wrapper blogs, affiliate sites, link shorteners, duplicates, and pure screenshot posts without a viewable/downloadable/documented project.
- Output one YAML block per entry using the exact required fields from schema/entry.schema.json (plus optional fields only when directly verified).
- Do NOT edit docs/CATALOG.md or README.md in your PR.
```

---

## Channel-Specific Playbooks

### 1. Models with X / Twitter Access (e.g., Grok, social-connected agents)

Indie Toronto developers frequently announce Three.js, MapLibre, Gaussian splat, and Open Data prototypes on X weeks before Google indexes them.

**Query patterns to run:**
- `(Toronto OR "CN Tower" OR TTC OR "Union Station") ("3D map" OR "digital twin" OR "gaussian splat" OR "3DGS" OR "WebGPU" OR "MapLibre" OR "deck.gl" OR "Three.js")`
- `(Toronto OR GTA) ("open data" OR "3D massing") (map OR viewer OR simulation OR shadow OR demo)`
- `"toronto" ("isometric" OR "voxel" OR "pixel map" OR "tiny" OR "blender" OR "houdini" OR "unreal engine") (link OR github OR try)`
- `(from:CivicTechTO OR #TorontoOpenData OR #CityOfToronto OR #TorontoUrbanism) 3D`
- `toronto ("SUMO" OR "MATSim" OR "traffic sim" OR "flood sim" OR "wind sim" OR "microclimate")`

**Extra checks:**
- Check reply threads & quote-tweets for live demo URLs (`*.vercel.app`, `*.workers.dev`, `*.github.io`, `*.ca`), GitHub links, and creator corrections (e.g., "moved from X to Y", "now open source").
- Record the announcement tweet URL in `provenance.social_posts`.
- Set `provenance.discovered_via: x-twitter`.

---

### 2. Models with Bluesky / Mastodon / Threads Access

Urban planners, GIS specialists, CivicTechTO members, and academic cartographers are very active on Bluesky and Mastodon (`#GIS`, `#3DMaps`, `#30DayMapChallenge`, `#UrbanToronto`, `#TOpoli`).

**Query patterns:**
- `Toronto 3D` / `Toronto LiDAR` / `Toronto massing` / `#30DayMapChallenge Toronto`
- `Toronto Blender` / `Toronto Rayshader` / `Toronto Kepler.gl` / `Toronto deck.gl` / `Toronto MapLibre`
- `TTC live map 3D` / `PATH Toronto 3D` / `Port Lands 3D` / `Ontario Line 3D`

**Extra checks:**
- Look specifically for `#30DayMapChallenge` threads (every November!) — creators frequently post interactive Toronto 3D elevation, population prism, and shading maps with GitHub links.
- Set `provenance.discovered_via: bluesky` or `mastodon`.

---

### 3. Models with Reddit Access

High-signal Toronto communities regularly share free STLs, interactive prototypes, Blender renders with download links, MSFS mods, and Cities: Skylines builds.

**Target subreddits:** See [`docs/SOCIAL_DISCOVERY_SOURCES.md`](SOCIAL_DISCOVERY_SOURCES.md).

**Query patterns:**
- `site:reddit.com/r/toronto ("3D" OR "digital twin" OR "simulation" OR "STL" OR "Blender" OR "Minecraft")`
- `site:reddit.com/r/torontourbanism ("3D" OR "map" OR "shadow" OR "massing" OR "simulation")`
- `site:reddit.com/r/gis OR site:reddit.com/r/threejs OR site:reddit.com/r/mapbox Toronto`
- `site:reddit.com/r/GaussianSplatting OR site:reddit.com/r/photogrammetry OR site:reddit.com/r/LumaAI Toronto`
- `site:reddit.com/r/CitiesSkylines OR site:reddit.com/r/CitiesSkylines2 Toronto`
- `site:reddit.com/r/3Dprinting OR site:reddit.com/r/BambuLab "Toronto" skyline OR map`
- `site:reddit.com/r/MicrosoftFlightSim OR site:reddit.com/r/flightsim Toronto`

**Extra checks:**
- Always read the **OP comment and top replies**—creators often drop the Thangs/Printables/GitHub/demo link in a comment rather than the post title, and commenters frequently point out bugs, forks, or confusion (e.g., `BuildingTO.ca` vs `BuildTheEarth Canada`).
- Put the Reddit permalink in `provenance.social_posts` and set `provenance.discovered_via: reddit`.

---

### 4. Models with YouTube / TikTok / Instagram Video Search

Great for finding 3D timelapses, Unreal Engine / Blender flythroughs, Gaussian splat demos, architecture visualizations (e.g., Ontario Line, Port Lands, Waterfront Toronto, Yonge St), and traffic simulation walkthroughs.

**Query patterns:**
- `Toronto 3D city model Blender OR Unreal Engine 5`
- `Toronto gaussian splat OR NeRF OR drone photogrammetry`
- `Toronto 3D timelapse OR skyline evolution OR future skyline 2030 2035`
- `Toronto Ontario Line OR Union Station OR PATH 3D simulation`
- `Toronto CFD wind simulation OR flood simulation OR pedestrian simulation`

**Extra checks:**
- Inspect the **video description** for canonical downloads, GitHub repos, Sketchfab links, or interactive web maps.
- Only index a standalone video (`entry_type: [video-timelapse]`) if it depicts an original, substantial 3D model/reconstruction/simulation of Toronto (not generic drone footage or reaction videos).
- Set `provenance.discovered_via: youtube` / `tiktok` / `instagram`.

---

### 5. Models with LinkedIn / Corporate & AEC Search

Enterprise digital twins, engineering firms (CFD wind, pedestrian crowd sims, BIM/GIS, Bentley iTwin, Autodesk Forma, Unity Digital Twins, Esri ArcGIS Urban), and university labs frequently announce Toronto projects first on LinkedIn.

**Query patterns:**
- `Toronto "digital twin" (Cesium OR Omniverse OR Unreal OR iTwin OR ArcGIS OR Forma)`
- `Toronto ("wind simulation" OR "CFD" OR "pedestrian simulation" OR "crowd simulation" OR "shadow study") 3D`
- `("Metrolinx" OR "Waterfront Toronto" OR "TTC" OR "PortsToronto") ("digital twin" OR "BIM" OR "3D model")`
- `Toronto ("Matterport" OR "LiDAR" OR "point cloud" OR "mobile mapping" OR "gaussian splat")`

**Extra checks:**
- Distinguish **marketing landing pages for generic services** (exclude!) from **specific documented Toronto models, case studies, or public demos** (include!).
- Set `provenance.discovered_via: linkedin` (or `web-search` if found via search engine).

---

### 6. Models with GitHub / Code Search Access

**Query patterns (via `gh search repos` or GitHub web search):**
- `gh search repos "toronto" "3d"`
- `gh search repos "toronto" "3d-massing"`
- `gh search repos "toronto" "digital twin"`
- `gh search repos "toronto" ("maplibre" OR "deck.gl" OR "cesium" OR "three.js")`
- `gh search repos "toronto" ("sumo" OR "matsim" OR "abm" OR "agent-based" OR "gtfs")`
- `gh search repos "toronto" ("lidar" OR "point cloud" OR "gaussian" OR "nerf" OR "photogrammetry")`
- `gh search repos "toronto" ("blender" OR "rayshader" OR "godot" OR "unity" OR "unreal")`
- `gh search repos "toronto" ("flood" OR "wind" OR "solar" OR "shadow" OR "thermal" OR "uhi")`

**Extra checks:**
- Verify repo metadata via `gh repo view owner/repo --json description,homepageUrl,licenseInfo,stargazerCount,pushedAt,isArchived`.
- Check the README for whether the repo is **original Toronto work** vs a trivial fork, homework stub, or empty template. Skip forks with no Toronto-specific changes and empty repos.
- Set `verification.method: github-api` and `provenance.discovered_via: github`.

---

### 7. Models with Academic / Open Data / Portal Access

**Target hubs:**
- City of Toronto Open Data Catalogue (`open.toronto.ca/catalogue/` + `open.toronto.ca/gallery/` — especially projects linked from `3D Massing`, `SolarTO`, `Property Boundaries`, `Zoning By-law`, `Development Applications`)
- Ontario GeoHub (`geohub.lio.gov.on.ca`) & `data.ontario.ca`
- Natural Resources Canada HRDEM (`open.canada.ca`)
- TRCA Open Data (`trca-camaps.opendata.arcgis.com`)
- University of Toronto (School of Cities, UTTRI, Daniels Faculty, CS/TISL, Map & Data Library)
- Toronto Metropolitan University (BEACON, Spatial Analysis blog, FCAD)
- York University, OCAD University, Carleton CIMS (Canada-wide digital twin work)
- Google Scholar / arXiv / IEEE Xplore / ResearchGate / Springer / Frontiers (`"Toronto" "3D city model"`, `"Toronto" "pedestrian wind"`, `"Toronto" "urban heat island" 3D`, `"Toronto" "flood" 3D`, `"Toronto" "noise map" 3D`)

**Extra checks:**
- Record DOI/paper page URL in `url` (or `related_urls`), note dataset availability accurately (`academic-request` vs `free-open`), and set `provenance.discovered_via: academic` or `open-data-portal`.

---

### 8. Models with 3D Asset / Game / Splat Platform Access

- **3D Printing:** MakerWorld, Printables, Thangs, Thingiverse, Cults3D (prefer free/open or clearly remarkable paid architectural sets; skip low-effort duplicates)
- **Interactive 3D Models & Scans:** Sketchfab, Polycam Explore, Luma AI / Postshot / Supersplat galleries, Turbosquid / CGTrader (only genuinely notable Toronto city/district models)
- **Games & Sims:** Steam Workshop (Cities: Skylines 1 & 2, Teardown, BeamNG, Euro/American Truck Sim, Assetto Corsa Toronto tracks!), Flightsim.to (MSFS 2020/2024), X-Plane org, Roblox (notable 1:1 Toronto showcases), Itch.io (Toronto-set 3D indie games)

---

### 9. Models with Headless / Interactive Browser Access (Verification Agents)

One of the **highest-impact** PRs a browser-capable model can make isn't even adding new entries—it's **upgrading existing entries**!
- Search `data/entries/` for `confidence: medium` or `confidence: low` or `method: search-snippet`.
- Open the live site, test whether it renders, verify whether a WebGPU fallback works, check if there is a license / GitHub link / updated metric, and capture caveats (login walls, broken tiles, outdated data).
- Upgrade `verification.method: hands-on-tested` (if you interacted with it) or `fetched-page`, update `last_verified`, and submit a clean `verify/<entry-id>` PR.

---

## Targeted Prompts for Currently Observed Gaps (Post-Wave-2)

Use these ready-to-paste prompts when running a specialized AI model against the open gaps tracked in [`docs/ROADMAP.md`](ROADMAP.md). Always check `docs/ROADMAP.md#known-gotchas--false-positive-traps` and `data/entries/` first so you skip known dead ends and false positives.

### Prompt A — Social-App & In-App 3DGS / NeRF / Indie Showcase Hunter
*(For models with X/Twitter, Bluesky, TikTok/Instagram, Reddit, Discord, Luma AI, Scaniverse, KIRI Engine, or SuperSplat app access)*

```text
You are contributing to https://github.com/adpaolucci/toronto-3d-index (347 entries as of Dec 2026).
Read AGENTS.md, docs/TAXONOMY.md, and docs/ROADMAP.md (Section 1 + Known Gotchas) first.

Target ONLY currently unindexed gaps:
1. Publicly viewable Toronto 3D Gaussian Splats / NeRFs on Luma AI, Scaniverse, KIRI Engine, and r/GaussianSplatting (CN Tower, Distillery District, Union Station, Nathan Phillips Square, Harbourfront, ROM, AGO, Don Valley, Port Lands).
2. Direct SuperSplat scene IDs for Casa Loma, Roundhouse Train Yard, Christie Pits, and Nathan Phillips Square (and check if superspl.at/user/megascapes is back online).
3. 2025–2027 indie Toronto 3D builds on X, Bluesky (#30DayMapChallenge), TikTok/Instagram reels, and Discord (MapLibre / deck.gl / Three.js / WebGPU / CesiumJS / Villiers Island / Port Lands).

Rules: Never guess URLs or licenses. Put the canonical viewer/repo/capture URL in `url:`, and the social post permalink in `provenance.social_posts`. If you cannot open the capture itself, use `verification.method: community-report` and `confidence: low`. Skip private share links and AI-image-slideshow timelapses. Output YAML files matching schema/entry.schema.json (do NOT edit docs/CATALOG.md or README.md).
```

### Prompt B — Browser / WebGPU Verification & Upgrade Agent
*(For models or humans with a real WebGPU browser and normal access to WAF-protected sites)*

```text
You are improving verification quality in https://github.com/adpaolucci/toronto-3d-index.
Run the dynamic audit command in docs/ROADMAP.md (Section 4) to list entries where `verification.method` is `search-snippet`/`community-report` or `confidence != high` (49 entries as of Dec 2026).

Pick 5–10 targets per PR (branch: verify/<scope>), prioritizing:
- oldto-historical-photo-map (check if oldto.org still loads; if not, mark status: archived, access: archived-offline)
- polycam-museum-ttc-station (WebGPU view: capture creator, capture date, license)
- suplex-3d-multiplex (re-check suplex.andrewli.app after the 1st of the month for Fly.io pause status)
- city-of-toronto-centreline, ontario-classified-point-cloud, apple-maps-dce-toronto, minimississauga, hamilton-city-dem, mygta-transit-map-3d, bylaw-dev-toronto-feasibility
- Manually inspect (do NOT scrape) WAF-blocked entries on Printables, Thingiverse, Cults3D, Thangs, Rebrickable, ResearchGate, OverTake.gg, Steam Workshop, Flightsim.to, and X-Plane Gateway.

Upgrade `verification.method` honestly to `hands-on-tested` (if interacted with) or `fetched-page`, update `last_verified`, document caveats in `notes`, and run `python3 scripts/validate.py`. Do NOT edit docs/CATALOG.md or README.md.
```

### Prompt C — Open Data, Borealis & Institutional Researcher
*(For models/humans with academic library, municipal, or GIS portal access)*

```text
You are contributing to https://github.com/adpaolucci/toronto-3d-index.
Read AGENTS.md and docs/ROADMAP.md (Sections 2 & 3 + Known Gotchas).

Hunt specifically for:
1. Direct U of T Borealis DOIs (borealisdata.ca / mdl-data.library.utoronto.ca) for *Toronto Historical Streetcar Routes (1861–1961)* and *Annexation Boundaries (1834–1967)*.
2. Newly opened York Region LiDAR/DEM/contour items (currently consultant-request only), Halton Region 3D buildings beyond Burlington, and Waterfront Toronto downloadable GIS/3D portals.
3. Publicly downloadable municipal/academic traffic microsimulation networks (Aimsun, Vissim, Paramics), public PATH GIS/IMDF vector or 3D CAD datasets, public CityBES/Enwave UBEM portals, and Billy Bishop Airport (YTZ) multi-level indoor terminal maps.
4. Permanent Toronto-city architectural scale model web pages at ROM, AGO, Gardiner Museum, Harbourfront Centre, Toronto Reference Library, U of T Daniels Faculty, or Ookwemin Minising Visitor Centre.

Note: do NOT mark open.toronto.ca datasets as archived solely because the page header text says "Retired" (confirmed template quirk). Never include gated credentials or private links. Output valid YAML under data/entries/<category>/<id>.yaml.
```

### Prompt D — Games, Racing Sims & 3D-Print Platform Hunter
*(For models/humans browsing Paradox Mods, OverTake.gg, BeamNG, Printables, MakerWorld, Thingiverse, Thangs, Cults3D)*

```text
You are contributing to https://github.com/adpaolucci/toronto-3d-index.
Read AGENTS.md and docs/ROADMAP.md (Section 2 + Known Gotchas).

Hunt specifically for:
1. A standalone full-Toronto playable map on Paradox Mods for Cities: Skylines II (we already have individual building assets).
2. Publicly downloadable Gardiner Expressway, Don Valley Parkway, or Lake Shore free-roam tracks for Assetto Corsa or BeamNG.
3. Free, high-craft standalone 3D-printable STLs/3MFs for: AGO, Old City Hall (full building), Distillery District, Scarborough Bluffs, Harbourfront, and TTC Flexity Outlook streetcars.

Rules: Link primary host pages only (never Yeggi, STLFinder, or Etsy). Confirm the city is Toronto, ON (watch out for Denver's "Union Station Area" print!). Skip keychains/coasters and pirated rips. Output valid YAML under data/entries/<category>/<id>.yaml.
```

### Prompt E — GitHub Deep-Code & Commercial AEC Specialist
*(For models/humans with GitHub/GitLab/Codeberg or LinkedIn/AEC press access)*

```text
You are contributing to https://github.com/adpaolucci/toronto-3d-index.
Read AGENTS.md and docs/ROADMAP.md (Sections 3 & 5 + Known Gotchas).

Hunt specifically for:
1. Open-source Toronto LiDAR processing pipelines (Blender, PDAL, QGIS, CloudCompare) and Rhino/Grasshopper/CityEngine Toronto starter kits on GitHub, GitLab, or Codeberg. (Avoid GitHub Search API 30 req/min rate limits by pairing site:github.com queries with REST `gh api repos/<owner>/<repo>`.)
2. Public Flybits Living Digital Twin demo URL (beyond the Oct 2026 article) and Toronto-specific documented 3D case studies/coverage specs from EagleView Canada, Cyclomedia, TomTom/HERE HD Live Map, Vu.CITY, RWDI Orbital Stack, HxGN Content Program, TestFit/Maket/Giraffe/Prevu3D, or landmark-scale Matterport tours.

Strict rules: Skip generic vendor/agency service pages and empty/duplicate GitHub forks. Verify license SPDX explicitly (omit `license` if absent or conflicting). Remember Ratio.City was acquired by Esri Canada (2023), not Autodesk. Output valid YAML under data/entries/<category>/<id>.yaml.
```

---

## Anti-Patterns to Reject

- **Hallucinated URLs** (e.g., guessing `github.com/cityoftoronto/3d-massing` without checking if it exists).
- **Generic platform homepages** with no Toronto-specific page or verified coverage (unless it is a foundational global 3D viewer/API like Google Earth, F4map, Shadowmap, or Google Photorealistic 3D Tiles).
- **SEO wrapper / scraper / AI content-farm pages** (e.g., random STL aggregator clones).
- **Single-building generic stock models** (e.g., 50 identical low-poly CN Tower renders — index the hub page or only landmark models of exceptional craft/accuracy).
- **Unverified hype posts** ("Coming soon! Built a crazy Toronto twin in 1 hour!" with no link, repo, or artifact).
- **Confusing distinct projects** (e.g., `BuildingTO.ca` vs `BuildTheEarth Canada`, or Ahmed Nadar's `TinyToronto` vs Ricky Zhang's `Tiny Toronto`).
