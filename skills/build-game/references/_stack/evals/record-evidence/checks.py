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
                  expected="Each recorded view has a verified embed or a documented gap",
                  evidence=["/outputs/main", "/evidence/page_ids", "/evidence/views", "/evidence/files"])
    if (not isinstance(doc, str) or not isinstance(ids, list) or not ids
            or not all(isinstance(i, str) for i in ids) or not isinstance(views, dict)
            or not isinstance(files, list) or not all(isinstance(f, str) for f in files)):
        return dict(result, status="unverified", observed="Missing report or evidence manifest")
    problems = []
    sections = dict(re.findall(r"^## (P[0-9]+)[ \t]*\r?\n(.*?)(?=^## |\Z)", doc, re.M | re.S))
    web = {"mobile", "tablet", "desktop"}
    for page in ids:
        body = sections.get(page, "")
        entries = views.get(page)
        if not isinstance(entries, dict) or not entries:
            problems.append(page + " missing views")
            continue
        if web.intersection(entries) and not web.issubset(entries):
            problems.append(page + " incomplete web views")
        if "**Functional differences**" not in body:
            problems.append(page + " missing comparison")
        images = re.findall(r"!\[[^\]]+\]\(([^)]+)\)", body)
        for view, path in entries.items():
            if path is None:
                if not any(str(view).lower() in line.lower() and "unavailable" in line.lower()
                           for line in body.splitlines()):
                    problems.append(f"{page} {view} undocumented gap")
            elif not isinstance(path, str) or path not in images or path not in files:
                problems.append(f"{page} {view} missing screenshot")
    for path in re.findall(r"(!?)\[[^\]]*\]\(([^)]+)\)", doc):
        image, target = path
        if not image and target.startswith(("#", "https://", "http://")):
            continue
        if not re.fullmatch(r"sources/[A-Za-z0-9_-][A-Za-z0-9_.-]*", target) or target not in files:
            problems.append("Unverified evidence link " + target)
    return dict(result, status="fail" if problems else "pass", observed=problems)
