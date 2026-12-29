# Discovery Roadmap & Bounties

Known gaps and high-value areas for future human contributors and AI agents with specialized search/social-media access. If you complete one of these, feel free to update this file in a dedicated PR (or mention it in your entry PR description).

## High-Priority Gaps to Fill

### 1. Public Gaussian Splats & NeRFs of Toronto (`lidar-photogrammetry`)
- Search **Luma AI**, **Polycam Explore**, **SuperSplat / PlayCanvas**, **Scaniverse**, **r/GaussianSplatting**, and **X** for publicly viewable 3DGS/NeRF captures of the CN Tower, Distillery District, Union Station, Nathan Phillips Square, Harbourfront, ROM, AGO, Don Valley, and Port Lands.

### 2. Missing Direct Live URLs & Upgrades (`confidence: medium` → `high`)
- [`toronto-floor-area-ratio-map`](../data/entries/interactive-web-maps/toronto-floor-area-ratio-map.yaml) — add the direct School of Cities app URL (currently links to Open Data Gallery item).
- [`flybits-living-digital-twin`](../data/entries/digital-twins/flybits-living-digital-twin.yaml) — confirm whether a public live demo URL exists beyond the Oct 2026 article.
- [`suplex-3d-multiplex`](../data/entries/simulations/suplex-3d-multiplex.yaml) — check whether public hosting has launched beyond the Devpost hackathon page.
- [`city-of-toronto-3d-massing`](../data/entries/official-open-data/city-of-toronto-3d-massing.yaml) — monitor the `Retired` badge observed on the portal header in Dec 2026 and link any successor dataset if released.
- Open Data Gallery items mentioning 3D that still need direct verification: **TinyToronto** (Ahmed Nadar), **Covert Ornithological Operations** (Yegor Sak), **ASTER - Toronto Housing, Transit & 3D Explorer** (Koushik Vishal Annamalai), **Kestral** (Signalstay Inc.), **CoolWalk Toronto** (shade routing model).

### 3. Official Federal & Regional Elevation Layers (`official-open-data`)
- **Natural Resources Canada (NRCan) HRDEM** (High-Resolution Digital Elevation Model) — find and verify the exact Open Canada / STAC / GeoTIFF URL covering Toronto.
- **City of Toronto Development Applications 3D / Context Map** and **Ontario Line / Metrolinx** public 3D visualizations or GIS hubs.
- **Overture Maps Foundation** Buildings / Base layers (Toronto extract tooling).

### 4. Engineering, Environmental & Microclimate Simulations (`simulations`)
- Pedestrian-level **wind / CFD simulations** (e.g., Frontiers 2021 downtown Toronto pedestrian wind map, RWDI / academic studies).
- **Urban heat island / thermal / shade-routing** 3D maps (e.g., CoolWalk Toronto).
- **Noise mapping** (3D acoustic propagation models of Toronto highways/rail/Pearson).
- **Air quality / dispersion** 3D models.
- **Pedestrian crowd / evacuation simulations** (Union Station, Scotiabank Arena, Rogers Centre, PATH).
- **Energy / building-stock urban simulations** (e.g., CityBES / U of T buildings digital twinning / IBDT Lab).

### 5. Transit, Underground & Indoor (`underground-indoor-transit`)
- 3D station models of **Union Station**, **Spadina**, **Bloor-Yonge**, **Ontario Line** stations.
- **Toronto Transit Commission (TTC)** or **GO Transit** 3D track/tunnel/corridor visualizers and **MapLibre/Cesium** live trackers.
- **Pearson Airport (YYZ)** and **Billy Bishop (YTZ)** 3D terminal maps.

### 6. Games, Racing Sims & Virtual Worlds (`games-virtual-worlds`)
- **Cities: Skylines II** Toronto maps, heightmaps, and OSM toolkits (e.g., Paradox Mods).
- **X-Plane** Toronto/CYYZ/CYTZ scenery packs.
- **Assetto Corsa / BeamNG / rFactor** Don Valley Parkway / Lakeshore / Gardiner / downtown Toronto tracks.
- **Roblox** notable Toronto recreations.
- **Commercial video games** featuring faithful 3D Toronto recreations (document carefully in `notes`!).

### 7. Additional 3D Asset & Print Models (`asset-models-3d-printing`)
- High-craft **Printables**, **Thingiverse**, and **Cults3D** neighbourhood/landmark collections (Union Station, City Hall, ROM, Harbourfront, Distillery District, Yonge-Dundas).
- Individual standout **Sketchfab** scenes (check licenses carefully).
- Architectural CAD / Rhino / Grasshopper / CityEngine open Toronto starter kits.

### 8. Social-Media-Only & Indie Web Creations (`interactive-web-maps`, `digital-twins`)
- Search **X**, **Bluesky** (`#30DayMapChallenge`), **Reddit**, **TikTok**, and **YouTube** for new 2025–2027 MapLibre / deck.gl / Three.js / WebGPU / CesiumJS Toronto projects, especially:
  - Additional `toronto-3d` GitHub repos worth vetting (only include substantive, unique builds!)
  - Housing/zoning/shadow explorers
  - Waterfront / Port Lands / Villiers Island transformation viewers
