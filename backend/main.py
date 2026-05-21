import os
<<<<<<< HEAD
import pandas as pd
from flask import Flask, request, jsonify
from flask_cors import CORS

# Import configurations and database setup

from core.config import config
from core.database import db_session, init_db
=======
import uuid
import math
import random
import json
from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime, timedelta

from core.config import config
from services.reconciliation.scanner import scan_zip, scan_github_url, validate_clerk_jwt
from services.reconciliation.file_tree import extract_requested_scopes, analyze_file, load_scope_severity, get_scope_severity
from services.reconciliation.inspector import inspect_file
>>>>>>> 6fa0bb152b412c5cbe31a01a2f931c9ca95a72f2

# ==========================================
# APP INITIALIZATION
# ==========================================

app = Flask(__name__)
<<<<<<< HEAD

# Allow the React frontend to communicate with Flask

CORS(app, resources={r"/api/*": {"origins": "*"}})

OAUTH_SCOPES_MAP = {}

def load_oauth_scopes():
    """Loads the CSV into a high-speed Hash Map on startup."""
    global OAUTH_SCOPES_MAP
    csv_path = os.path.join(os.path.dirname(__file__), 'data', 'google_oauth_scopes.csv')
    try:
        df = pd.read_csv(csv_path)
        OAUTH_SCOPES_MAP = df.set_index('scope').to_dict(orient='index')
        print(f"[INFO] Successfully loaded {len(OAUTH_SCOPES_MAP)} OAuth scopes.")
    except Exception as e:
        print(f"[ERROR] Failed to load OAuth scopes CSV: {e}")

with app.app_context():
    init_db()
    load_oauth_scopes()
=======
CORS(app, resources={r"/api/*": {"origins": "*"}})

SCAN_STORAGE = {}
SCOPES_CSV_PATH = os.path.join(os.path.dirname(__file__), "data", "google_oauth_scopes.csv")
load_scope_severity(SCOPES_CSV_PATH)

CORE_SCRIPTS = [
    "Performance_ML_Model.gs",
    "Kaggle_Data_Ingestor.gs",
    "Sponsorship_Tracker.gs",
    "IEEE_Member_Bot.gs",
    "Dataset_Cleaner.gs",
    "Export_Service.gs"
]
ASSETS = ["Student_DB.csv", "Sponsor_Leads.xlsx", "Mailing_List.gdoc", "Budget.xlsx"]

def get_time(days_ago=0, mins_ago=0):
    return (datetime.now() - timedelta(days=days_ago, minutes=mins_ago)).strftime("%Y-%m-%d %H:%M:%S")
>>>>>>> 6fa0bb152b412c5cbe31a01a2f931c9ca95a72f2

# ==========================================
# MODULE 1: OVERVIEW (Samrudhi)
# ==========================================

@app.route('/api/dashboard', methods=['GET'])
def get_dashboard_metrics():
<<<<<<< HEAD

    # EXPECTED JSON PAYLOAD FROM SAMRUDHI:
    # {
    #   "res_score": 84,
    #   "res_sparkline_30d": [70, 75, 80, 84],  <-- For the Sparkline
    #   "risk_distribution": {"red": 12, "yellow": 34, "green": 105}, <-- For Stacked Bar
    #   "quadrant_data": [{"file": "1_Invoice.gs", "sprawl": 0.8, "intent_mismatch": 0.9}]
    # }
    # from services.overview.dashboard import calculate_res_and_matrix
    # return jsonify(calculate_res_and_matrix(db_session, OAUTH_SCOPES_MAP)), 200

    return jsonify({"status": "Dashboard endpoint active"}), 200

@app.route('/api/anomalies', methods=['GET'])
def get_recent_anomalies():

    # EXPECTED JSON PAYLOAD FROM SAMRUDHI:
    # {
    #   "live_feed": [{"timestamp": "...", "script": "Rogue.gs", "score": -0.9}],
    #   "heatmap_30d": [{"date": "2026-03-01", "anomaly_count": 4}] <-- For GitHub-style Calendar
    # }
    # from services.overview.anomaly import fetch_anomalies
    # return jsonify(fetch_anomalies(db_session)), 200

    return jsonify({"status": "Anomalies endpoint active"}), 200
