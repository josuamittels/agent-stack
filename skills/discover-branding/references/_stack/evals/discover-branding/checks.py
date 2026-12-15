import re


def check_identity(record):
    outputs = record.get("outputs", {})
    evidence = record.get("evidence", {})
    brief, guide = outputs.get("brief"), outputs.get("main")
    fields = {"direction": "Design brief", "positioning": "Positioning and audiences"}
    result = dict(step="Formalize the result", aspect="Identity handoff",
                  expected="Both decision lines in the brief and corresponding guide sections",
                  evidence=["/outputs/brief", "/outputs/main", "/evidence/direction",
                            "/evidence/positioning"])
    if (not isinstance(brief, str) or not isinstance(guide, str)
            or any(not isinstance(evidence.get(key), str) or not evidence[key].strip()
                   or len(evidence[key].splitlines()) != 1 for key in fields)):
        return dict(result, status="unverified", observed="Incomplete outputs or decision evidence")

    chunks = re.split(r"^## (.+?)[ \t]*$", guide.replace("\r\n", "\n"), flags=re.M)
    headings = chunks[1::2]
    sections = dict(zip(headings, chunks[2::2]))
    if any(headings.count(title) > 1 for title in fields.values()):
        return dict(result, status="unverified", observed="Ambiguous guide sections")
    missing = []
    for key, title in fields.items():
        line = evidence[key].strip()
        if line not in map(str.strip, brief.splitlines()):
            missing.append("brief/" + key)
        if line not in map(str.strip, sections.get(title, "").splitlines()):
            missing.append("guide/" + title)
    return dict(result, status="fail" if missing else "pass", observed={"missing": missing})
