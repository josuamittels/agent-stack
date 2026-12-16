from collections import Counter
from urllib.parse import unquote
from xml.etree import ElementTree as ET


def result(status, aspect, observed, expected, *extra):
    return dict(status=status, step="Inspect exported SVG", aspect=aspect,
                observed=observed, expected=expected, evidence=["/outputs/main", *extra])


def framing(record):
    spec = record["constraints"]["viewBox"]
    try:
        source = ET.fromstring(record["evidence"]["source_svg"])
    except (ET.ParseError, TypeError, ValueError):
        return result("unverified", "Source framing", "Unreadable source", "SVG source",
                      "/evidence/source_svg")
    expected = spec["value"] if spec["source"] == "request" else source.get("viewBox")
    try:
        root = ET.fromstring(record["outputs"]["main"])
    except ET.ParseError:
        return result("fail", "SVG framing", "Malformed XML", "SVG document")
    valid = root.tag == "{http://www.w3.org/2000/svg}svg" and root.get("viewBox") == expected
    return result("pass" if valid else "fail", "SVG framing", [root.tag, root.get("viewBox")],
                  ["SVG root", expected], "/constraints/viewBox", "/evidence/source_svg")


def fragments(record):
    try:
        root = ET.fromstring(record["outputs"]["main"])
    except ET.ParseError:
        return result("fail", "Fragment references", "Malformed XML", "SVG document")
    ids = Counter(node.get("id") for node in root.iter() if "id" in node.attrib)
    refs = {unquote(value[1:]) for node in root.iter()
            for key in ("href", "{http://www.w3.org/1999/xlink}href")
            if (value := node.get(key, "").strip()).startswith("#")}
    issues = sorted({key for key, count in ids.items() if count > 1} | (refs - ids.keys()))
    return result("fail" if issues else "pass", "Duplicate or unresolved IDs", issues, [])