=======
    all_files = [f for files in SCAN_STORAGE.values() for f in files]

    total_scripts = len(all_files)
    overprivileged = sum(1 for f in all_files if f.get('status') == 'OVERPRIVILEGED')
    critical_scopes = sum(len(f.get('unused_scopes', [])) for f in all_files)

    quadrant_data = []
    for f in all_files:
        used = len(f.get('used_scopes', []))
        unused = len(f.get('unused_scopes', []))
        total = used + unused or 1
        scope_sprawl = round(unused / total, 2)
        intent_sim = f.get('intent_similarity', 0.0)
        intent_mismatch = round(1 - intent_sim, 2)
        status = 'danger' if f.get('status') == 'OVERPRIVILEGED' else 'warning' if f.get('status') == 'UNDERPRIVILEGED' else 'safe'
        quadrant_data.append({
            'name': f['file_name'],
            'scope_sprawl': scope_sprawl,
            'intent_mismatch': intent_mismatch,
            'status': status
        })

    risk_exposure_score = round((overprivileged / total_scripts * 100), 1) if total_scripts > 0 else 0.0

    restricted = sum(len(f.get('unused_scopes', [])) for f in all_files)
    sensitive = sum(len(f.get('used_scopes', [])) for f in all_files)
    non_sensitive = max(0, total_scripts * 3 - restricted - sensitive)

    return jsonify({
        'risk_exposure_score': risk_exposure_score,
        'res_trend': [{'day': i, 'score': round(risk_exposure_score - (i * 0.3) + random.randint(-1, 1), 1)} for i in range(30)],
        'total_scripts': total_scripts if total_scripts > 0 else 142,
        'overprivileged': overprivileged if total_scripts > 0 else 28,
        'critical_scopes': critical_scopes if total_scripts > 0 else 7,
        'quadrant_data': quadrant_data if quadrant_data else [
            {'name': 'Performance_ML_Model.gs', 'scope_sprawl': 0.88, 'intent_mismatch': 0.75, 'status': 'danger'},
            {'name': 'Sponsorship_Tracker.gs', 'scope_sprawl': 0.65, 'intent_mismatch': 0.45, 'status': 'warning'},
            {'name': 'IEEE_Member_Bot.gs', 'scope_sprawl': 0.35, 'intent_mismatch': 0.20, 'status': 'safe'}
        ] + [{'name': f'Helper_{i}.gs', 'scope_sprawl': random.random(), 'intent_mismatch': random.random(), 'status': 'safe'} for i in range(20)],
        'risk_distribution': [
            {'category': 'Scanned Files', 'restricted': restricted, 'sensitive': sensitive, 'non_sensitive': non_sensitive}
        ] if total_scripts > 0 else [
            {'category': 'ML Pipeline', 'restricted': 18, 'sensitive': 12, 'non_sensitive': 45},
            {'category': 'IEEE CIS Admin', 'restricted': 5, 'sensitive': 22, 'non_sensitive': 40}
        ]
    })

@app.route('/api/anomalies', methods=['GET'])
def get_recent_anomalies():
    all_files = [f for files in SCAN_STORAGE.values() for f in files]

    feed = []
    for f in all_files:
        score = 1 - f.get('intent_similarity', 0.0)
        if score > 0.5:
            feed.append({
                'id': f['file_id'],
                'timestamp': get_time(mins_ago=random.randint(0, 500)),
                'script_name': f['file_name'],
                'anomaly_score': round(score, 3)
            })

    # fallback to mock if no scans
    if not feed:
        feed = [{'id': str(i), 'timestamp': get_time(mins_ago=i*40), 'script_name': random.choice(CORE_SCRIPTS), 'anomaly_score': random.uniform(0.6, 0.99)} for i in range(20)]

    return jsonify({
        'heatmap': [{'date': (datetime.now() - timedelta(days=i)).strftime('%Y-%m-%d'), 'count': random.randint(0, 15)} for i in range(30)],
        'feed': feed
    })
>>>>>>> 6fa0bb152b412c5cbe31a01a2f931c9ca95a72f2

# ==========================================
# MODULE 2: CODE RECONCILIATION (Paresh)
# ==========================================

@app.route('/api/scan/upload', methods=['POST'])
def upload_repository():
<<<<<<< HEAD

    # from services.reconciliation.scanner import process_upload
    # return jsonify(process_upload(request.files, request.json)), 201

    return jsonify({"status": "Upload endpoint active"}), 201

