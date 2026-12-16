import re
from collections import Counter


def check_pages(record):
    doc = record.get("outputs", {}).get("main")
    ids = record.get("evidence", {}).get("page_ids")
    result = dict(step="Reconcile the map", aspect="Inventory and page links",
                  expected="One section per discovered ID and matching page links",
                  evidence=["/outputs/main", "/evidence/page_ids"])
    if (not isinstance(doc, str) or not isinstance(ids, list) or not ids
            or any(not isinstance(i, str) or not re.fullmatch(r"P[0-9]+", i) for i in ids)
            or len(set(ids)) != len(ids)):
        return dict(result, status="unverified", observed="Missing map or invalid inventory")

    sections = Counter(re.findall(r"^## (P[0-9]+)[ \t]*\r?$", doc, re.M))
    links = re.findall(r"\[(P[0-9]+)\]\(([^)]*)\)", doc)
    broken = [(i, url) for i, url in links if i not in sections or url != "#" + i.lower()]
    problems = dict(missing=sorted(set(ids) - sections.keys()),
                    extra=sorted(sections.keys() - set(ids)),
                    duplicates=sorted(i for i, n in sections.items() if n > 1),
                    unlinked=sorted(set(ids) - {i for i, _ in links}), broken=broken)
    return dict(result, status="fail" if any(problems.values()) else "pass", observed=problems)


def check_views(record):
    doc = record.get("outputs", {}).get("main")
    evidence = record.get("evidence", {})
    ids, views, files = (evidence.get(k) for k in ("page_ids", "views", "files"))
    result = dict(step="Reconcile the map", aspect="Screenshot references",
                  expected="Every page and flow step has a distinct verified embed per required view",
                  evidence=["/outputs/main", "/evidence/page_ids", "/evidence/platforms", "/evidence/flows", "/evidence/views", "/evidence/files"])
    if (not isinstance(doc, str) or not isinstance(ids, list) or not ids
            or not all(isinstance(i, str) for i in ids) or not isinstance(views, dict)
            or not isinstance(files, list) or not all(isinstance(f, str) for f in files)):
        return dict(result, status="unverified", observed="Missing report or evidence manifest")
    problems = []
    sections = dict(re.findall(r"^## (P[0-9]+)[ \t]*\r?\n(.*?)(?=^## |\Z)", doc, re.M | re.S))
    platforms, flows = evidence.get("platforms"), evidence.get("flows")
    if (not isinstance(platforms, list) or not platforms
            or not all(isinstance(v, str) and v.strip() for v in platforms)
            or not isinstance(flows, dict)):
        return dict(result, status="unverified", observed="Missing platforms or flow inventory")
    required = set(platforms)
    if "web" in required:
        required.remove("web")
        required.update(("mobile", "tablet", "desktop"))
    owners = {page: page for page in ids}
    for flow, steps in flows.items():
        if not isinstance(steps, list) or not steps:
            problems.append(f"{flow} missing steps")
            continue
        for step in steps:
            key = step.get("id") if isinstance(step, dict) else None
            if (not isinstance(key, str) or not key or key in owners
                    or step.get("page") not in ids or not step.get("action")):
                problems.append(f"{flow} invalid or duplicate step {key}")
                continue
            owners[key] = step["page"]
    used = set()
    gaps = []
    for key, page in owners.items():
        body = sections.get(page, "")
        if key == page and "**Functional differences**" not in body:
            problems.append(page + " missing comparison")
        entries = views.get(key)
        if not isinstance(entries, dict):
            problems.append(key + " missing views")
            continue
        for view in sorted(required - entries.keys()):
            problems.append(f"{key} {view} missing view")
        images = re.findall(r"!\[([^\]]+)\]\(([^)]+)\)", body)
        for view, path in entries.items():
            label = f"{key} {view}"
            if path is None:
                if any(label in line and "Unavailable" in line for line in body.splitlines()):
                    gaps.append(label + " unavailable")
                else:
                    problems.append(label + " undocumented gap")
            elif not isinstance(path, str) or path not in files or not any(
                    target == path and (alt == label or alt.startswith(label + " "))
                    for alt, target in images):
                problems.append(label + " missing or mislabeled screenshot")
            elif path in used:
                problems.append(label + " reused screenshot")
            else:
                used.add(path)
    for key in views.keys() - owners.keys():
        problems.append(key + " has no inventory entry")
    for path in re.findall(r"(!?)\[[^\]]*\]\(([^)]+)\)", doc):
        image, target = path
        if not image and target.startswith(("#", "https://", "http://")):
            continue
        if not re.fullmatch(r"sources/[A-Za-z0-9_-][A-Za-z0-9_.-]*", target) or target not in files:
            problems.append("Unverified evidence link " + target)
    return dict(result, status="fail" if problems else "unverified" if gaps else "pass",
                observed=problems + gaps)
