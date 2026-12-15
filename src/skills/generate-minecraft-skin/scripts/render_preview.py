import argparse
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

SIZE = (320, 520)
SCALE = 2


def project(point, yaw):
    x, y, z = point
    a, b = math.cos(yaw), math.sin(yaw)
    pitch = 0.21
    return (
        SCALE * (160 + 13 * (x * a + z * b)),
        SCALE * (260 + 13 * (y * math.cos(pitch) + (z * a - x * b) * math.sin(pitch))),
    )


def paint_face(canvas, texture, corners, light):
    (x, y), (x1, y1), (x2, y2) = corners
    a, b, c, d = x1 - x, x2 - x, y1 - y, y2 - y
    det = a * d - b * c
    if det < 0.001:
        return
    w, h = texture.size
    inverse = (d*w/det, -b*w/det, (b*y-d*x)*w/det,
               -c*h/det, a*h/det, (c*x-a*y)*h/det)
    shade = [round(i * light) for i in range(256)]
    texture = texture.point(shade * 3 + list(range(256)))
    canvas.alpha_composite(texture.transform(canvas.size, Image.Transform.AFFINE, inverse))


def box(canvas, skin, yaw, center, size, uv, inflate, mirror):
    cx, cy = center
    w, h, d = size
    x, y, z = [axis / 2 + inflate for axis in size]
    scale = skin.width // 64
    faces = [
        (d, d, w, h, (-x,-y,z), (x,-y,z), (-x,y,z), 1),
        (2*d+w, d, w, h, (x,-y,-z), (-x,-y,-z), (x,y,-z), .96),
        (0, d, d, h, (-x,-y,-z), (-x,-y,z), (-x,y,-z), .80),
        (d+w, d, d, h, (x,-y,z), (x,-y,-z), (x,y,z), .84),
        (d, 0, w, d, (-x,-y,-z), (x,-y,-z), (-x,-y,z), 1),
    ]
    for u, v, width, height, origin, right, bottom, light in faces:
        if mirror and u in (0, d + w):
            u = d + w if u == 0 else 0
        left, top = (uv[0] + u) * scale, (uv[1] + v) * scale
        texture = skin.crop((left, top, left + width * scale, top + height * scale))
        if mirror:
            texture = texture.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
        corners = [project((cx+i, cy+j, k), yaw) for i, j, k in (origin, right, bottom)]
        paint_face(canvas, texture, corners, light)


def panel(skin, model, yaw, layered):
    arm = 3 if model == "slim" else 4
    legacy = skin.height == 32
    canvas = Image.new("RGBA", tuple(n * SCALE for n in SIZE), "#e4efe9")
    ImageDraw.Draw(canvas).ellipse((160, 948, 480, 998), fill="#bad3c9")
    parts = [
        ((-2,10), (4,12,4), (0,16), (0,32)),
        ((2,10), (4,12,4), (16,48), (0,48)),
        ((-4-arm/2,-2), (arm,12,4), (40,16), (40,32)),
        ((4+arm/2,-2), (arm,12,4), (32,48), (48,48)),
        ((0,-2), (8,12,4), (16,16), (16,32)),
        ((0,-12), (8,8,8), (0,0), (32,0)),
    ]
    order = [1,0,3,4,2,5] if math.sin(yaw) >= 0 else [0,1,2,4,3,5]
    for index in order:
        center, size, base, outer = parts[index]
        mirror = legacy and index in (1,3)
        if mirror:
            base = parts[index-1][2]
        box(canvas, skin, yaw, center, size, base, 0, mirror)
        if layered and (not legacy or index == 5):
            box(canvas, skin, yaw, center, size, outer, .5 if index == 5 else .25, False)
    return canvas.resize(SIZE, Image.Resampling.BOX)


def render(source, model, layered):
    with Image.open(source, formats=["PNG"]) as image:
        if image.size not in {(64,32), (64,64), (128,128)}:
            raise ValueError("Unsupported skin dimensions")
        if model not in ("classic", "slim") or (image.height == 32 and model != "classic"):
            raise ValueError("Unsupported arm model")
        skin = image.convert("RGBA")
    result = Image.new("RGB", (960, 566), "#e4efe9")
    draw = ImageDraw.Draw(result)
    font = ImageFont.load_default(size=18)
    labels = ("Front · base only", "Front · outer layer", "Back · outer layer") if layered else (
        "Front", "Front three-quarter", "Rear three-quarter")
    for i, yaw in enumerate((0, .56, math.pi + .56)):
        result.paste(panel(skin, model, yaw, layered and i > 0), (320*i, 0))
        draw.text((160+320*i, 536), labels[i], font=font, anchor="mm", fill="#173c36")
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("skin", type=Path)
    parser.add_argument("preview", type=Path)
    parser.add_argument("--model", choices=["classic", "slim"], required=True)
    parser.add_argument("--layers", choices=["flat", "layered"], required=True)
    args = parser.parse_args()
    if args.skin.resolve() == args.preview.resolve():
        parser.error("Use a separate preview path")
    render(args.skin, args.model, args.layers == "layered").save(args.preview, "PNG")
