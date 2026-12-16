import re


def check_targets(record):
    targets = record["constraints"]["targets"]["value"]
    runs = record["evidence"]["runs"]
    fields = ("minecraft", "loader", "loader_version", "mod_id", "mod_version", "side")
    missing = []
    differences = []
    if not isinstance(targets, dict) or not targets:
        missing.append("targets")
        targets = {}
    if not isinstance(runs, dict):
        runs = {}
    for key, target in targets.items():
        run = runs.get(key)
        if not isinstance(target, dict) or not isinstance(run, dict):
            missing.append(key)
            continue
        for field in fields:
            expected = target.get(field)
            actual = run.get(field)
            if not all(isinstance(v, str) and v.strip() for v in (expected, actual)):
                missing.append([key, field])
            elif actual != expected:
                differences.append([key, field, expected, actual])
        built = run.get("built_sha256")
        installed = run.get("installed_sha256")
        if not all(isinstance(v, str) and re.fullmatch(r"[a-fA-F0-9]{64}", v) for v in (built, installed)):
            missing.append([key, "sha256"])
        elif built.lower() != installed.lower():
            differences.append([key, "sha256", built, installed])
    return {
        "status": "fail" if differences else "unverified" if missing else "pass",
        "step": "Compare required installations with recorded launches",
        "aspect": "Minecraft mod target and JAR identity",
        "observed": {"differences": differences, "missing": missing},
        "expected": "Exact target field matches and equal built and installed JAR SHA-256 digests",
        "evidence": ["/constraints/targets/value", "/evidence/runs"],
    }
