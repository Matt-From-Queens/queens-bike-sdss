# Queens Bicycle Infrastructure Priority SDSS

Multi-Criteria Decision Analysis (MCDA) web application for evaluating bicycle infrastructure priority across six stakeholder archetypes:

- Vision Zero
- Working Class
- Commercial Driver
- Emergency Response
- Bike Extension
- Residential Preservation

## Architecture & Key Fixes
- **Backend:** Flask serving GeoJSON candidate units from `/api/candidates` (with archetype-keyed scoring).
- **Geometry & Layout:** `MultiPoint` normalization for candidate features and a `100vh` flex container layout so `<aside class="sidebar">` and `#map` do not clip.
- **UI & Trade-offs:**
- Sidebar **Selected Unit Trade-offs** card with cached cross-archetype comparison.
- Weight-sum guardrail (target 100% for apples-to-apples custom weighting) and collapsible **Methodology & Data Notes**.
- Shareable URL state (`archetype`, `min_score`, `radius`, `lat`, `lng`, `zoom`) via **Copy Share Link**.
- Filter-aware **Export GeoJSON** downloading `queens_bike_<archetype>_min<score>.geojson` with `metadata`.

## Score Interpretation
Scores are **relative MCDA trade-off indices** (higher/warmer = stronger fit under active weights), not raw crash counts. Underlying inputs include 500ft crash context, 1/4-mi dock access, bike-gap coverage, bus overlap, and curb parking sensitivity.

## Run Locally (OSGeo-Live)
bash
cd ~/wq_sdss
python3 
app.py
Open http://127.0.0.1:5000
