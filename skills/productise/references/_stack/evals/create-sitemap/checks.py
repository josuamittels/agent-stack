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
