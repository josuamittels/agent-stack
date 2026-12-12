"""Source-free academic PDF layout and cover, using standard-library OOXML."""
from __future__ import annotations

import copy
import io
import json
import os
from pathlib import Path
import xml.etree.ElementTree as ET
from zipfile import ZipFile, ZIP_DEFLATED, ZipInfo

from research_common import TEMPLATES, ResearchError, file_hash, load, plain_inlines, require, walk

W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
NS = {"w": W, "r": R}
ET.register_namespace("w", W)
ET.register_namespace("r", R)
LAYOUT = TEMPLATES / "pdf-layout.json"
REFERENCE = TEMPLATES / "pdf-reference.docx"


def element(tag, attributes=None, text=None):
    value = ET.Element("{" + W + "}" + tag, {"{" + W + "}" + k: str(v) for k, v in (attributes or {}).items()})
    value.text = text
    return value


def child(parent, tag, attributes=None, text=None):
    value = element(tag, attributes, text)
    parent.append(value)
    return value


def xml(root):
    return ET.tostring(root, encoding="utf-8", xml_declaration=True)


def archive_bytes(parts):
    output = io.BytesIO()
    with ZipFile(output, "w", ZIP_DEFLATED) as archive:
        for name, value in sorted(parts.items()):
            info = ZipInfo(name, (2000, 1, 1, 0, 0, 0))
            info.compress_type = ZIP_DEFLATED
            archive.writestr(info, value)
    return output.getvalue()


def twips(mm):
    return round(mm * 1440 / 25.4)


def metadata(path):
    values = load(path) if path else {}
    require(isinstance(values, dict) and set(values) <= {"subtitle", "author", "affiliation", "date"},
            "PDF metadata accepts only subtitle, author, affiliation and date")
    require(all(isinstance(v, str) and len(v) <= 500 and not any(ord(c) < 32 and c != '\n' for c in v)
                for v in values.values()), "PDF metadata values must be plain strings of at most 500 characters")
    return {k: v.strip() for k, v in values.items() if v.strip()}


def pdf_ast(ast):
    output = copy.deepcopy(ast)
    blocks = output["blocks"]
    require(blocks and blocks[0].get("t") == "Header" and blocks[0]["c"][0] == 1,
            "PDF input needs a single leading # report title")
    title = plain_inlines(blocks.pop(0)["c"][2]).strip()
    require(title, "PDF report title cannot be empty")
    for node in walk(output["blocks"]):
        if node.get("t") == "Header":
            require(node["c"][0] >= 2, "Only the leading report title may use heading level 1")
            node["c"][0] -= 1
    output["meta"] = {}
    return output, title


def paragraph(style, text):
    p = element("p")
    child(child(p, "pPr"), "pStyle", {"val": style})
    for index, line in enumerate(text.split("\n")):
        r = child(p, "r")
        if index:
            child(r, "br")
        child(r, "t", text=line)
    return p


def fit_table(table, width):
    props = table.find("w:tblPr", NS)
    if props is None:
        props = element("tblPr")
        table.insert(0, props)
    for tag, values in [("tblW", {"w": width, "type": "dxa"}),
                        ("tblInd", {"w": 0, "type": "dxa"}),
                        ("jc", {"val": "center"}), ("tblLayout", {"type": "fixed"})]:
        for old in props.findall("w:" + tag, NS):
            props.remove(old)
        child(props, tag, values)
    grid = table.find("w:tblGrid", NS)
    require(grid is not None and len(grid), "PDF table requires a column grid")
    weights = [max(1, int(col.get("{" + W + "}w", "1"))) for col in grid]
    widths, previous, cumulative = [], 0, 0
    for col, weight in zip(grid, weights):
        cumulative += weight
        boundary = round(width * cumulative / sum(weights))
        widths.append(boundary - previous)
        col.set("{" + W + "}w", str(widths[-1]))
        previous = boundary
    for row in table.findall("w:tr", NS):
        before = row.find("w:trPr/w:gridBefore", NS)
        offset = int(before.get("{" + W + "}val", "0")) if before is not None else 0
        for cell in row.findall("w:tc", NS):
            cell_props = cell.find("w:tcPr", NS)
            if cell_props is None:
                cell_props = element("tcPr")
                cell.insert(0, cell_props)
            span = cell_props.find("w:gridSpan", NS)
            count = int(span.get("{" + W + "}val", "1")) if span is not None else 1
            require(count > 0 and offset + count <= len(widths), "PDF table cells exceed their column grid")
            cell_width = sum(widths[offset:offset + count])
            for old in cell_props.findall("w:tcW", NS):
                cell_props.remove(old)
            child(cell_props, "tcW", {"w": cell_width, "type": "dxa"})
            offset += count


