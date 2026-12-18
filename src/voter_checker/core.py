"""ARA 1550 Voter Registration Checker — pure core (stdlib only).

Educational checklist/planner. Not legal advice, not an official source.
Age bands follow the widely known Brazilian pattern (16-17 and 70+ optional,
18-69 mandatory) purely as a planning heuristic; rules vary and change.
"""
from datetime import date

REFERENCE = "2026-12-18"
DOCS = ["photo_id", "proof_of_address", "birth_or_marriage_certificate"]

def _age(birth, ref):
    return ref.year - birth.year - ((ref.month, ref.day) < (birth.month, birth.day))

def demo_payload():
    return {"birth_date": "1998-04-12", "reference_date": REFERENCE, "registered": True,
            "moved_recently": True, "documents": ["photo_id", "proof_of_address"],
            "polling_place_known": False, "distance_km": 3.2, "transport": "bus",
            "queue_minutes_estimate": 25}

def analyze(p):
    if not isinstance(p, dict): raise ValueError("payload must be a JSON object")
    try:
        birth = date.fromisoformat(str(p["birth_date"]))
        ref = date.fromisoformat(str(p.get("reference_date", REFERENCE)))
    except Exception as e: raise ValueError("birth_date/reference_date must be YYYY-MM-DD") from e
    age = _age(birth, ref)
    if age < 0 or age > 130: raise ValueError("implausible age")
    if age < 16: obligation = "not_yet_eligible"
    elif age < 18 or age >= 70: obligation = "optional"
    else: obligation = "mandatory"
    docs = [str(d) for d in p.get("documents", [])]
    missing_docs = [d for d in DOCS if d not in docs]
    checks = {
        "age_eligible": age >= 16,
        "registered": bool(p.get("registered")),
        "address_current": not bool(p.get("moved_recently")),
        "documents_complete": not missing_docs,
        "polling_place_known": bool(p.get("polling_place_known")),
    }
    score = round(100 * sum(checks.values()) / len(checks))
    steps = []
    if not checks["age_eligible"]: steps.append("Wait until age 16 to register (optional at 16-17 in Brazil).")
    if not checks["registered"]: steps.append("Register with the official electoral authority; bring the documents listed.")
    if not checks["address_current"]: steps.append("You moved: request a transfer/update of your registration before the official deadline.")
    if missing_docs: steps.append("Gather missing documents: " + ", ".join(missing_docs) + ".")
    if not checks["polling_place_known"]: steps.append("Confirm your polling place/section on the official electoral site or app before election day.")
    if not steps: steps.append("All set: bring a photo ID and arrive with time to spare.")
    dist = float(p.get("distance_km", 0) or 0)
    speed = {"walk": 5, "bus": 18, "car": 30, "bike": 14}.get(str(p.get("transport", "walk")), 5)
    travel = round(dist / speed * 60) if dist else 0
    buffer_min = travel + int(p.get("queue_minutes_estimate", 20) or 0) + 15
    return {"agent": "ara1550", "reference_date": ref.isoformat(), "age": age,
            "obligation": obligation, "checks": checks, "readiness_score": score,
            "missing_documents": missing_docs, "next_steps": steps,
            "travel_minutes_estimate": travel, "leave_buffer_minutes": buffer_min,
            "disclaimer": "Educational planning aid only; not legal advice. Verify with the official electoral authority."}

def chart_svg(payload=None):
    r = analyze(payload or demo_payload())
    rows = [(k.replace("_", " "), 100 if v else 18) for k, v in r["checks"].items()]
    bars = ""
    for i, (label, v) in enumerate(rows):
        y = 70 + i * 52
        bars += (f'<text x="30" y="{y+18}" fill="#e2e8f0" font-size="15">{label}</text>'
                 f'<rect x="300" y="{y}" width="420" height="24" rx="8" fill="#1e293b"/>'
                 f'<rect x="300" y="{y}" width="{int(4.2*v)}" height="24" rx="8" fill="#38bdf8"/>'
                 f'<text x="735" y="{y+18}" fill="#38bdf8" font-size="15">{v}%</text>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 380">'
            '<rect width="800" height="380" fill="#0b1020"/>'
            '<text x="30" y="42" fill="#eef2ff" font-size="22" font-family="sans-serif">ARA 1550 · Voter readiness by check</text>'
            + bars + f'<text x="30" y="360" fill="#94a3b8" font-size="14">score {r["readiness_score"]}/100 · demo 2026-12-18 · not an official source</text></svg>\n')
