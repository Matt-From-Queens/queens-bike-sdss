# Queens Bicycle Infrastructure Priority SDSS

Interactive Spatial Decision Support System (SDSS) for prioritizing bicycle infrastructure candidate units across Western Queens using stakeholder-weighted Multi-Criteria Decision Analysis (MCDA).

**Live Demo:** https://matt-from-queens.github.io/queens-bike-sdss/

## Archetypes & Features
- **Stakeholder Archetypes:** Vision Zero, Working Class, Commercial Driver, Emergency Response, Bike Extension, and Residential Preservation.
- **Client Filtering:** Score sliders, radius controls, and per-unit archetype trade-off comparisons in Leaflet.
- **Static Export:** Client-side GeoJSON `FeatureCollection` download (`EPSG:4326`).

## Repository Layout
- `docs/index.html` — Static GitHub Pages web app, MCDA controls, and capture-phase `#export-geojson` guard.
- `docs/candidates.json` — Pre-exported `MultiPoint` GeoJSON dataset (`unit_id`, `crashes_500ft`, `docks_qtr_mi`, `score`, `scores`).
- `data/`, `modeler/`, `raw/` — Local scratch/pipeline folders excluded via `.gitignore`.

## Static Export & Validation
- GitHub Pages serves static assets only; `#export-geojson` intercepts clicks in the capture phase (`stopImmediatePropagation()`) to export from `rawGeoJSON` (falling back to `./candidates.json`) when `/api/candidates` is unavailable.
- Verified `wq_sdss_working_class.geojson` in QGIS for `EPSG:4326` alignment over Queens, zero GEOS validity errors, and populated attribute/score fields.

## Local Preview & Deploy
```bash
cd ~/wq_sdss/docs && python3 -m http.server 8000
```
