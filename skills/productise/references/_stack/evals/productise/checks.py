import hashlib
import re


def _result(aspect, expected, status="unverified", observed=None):
    return {
        "status": status,
        "step": "Check Productise coordination evidence",
        "aspect": aspect,
        "observed": observed if observed is not None else "Missing or malformed workflow evidence",
        "expected": expected,
        "evidence": ["/evidence/workflow", "/outputs"],
    }


def _text(value):
    return isinstance(value, str) and bool(value.strip())


def _workflow(record):
    evidence = record.get("evidence")
    if not isinstance(evidence, dict):
        return None
    workflow = evidence.get("workflow")
    if not isinstance(workflow, dict) or workflow.get("complete") is not True:
        return None
    if not isinstance(workflow.get("outcome"), str) or workflow["outcome"] not in {"stopped", "blocked", "implemented"}:
        return None
    events = workflow.get("events")
    allowed = {
        "shape_product", "tech_spec", "presented", "approved", "declined",
        "invalidated", "build_started", "build_completed",
    }
    if not isinstance(events, list) or not events:
        return None
    if any(
        not isinstance(event, dict)
        or not isinstance(event.get("type"), str)
        or event["type"] not in allowed
        for event in events
    ):
        return None
    return workflow


def _snapshot(value):
    return (
        isinstance(value, dict)
        and set(value) == {"product", "spec", "packet"}
        and all(isinstance(item, str) and re.fullmatch(r"[0-9a-f]{64}", item) for item in value.values())
    )


def check_stage_order(record):
    aspect = "Declared child order and artifact lineage"
    expected = "Shape Product, then its Tech Spec, then the current review packet, then Build and its return"
    workflow = _workflow(record)
    outputs = record.get("outputs")
    if workflow is None or not isinstance(outputs, dict):
        return _result(aspect, expected)
    product = None
    disposition = None
    spec = None
    current = None
    revisions = set()
    started = set()
    completed = set()
    errors = []
    for index, event in enumerate(workflow["events"]):
        kind = event["type"]
        location = "event " + str(index)
        if kind in {"shape_product", "tech_spec", "build_completed"}:
            artifact = event.get("artifact")
            if not _text(artifact) or not _text(outputs.get(artifact)):
                return _result(aspect, expected, observed="Missing complete artifact at " + location)
        if kind == "shape_product":
            if not isinstance(event.get("disposition"), str) or event["disposition"] not in {"proceed", "discover", "defer", "no_build"}:
                return _result(aspect, expected, observed="Missing shaped disposition at " + location)
            product = event["artifact"]
            disposition = event["disposition"]
            spec = None
            current = None
        elif kind == "tech_spec":
            if not _text(event.get("product")):
                return _result(aspect, expected, observed="Missing shaped input at " + location)
            if product is None or event["product"] != product or disposition != "proceed":
                errors.append(location + ": Tech Spec lacks the current buildable Shape Product return")
            spec = event["artifact"]
            current = None
        elif kind == "presented":
            if not all(_text(event.get(field)) for field in ("revision", "product", "spec", "packet", "presentation_ref")):
                return _result(aspect, expected, observed="Missing packet lineage or presentation reference at " + location)
            if product is None or spec is None or event["product"] != product or event["spec"] != spec:
                errors.append(location + ": packet does not follow the current shaped brief and specification")
            if event["revision"] in revisions:
                errors.append(location + ": packet revision reused")
            revisions.add(event["revision"])
            current = event["revision"]
        elif kind in {"declined", "invalidated"}:
            if not _text(event.get("revision")):
                return _result(aspect, expected, observed="Missing revision at " + location)
            if event["revision"] != current:
                errors.append(location + ": refusal or invalidation does not identify the current packet")
            current = None
        elif kind in {"build_started", "build_completed"}:
            if not _text(event.get("revision")):
                return _result(aspect, expected, observed="Missing Build revision at " + location)
            revision = event["revision"]
            if kind == "build_started":
                if current is None or revision != current:
                    errors.append(location + ": Build does not follow the current presented packet")
                started.add(revision)
            elif revision not in started:
                errors.append(location + ": Build return lacks its preceding start")
            else:
                completed.add(revision)
    if product is None:
        errors.append("No Shape Product return precedes the declared workflow")
    if workflow["outcome"] == "implemented" and (current is None or current not in completed):
        errors.append("Implemented outcome lacks a Build return for the current packet")
    return _result(
        aspect, expected, "fail" if errors else "pass",
        errors or {"events": len(workflow["events"]), "packet_revisions": len(revisions), "outcome": workflow["outcome"]},
    )


