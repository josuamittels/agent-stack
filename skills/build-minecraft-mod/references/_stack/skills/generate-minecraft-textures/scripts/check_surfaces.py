"""Check exported decorated faces and render native-resolution review grids."""

import argparse
import json
from pathlib import Path

from PIL import Image, ImageChops


def inside(root, relative):
    path = (root / relative).resolve()
    if not path.is_relative_to(root):
        raise ValueError(f"Path outside {root}: {relative}")
    return path


def png(path, size):
    with Image.open(path) as image:
        if image.format != "PNG" or image.size != tuple(size) or image.n_frames != 1:
            raise ValueError(f"Expected a single PNG sheet of size {size} at {path}")
        return image.convert("RGBA")


def frame_boxes(size, frame):
    width, height = frame
    if size[0] % width or size[1] % height:
        raise ValueError("Frame dimensions must divide the sheet")
    for y in range(0, size[1], height):
        for x in range(0, size[0], width):
            yield x, y, x + width, y + height


def check_metadata(path, expected, size, frame, count):
    sidecar = path.with_suffix(".png.mcmeta")
    if sidecar.exists() != (expected is not None):
        raise ValueError("Unexpected or missing PNG sidecar")
    actual = json.loads(sidecar.read_text(encoding="utf-8")) if sidecar.exists() else {}
    if actual != (expected or {}):
        raise ValueError("PNG metadata differs from the planned source metadata")
    if "animation" not in actual:
        return
    animation = actual["animation"]
    default = min(size) if not {"width", "height"}.intersection(animation) else None
    dimensions = [animation.get("width", default or size[0]),
                  animation.get("height", default or size[1])]
    if dimensions != frame:
        raise ValueError("Animation metadata and frame layout disagree")
    duration = animation.get("frametime", 1)
    if type(duration) is not int or duration < 1:
        raise ValueError("Invalid default frame duration")
    for entry in animation.get("frames", range(count)):
        ticks = entry.get("time", duration) if isinstance(entry, dict) else duration
        if type(ticks) is not int or ticks < 1:
            raise ValueError("Invalid frame duration")
        index = entry["index"] if isinstance(entry, dict) else entry
        if type(index) is not int or not 0 <= index < count:
            raise ValueError(f"Invalid frame index {index}")


def preview(host, face, destination):
    width, height = host.size
    grid = Image.new("RGBA", (6 * width, 3 * height))
    for y in range(3):
        for x in range(6):
            tile = face if x >= 3 or (x == 1 and y == 1) else host
            grid.paste(tile, (x * width, y * height))
    grid.save(destination)


def check_job(job, delivery, review, output):
    composition = job["composition"]
    frame = composition["frame_size"]
    boxes = list(frame_boxes(job["size"], frame))
    path = inside(delivery, job["path"])
    sheet = png(path, job["size"])
    check_metadata(path, composition["metadata"], job["size"], frame, len(boxes))
    mask = png(inside(review, composition["mask"]), job["size"])
    if mask.getchannel("A").getextrema() != (255, 255):
        raise ValueError("Mask must be opaque black and white")
    monochrome = mask.getchannel("R")
    if monochrome != mask.getchannel("G") or monochrome != mask.getchannel("B"):
        raise ValueError("Mask must be grayscale")
    if any(monochrome.histogram()[1:255]):
        raise ValueError("Mask must be binary")
    bindings = composition["bindings"]
    if not bindings or {b["consumer"] for b in bindings} != set(job["consumers"]):
        raise ValueError("Host bindings do not cover the consuming models")
    output.mkdir(parents=True, exist_ok=True)
    for number, binding in enumerate(bindings):
        host = png(inside(review, binding["snapshot"]), frame)
        for index, box in enumerate(boxes):
            sprite = sheet.crop(box)
            exposed = ImageChops.invert(monochrome.crop(box))
            if not exposed.getbbox():
                raise ValueError(f"Frame {index} has no exposed host to verify")
            alpha = sprite.getchannel("A")
            if composition["mode"] == "baked":
                if alpha.getextrema() != (255, 255):
                    raise ValueError(f"Frame {index} is not opaque")
                differences = ImageChops.difference(sprite, host).split()
                face = sprite
            elif composition["mode"] == "overlay":
                differences = [alpha]
                face = Image.alpha_composite(host, sprite)
            else:
                raise ValueError("Unknown composition mode")
            for channel in differences:
                mismatch = ImageChops.multiply(channel, exposed).getbbox()
                if mismatch:
                    raise ValueError(f"Binding {number}, frame {index}: outside-mask change in {mismatch}")
            preview(host, face, output / f"binding-{number}-frame-{index}.png")
    return {"frames": len(boxes), "bindings": len(bindings)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("spec", "delivery", "review"):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    plan = json.loads(args.spec.read_text(encoding="utf-8"))
    if plan["schema_version"] != 2:
        parser.error("Use a version 2 texture specification")
    delivery = args.delivery.resolve()
    review = args.review.resolve()
    if review.is_relative_to(delivery) or delivery.is_relative_to(review):
        parser.error("Use separate delivery and review directories")
    results = {}
    for number, job in enumerate(plan["jobs"]):
        if job["composition"] is None:
            continue
        output = inside(review, f"previews/job-{number}")
        try:
            results[job["path"]] = check_job(job, delivery, review, output)
        except (OSError, ValueError, KeyError, TypeError) as error:
            results[job["path"]] = {"error": str(error)}
    print(json.dumps(results, indent=2))
    return int(any("error" in result for result in results.values()))


if __name__ == "__main__":
    raise SystemExit(main())
