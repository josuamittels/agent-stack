#!/usr/bin/env python3
"""Rebuild the source-free Word styling template from Pandoc's stock reference."""
from __future__ import annotations

import argparse
import io
import subprocess
import xml.etree.ElementTree as ET
from zipfile import ZipFile

from research_common import binary, load
from research_pdf import LAYOUT, REFERENCE, NS, W, R, archive_bytes, child, element, twips, xml


def build(executable=None):
    result = subprocess.run([binary("pandoc", executable), "--print-default-data-file", "reference.docx"],
                            capture_output=True, check=True)
    with ZipFile(io.BytesIO(result.stdout)) as source:
        parts = {name: source.read(name) for name in source.namelist()}
    config = load(LAYOUT)
    page, typography = config["page"], config["type"]
    styles = ET.fromstring(parts["word/styles.xml"])
    for node in list(styles):
        if node.tag.endswith("docDefaults"):
            styles.remove(node)
    defaults = child(styles, "docDefaults")
    rpr = child(child(defaults, "rPrDefault"), "rPr")
    child(rpr, "rFonts", {k: typography["family"] for k in ["ascii", "hAnsi", "eastAsia", "cs"]})
    child(rpr, "sz", {"val": 2 * typography["body_pt"]})
    child(rpr, "color", {"val": "000000"})
    child(child(defaults, "pPrDefault"), "pPr")
    line = round(240 * typography["line_spacing"])
    first_line = twips(config["paragraph"]["first_line_mm"])
    for style in styles.findall("w:style", NS):
        style_id = style.get("{" + W + "}styleId")
        if style.get("{" + W + "}type") != "paragraph":
            continue
        for tag in ["pPr", "rPr"]:
            for old in style.findall("w:" + tag, NS):
                style.remove(old)
        ppr = child(style, "pPr")
        rpr = child(style, "rPr")
        child(rpr, "rFonts", {k: typography["family"] for k in ["ascii", "hAnsi", "eastAsia", "cs"]})
        child(rpr, "sz", {"val": 2 * typography["body_pt"]})
        child(rpr, "color", {"val": "000000"})
        child(ppr, "widowControl")
        child(ppr, "spacing", {"before": 0, "after": 0, "line": line, "lineRule": "auto"})
        child(ppr, "ind", {"firstLine": 0})
        child(ppr, "jc", {"val": "both"})
        if style_id in {"Normal", "BodyText"}:
            ppr.find("w:ind", NS).set("{" + W + "}firstLine", str(first_line))
        if style_id.startswith("Heading") and style_id[-1:].isdigit():
            level = int(style_id[-1])
            child(ppr, "keepNext")
            child(ppr, "keepLines")
            child(ppr, "outlineLvl", {"val": level - 1})
            ppr.find("w:jc", NS).set("{" + W + "}val", "center" if level == 1 else "left")
            ppr.find("w:spacing", NS).attrib.update({"{" + W + "}before": str(20 * config["headings"]["before_pt"]),
                                                    "{" + W + "}after": str(20 * config["headings"]["after_pt"])})
            child(rpr, "b")
            if level == 1 and config["headings"]["section_page_break"]:
                child(ppr, "pageBreakBefore")
            if level >= 3:
                child(rpr, "i")
        if style_id in {"Title", "Subtitle", "Author", "Date"}:
            ppr.find("w:jc", NS).set("{" + W + "}val", "center")
            ppr.find("w:spacing", NS).attrib.update({"{" + W + "}line": "288", "{" + W + "}after": "140"})
            if style_id == "Title":
                rpr.find("w:sz", NS).set("{" + W + "}val", str(2 * typography["title_pt"]))
                child(rpr, "b")
        if style_id in {"Caption", "ImageCaption", "TableCaption", "FootnoteText", "FootnoteBlockText", "Table", "Compact"}:
            rpr.find("w:sz", NS).set("{" + W + "}val", str(2 * typography["small_pt"]))
            ppr.find("w:spacing", NS).set("{" + W + "}line", "288")
        if style_id in {"Caption", "ImageCaption", "TableCaption"}:
            child(rpr, "i")
            ppr.find("w:jc", NS).set("{" + W + "}val", "center")
        if style_id == "Bibliography":
            ppr.find("w:ind", NS).attrib.update({"{" + W + "}left": str(first_line), "{" + W + "}hanging": str(first_line)})
            ppr.find("w:ind", NS).attrib.pop("{" + W + "}firstLine")
        if style_id in {"BlockText", "SourceCode"}:
            ppr.find("w:jc", NS).set("{" + W + "}val", "left")
        if style_id == "SourceCode":
            rpr.find("w:rFonts", NS).attrib.update({"{" + W + "}" + k: "Liberation Mono" for k in ["ascii", "hAnsi", "eastAsia", "cs"]})
    for style in styles.findall("w:style", NS):
        if style.get("{" + W + "}styleId") == "Hyperlink":
            for node in style.findall("w:rPr", NS):
                style.remove(node)
            child(child(style, "rPr"), "color", {"val": "000000"})
    parts["word/styles.xml"] = xml(styles)
    document = element("document")
    body = child(document, "body")
    child(body, "p")
    section = child(body, "sectPr")
    child(section, "footerReference", {"type": "default"}).set("{" + R + "}id", "rIdResearchFooter")
    child(section, "footerReference", {"type": "first"}).set("{" + R + "}id", "rIdResearchFirstFooter")
    child(section, "pgSz", {"w": twips(page["width_mm"]), "h": twips(page["height_mm"]), "orient": "portrait"})
    child(section, "pgMar", {k: twips(page["margin_mm"]) for k in ["top", "right", "bottom", "left"]} | {"header": 720, "footer": twips(page["footer_mm"])})
    child(section, "titlePg")
    parts["word/document.xml"] = xml(document)
    footer = element("ftr")
    p = child(footer, "p")
    ppr = child(p, "pPr")
    child(ppr, "jc", {"val": "right"})
    child(ppr, "ind", {"firstLine": 0})
    field = child(p, "fldSimple", {"instr": " PAGE "})
    child(child(field, "r"), "t", text="1")
    parts["word/footer-research.xml"] = xml(footer)
    first_footer = element("ftr")
    child(first_footer, "p")
    parts["word/footer-research-first.xml"] = xml(first_footer)
    rels = ET.fromstring(parts["word/_rels/document.xml.rels"])
    rel_ns = "http://schemas.openxmlformats.org/package/2006/relationships"
    for rel_id, name in [("rIdResearchFooter", "footer-research.xml"), ("rIdResearchFirstFooter", "footer-research-first.xml")]:
        ET.SubElement(rels, "{" + rel_ns + "}Relationship", {"Id": rel_id, "Type": R + "/footer", "Target": name})
    ET.register_namespace("", rel_ns)
    parts["word/_rels/document.xml.rels"] = xml(rels)
    types = ET.fromstring(parts["[Content_Types].xml"])
    for name in ["footer-research.xml", "footer-research-first.xml"]:
        ET.SubElement(types, "{http://schemas.openxmlformats.org/package/2006/content-types}Override",
                      {"PartName": "/word/" + name, "ContentType": "application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"})
    ET.register_namespace("", "http://schemas.openxmlformats.org/package/2006/content-types")
    parts["[Content_Types].xml"] = xml(types)
    parts["docProps/core.xml"] = b'<?xml version="1.0" encoding="UTF-8"?><cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties"/>'
    parts["docProps/custom.xml"] = b'<?xml version="1.0" encoding="UTF-8"?><Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/custom-properties"/>'
    REFERENCE.write_bytes(archive_bytes(parts))
    return REFERENCE


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pandoc")
    print(build(parser.parse_args().pandoc))
