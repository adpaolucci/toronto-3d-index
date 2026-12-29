# Taxonomy & Scope Guidelines

## Geographic Scope

Every entry must cover Toronto, Ontario, Canada in a meaningful way. Set `coverage.scope` accurately:

| Scope ID | Definition |
| --- | --- |
| `city-of-toronto` | Full City of Toronto (amalgamated 6 former boroughs) or most of it |
| `downtown-core` | Financial District, Entertainment District, Union Station, core downtown |
| `old-toronto` | Pre-1998 City of Toronto (Humber to Beaches / roughly Bloor–St. Clair–Danforth) |
| `neighbourhood-corridor` | Specific street, transit corridor (e.g., Line 5 Eglinton), or neighbourhood |
| `waterfront-portlands` | Waterfront, Port Lands, Villiers Island, Don River mouth, Toronto Islands |
| `landmark-site` | Single landmark, station, campus, or building (only if notable) |
| `gta-gtha` | Greater Toronto / Hamilton Area or GO Transit commuter shed |
| `ontario-provincial` | Province-wide dataset or platform that includes Toronto tiles/coverage |
| `global-with-toronto` | Global 3D map/platform/API with confirmed strong Toronto coverage |

## What Is In Scope vs Out of Scope

**In scope:**
- 3D building massing, elevation/terrain (DTM/DSM/HRDEM), LiDAR, and point clouds
- Interactive 3D web maps, isometric/illustrated city maps, and global 3D globes (major platforms)
- Digital twins & live dashboards overlaying real-time feeds onto 3D Toronto geometry
- Simulations grounded in Toronto geometry/data: traffic (SUMO, MATSim), transit (GTFS), pedestrian/crowd, flood/stormwater, wind/CFD, shadow/sun/solar, thermal/heat, zoning feasibility, urban growth
- Photogrammetry, NeRFs, 3D Gaussian Splats, and Blender/GIS pipelines
- Historical/temporal 3D reconstructions and high-craft 3D timelapse videos
- Multi-level underground/indoor maps (PATH, TTC/GO stations, tunnels)
- Downloadable 3D meshes & 3D-printable city/skyline/notable-landmark files
- Game worlds, flight-sim scenery, racing/driving tracks, and indie games depicting real Toronto
- Public physical scale models of Toronto

**Out of scope (unless directly feeding a 3D model):**
- Purely 2D maps without elevation, multi-level structure, volumetric analysis, or 3D view
- Pure photography, drone videos, or stock photos without 3D reconstruction
- Generic service-agency marketing pages ("We offer 3D scanning in Toronto!") with no public model, dataset, demo, or case study
- Duplicate re-uploads, link-aggregator spam, SEO blogs, or pirated Google/Apple Earth rips
- Generic single-asset CN Tower trinkets unless exceptionally detailed or historically notable (prefer linking the collection/tag hub)

## Categories

Defined canonically in [`data/categories.yaml`](../data/categories.yaml). When an entry spans two categories (e.g., an open-source real-time transit simulator), pick the **single most defining** primary category and capture secondary roles in `entry_type` and `tags`:

1. `official-open-data`
2. `interactive-web-maps`
3. `digital-twins`
4. `simulations`
5. `lidar-photogrammetry`
6. `historical-temporal`
7. `underground-indoor-transit`
8. `asset-models-3d-printing`
9. `games-virtual-worlds`
10. `physical-scale-models`
11. `commercial-aec-platforms`

## Access Values

- `free-open` — Freely accessible/downloadable without payment or mandatory login
- `free-account` — Free to download/use, but requires creating an account (e.g., MakerWorld, Flightsim.to)
- `freemium` — Free tier or free preview, paid upgrades/full sizes/API quotas
- `paid-commercial` — Commercial purchase, subscription, or enterprise license
- `academic-request` — Academic/research release requiring request, citation agreement, or institutional access
- `in-person-free` — Physical model viewable in person for free (e.g., Toronto City Hall lobby)
- `in-person-ticketed` — Physical model requiring paid admission (e.g., Pocket Planet Canada)
- `archived-offline` — No longer live; archived/historical reference
- `source-build-only` — No hosted live demo; must clone/build/run locally from source

## Status Values

- `active` — Live, maintained, or routinely refreshed
- `beta-wip` — Usable but explicitly labeled work-in-progress / beta / incomplete
- `research-prototype` — Hackathon or academic prototype (may lack permanent hosting)
- `static-snapshot` — Complete published snapshot, not actively updated
- `archived` — Deprecated, sunset, or read-only archive
- `unknown` — Status could not be confirmed

## Verification Method & Confidence Rubric

| Method | Meaning | Typical Max Confidence |
| --- | --- | --- |
| `hands-on-tested` | Opened and interacted with live app, dataset, or downloaded file | `high` |
| `fetched-page` | Directly fetched and read the canonical page | `high` |
| `github-api` | Inspected repository metadata & README via GitHub API / `gh` | `high` |
| `search-snippet` | Verified via search-engine result snippet without fetching full page | `medium` (or `high` for major canonical portals confirmed across multiple sources) |
| `community-report` | Seen only in a social post, comment, or article; primary link unverified | `low` (or `medium` if corroborated by reputable news media) |
