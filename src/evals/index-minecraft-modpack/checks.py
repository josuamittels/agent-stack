import re
from pathlib import Path


TEMPLATES = Path(__file__).resolve().parents[2] / "skills/index-minecraft-modpack/templates"
ROOTS = ("README.md", "archives.md", "config.md", "pack-resolution.md")
FIELDS = ("id", "version", "sha256")


def sections(text):
    # Ignore code examples that contain Markdown-like lines.
    lines = []
    fence = None
    for line in text.splitlines():
        if fence:
            if re.fullmatch(r" {0,3}" + fence[0] + "{%d,}" % len(fence) + r"\s*", line):
                fence = None
            continue
        match = re.match(r" {0,3}(`{3,}|~{3,})", line)
        if match:
            fence = match[1]
        else:
            lines.append(line.strip())
    return re.split(r"^(## .+)$", "\n".join(lines), flags=re.M)


def check_template(path, text, template):
    expected, actual = sections(template), sections(text)
    if actual[1::2] != expected[1::2]:
        return [f"{path} section names or order differ from template"]
    issues = []
    if not actual[0].startswith("# ") or any(
        token in text for token in ("{{pack}}", "{{mod}}", "<!--")
    ):
        issues.append(f"{path} missing title or unfinished template")
    for i in range(0, len(expected), 2):
        label = path if not i else f"{path} {expected[i - 1]}"
        lines = actual[i].splitlines()
        required = [line for line in expected[i].splitlines() if line.startswith(("|", "["))]
        if any(line not in lines for line in required):
            issues.append(f"{label} missing navigation or table fields")
        if i and not any(line and line not in required for line in lines):
            issues.append(f"{label} empty")
    return issues


def check_builds(record):
    mods, pages = record["evidence"]["mods"], record["outputs"]
    result = {
        "step": "Compare the generated reference with the scan and bundled templates",
        "aspect": "Fixed paths, section order, table headers, index links and installed builds",
        "status": "unverified",
        "expected": "Four pack pages and one complete template per distinct scanned ID",
        "observed": "Missing or inconsistent inventory evidence",
        "evidence": ["/evidence/mods", "/outputs"],
    }
    if not isinstance(mods, dict):
        return result
    expected = {}
    seen = set()
    for key, builds in mods.items():
        if not re.fullmatch(r"[a-z0-9_-]+", key) or not isinstance(builds, list) or not builds:
            return result
        rows = []
        for build in builds:
            if not isinstance(build, dict) or not all(
                isinstance(build.get(f), str) and build[f].strip() for f in FIELDS
            ) or not re.fullmatch(r"[a-f0-9]{64}|unknown", build["sha256"]):
                return result
            rows.append(tuple(build[f] for f in FIELDS))
        if len({row[0] for row in rows}) != 1 or rows[0][0] in seen:
            return result
        seen.add(rows[0][0])
        expected[f"contents/{key}.md"] = rows

    issues = []
    paths = set(ROOTS) | set(expected)
    for path in sorted(paths.symmetric_difference(pages)):
        issues.append(f"{path} unexpected" if path in pages else f"{path} missing")
    try:
        templates = {name: (TEMPLATES / name).read_text(encoding="utf-8")
                     for name in (*ROOTS, "mod.md")}
    except OSError as error:
        return dict(result, observed=f"Unavailable template: {error.filename}")
    for path in sorted(paths.intersection(pages)):
        text = pages[path]
        issues.extend(check_template(path, text, templates[path if path in ROOTS else "mod.md"]))
        parts = sections(text)
        if path == "README.md" and "## Mod index" in parts:
            table = parts[parts.index("## Mod index") + 1]
            links = re.findall(r"\[([^\]]+)\]\((contents/[^)]+\.md)\)", table)
            if links != [(key, f"contents/{key}.md") for key in sorted(mods)]:
                issues.append("README.md mod links differ from the ordered inventory")
        if path in expected and "## Identity and builds" in parts:
            table = parts[parts.index("## Identity and builds") + 1]
            rows = [tuple(cell.strip() for cell in line.split("|")[1:4])
                    for line in table.splitlines() if line.startswith("|")][2:]
            if rows != expected[path]:
                issues.append(f"{path} build rows differ from scanned IDs, versions or hashes")
    return dict(result, status="fail" if issues else "pass",
                observed={"distinct_mods": len(mods), "issues": issues})
