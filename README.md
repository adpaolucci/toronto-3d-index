# Toronto 3D Index

A curated, schema-validated, open-source index of **3D models, interactive maps, digital twins, simulations, point clouds, underground networks, virtual worlds, and physical scale models** of **Toronto, Ontario, Canada**.

Built to be maintained collaboratively by **humans and AI research/coding agents** with diverse search and social media access via conflict-free pull requests.

> Browse the complete searchable catalog: **[`docs/CATALOG.md`](docs/CATALOG.md)**

## Index Snapshot

<!-- CATALOG:START -->
> **Indexed resources:** `84` · **Free/Open:** `54` · **Open Source:** `33` · **High-confidence verified:** `67` · **Last verified:** `2026-12-28`

| Category | Count | Highlights |
| --- | ---: | --- |
| [Official & Open Geospatial Data](docs/CATALOG.md#official-open-data) | 10 | [City of Toronto 3D Massing](https://open.toronto.ca/dataset/3d-massing/), [City of Toronto Web Map Services (Hillshade & Orthoimagery)](https://open.toronto.ca/dataset/web-map-services/), [Ontario Classified Point Cloud (LiDAR-Derived)](https://geohub.lio.gov.on.ca/maps/mnrf::ontario-classified-point-cloud-lidar-derived/about), *+7 more* |
| [Interactive 3D Web Maps & Viewers](docs/CATALOG.md#interactive-web-maps) | 16 | [Apple Maps Detailed City Experience (Toronto)](https://en.wikipedia.org/wiki/Detailed_City_Experience), [Awesome Slop Cities (Interactive World Map incl. Toronto)](https://zz85.github.io/slop-cities/map/), [Downtown Toronto · 3D (apanic30)](https://github.com/apanic30/toronto-3d), *+13 more* |
| [Digital Twins & Real-Time City Dashboards](docs/CATALOG.md#digital-twins) | 10 | [City Digital Twin Ontology (U of T Urban Data Research Centre)](https://github.com/csse-uoft/city-digital-twin-ontology), [Digital Twins for Planning and Construction (TMU BEACON)](https://www.torontomu.ca/beacon/projects/digital-twins-for-planning-and-construction/), [FlowTO (On-Device Traffic & Transit Digital Twin of Toronto)](https://github.com/Lironktf/flowTO), *+7 more* |
| [Simulations & Analytical Models](docs/CATALOG.md#simulations) | 11 | [6ixth Sense (3D Construction & Traffic Impact Analyzer)](https://github.com/abishanB/6ixthSense), [Envisioning Climate Futures (U of T Flood Modeling)](https://web.cs.toronto.edu/news-events/news/envisioning-climate-futures), [Explore Flood Resilience in Toronto (TMU Spatial)](https://spatial.blog.torontomu.ca/2024/11/26/explore-flood-resilience-in-toronto-an-interactive-mapping-tool/), *+8 more* |
| [LiDAR, Point Clouds, Photogrammetry & Splats](docs/CATALOG.md#lidar-photogrammetry) | 5 | [3D Pole Detection & Dimensioning (Toronto-3D LiDAR)](https://github.com/Danimannnm/3D-PointCloud-Segmentation-OBB), [EventSplat: 3D Gaussian Splatting (U of T TISL)](https://tisl.cs.toronto.edu/publications/EventSplat%3A%203D%20Gaussian%20Splatting%20from%20Moving%20Event%20Cameras%20for%20Real-time%20Rendering), [Powerline Detection from 3D LiDAR Point Clouds (Toronto-3D)](https://github.com/liuxinren456852/powerline-detection-from-3D-LiDAR-point-clouds), *+2 more* |
| [Historical & Time-Lapse 3D Models](docs/CATALOG.md#historical-temporal) | 5 | [Mapping Development Changes Along the Eglinton Crosstown Corridor](https://schoolofcities.utoronto.ca/mapping-development-changes-along-the-eglinton-crosstown-corridor/), [Mapping Toronto's Post-War Urban Sprawl & Infill Growth (1945–2021)](https://spatial.blog.torontomu.ca/2025/11/18/mapping-torontos-post-war-urban-sprawl-infill-growth-1945-2021/), [The Evolution of Toronto \| 3D City Timelapse (1700–Now)](https://www.youtube.com/watch?v=J6iIB_KUQZ4), *+2 more* |
| [Underground, PATH, Transit & Indoor 3D](docs/CATALOG.md#underground-indoor-transit) | 3 | [PATH Map (Mappedin)](https://pathmap.to/), [Pathmap (Toronto PATH + 360° Views)](https://pathmap.ca/), [Toronto Path App](https://torontopathapp.com/) |
| [Downloadable 3D Assets & Printable Models](docs/CATALOG.md#asset-models-3d-printing) | 5 | [Detailed Printable Model of Toronto (Thangs / r/toronto)](https://than.gs/m/1127876), [Sketchfab: Toronto 3D Models Hub](https://sketchfab.com/tags/toronto), [TerraPrinter: Downtown Toronto 3D Printable City Model](https://terraprinter.com/maps/downtown-toronto/), *+2 more* |
| [Games, Flight Sims & Virtual Worlds](docs/CATALOG.md#games-virtual-worlds) | 12 | [BuildTheEarth Canada (Toronto 1:1 Minecraft)](https://github.com/BTE-Canada), [Cities: Skylines — Toronto Workshop Collection](https://steamcommunity.com/workshop/filedetails/?id=546394412), [Cities: Skylines — Toronto, Canada 2.0 Refined](https://steamcommunity.com/sharedfiles/filedetails/?id=407345037), *+9 more* |
| [Physical Scale Models & Exhibitions](docs/CATALOG.md#physical-scale-models) | 2 | [Pocket Planet Canada (formerly Little Canada)](https://pocketplanet.ca/toronto/), [TinyTO — Toronto City Hall Interactive City Model](https://www.toronto.ca/business-economy/partnerships-sponsorships-donations/partner-2/creating-a-new-state-of-the-art-city-model/) |
| [Commercial, AEC & Enterprise Platforms](docs/CATALOG.md#commercial-aec-platforms) | 5 | [Ecopia AI High-Precision Digital Map of Toronto](https://www.ecopiatech.com/resources/news/ecopia-ai-announces-the-delivery-of-a-high-precision-digital-map-of-the-city-of-toronto-to-support-the-advancement-of-autonomous-vehicles), [Equator Studios — City of Toronto GIS Data](https://gis.equatorstudios.com/gis/canada/ontario_city_of_toronto/), [Google Maps Platform Photorealistic 3D Tiles](https://developers.google.com/maps/documentation/tile/use-renderer), *+2 more* |
<!-- CATALOG:END -->

## Why This Repo Exists

Toronto's 3D ecosystem is scattered across municipal portals, academic labs, indie WebGPU/MapLibre repos, Reddit threads, X build threads, YouTube timelapses, Discord-coordinated Minecraft servers, Steam Workshop, Printables/MakerWorld, and Flightsim.to. This repository provides:

1. **One canonical YAML file per resource** (`data/entries/<category>/<id>.yaml`) so parallel PRs from different people and AI models rarely conflict.
2. **Strict JSON Schema validation + duplicate URL detection** (`scripts/validate.py` + GitHub Actions CI).
3. **Transparent verification & provenance** recording *how* each entry was discovered (`web-search`, `reddit`, `x-twitter`, `youtube`, `github`, etc.), *how* it was verified (`fetched-page`, `github-api`, `search-snippet`, `hands-on-tested`), and its confidence level.
4. **Auto-generated catalog** ([`docs/CATALOG.md`](docs/CATALOG.md)) and README summary rebuilt automatically on merge to `main`.
5. **Turnkey instructions for AI models** with varying tool access to search, verify, and submit clean PRs without hallucinations or duplicates.

## Quick Navigation

| Document | Purpose |
| --- | --- |
| [`docs/CATALOG.md`](docs/CATALOG.md) | Full generated index of all entries organized by category |
| [`AGENTS.md`](AGENTS.md) | Authoritative operating rules for AI coding and research agents |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | How to add, update, or verify entries (humans & agents) |
| [`docs/AI_RESEARCH_PLAYBOOK.md`](docs/AI_RESEARCH_PLAYBOOK.md) | Copy-paste prompts & search strategies for models with web/X/Reddit/YouTube/LinkedIn/GitHub access |
| [`docs/SOCIAL_DISCOVERY_SOURCES.md`](docs/SOCIAL_DISCOVERY_SOURCES.md) | Subreddits, hashtags, portals, forums, and 3D platforms to search |
| [`docs/TAXONOMY.md`](docs/TAXONOMY.md) | Scope rules (Toronto vs GTA/global), categories, and rating definitions |
| [`docs/SCHEMA_REFERENCE.md`](docs/SCHEMA_REFERENCE.md) | Annotated field-by-field YAML specification |
| [`docs/PR_WORKFLOW.md`](docs/PR_WORKFLOW.md) | Branching, validation, CI checks, and PR checklist |
| [`docs/ROADMAP.md`](docs/ROADMAP.md) | High-priority gaps and discovery bounties for future PRs |

## Quick Start for Contributors

### Add an entry via Pull Request

```bash
git clone https://github.com/adpaolucci/toronto-3d-index.git
cd toronto-3d-index
git checkout -b add/<entry-id>

# Create data/entries/<category>/<entry-id>.yaml (see docs/SCHEMA_REFERENCE.md)

pip install -r scripts/requirements.txt
python3 scripts/validate.py
# Optional: check live reachability (warnings only)
python3 scripts/validate.py --check-urls
```

You **do not** need to edit `docs/CATALOG.md` or `README.md` in your PR — a GitHub Action automatically regenerates them when your PR merges to `main` (preventing merge conflicts across concurrent PRs).

### Don't want to write YAML?

Open a GitHub issue using the **Suggest a 3D Resource** form (`.github/ISSUE_TEMPLATE/add-entry.yml`) or **Report Stale / Broken Entry** form (`.github/ISSUE_TEMPLATE/update-or-broken-link.yml`).

### Using an AI model to find new entries?

Give your agent/model the URL or contents of [`AGENTS.md`](AGENTS.md) and [`docs/AI_RESEARCH_PLAYBOOK.md`](docs/AI_RESEARCH_PLAYBOOK.md). Those docs include specialized research prompts for models with **X/Twitter**, **Bluesky**, **Reddit**, **YouTube**, **TikTok/Instagram**, **LinkedIn**, **GitHub**, **academic search**, or **general web search**.

### Help close currently observed gaps

See [`docs/ROADMAP.md`](docs/ROADMAP.md) for **step-by-step gap-closure instructions**, **known false-positive traps**, and a live command listing entries needing verification upgrades—paired with 5 ready-to-paste targeted prompts in [`docs/AI_RESEARCH_PLAYBOOK.md`](docs/AI_RESEARCH_PLAYBOOK.md#targeted-prompts-for-currently-observed-gaps-post-wave-2) for social/in-app 3DGS captures, browser/WebGPU verification, open-data/Borealis research, games/3D prints, and GitHub/AEC deep dives.

## License

- Index structure, scripts, and documentation are licensed under the [MIT License](LICENSE).
- Indexed third-party resources retain their own respective licenses and terms of use.

> **Disclaimer:** This is an independent community index and is not affiliated with the City of Toronto, Metrolinx, TTC, TRCA, the Government of Ontario, or any listed project creator.
