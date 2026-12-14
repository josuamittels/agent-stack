import re
from collections import Counter


def check_builds(record):
    mods = record["evidence"]["mods"]
    pages = record["outputs"]
    links = Counter(re.findall(r"\[([^\]]+)\]\((mods/[^)]+\.md)\)", pages["README.md"]))
    result = {
        "step": "Reconcile mod links and build identifiers with the instance scan",
        "aspect": "Per-occurrence coverage and artifact identity",
        "status": "unverified",
        "expected": "One linked page per scanned mod with ID, version and SHA-256",
        "observed": "Incomplete scan evidence",
        "evidence": ["/evidence/mods", "/outputs"],
    }
    if not isinstance(mods, dict):
        return result
    issues = []
    for key, build in mods.items():
        if not isinstance(build, dict) or not all(
            isinstance(build.get(field), str) and build[field].strip()
            for field in ("id", "version", "sha256")
        ) or not re.fullmatch(r"[a-fA-F0-9]{64}|unknown", build["sha256"]):
            return result
        path = f"mods/{key}.md"
        if links[key, path] != 1 or path not in pages:
            issues.append(f"{path} missing or incorrectly linked")
            continue
        for field in ("id", "version", "sha256"):
            if not re.search(r"(?<![\w.-])" + re.escape(build[field]) + r"(?![\w.-])", pages[path]):
                issues.append(f"{path} missing {field}")
    result.update(status="fail" if issues else "pass",
                  observed={"mod_count": len(mods), "issues": issues})
    return result
