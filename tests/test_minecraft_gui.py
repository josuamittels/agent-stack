"""Regression checks for the texture production tools, independent of a game installation."""
import json
from pathlib import Path
import sys
import tempfile
import unittest
from zipfile import ZipFile

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src/skills/generate-minecraft-textures/scripts'))
import build_gallery
import check_archive
import check_gui


class ProductionTools(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)

    def panel(self, width):
        size = (width, 8)
        sheet = Image.new("RGBA", size, "gray")
        if width == 184:
            sheet.paste((0, 0, 0, 0), (176, 4, width, 8))
        sheet.save(self.root / "panel.png")
        sheet.save(self.root / "original.png")
        sheet.save(self.root / "base.png")
        sheet.crop((0, 4, width, 8)).save(self.root / "inventory.png")
        Image.new("RGBA", size).save(self.root / "art.png")
        protected = Image.new("L", size)
        protected.paste(255, (4, 4, 12, 8))
        protected.save(self.root / "slots.png")
        protected.point(lambda x: 255-x).save(self.root / "safe.png")
        Image.new("L", size, 255).save(self.root / "editable.png")
        rect = [0, 0, *size]
        return dict(path="panel.png", size=list(size), source="original.png",
                    geometry="original.png", editable="editable.png", protected="slots.png",
                    decorative="safe.png", functional="original.png", art="art.png", base="base.png",
                    components=[dict(rect=[0, 4, width, 4], reference="inventory.png")],
                    metadata={}, required=["idle"], states={"idle":dict(size=size, layers=[dict(rect=rect, dest=rect)])})

    def run_check(self, row):
        return check_gui.check(row, self.root, self.root, self.root / "out")

    def test_inventory_margins_and_stepped_shape(self):
        for width in (176, 184, 206, 220):
            with self.subTest(width=width):
                row = self.panel(width)
                self.assertEqual(self.run_check(row), ["idle"])
                sheet = check_gui.image(self.root, "panel.png")
                sheet.putpixel((width-1, 7), (15, 20, 25, 255))
                for name in ("panel.png", "base.png"):
                    sheet.save(self.root / name)
                with self.assertRaisesRegex(ValueError, "alpha|inventory"):
                    self.run_check(row)

    def test_overlap_state_and_bounds(self):
        row = self.panel(176)
        art = check_gui.image(self.root, "art.png")
        art.putpixel((5, 6), (0, 0, 0, 255))
        art.save(self.root / "art.png")
        with self.assertRaisesRegex(ValueError, "overlap"):
            self.run_check(row)
        row = self.panel(176)
        row["required"].append("active")
        with self.assertRaisesRegex(ValueError, "state coverage"):
            self.run_check(row)
        row["states"]["active"] = dict(size=(176, 8), layers=[dict(rect=[0,0,8,8],dest=[170,0,8,8])])
        with self.assertRaisesRegex(ValueError, "bounds"):
            self.run_check(row)

    def test_repeated_rows_and_progress_overlay(self):
        row = self.panel(176)
        Image.new("RGBA", (8, 2), "orange").save(self.root / "progress.png")
        expected = Image.new("RGBA", (176, 24), "gray")
        expected.paste("orange", (50, 2, 58, 4))
        expected.save(self.root / "assembled.png")
        Image.new("L", expected.size, 255).save(self.root / "all.png")
        layers = [dict(rect=[0, 0, 176, 8], dest=[0, y, 176, 8]) for y in (0, 8, 16)]
        layers.append(dict(path="progress.png", rect=[0, 0, 8, 2], dest=[50, 2, 8, 2]))
        row["states"]["active"] = dict(size=expected.size, layers=layers,
                                        expected="assembled.png", mask="all.png")
        row["required"].append("active")
        self.assertEqual(self.run_check(row), ["active", "idle"])
        layers[-1]["dest"][0] += 1
        with self.assertRaisesRegex(ValueError, "active mismatch"):
            self.run_check(row)
        layers[-1]["dest"][0] -= 1
        layers[1]["dest"][1] += 1
        with self.assertRaisesRegex(ValueError, "active mismatch"):
            self.run_check(row)

    def test_unrelated_atlas_pixels_and_metadata(self):
        row = self.panel(176)
        row["metadata"] = {"panel.png.mcmeta":{"animation":{"frametime":2}}}
        (self.root / "panel.png.mcmeta").write_text('{"animation":{"frametime":3}}')
        with self.assertRaisesRegex(ValueError, "mcmeta"):
            self.run_check(row)
        row["editable"] = "safe.png"
        sheet = check_gui.image(self.root, "panel.png")
        sheet.putpixel((6, 6), (0, 0, 0, 255))
        sheet.save(self.root / "panel.png")
        with self.assertRaisesRegex(ValueError, "atlas"):
            self.run_check(row)

    def test_gallery(self):
        self.panel(176)
        manifest = self.root / "rows.json"
        manifest.write_text(json.dumps([dict(path="<press>",images={"Current":"panel.png"})]))
        page = self.root / "index.html"
        build_gallery.build(manifest, page)
        self.assertIn("&lt;press&gt;", page.read_text())
        self.assertIn("data:image/png;base64,", page.read_text())

    def test_unrelated_zip_changes(self):
        def pack(name, content, other):
            path = self.root / name
            with ZipFile(path, "w") as archive:
                archive.writestr("gui", content)
                archive.writestr("local", other)
            return check_archive.inventory(path)
        before = pack("a.zip", "original", "edit")
        after = pack("b.zip", "new", "edit")
        plan = dict(baseline=before["sha256"], changes={"gui":after["entries"]["gui"]})
        check_archive.verify(before, after, plan)
        with self.assertRaises(ValueError):
            check_archive.verify(before, pack("c.zip", "new", "lost"), plan)


if __name__ == "__main__":
    unittest.main()
