"""Validate GUI sheets against independent review fixtures and render state previews."""
import argparse
import json
from pathlib import Path

from PIL import Image, ImageChops


def require(condition, message):
    if not condition:
        raise ValueError(message)


def inside(root, name):
    path = (root / name).resolve()
    require(bool(name) and not Path(name).is_absolute() and path.is_relative_to(root.resolve()), name)
    return path


def image(root, name, size=None):
    with Image.open(inside(root, name)) as src:
        require(src.format == "PNG" and not getattr(src, "is_animated", False), name)
        require(size is None or list(src.size) == list(size), f"size mismatch: {name}")
        return src.convert("RGBA")


def mask(root, name, size):
    src = image(root, name, size)
    red, green, blue, alpha = src.split()
    require(red == green == blue and alpha.getextrema() == (255, 255)
            and not any(red.histogram()[1:255]), f"invalid mask: {name}")
    return red


def box(rect, size):
    x, y, w, h = rect
    require(all(type(i) is int for i in rect) and min(x, y) >= 0 and min(w, h) > 0
            and x + w <= size[0] and y + h <= size[1], f"out of bounds: {rect}")
    return x, y, x + w, y + h


def compare(actual, expected, region, label):
    diff = ImageChops.difference(actual, expected)
    for channel in diff.split():
        bad = ImageChops.multiply(channel, region).getbbox()
        require(not bad, f"{label} mismatch at {bad}")


def check(row, delivery, review, output):
    sheet = image(delivery, row["path"], row["size"])
    size = sheet.size
    source = image(review, row["source"], size)
    region = mask(review, row["editable"], size)
    protected = mask(review, row["protected"], size)
    allowed = mask(review, row["decorative"], size)
    require(region.getbbox(), "empty editable area")
    require(not ImageChops.subtract(allowed, region).getbbox()
            and not ImageChops.multiply(allowed, protected).getbbox(), "unsafe decorative mask")
    compare(sheet, source, ImageChops.invert(region), "atlas")
    alpha = image(review, row["geometry"], size).getchannel("A")
    require(sheet.getchannel("A") == alpha, "panel alpha or silhouette")
    delta = ImageChops.difference(source.getchannel("A"), alpha)
    if delta.getbbox():
        approved = mask(review, row["alpha_changes"], size)
        require(not ImageChops.subtract(delta, approved).getbbox(), "unapproved alpha change")
    art = image(review, row["art"], size)
    require(not ImageChops.subtract(art.getchannel("A"), allowed).getbbox(), "decoration overlap")
    base = image(review, row["base"], size)
    require(Image.alpha_composite(base, art) == sheet, "export differs from layer composition")
    if protected.getbbox():
        compare(sheet, image(review, row["functional"], size), protected, "protected pixels")
    for part in row["components"]:
        crop = sheet.crop(box(part["rect"], size))
        ref = image(review, part["reference"], crop.size)
        area = mask(review, part["mask"], crop.size) if "mask" in part else Image.new("L", crop.size, 255)
        require(area.getbbox(), "empty component mask")
        compare(crop, ref, area, part["reference"])
    for name, expected in row["metadata"].items():
        require(json.loads(inside(delivery, name).read_text(encoding="utf-8")) == expected, name)
    states = row["states"]
    require(states and sorted(states) == sorted(row["required"]), "state coverage")
    output.mkdir(parents=True, exist_ok=True)
    for index, (name, state) in enumerate(sorted(states.items())):
        canvas = Image.new("RGBA", state["size"])
        require(state["layers"], "empty state")
        rendered = False
        for layer in state["layers"]:
            if "fixture" in layer:
                src = image(review, layer["fixture"])
            else:
                rendered = True
                src = image(delivery, layer["path"]) if "path" in layer else sheet
            patch = src.crop(box(layer["rect"], src.size))
            x, y, right, bottom = box(layer["dest"], canvas.size)
            target = right - x, bottom - y
            if patch.size != target:
                require(layer.get("stretch") is True, "unplanned scaling")
                patch = patch.resize(target, Image.Resampling.NEAREST)
            canvas.alpha_composite(patch, (x, y))
        require(rendered, "fixture-only state")
        canvas.save(output / f"{index}.png")
        if "expected" in state:
            expected = image(review, state["expected"], canvas.size)
            area = mask(review, state["mask"], canvas.size)
            require(area.getbbox(), "empty state mask")
            compare(canvas, expected, area, name)
    return sorted(states)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("contract", "delivery", "output"):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    rows = json.loads(args.contract.read_text(encoding="utf-8"))
    require(isinstance(rows, dict) and rows, "missing GUI contracts")
    results = {}
    for index, (key, row) in enumerate(sorted(rows.items())):
        try:
            results[key] = check(row, args.delivery, args.contract.parent, args.output / str(index))
        except (ValueError, KeyError, TypeError, OSError) as exc:
            results[key] = {"error": str(exc)}
    print(json.dumps(results, indent=2))
    return int(any(isinstance(value, dict) for value in results.values()))


if __name__ == "__main__":
    raise SystemExit(main())
