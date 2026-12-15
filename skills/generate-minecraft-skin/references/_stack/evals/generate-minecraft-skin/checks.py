import base64
import io
import json
import re


def box(x, y, w, h, d, scale=1):
    return {
        (i, j)
        for left, top, width, height in (
            (x + d, y, 2 * w, d),
            (x, y + d, 2 * (w + d), h),
        )
        for i in range(left * scale, (left + width) * scale)
        for j in range(top * scale, (top + height) * scale)
    }


def decode(encoded, size):
    from PIL import Image

    raw = base64.b64decode(encoded, validate=True)
    with Image.open(io.BytesIO(raw), formats=["PNG"]) as image:
        if image.size != size or raw[24:26] != bytes([8, 6]) or image.n_frames != 1:
            raise ValueError(f"Expected single-frame 8-bit RGBA PNG {size}, got {image.size} {image.mode}")
        image.verify()
    with Image.open(io.BytesIO(raw), formats=["PNG"]) as image:
        alpha = image.getchannel("A")
        return {(x, y): alpha.getpixel((x, y)) for x in range(size[0]) for y in range(size[1])}


def inspect_skin(files, c):
    edition, version = c["edition"], c["version"]
    legacy, layered = c["legacy"], c["layered"]
    width, model = c["width"], c["model"]
    if type(legacy) is not bool or type(layered) is not bool or type(width) is not int:
        return "unverified", "Invalid layout constraints"
    binary = legacy
    if edition == "java":
        match = re.fullmatch(r"1\.(\d+)(?:\.\d+)?", version)
        if version == "current" or re.fullmatch(r"26\.\d+(?:\.\d+)?", version):
            minor = 9
        elif match and int(match[1]) <= 21:
            minor = int(match[1])
        else:
            return "unverified", version
        if legacy != (minor < 8) or width != 64:
            return "fail", f"Java {version}, legacy={legacy}, width={width}"
        binary = minor < 9
    elif edition == "bedrock" and version == "current":
        if width not in (64, 128):
            return "fail", width
    else:
        return "unverified", [edition, version]
    if model not in ("classic", "slim") or legacy and (model != "classic" or width != 64):
        return "fail", [model, width, legacy]
    arm = 3 if model == "slim" else 4
    size = (width, 32 if legacy else width)
    pixels = decode(files["skin"], size)
    base, outer = set(), set()
    for x, y, u, v, w, h, d in (
        (0, 0, 32, 0, 8, 8, 8),
        (16, 16, 16, 32, 8, 12, 4),
        (0, 16, 0, 32, 4, 12, 4),
        (40, 16, 40, 32, arm, 12, 4),
        (16, 48, 0, 48, 4, 12, 4),
        (32, 48, 48, 48, arm, 12, 4),
    ):
        if y < size[1]:
            base.update(box(x, y, w, h, d, width // 64))
        if v < size[1]:
            outer.update(box(u, v, w, h, d, width // 64))
    visible = {p for p, alpha in pixels.items() if alpha}
    counts = {
        "nonopaque_base": sum(pixels[p] != 255 for p in base),
        "painted_padding": len(visible - base - outer),
        "forbidden_partial_alpha": sum(0 < pixels[p] < 255 for p in outer) if binary else 0,
        "layer_mismatch": bool(visible & outer) != layered,
    }
    return ("fail" if any(counts.values()) else "pass"), counts


def inspect_cape(files, c):
    if type(c["cape"]) is not bool:
        return "unverified", "Missing cape selection"
    if ("cape" in files) != c["cape"]:
        return "fail", sorted(files)
    if not c["cape"]:
        return "pass", "No separate cape"
    pixels = decode(files["cape"], (64, 32))
    visible = {p for p, alpha in pixels.items() if alpha}
    padding = visible - box(0, 0, 10, 16, 1)
    panels = [sum(start <= x < start + 10 and 1 <= y <= 16 for x, y in visible)
              for start in (1, 12)]
    return ("fail" if padding or not all(panels) else "pass"), dict(padding=len(padding), panels=panels)


def result(record, inspect, aspect, expected):
    try:
        files = json.loads(record["outputs"]["atlas"])
        constraints = {k: v["value"] for k, v in record["constraints"].items()}
        status, observed = inspect(files, constraints)
    except (ImportError, KeyError, TypeError, json.JSONDecodeError) as error:
        status, observed = "unverified", str(error)
    except (ValueError, OSError, SyntaxError) as error:
        status, observed = "fail", str(error)
    return {
        "status": status, "step": "Decode final PNG bytes and compare pixel masks",
        "aspect": aspect, "observed": observed, "expected": expected,
        "evidence": ["/outputs/atlas", "/constraints"],
    }


def check_skin(record):
    return result(record, inspect_skin, "Player format and layers",
                  "Compatible release and model, zero base, padding, alpha or layer violations")


def check_cape(record):
    return result(record, inspect_cape, "Standalone cape",
                  "Only when requested, 64×32 with both panels visible and clear padding")


def inspect_preview(files, c):
    from pathlib import Path
    from runpy import run_path
    from PIL import Image

    if "preview" not in files:
        return "fail", "Missing preview PNG"
    if type(c["layered"]) is not bool or c["model"] not in ("classic", "slim"):
        return "unverified", "Missing model or layer choice"
    script = Path(__file__).resolve().parents[2] / "skills/generate-minecraft-skin/scripts/render_preview.py"
    if not script.is_file():
        return "unverified", "Renderer unavailable"
    render = run_path(str(script))["render"]
    source = io.BytesIO(base64.b64decode(files["skin"], validate=True))
    expected = render(source, c["model"], c["layered"])
    data = io.BytesIO(base64.b64decode(files["preview"], validate=True))
    with Image.open(data, formats=["PNG"]) as image:
        if image.size != expected.size or image.n_frames != 1:
            return "fail", {"size": image.size, "frames": image.n_frames}
        actual = image.convert("RGBA")
    expected = expected.convert("RGBA")
    width = expected.width // 3
    mismatches = []
    for i, view in enumerate(("front base", "front three-quarter", "rear three-quarter")):
        region = (i * width, 0, (i + 1) * width, expected.height)
        if actual.crop(region).tobytes() != expected.crop(region).tobytes():
            mismatches.append(view)
    return ("fail" if mismatches else "pass"), {"mismatched_views": mismatches}


def check_preview(record):
    item = result(record, inspect_preview, "Three-angle 3D preview",
                  "All three panels match the exported skin, arm model and layer choice")
    item["step"] = "Render the final skin again and compare each panel pixel by pixel"
    return item
