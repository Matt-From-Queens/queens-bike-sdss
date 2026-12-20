import json
import os
from flask import Flask, jsonify, render_template, request
import psycopg2

app = Flask(__name__)

def get_conn():
    return psycopg2.connect(
        host=os.getenv("PGHOST", "127.0.0.1"),
        port=int(os.getenv("PGPORT", "5432")),
        dbname=os.getenv("PGDATABASE", "wq_sdss"),
        user=os.getenv("PGUSER", "sdss_reader"),
        password=os.getenv("PGPASSWORD", "sdss_readonly_2026"),
    )

STAKEHOLDER_COLS = {
    "vision_zero": "score_vision_zero",
    "working_class": "score_working_class",
    "commercial_driver": "score_commercial_driver",
    "emergency_response": "score_emergency_response",
    "future_bike_expansion": "score_future_bike_expansion",
    "residential_preservation": "score_residential_preservation",
}

@app.get("/")
def index():
    return render_template("index.html")

@app.get("/api/health")
def health():
    return jsonify({"status": "ok", "db": "wq_sdss"})

@app.get("/api/candidates")
def candidates():
    archetype = request.args.get("archetype", "vision_zero")
    col = STAKEHOLDER_COLS.get(archetype)
    if not col:
        return jsonify({"error": "invalid archetype"}), 400
    sql = f"""
        SELECT jsonb_build_object(
            'type', 'FeatureCollection',
            'features', COALESCE(jsonb_agg(
                jsonb_build_object(
                    'type', 'Feature',
                    'geometry', ST_AsGeoJSON(geom)::jsonb,
                    'properties', jsonb_build_object(
                'unit_id', unit_id,
                'crashes_500ft', crashes_500ft,
                'docks_qtr_mi', docks_qtr_mi,
                'score', {col}
            )
                )
            ), '[]'::jsonb)
        )
        FROM (
            SELECT * FROM sdss_api.candidate_mcda ORDER BY {col} DESC
        ) sub;
    """
    with get_conn() as conn, conn.cursor() as cur:
        cur.execute(sql)
        fc = cur.fetchone()[0]
    return jsonify(fc if isinstance(fc, dict) else json.loads(fc))

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
