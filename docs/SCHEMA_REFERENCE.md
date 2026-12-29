# Schema Reference

Every entry lives in its own YAML file at:

```
data/entries/<category>/<id>.yaml
```

The machine-readable schema is [`schema/entry.schema.json`](../schema/entry.schema.json) (JSON Schema Draft 2020-12). Unknown fields are rejected (`additionalProperties: false`).

## Required Fields

| Field | Type | Constraints & Notes |
| --- | --- | --- |
| `id` | string | Lowercase kebab-case (`^[a-z0-9]+(?:-[a-z0-9]+)*$`), 3–64 chars. **Must match filename without `.yaml`.** |
| `name` | string | 2–140 chars. Official or widely recognized title. |
| `category` | enum | One of the 11 IDs in `data/categories.yaml`. **Must match parent directory name.** |
| `entry_type` | list[enum] | ≥1 unique values: `dataset`, `web-app`, `simulation`, `digital-twin`, `point-cloud`, `mesh-model`, `3d-print`, `game-world`, `flight-sim`, `physical-model`, `video-timelapse`, `research-paper`, `source-code`, `platform`, `api-tiles`. |
| `url` | string | Canonical `http://` or `https://` URL. Prefer `https://`. Duplicate canonicalized URLs fail validation. |
| `summary` | string | 25–600 chars. Neutral, factual 1–3 sentence description. |
| `coverage` | object | `{ scope: <enum>, area_notes?: string }`. See [`TAXONOMY.md`](TAXONOMY.md). |
| `access` | enum | `free-open`, `free-account`, `freemium`, `paid-commercial`, `academic-request`, `in-person-free`, `in-person-ticketed`, `archived-offline`, `source-build-only`. |
| `status` | enum | `active`, `beta-wip`, `research-prototype`, `archived`, `static-snapshot`, `unknown`. |
| `last_verified` | string | ISO date `YYYY-MM-DD` (cannot be in the future). |
| `verification` | object | `{ method: <enum>, confidence: high\|medium\|low, notes?: string }`. |
| `provenance` | object | `{ discovered_via: <enum>, added_by: string, added_date: YYYY-MM-DD, social_posts?: [url] }`. |

## Optional Fields (Add Only When Verified)

| Field | Type | Notes |
| --- | --- | --- |
| `creators` | list[string] | People, teams, institutions, or agencies. |
| `year_published` | int or string | e.g., `2026` or `'2015-2026'`. |
| `last_updated` | string | `YYYY`, `YYYY-MM`, or `YYYY-MM-DD`. |
| `repo_url` | string | Source repo URL if distinct from `url`. |
| `demo_url` | string | Live demo URL if distinct from `url`. |
| `related_urls` | list[{label, url}] | Docs, methodology, Open Data gallery items, press articles, mirrors. |
| `license` | string | Explicit license only (e.g., `MIT`, `Open Government Licence – Toronto`, `CC-BY-SA-4.0`). |
| `open_source` | boolean | `true` only if source code is publicly available. |
| `tech_stack` | list[string] | Unique list (e.g., `Three.js`, `WebGPU`, `MapLibre GL`, `Rust`, `Eclipse SUMO`). |
| `formats` | list[string] | File/streaming formats (e.g., `SHP`, `Multipatch`, `PMTiles`, `3D Tiles`, `STL`, `3MF`, `GLB`). |
| `data_sources` | list[string] | Upstream datasets (e.g., `City of Toronto 3D Massing`, `OpenStreetMap`, `TTC GTFS`). |
| `key_metrics` | string | Verified quantitative facts (building counts, scale, tiles, stars, resolution). |
| `tags` | list[string] | Lowercase kebab-case keywords for filtering. |
| `notes` | string | Caveats, limitations, rebrands, platform requirements, licensing quirks. |

## Annotated Example

```yaml
id: gta-twin-hanzpo
name: GTA Twin (3D Greater Toronto Transit Simulation)
category: digital-twins
entry_type:
  - web-app
  - digital-twin
  - simulation
  - source-code
url: https://toronto.hanznathanpo.workers.dev
repo_url: https://github.com/hanzpo/toronto
summary: To-scale 3D browser simulation of the entire GO Transit region from Niagara Falls and Kitchener to Barrie and Oshawa, combining terrain, buildings, and every bus, streetcar, subway, GO, UP Express, and VIA train on real GTFS timetables.
coverage:
  scope: gta-gtha
  area_notes: Full GO rail/bus corridor from Niagara Falls and Kitchener to Barrie and Oshawa.
access: free-open
status: active
last_verified: '2026-12-28'
verification:
  method: fetched-page
  confidence: high
provenance:
  discovered_via: github
  added_by: antigravity-agent
  added_date: '2026-12-28'
creators:
  - hanzpo
year_published: 2026
last_updated: '2026-11-11'
license: MIT
open_source: true
tech_stack:
  - TypeScript
  - React
  - Three.js
  - WebGPU
  - Rust
  - WebAssembly
  - Python
  - Cloudflare Workers
data_sources:
  - OpenStreetMap
  - Copernicus DEM
  - City of Toronto 3D Massing
  - GTFS feeds from 16 transit agencies
tags:
  - gtfs
  - transit
  - go-transit
  - ttc
  - wasm
  - webgpu
```
