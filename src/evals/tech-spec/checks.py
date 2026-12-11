def _result(aspect, expected, evidence):
    return {
        "status": "unverified",
        "step": "Check technical specification plan structure",
        "aspect": aspect,
        "observed": "Missing or malformed plan evidence",
        "expected": expected,
        "evidence": evidence,
    }


def _strings(value):
    return isinstance(value, list) and all(
        isinstance(item, str) and item.strip() for item in value
    )


def _entries(value):
    return isinstance(value, list) and all(
        isinstance(item, dict)
        and isinstance(item.get("id"), str)
        and item["id"].strip()
        for item in value
    )


def check_traceability(record):
    result = _result(
        "Declared IDs, anchors, references, and requirement coverage",
        "Unique IDs anchored in the output, resolved references, acceptance and task "
        "coverage for every declared requirement, and justified enabling work",
        ["/outputs/main", "/evidence/plan"],
    )
    text = record.get("outputs", {}).get("main")
    plan = record.get("evidence", {}).get("plan")
    if not isinstance(text, str) or not isinstance(plan, dict):
        return result
    requirements = plan.get("requirements")
    acceptance = plan.get("acceptance")
    tasks = plan.get("tasks")
    if not all(_entries(items) for items in (requirements, acceptance, tasks)):
        return result
    entries = requirements + acceptance + tasks
    if any(
        not isinstance(item.get("anchor"), str) or not item["anchor"].strip()
        for item in entries
    ):
        return result
    if any(not _strings(item.get("requirements")) for item in acceptance + tasks):
        return result
    if any(not isinstance(item.get("enables"), str) for item in tasks):
        return result
    errors = []
    if not requirements or not acceptance or not tasks:
        errors.append("A declared requirements, acceptance, or task inventory is empty")
    ids = [item["id"] for item in entries]
    if len(set(ids)) != len(ids):
        errors.append("IDs are not globally unique")
    for item in entries:
        if item["id"] not in item["anchor"] or item["anchor"] not in text:
            errors.append("ID anchor is absent from the complete spec: " + item["id"])
    known = {item["id"] for item in requirements}
    for item in acceptance + tasks:
        unknown = set(item["requirements"]) - known
        if unknown:
            errors.append("Unknown requirements for " + item["id"] + ": " + ", ".join(sorted(unknown)))
        if len(set(item["requirements"])) != len(item["requirements"]):
            errors.append("Duplicate requirement references for " + item["id"])
    for item in acceptance:
        if not item["requirements"]:
            errors.append("Acceptance check has no requirement: " + item["id"])
    for item in tasks:
        if not item["requirements"] and not item["enables"].strip():
            errors.append("Task has neither a requirement nor enabling purpose: " + item["id"])
    for label, items in (("acceptance", acceptance), ("implementation", tasks)):
        covered = {ref for item in items for ref in item["requirements"]}
        missing = known - covered
        if missing:
            errors.append("Requirements without " + label + " coverage: " + ", ".join(sorted(missing)))
    result["status"] = "fail" if errors else "pass"
    result["observed"] = errors or {
        "declared_requirements": len(requirements),
        "declared_acceptance_checks": len(acceptance),
        "declared_tasks": len(tasks),
        "limit": "Checks declared structure only, not inventory completeness or semantic alignment",
    }
    return result


def check_dependencies(record):
    result = _result(
        "Declared task dependency graph and implementation order",
        "Unique task IDs with resolved dependencies strictly earlier in the plan",
        ["/evidence/plan/tasks"],
    )
    plan = record.get("evidence", {}).get("plan")
    if not isinstance(plan, dict):
        return result
    tasks = plan.get("tasks")
    if not _entries(tasks) or any(not _strings(item.get("depends_on")) for item in tasks):
        return result
    errors = []
    ids = [item["id"] for item in tasks]
    if not tasks:
        errors.append("Task inventory is empty")
    if len(set(ids)) != len(ids):
        errors.append("Duplicate task IDs")
    known = set(ids)
    preceding = set()
    for task in tasks:
        dependencies = task["depends_on"]
        if len(set(dependencies)) != len(dependencies):
            errors.append("Duplicate dependencies for " + task["id"])
        for dependency in dependencies:
            if dependency not in known:
                errors.append("Unknown dependency for " + task["id"] + ": " + dependency)
            elif dependency not in preceding:
                errors.append("Dependency is self-referencing, cyclic, or out of order for " + task["id"] + ": " + dependency)
        preceding.add(task["id"])
    result["status"] = "fail" if errors else "pass"
    result["observed"] = errors or {"tasks_in_dependency_order": len(tasks)}
    return result
