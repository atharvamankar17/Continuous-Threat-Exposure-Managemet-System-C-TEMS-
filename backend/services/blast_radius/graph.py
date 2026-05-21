"""
Blast Radius — Graph ML Layer
==============================
Builds a Directed Acyclic Graph (DAG) in memory using NetworkX.

Node types
----------
  user   : Google Workspace user / admin
  script : Apps Script file (.gs)
  file   : Drive / Sheets / Docs asset

Edge semantics
--------------
  user  → script  : user owns / authorises the script
  script → file   : script accesses the file via an OAuth scope

Sensitivity weights (used in the BFS decay formula)
----------------------------------------------------
  CRITICAL  → 1.0
  HIGH      → 0.75
  MEDIUM    → 0.5
  LOW       → 0.25
  NONE      → 0.1
"""

import networkx as nx

# ---------------------------------------------------------------------------
# Sensitivity weight map
# ---------------------------------------------------------------------------
SENSITIVITY_WEIGHTS = {
    "CRITICAL": 1.0,
    "HIGH": 0.75,
    "MEDIUM": 0.5,
    "LOW": 0.25,
    "NONE": 0.1,
}

# ---------------------------------------------------------------------------
# Static demo topology
# Mirrors the IEEE Student Insight Engine workspace described in the PRD.
# In production this would be fetched from PostgreSQL.
# ---------------------------------------------------------------------------
_USERS = [
    {"id": "u_atharva",    "label": "Atharva (Admin)",  "type": "user"},
    {"id": "u_ieee_lead",  "label": "IEEE_Lead",         "type": "user"},
    {"id": "u_researcher", "label": "Researcher",        "type": "user"},
]

_SCRIPTS = [
    {"id": "s0", "label": "Performance_ML_Model.gs",  "type": "script"},
    {"id": "s1", "label": "Kaggle_Data_Ingestor.gs",  "type": "script"},
    {"id": "s2", "label": "Sponsorship_Tracker.gs",   "type": "script"},
    {"id": "s3", "label": "IEEE_Member_Bot.gs",        "type": "script"},
    {"id": "s4", "label": "Dataset_Cleaner.gs",        "type": "script"},
    {"id": "s5", "label": "Export_Service.gs",         "type": "script"},
]

_FILES = [
    {"id": "f0", "label": "Student_DB.csv",        "type": "file", "sensitivity": "CRITICAL"},
    {"id": "f1", "label": "Sponsor_Leads.xlsx",    "type": "file", "sensitivity": "HIGH"},
    {"id": "f2", "label": "Mailing_List.gdoc",     "type": "file", "sensitivity": "MEDIUM"},
    {"id": "f3", "label": "Budget.xlsx",           "type": "file", "sensitivity": "HIGH"},
    {"id": "f4", "label": "ML_Outputs.csv",        "type": "file", "sensitivity": "MEDIUM"},
    {"id": "f5", "label": "Member_Registry.sheet", "type": "file", "sensitivity": "HIGH"},
]

# (source_id, target_id, scope_label)
_EDGES = [
    # user → script ownership
    ("u_atharva",    "s0", "owner"),
    ("u_atharva",    "s1", "owner"),
    ("u_ieee_lead",  "s2", "owner"),
    ("u_ieee_lead",  "s3", "owner"),
    ("u_researcher", "s4", "owner"),
    ("u_researcher", "s5", "owner"),
    # script → file access via OAuth scopes
    ("s0", "f0", "spreadsheets.readonly"),
    ("s0", "f4", "drive.file"),
    ("s1", "f0", "spreadsheets"),
    ("s1", "f4", "drive.file"),
    ("s2", "f1", "spreadsheets"),
    ("s2", "f3", "spreadsheets.readonly"),
    ("s3", "f2", "gmail.send"),
    ("s3", "f5", "spreadsheets"),
    ("s4", "f0", "drive.readonly"),
    ("s4", "f4", "drive.file"),
    ("s5", "f1", "drive.file"),
    ("s5", "f2", "docs.readonly"),
    ("s5", "f3", "spreadsheets.readonly"),
]


def build_graph() -> nx.DiGraph:
    """Construct the in-memory DAG from the static topology."""
    G = nx.DiGraph()

    for node in _USERS + _SCRIPTS + _FILES:
        G.add_node(node["id"], **node)

    for src, dst, scope in _EDGES:
        G.add_edge(src, dst, scope=scope)

    return G


def get_topology() -> dict:
    """Return nodes + edges in the shape the frontend expects."""
    G = build_graph()
    nodes = [G.nodes[n] for n in G.nodes]
    edges = [{"source": u, "target": v, "scope": d["scope"]} for u, v, d in G.edges(data=True)]
    return {"nodes": nodes, "edges": edges}


def simulate_blast_radius(script_id: str) -> dict:
    """
    BFS from the compromised script node.

    Predictive Blast Radius score (per reachable file):
        contribution = sensitivity_weight(file) / hop_distance

    Total blast_radius_pct = min(100, round(sum(contributions) / max_possible * 100))
    """
    G = build_graph()

    if script_id not in G.nodes:
        return {"blast_radius_pct": 0, "weighted_score": 0.0, "rows": []}

    # BFS — collect (node_id, hop_distance)
    visited = {}   # node_id → hop_distance
    queue = [(script_id, 0)]
    while queue:
        current, depth = queue.pop(0)
        if current in visited:
            continue
        visited[current] = depth
        for neighbour in G.successors(current):
            if neighbour not in visited:
                queue.append((neighbour, depth + 1))

    # Build result rows for every reachable *file* node (exclude the script itself)
    rows = []
    total_score = 0.0
    max_possible = sum(SENSITIVITY_WEIGHTS.values()) * len(_FILES)

    for node_id, hop in visited.items():
        if node_id == script_id or hop == 0:
            continue
        node_data = G.nodes[node_id]
        if node_data.get("type") != "file":
            continue

        sensitivity = node_data.get("sensitivity", "NONE")
        weight = SENSITIVITY_WEIGHTS.get(sensitivity, 0.1)
        contribution = weight / hop
        total_score += contribution

        risk = "danger" if sensitivity in ("CRITICAL", "HIGH") else "warning" if sensitivity == "MEDIUM" else "safe"
        rows.append({
            "depth": hop,
            "target": node_data["label"],
            "type": "File",
            "sensitivity": sensitivity,
            "weighted_score": round(contribution, 3),
            "risk": risk,
        })

    rows.sort(key=lambda r: (-r["weighted_score"], r["depth"]))
    blast_radius_pct = min(100, round((total_score / max_possible) * 100)) if max_possible else 0

    return {
        "blast_radius_pct": blast_radius_pct,
        "weighted_score": round(total_score, 3),
        "rows": rows,
    }
