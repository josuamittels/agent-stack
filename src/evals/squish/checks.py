"""Reconcile supplied text sizes and declared exact literals, without quality judgments."""
import math


def result(status, aspect, observed, expected):
    return {
        "status": status,
        "step": "Preservation and measurement",
        "aspect": aspect,
        "observed": observed,
        "expected": expected,
        "evidence": ["/evidence/resources", "/evidence/protected_literals", "/outputs"],
    }


def resources(record):
    items = record.get("evidence", {}).get("resources")
    if not isinstance(items, list) or not items:
        raise ValueError("A non-empty resource list is required")
    outputs = record.get("outputs")
    if not isinstance(outputs, dict):
        raise ValueError("Complete resource outputs are required")
    indexed = {}
    for item in items:
        if not isinstance(item, dict):
            raise ValueError("Resource entries must be objects")
        key = item.get("output_key")
        if not isinstance(key, str) or not key or key in indexed:
            raise ValueError("Each resource needs a unique output_key")
        if not isinstance(item.get("path"), str) or not item["path"]:
            raise ValueError("Each resource needs its destination path")
        if not isinstance(item.get("before_text"), str) or not isinstance(outputs.get(key), str):
            raise ValueError("Complete before and after text is required for " + key)
        indexed[key] = (item, outputs[key])
    return indexed


def counts(text):
    return {"bytes": len(text.encode("utf-8")), "characters": len(text), "words": len(text.split())}


def check_resource_sizes(record):
    try:
        indexed = resources(record)
    except (ValueError, TypeError, AttributeError) as exc:
        return result("unverified", "text sizes", str(exc), "complete resource snapshots")
    observations, failed, missing = [], False, False
    for key, (item, after_text) in indexed.items():
        before, after = counts(item["before_text"]), counts(after_text)
        percent = round(100 * (before["characters"] - after["characters"]) / before["characters"], 2) if before["characters"] else None
        reported = item.get("reported")
        mismatches, unavailable = [], []
        if not isinstance(reported, dict):
            missing = True
            observations.append({"key": key, "missing": "reported counts"})
            continue
        for stage, actual in (("before", before), ("after", after)):
            given = reported.get(stage)
            for unit, value in actual.items():
                if not isinstance(given, dict) or unit not in given or type(given[unit]) is not int:
                    unavailable.append(stage + "." + unit)
                elif given[unit] != value:
                    mismatches.append(stage + "." + unit)
        if "character_reduction_percent" not in reported:
            unavailable.append("character_reduction_percent")
        else:
            given = reported["character_reduction_percent"]
            if percent is None:
                if given is not None:
                    mismatches.append("character_reduction_percent")
            elif type(given) not in (int, float) or not math.isfinite(given):
                unavailable.append("character_reduction_percent")
            elif abs(given - percent) > 0.005:
                mismatches.append("character_reduction_percent")
        failed = failed or bool(mismatches)
        missing = missing or bool(unavailable)
        observations.append({"key": key, "before": before, "after": after, "character_reduction_percent": percent, "mismatches": mismatches, "unavailable": unavailable})
    return result("fail" if failed else "unverified" if missing else "pass", "text sizes", observations, "all supplied counts and percentages reconcile")


def check_protected_literals(record):
    try:
        indexed = resources(record)
        literals = record.get("evidence", {}).get("protected_literals")
        if not isinstance(literals, list):
            raise ValueError("An explicit protected_literals list is required")
        if not literals:
            return result("not_applicable", "protected literals", [], "no protected literals declared")
        observations, failed, missing = [], False, False
        for index, item in enumerate(literals):
            if not isinstance(item, dict) or not isinstance(item.get("text"), str) or not item["text"]:
                missing = True
                observations.append({"index": index, "unavailable": "non-empty literal"})
                continue
            valid = True
            for field in ("before_keys", "after_keys"):
                keys = item.get(field)
                if not isinstance(keys, list) or not keys or any(not isinstance(key, str) or key not in indexed for key in keys):
                    valid = False
            if not valid:
                missing = True
                observations.append({"index": index, "unavailable": "designated resources"})
                continue
            source = any(item["text"] in indexed[key][0]["before_text"] for key in item["before_keys"])
            final = any(item["text"] in indexed[key][1] for key in item["after_keys"])
            missing = missing or not source
            failed = failed or (source and not final)
            observations.append({"index": index, "source_present": source, "final_present": final})
        return result("fail" if failed else "unverified" if missing else "pass", "protected literals", observations, "each declared literal survives in a designated final resource")
    except (ValueError, TypeError, AttributeError) as exc:
        return result("unverified", "protected literals", str(exc), "complete literal and resource evidence")