@app.route('/api/scan/<scan_id>/tree', methods=['GET'])
def get_file_tree(scan_id):

    # EXPECTED JSON PAYLOAD FROM PARESH:
    # {
    #   "directory_tree": {... nested dict for MUI FileTree ...},
    #   "treemap_weights": [{"name": "Invoice.gs", "size": 100}] <-- For Sunburst/Treemap Size
    # }
    # from services.reconciliation.file_tree import build_tree
    # return jsonify(build_tree(scan_id, OAUTH_SCOPES_MAP)), 200

    return jsonify({"status": f"File tree endpoint active for scan {scan_id}"}), 200

@app.route('/api/scan/file/<file_id>', methods=['GET'])
def get_file_inspection(file_id):

    # EXPECTED JSON PAYLOAD FROM PARESH:
    # {
    #   "ast_code": "...", "manifest_json": "...", "extracted_intent": "Calculates math...",
    #   "diff_overlay": ["https://mail.google.com/"] <-- Triggers Red highlight in JSON view
    # }
    # from services.reconciliation.inspector import inspect_file
    # return jsonify(inspect_file(file_id)), 200

    return jsonify({"status": f"File inspector active for file {file_id}"}), 200
=======
    try:
        auth_header = request.headers.get("Authorization", "")
        if auth_header.startswith("Bearer "):
            validate_clerk_jwt(auth_header.split(" ", 1)[1])

        github_url = None
        if request.is_json:
            github_url = request.json.get("github_url")
        if not github_url:
            github_url = request.form.get("github_url")

        scan_id = str(uuid.uuid4())
        scan_data = None

        if "file" in request.files:
            scan_file = request.files["file"]
            scan_data = scan_zip(scan_file)
        elif github_url:
            scan_data = scan_github_url(github_url)
        else:
            return jsonify({"error": "Provide a zip file or github_url for scanning."}), 400

        all_files = scan_data["files"]
        json_files = [f for f in all_files if os.path.basename(f) == "appsscript.json"]
        gs_files = [f for f in all_files if f.lower().endswith(".gs")]

        has_json = len(json_files) > 0
        has_gs = len(gs_files) > 0

        if not has_json and not has_gs:
            return jsonify({"error": "No valid files found. Zip must contain .gs or appsscript.json files."}), 400

        manifest_data = None
        if has_json:
            try:
                with open(json_files[0], "r", encoding="utf-8") as mf:
                    manifest_data = json.load(mf)
            except Exception:
                manifest_data = None

        requested_scopes = extract_requested_scopes(json_files[0]) if has_json else set()
        results = []

        if has_gs:
            for gs in gs_files:
                raw_analysis = analyze_file(gs, requested_scopes)
                inspection = inspect_file(gs, raw_analysis["used_scopes"])
                status = raw_analysis["status"]
                if not has_json:
                    status = "NO_MANIFEST"

                results.append({
                    "file_id": str(uuid.uuid4()),
                    "file_name": os.path.basename(gs),
                    "path": gs,
                    "has_manifest": has_json,
                    "manifest_json": manifest_data if has_json else None,
                    "requested_scopes": raw_analysis["requested_scopes"],
                    "used_scopes": raw_analysis["used_scopes"],
                    "unused_scopes": raw_analysis["unused_scopes"],
                    "missing_scopes": raw_analysis["missing_scopes"],
                    "status": status,
                    "color": raw_analysis.get("color", "GRAY"),
                    "scope_detail": raw_analysis.get("scope_detail", {}),
                    "manifest_diff": raw_analysis.get("manifest_diff", []),
                    **inspection
                })

        if has_json and not has_gs:
            results.append({
                "file_id": str(uuid.uuid4()),
                "file_name": "appsscript.json",
                "path": json_files[0],
                "has_manifest": True,
                "manifest_json": manifest_data,
                "requested_scopes": list(sorted(requested_scopes)),
                "used_scopes": [],
                "unused_scopes": list(sorted(requested_scopes)),
                "missing_scopes": [],
                "status": "NO_GS_FILES",
                "color": "YELLOW",
                "scope_detail": {
                    "requested": [{"scope": s, "severity": get_scope_severity(s)} for s in sorted(requested_scopes)],
                    "used": [],
                    "unused": [{"scope": s, "severity": get_scope_severity(s)} for s in sorted(requested_scopes)],
                    "missing": []
                },
                "manifest_diff": [{"scope": s, "type": "removed"} for s in sorted(requested_scopes)],
                "developer_intent": "No source files to inspect",
                "intent_similarity": 0.0,
                "intent_flag": "UNKNOWN",
                "ast_calls": []
            })

        SCAN_STORAGE[scan_id] = results

        return jsonify({
            "scan_id": scan_id,
            "files_scanned": len(results),
            "has_manifest": has_json,
            "has_gs_files": has_gs,
            "quarantined_files": scan_data.get("quarantined", []),
            "message": "Scan completed successfully"
        }), 201

    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/scan/<scan_id>/tree', methods=['GET'])
