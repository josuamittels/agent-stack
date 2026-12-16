import re

SECTIONS = [
    "Design brief", "Positioning and audiences", "Architecture and messaging",
    "Voice and tone", "Marks and partnerships", "Color and materials", "Typography",
    "Shape and composition", "Art direction and data", "Motion, sound and touch",
    "Tokens", "Components and states", "Accessibility and localization",
    "Applications", "Assets and governance", "Sources", "Implementation handoff",
]
KEY = r"[a-z][a-z0-9-]*(?:\.[a-z][a-z0-9-]*)+"


def rows(section):
    for line in section.splitlines():
        line = line.strip()
        if line.startswith("|") and not re.fullmatch(r"[| :\-]+", line):
            yield [cell.strip() for cell in line.strip("|").split("|")]


def check_guide(record):
    guide = record.get("outputs", {}).get("main")
    result = dict(step="Brand handoff", aspect="Section order and token integrity",
                  expected="Ordered guide with registered sources and typed, resolving tokens",
                  evidence=["/outputs/main", "/outputs/voice"])
    if not isinstance(guide, str):
        return dict(result, status="unverified", observed="Missing guide")
    parts = re.split(r"^## (.+?)\s*$", guide, flags=re.M)
    sections = dict(zip(parts[1::2], parts[2::2]))
    errors = []
    if parts[1::2] != SECTIONS:
        errors.append({"headings": parts[1::2]})
    voice = record["outputs"].get("voice")
    if not isinstance(voice, str) or not voice.strip():
        errors.append("Missing voice profile")
    if not re.search(r"(?<!!)\[[^\]\n]+\]\((?:\./)?voice-profile\.md\)", sections.get("Voice and tone", "")):
        errors.append("Missing voice profile link under Voice and tone")
    sources = set()
    for row in rows(sections.get("Sources", "")):
        if row[0] == "ID":
            continue
        if not re.fullmatch(r"S[1-9]\d*", row[0]) or row[0] in sources or len(row) < 2 or not row[1]:
            errors.append("Invalid source " + row[0])
        else:
            sources.add(row[0])
    if not sources:
        errors.append("No registered source")
    tokens = {}
    table = list(rows(sections.get("Tokens", "")))
    if not table or table[0] != ["Key", "Type", "Value or alias", "Context", "Use and limits", "Status", "Source"]:
        errors.append("Missing token schema")
    for row in table[1:]:
        if len(row) != 7 or not all(row):
            errors.append("Incomplete token " + row[0])
            continue
        key, kind, value, _, _, status, source = row
        if not re.fullmatch(KEY, key) or key in tokens:
            errors.append("Invalid or duplicate key " + key)
        if source not in sources or status not in {"documented", "observed", "inferred", "proposed"}:
            errors.append("Invalid provenance " + key)
        tokens[key] = (kind, value)
    for key, (kind, value) in tokens.items():
        seen = {key}
        while "{" in value or "}" in value:
            target = value[1:-1]
            if (not re.fullmatch(r"\{" + KEY + r"\}", value) or target in seen
                    or target not in tokens or tokens[target][0] != kind):
                errors.append("Invalid alias chain at " + key + " via " + value)
                break
            seen.add(target)
            value = tokens[target][1]
    return dict(result, status="fail" if errors else "pass",
                observed=errors or {"tokens": len(tokens), "sources": len(sources)})


def check_sources(record):
    from urllib.parse import unquote

    guide = record.get("outputs", {}).get("main")
    files = record.get("evidence", {}).get("source_files")
    result = dict(step="Asset inventory", aspect="Bundled files and relative links",
                  expected="Every bundled file registered and every sources/ link backed by a file",
                  evidence=["/outputs/main", "/evidence/source_files"])
    if (not isinstance(guide, str) or not isinstance(files, list)
            or not all(isinstance(p, str) for p in files)):
        return dict(result, status="unverified", observed="Missing guide or file inventory")

    def links(text):
        return {unquote(path) for path in re.findall(r"\]\((sources/[^)#?\s]+)", text)}

    parts = re.split(r"^## (.+?)\s*$", guide, flags=re.M)
    sections = dict(zip(parts[1::2], parts[2::2]))
    registered = links(sections.get("Assets and governance", "") + "\n" + sections.get("Sources", ""))
    actual = set(files)
    issues = {
        "missing": sorted(links(guide) - actual),
        "unregistered": sorted(actual - registered),
        "invalid": sorted(p for p in actual if not p.startswith("sources/")
                          or set(p.split("/")) & {"", ".", ".."}),
    }
    return dict(result, status="fail" if any(issues.values()) else "pass", observed=issues)