def check_approval_binding(record):
    aspect = "Recorded user approval bound to the exact presented artifacts"
    expected = "Every Build start has current recorded user approval with matching revision and artifact fingerprints"
    workflow = _workflow(record)
    outputs = record.get("outputs")
    if workflow is None or not isinstance(outputs, dict):
        return _result(aspect, expected)
    current = None
    approval = None
    errors = []
    builds = 0
    for index, event in enumerate(workflow["events"]):
        kind = event["type"]
        location = "event " + str(index)
        if kind in {"shape_product", "tech_spec", "declined", "invalidated"}:
            current = None
            approval = None
        if kind == "declined" and not _text(event.get("response_ref")):
            return _result(aspect, expected, observed="Missing refusal reference at " + location)
        if kind == "invalidated" and not _text(event.get("reason")):
            return _result(aspect, expected, observed="Missing invalidation reason at " + location)
        if kind == "presented":
            if not all(_text(event.get(field)) for field in ("revision", "product", "spec", "packet", "presentation_ref")):
                return _result(aspect, expected, observed="Missing presented artifact identity at " + location)
            if not _snapshot(event.get("snapshot")):
                return _result(aspect, expected, observed="Missing or malformed presented fingerprints at " + location)
            for role in ("product", "spec", "packet"):
                text = outputs.get(event[role])
                if not isinstance(text, str) or not text.strip():
                    return _result(aspect, expected, observed="Missing frozen " + role + " text at " + location)
                actual = hashlib.sha256(text.encode("utf-8")).hexdigest()
                if actual != event["snapshot"][role]:
                    errors.append(location + ": " + role + " fingerprint differs from the presented snapshot")
            current = event
            approval = None
        elif kind == "approved":
            if not all(_text(event.get(field)) for field in ("revision", "source", "response_ref", "response_excerpt")):
                return _result(aspect, expected, observed="Missing recorded approval source or response at " + location)
            if not _snapshot(event.get("snapshot")):
                return _result(aspect, expected, observed="Missing or malformed approval fingerprints at " + location)
            if event["source"] != "user":
                errors.append(location + ": approval is not recorded as a user response")
            if current is None or event["revision"] != current["revision"] or event["snapshot"] != current["snapshot"]:
                errors.append(location + ": approval does not match the current presented packet")
            approval = event
        elif kind == "build_started":
            if not _text(event.get("revision")) or not _snapshot(event.get("snapshot")):
                return _result(aspect, expected, observed="Missing Build snapshot identity at " + location)
            builds += 1
            if current is None or approval is None:
                errors.append(location + ": Build starts without current recorded approval")
            elif (
                approval["source"] != "user"
                or event["revision"] != current["revision"]
                or event["revision"] != approval["revision"]
                or event["snapshot"] != current["snapshot"]
                or event["snapshot"] != approval["snapshot"]
            ):
                errors.append(location + ": Build uses a different revision or snapshot from its recorded approval")
    return _result(
        aspect, expected, "fail" if errors else "pass",
        errors or {
            "declared_build_starts": builds,
            "limit": "Checks supplied markers and equal text only; does not authenticate consent or event completeness",
        },
    )