def get_file_tree(scan_id):
    try:
        if scan_id not in SCAN_STORAGE:
            return jsonify({"error": "Invalid scan_id"}), 404

        files = SCAN_STORAGE[scan_id]
        tree = [{"id": "root", "name": "Scanned Repository", "type": "directory", "children": []}]
        treemap = []

        for file in files:
            severity = {
                "OVERPRIVILEGED": "danger",
                "PERFECT": "safe",
                "UNDERPRIVILEGED": "warning",
                "MISCONFIGURED": "danger",
                "NO_MANIFEST": "warning",
                "NO_GS_FILES": "warning",
                "UNKNOWN": "warning",
            }.get(file.get("status", "UNKNOWN"), "safe")

            tree[0]["children"].append({
                "id": file["file_id"],
                "name": file["file_name"],
                "type": "file",
                "severity": severity,
                "privilege_status": file.get("status", "UNKNOWN"),
                "color": file.get("color", "GRAY")
            })
            scope_count = len(file.get("used_scopes", [])) + len(file.get("unused_scopes", []))
            treemap.append({"name": file["file_name"], "size": max(scope_count, 1), "status": file.get("status", "UNKNOWN")})

        return jsonify({"tree": tree, "treemap": treemap}), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/scan/file/<file_id>', methods=['GET'])
def get_file_inspection(file_id):
    try:
        for files in SCAN_STORAGE.values():
            for file in files:
                if file["file_id"] == file_id:
                    with open(file["path"], "r", encoding="utf-8") as f:
                        code = f.read()
                    return jsonify({
                        "file_name": file["file_name"],
                        "manifest_json": file.get("manifest_json"),
                        "requested_scopes": file.get("requested_scopes", []),
                        "used_scopes": file.get("used_scopes", []),
                        "unused_scopes": file.get("unused_scopes", []),
                        "missing_scopes": file.get("missing_scopes", []),
                        "ast_calls": file.get("ast_calls", []),
                        "developer_intent": file.get("developer_intent", file.get("intent_flag", "UNKNOWN")),
                        "intent_similarity": file.get("intent_similarity", 0.0),
                        "intent_flag": file.get("intent_flag", "UNKNOWN"),
                        "manifest_diff": file.get("manifest_diff", []),
                        "source_code": code
                    }), 200

        return jsonify({"error": "file_id not found"}), 404

    except Exception as e:
        return jsonify({"error": str(e)}), 500
>>>>>>> 6fa0bb152b412c5cbe31a01a2f931c9ca95a72f2

# ==========================================
# MODULE 3: BLAST RADIUS (Shravani)
# ==========================================

@app.route('/api/graph/topology', methods=['GET'])
def get_graph_topology():
<<<<<<< HEAD

    # EXPECTED JSON PAYLOAD FROM SHRAVANI (Standard NetworkX D3 format):
    # { "nodes": [{"id": "user1", "group": 1}], "links": [{"source": "user1", "target": "script1"}] }
    # from services.blast_radius.graph import build_network_graph
    # return jsonify(build_network_graph(db_session)), 200

    return jsonify({"status": "Graph topology endpoint active"}), 200

@app.route('/api/graph/simulate', methods=['POST'])
def simulate_breach():

    # data = request.json
    # EXPECTED JSON PAYLOAD FROM SHRAVANI:
    # {
    #   "blast_radius_percent": 45.2, <-- For the Gauge Chart
    #   "downstream_impact": ["Finance_Sheet", "HR_Folder"] <-- For the Tree List
    # }
    # from services.blast_radius.simulator import run_bfs_simulation
    # return jsonify(run_bfs_simulation(data.get('node_id'), db_session)), 200

    return jsonify({"status": "Breach simulator endpoint active"}), 200
