import base64
import gzip
import json
import os
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import unittest
import zipfile


SKILL = Path(__file__).resolve().parents[1] / "skills" / "axure-prototype"
SCRIPTS = {9: "build_rp9.py", 11: "build_rp.py"}
PNG = base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAIAAACQd1PeAAAADElEQVR4nGP4z8AAAAMBAQDJ/pLvAAAAAElFTkSuQmCC"
)
BOX = dict(type="box", x=0, y=0, w=120, h=40, text="订单 · Order", bold=True)
FIELD = dict(type="field", x=130, y=0, w=120, h=40, hint="输入编号")
IMAGE = dict(type="image", x=260, y=0, w=40, h=40, src="素材/a.png")


class Builders(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.source = self.root / "页面.json"
        self.output = self.root / "原型.rp"
        (self.root / "素材").mkdir()
        (self.root / IMAGE["src"]).write_bytes(PNG)

    def layout(self, *widgets, fidelity="high-fidelity", encoding="utf-8"):
        self.source.write_text(json.dumps(
            {"fidelity": fidelity, "widgets": widgets}, ensure_ascii=False
        ), encoding=encoding)

    def cli(self, version, *args):
        return subprocess.run(
            [sys.executable, str(SKILL / "scripts" / SCRIPTS[version]), str(self.source),
             *map(str, args)], capture_output=True, cwd=self.root, encoding="utf-8",
            env=dict(os.environ, PYTHONIOENCODING="utf-8"), timeout=20,
        )

    def test_generates_both_versions_with_unicode_and_images(self):
        for version in SCRIPTS:
            with self.subTest(version=version):
                widgets = [BOX, IMAGE] + ([FIELD, dict(FIELD, hint="第二个字段")] if version == 11 else [])
                self.layout(*widgets, fidelity="高保真原型", encoding="utf-8-sig")
                check = self.cli(version, "--validate")
                self.assertEqual(check.returncode, 0, check.stderr)
                self.assertFalse(self.output.exists())
                result = self.cli(version, self.output)
                self.assertEqual(result.returncode, 0, result.stderr)
                raw = self.output.read_bytes()
                with zipfile.ZipFile(SKILL / "assets" / f"rp{version}.zip") as template:
                    prefix = template.read("prefix")
                    self.assertTrue(raw.startswith(prefix))
                offset = len(prefix)
                zero, compressed_size = struct.unpack_from("<II", raw, offset)
                payload = raw[offset + 8:]
                self.assertEqual((zero, compressed_size), (0, len(payload)))
                page = gzip.decompress(payload)
                self.assertIn(BOX["text"].encode(), page)
                self.assertIn(PNG, page)
                if version == 11:
                    self.assertIn(FIELD["hint"].encode(), page)
                    self.assertIn("第二个字段".encode(), page)
                self.output.unlink()

    def test_rejects_rp9_field_without_creating_file(self):
        self.layout(FIELD)
        for args in (("--validate",), (self.output,)):
            result = self.cli(9, *args)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("Widget 1", result.stderr)
            self.assertIn("RP 9 editor", result.stderr)
            self.assertFalse(self.output.exists())

    def test_reports_multiple_inputs_in_one_run(self):
        self.layout(dict(BOX, w=False, bg="blue"), dict(IMAGE, src="missing.png"), dict(BOX, x=10**400))
        for version in SCRIPTS:
            result = self.cli(version, self.output)
            self.assertNotEqual(result.returncode, 0)
            for message in ("Widget 1", "w must", "bg must", "Widget 2", "PNG file not found",
                            "Widget 3", "x must"):
                self.assertIn(message, result.stderr)
            self.assertNotIn("Traceback", result.stderr)
            self.assertFalse(self.output.exists())

    def test_rejects_bad_image_paths_and_non_png_data(self):
        (self.root / "素材" / "wrong.png").write_bytes(b"not a PNG")
        self.layout(*(dict(IMAGE, src=s) for s in (
            "../outside.png", str(self.root / IMAGE["src"]), "C:outside.png", "素材/wrong.png"
        )))
        result = self.cli(11, "--validate")
        self.assertNotEqual(result.returncode, 0)
        for message in ("stay inside", "must be relative", "Widget 3", "Invalid PNG"):
            self.assertIn(message, result.stderr)

    def test_rejects_duplicate_json_keys(self):
        self.source.write_text('{"fidelity":"wireframe","widgets":[],"widgets":[]}', encoding="utf-8")
        result = self.cli(11, "--validate")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Duplicate JSON key", result.stderr)

    def test_preserves_existing_file_and_rejects_non_rp_output(self):
        self.layout(BOX, fidelity="wireframe")
        self.output.write_bytes(b"existing project")
        for version in SCRIPTS:
            result = self.cli(version, self.output)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("Output already exists", result.stderr)
            self.assertEqual(self.output.read_bytes(), b"existing project")
            alternate = self.output.with_suffix(".txt")
            result = self.cli(version, alternate)
            self.assertNotEqual(result.returncode, 0)
            self.assertFalse(alternate.exists())

    def test_accepts_only_output_or_validate(self):
        self.layout(BOX)
        for args in ((), (self.output, "--validate")):
            self.assertEqual(self.cli(11, *args).returncode, 2)
            self.assertFalse(self.output.exists())


if __name__ == "__main__":
    unittest.main()
