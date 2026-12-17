"""Build a portable, searchable HTML contact sheet from local PNG previews."""
import argparse
import base64
import html
import json
from pathlib import Path


def build(manifest, output):
    rows = json.loads(manifest.read_text(encoding="utf-8"))
    with output.open("w", encoding="utf-8") as out:
        out.write("""<!doctype html><meta charset=utf-8><title>Texture review</title>
<style>body{background:#24252a;color:#eee;font:16px system-ui;margin:2em}
header{position:sticky;top:0;background:#24252a;padding:1em}div{display:flex;overflow:auto}
figure{margin:1em}img{image-rendering:pixelated}section{border-top:1px solid #888}</style>
<header><label>Filter by resource, family, state or status <input type=search></label>
<label>Zoom <select><option>1</option><option>2</option><option>4</option></select></label></header>""")
        for row in rows:
            out.write("<section><h2>" + html.escape(row["path"]) + "</h2>")
            for key, value in row.items():
                if key != "images":
                    out.write("<p>" + html.escape(f"{key} — {value}") + "</p>")
            out.write("<div>")
            for label, relative in row["images"].items():
                path = (manifest.parent / relative).resolve()
                if not path.is_relative_to(manifest.parent.resolve()) or path.suffix.lower() != ".png":
                    raise ValueError(relative)
                data = base64.b64encode(path.read_bytes()).decode("ascii")
                out.write(f'<figure><figcaption>{html.escape(label)}</figcaption><img loading="lazy" alt="{html.escape(label)}" src="data:image/png;base64,{data}"></figure>')
            out.write("</div></section>")
        out.write("""<script>
document.querySelector('input').oninput=e=>document.querySelectorAll('section').forEach(
s=>s.hidden=!e.target.value.toLowerCase().split(/ +/).every(t=>s.textContent.toLowerCase().includes(t)))
document.querySelector('select').onchange=e=>document.querySelectorAll('img').forEach(
i=>i.style.zoom=e.target.value)
</script>""")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    build(args.manifest, args.output)
