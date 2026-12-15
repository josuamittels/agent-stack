"""Compare the supplied inventory with the two player lists in Markdown."""

import re
from collections import Counter


def player_coverage(record):
    report = record.get("outputs", {}).get("main")
    evidence = record.get("evidence", {})
    ids = evidence.get("player_ids")
    result = {
        "status": "unverified",
        "step": "Compare player identifiers",
        "aspect": "Register and profile coverage",
        "observed": "Missing or malformed inventory or report",
        "expected": "One register row and one heading per unique player ID",
        "evidence": ["/outputs/main", "/evidence/player_ids"],
    }
    if not isinstance(report, str) or not report.strip() or not isinstance(ids, list):
        return result
    if not all(isinstance(i, str) and re.fullmatch(r"P[0-9]+", i) for i in ids):
        return result
    rows = re.findall(r"^\|[ \t]*(P[0-9]+)[ \t]*\|", report, re.M)
    headings = re.findall(r"^####[ \t]+(P[0-9]+)\b", report, re.M)
    result["observed"] = {"inventory": ids, "rows": rows, "profiles": headings}
    if not ids and not rows and not headings:
        reason = evidence.get("empty_reason")
        if isinstance(reason, str) and reason.strip():
            result["status"] = "not_applicable"
            result["evidence"].append("/evidence/empty_reason")
        return result
    matches = len(ids) == len(set(ids)) and Counter(ids) == Counter(rows) == Counter(headings)
    result["status"] = "pass" if matches else "fail"
    return result