def apply_cover(path, title, values):
    layout = load(LAYOUT)
    with ZipFile(path) as archive:
        parts = {name: archive.read(name) for name in archive.namelist()}
    document = ET.fromstring(parts["word/document.xml"])
    body = document.find("w:body", NS)
    require(body is not None, "Missing Word document body")
    table = element("tbl")
    props = child(table, "tblPr")
    width = twips(layout["page"]["width_mm"] - 2 * layout["page"]["margin_mm"])
    for report_table in body.findall("w:tbl", NS):
        fit_table(report_table, width)
    child(props, "tblW", {"w": width, "type": "dxa"})
    child(props, "tblLayout", {"type": "fixed"})
    borders = child(props, "tblBorders")
    for side in ["top", "left", "bottom", "right", "insideH", "insideV"]:
        child(borders, side, {"val": "nil"})
    child(child(table, "tblGrid"), "gridCol", {"w": width})
    for height, align, paragraphs in [
        (layout["cover"]["title_region_mm"], "center", [("Title", title)] +
         ([("Subtitle", values["subtitle"])] if values.get("subtitle") else [])),
        (layout["cover"]["details_region_mm"], "bottom", [("Author", values[k]) for k in
         ["author", "affiliation", "date"] if values.get(k)]),
    ]:
        row = child(table, "tr")
        row_props = child(row, "trPr")
        child(row_props, "trHeight", {"val": twips(height), "hRule": "atLeast"})
        child(row_props, "cantSplit")
        cell = child(row, "tc")
        cell_props = child(cell, "tcPr")
        child(cell_props, "tcW", {"w": width, "type": "dxa"})
        child(cell_props, "vAlign", {"val": align})
        for style, text in paragraphs or [("Author", "")]:
            cell.append(paragraph(style, text))
    body.insert(0, table)
    first = next((p for p in list(body)[1:] if p.tag == "{" + W + "}p"), None)
    if first is not None:
        props = first.find("w:pPr", NS)
        if props is None:
            props = element("pPr")
            first.insert(0, props)
        child(props, "pageBreakBefore")
    parts["word/document.xml"] = xml(document)
    core = ET.fromstring(parts["docProps/core.xml"])
    dc = "http://purl.org/dc/elements/1.1/"
    cp = "http://schemas.openxmlformats.org/package/2006/metadata/core-properties"
    for node in list(core):
        core.remove(node)
    ET.SubElement(core, "{" + dc + "}title").text = title
    if values.get("author"):
        ET.SubElement(core, "{" + dc + "}creator").text = values["author"]
    ET.SubElement(core, "{" + cp + "}keywords").text = ""
    parts["docProps/core.xml"] = xml(core)
    path.write_bytes(archive_bytes(parts))


def template_receipt(metadata_path=None):
    return {"name": load(LAYOUT)["name"], "reference": str(REFERENCE),
            "reference_sha256": file_hash(REFERENCE), "layout": str(LAYOUT),
            "layout_sha256": file_hash(LAYOUT), "page_size": "A4",
            "metadata": str(metadata_path.resolve()) if metadata_path else None,
            "metadata_sha256": file_hash(metadata_path) if metadata_path else None}


def font_environment(directories, temporary):
    if not directories:
        return None, []
    config = ET.Element("fontconfig")
    base = os.environ.get("FONTCONFIG_FILE", "/etc/fonts/fonts.conf")
    if Path(base).is_file():
        ET.SubElement(config, "include", {"ignore_missing": "yes"}).text = base
    inputs = []
    for path in directories:
        path = path.resolve()
        require(path.is_dir(), f"Missing local font directory: {path}")
        fonts = sorted(p for p in path.rglob("*") if p.is_file() and p.suffix.lower() in {".ttf", ".otf", ".ttc"})
        require(fonts, f"No local font files in {path}")
        ET.SubElement(config, "dir").text = str(path)
        inputs.extend({"path": str(p), "sha256": file_hash(p)} for p in fonts)
    ET.SubElement(config, "cachedir").text = str(temporary / "font-cache")
    path = temporary / "fonts.conf"
    path.write_bytes(xml(config))
    return {**os.environ, "FONTCONFIG_FILE": str(path)}, inputs


def inspect_pdf(path):
    try:
        from pypdf import PdfReader
    except ImportError as exc:
        raise ResearchError("missing_dependency", "PDF verification requires pypdf", True) from exc
    pdf = PdfReader(path)
    require(bool(pdf.pages), "PDF has no pages")
    families = set()
    for page in pdf.pages:
        require(abs(float(page.mediabox.width) - 595.276) < 1 and abs(float(page.mediabox.height) - 841.89) < 1,
                "PDF template must produce A4 pages")
        resources = page.get("/Resources")
        resources = resources.get_object() if resources is not None else {}
        fonts = resources.get("/Font")
        fonts = fonts.get_object() if fonts is not None else {}
        for font in fonts.values():
            families.add(str(font.get_object().get("/BaseFont", "")))
    require(any("ebgaramond" in name.lower().replace("-", "") for name in families),
            "EB Garamond was substituted; make the family available to the converter (use --font-dir on Fontconfig hosts) and retry",
            "font_substitution")
    return {"pages": len(pdf.pages), "page_size": "A4", "font_names": sorted(families)}