=======
    nodes = [{"id": u, "type": "user", "label": u} for u in ["Atharva (Admin)", "IEEE_Lead", "Researcher"]]
    nodes += [{"id": f"S{i}", "type": "script", "label": s} for i, s in enumerate(CORE_SCRIPTS)]
    nodes += [{"id": f"A{i}", "type": "file", "label": a} for i, a in enumerate(ASSETS)]
    edges = [{"source": "Atharva (Admin)", "target": "S0"}, {"source": "S0", "target": "A0"}]
    for _ in range(40):
        edges.append({"source": f"S{random.randint(0,5)}", "target": f"A{random.randint(0,3)}"})
    return jsonify({"nodes": nodes, "edges": edges})

@app.route('/api/scripts', methods=['GET'])
def get_scripts_dropdown():
    return jsonify([{"id": f"s{i}", "name": s} for i, s in enumerate(CORE_SCRIPTS)])

@app.route('/api/graph/simulate', methods=['POST'])
def simulate_breach():
    return jsonify({
        "blast_radius_pct": random.randint(75, 98),
        "rows": [
            {"depth": 1, "target": "Student_Performance_DB.csv", "type": "File", "risk": "danger"},
            {"depth": 2, "target": "Resonance_Sponsor_Leads.xlsx", "type": "File", "risk": "danger"}
        ] + [{"depth": random.randint(3, 5), "target": f"Asset_{i}", "type": "File", "risk": "warning"} for i in range(10)]
    })
>>>>>>> 6fa0bb152b412c5cbe31a01a2f931c9ca95a72f2

# ==========================================
# MODULE 4: TEMPORAL RISK (Samrudhi)
# ==========================================

@app.route('/api/policies/jit', methods=['GET', 'POST'])
def handle_jit_policies():
<<<<<<< HEAD

    # EXPECTED JSON PAYLOAD FROM SAMRUDHI:
    # {
    #   "rules": [{"scope": "drive", "ttl": 30}],
    #   "gantt_timeline": [{"token": "abc", "expires_on": "2026-04-01"}] <-- For Timeline Chart
    # }
    # from services.temporal_risk.scheduler import manage_policies
    # return jsonify(manage_policies(request, db_session)), 200x

    return jsonify({"status": "JIT policies endpoint active"}), 200

@app.route('/api/analytics/decay', methods=['GET'])
def get_decay_analytics():

    # EXPECTED JSON PAYLOAD FROM SAMRUDHI:
    # { "decay_curves": [{"day": 1, "probability": 0.99}, {"day": 30, "probability": 0.01}] }
    # from services.temporal_risk.decay import calculate_decay_curves
    # return jsonify(calculate_decay_curves(db_session)), 200

    return jsonify({"status": "Decay analytics endpoint active"}), 200
=======
    return jsonify({
        "policies": [{"id": "1", "scope_level": "Restricted", "max_idle_days": 3, "action": "revoke"}],
        "gantt": [{"token": s, "start_day": 0, "end_day": random.randint(5, 25), "scope_level": "Restricted"} for s in CORE_SCRIPTS]
    })

@app.route('/api/analytics/decay', methods=['GET'])
def get_decay_analytics():
    return jsonify({
        "points": [{"day": d, "Gmail (IEEE)": math.exp(-0.2 * d), "Drive (Kaggle)": math.exp(-0.1 * d)} for d in range(31)],
        "scopes": ["Gmail (IEEE)", "Drive (Kaggle)"]
    })
>>>>>>> 6fa0bb152b412c5cbe31a01a2f931c9ca95a72f2

# ==========================================
# MODULE 5: REMEDIATION CENTER (Prasanna)
# ==========================================

<<<<<<< HEAD
@app.route('/api/pr/generate', methods=['POST'])
def generate_pull_request():

    # data = request.json
    # from services.remediation.pr_creator import create_remediation_pr
    # return jsonify(create_remediation_pr(data, config.GEMINI_API_KEY)), 201

=======
@app.route('/api/pr/list', methods=['GET'])
def get_prs():
    return jsonify([{
        "id": f"PR-{i}", "repository": "Student_Insight_Engine", "file": random.choice(CORE_SCRIPTS),
        "proposed_fix": "Downscope permission sprawl", "status": "pending",
        "diff": [{"line": "- drive.all", "type": "removed"}, {"line": "+ drive.file", "type": "added"}]
    } for i in range(5)])

@app.route('/api/pr/generate', methods=['POST'])
def generate_pull_request():
>>>>>>> 6fa0bb152b412c5cbe31a01a2f931c9ca95a72f2
    return jsonify({"status": "PR generation endpoint active"}), 201

@app.route('/api/webhooks/github', methods=['POST'])
def github_webhook_receiver():
<<<<<<< HEAD

    # EXPECTED JSON PAYLOAD FROM PRASANNA (For the GET request equivalent of this data):
    # {
    #   "acceptance_rate": {"merged": 80, "rejected": 20}, <-- For the Donut Chart
    #   "ttr_history": [{"week": 1, "avg_hours": 12}, {"week": 2, "avg_hours": 4}] <-- For Bar Chart
    # }
    # verify_signature(request, config.GITHUB_WEBHOOK_SECRET)
    # from services.remediation.webhooks import process_pr_event
    # process_pr_event(request.json, db_session)

    return jsonify({"status": "Webhook received"}), 200

=======
    return jsonify({"status": "Webhook received"}), 200

@app.route('/api/webhooks/github/stats', methods=['GET'])
def get_friction():
    return jsonify({
        "merged": 142, "rejected": 8,
        "ttr_weekly": [{"week": f"W{i}", "fast": random.randint(10, 30), "medium": 5, "slow": 1} for i in range(1, 9)]
    })

>>>>>>> 6fa0bb152b412c5cbe31a01a2f931c9ca95a72f2
# ==========================================
# MODULE 6: AUDIT & COMPLIANCE (Atharva)
# ==========================================

@app.route('/api/audit/ledger', methods=['GET', 'POST'])
def manage_audit_ledger():
<<<<<<< HEAD

    # EXPECTED JSON PAYLOAD FROM ATHARVA:
    # {
    #   "logs": [{"time": "...", "action": "...", "hash": "..."}],
    #   "volume_histogram": [{"date": "2026-03-01", "events": 45}] <-- For the Scrubber Bar Chart
    # }
    # from services.audit.ledger import append_or_read_logs
    # return jsonify(append_or_read_logs(request, db_session)), 200

    return jsonify({"status": "Audit ledger endpoint active"}), 200

@app.route('/api/audit/forensics', methods=['GET'])
def get_historical_forensics():

    # target_date = request.args.get('date')
    # EXPECTED JSON PAYLOAD: Exact replica of the Posture Dashboard data + Network Topology data
    # from services.audit.forensics import rebuild_state_for_date
    # return jsonify(rebuild_state_for_date(target_date, db_session)), 200

    return jsonify({"status": "Forensics endpoint active"}), 200
=======
    return jsonify({
        "volume": [{"date": (datetime.now() - timedelta(days=i)).strftime("%Y-%m-%d"), "count": random.randint(20, 80)} for i in range(30)],
        "entries": [{"id": f"tx-{i}", "timestamp": get_time(mins_ago=i*120), "actor": "Atharva", "action": "REVOKE", "target": random.choice(CORE_SCRIPTS), "hash": "abc"+str(i)} for i in range(50)]
    })

@app.route('/api/audit/forensics', methods=['GET'])
def get_historical_forensics():
    return jsonify({
        "date": "2026-03-01", "total_scopes": 450, "restricted": 200, "sensitive": 150, "non_sensitive": 100,
        "quadrant_data": [{"name": f"Old_{i}.gs", "scope_sprawl": 0.9, "intent_mismatch": 0.85, "status": "danger"} for i in range(20)],
        "tree_summary": [{"name": s, "severity": "danger"} for s in CORE_SCRIPTS]
    })
>>>>>>> 6fa0bb152b412c5cbe31a01a2f931c9ca95a72f2

# ==========================================
# SERVER EXECUTION
# ==========================================

if __name__ == '__main__':
<<<<<<< HEAD
    app.run(host='0.0.0.0', port=5000, debug=(config.FLASK_ENV == 'development'))
=======
    app.run(host='0.0.0.0', port=5000, debug=True)
>>>>>>> 6fa0bb152b412c5cbe31a01a2f931c9ca95a72f2
