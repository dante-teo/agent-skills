import json
from pathlib import Path
import subprocess
import tempfile
import unittest

HERE = Path(__file__).resolve().parent
SCRIPT = HERE.parent / "skills/blender-production/scripts/review.py"


def blender(*args):
    return subprocess.run(
        ["blender", "-b", "--factory-startup", "-Y", "-t", "2", "--python-exit-code", "1", *args],
        capture_output=True, text=True, timeout=60,
    )


class Review(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(temp.cleanup)
        cls.source = Path(temp.name) / "shot.blend"
        result = blender("-P", HERE / "scene.py", "--", cls.source)
        if result.returncode:
            raise AssertionError(result.stdout + result.stderr)
        cls.original = cls.source.read_bytes()

    def setUp(self):
        self.out = self.source.parent / self._testMethodName

    def review(self, *args, fail=False, pressure=False):
        runner = ["-P", HERE / "pressure.py"] if pressure else ["-P", SCRIPT]
        result = blender(self.source, *runner, "--", "--out", self.out, "--edge", "32",
                         "--samples", "1", *args, *([SCRIPT] if pressure else []))
        self.assertEqual(result.returncode != 0, fail, result.stdout + result.stderr)
        self.assertEqual(self.original, self.source.read_bytes())
        report = json.loads((self.out / "review.json").read_text())
        self.assertEqual({p.name for p in self.out.glob("*.png")},
                         {p["file"] for p in report["previews"]})
        return report

    def test_audit(self):
        report = self.review("--audit-only", "--require-file", SCRIPT, "--require-file", self.source)
        self.assertEqual(report["previews"], [])
        self.assertEqual(set(report["available_cameras"]), {"Hero", "Top"})

    def test_missing(self):
        report = self.review("--require-file", SCRIPT, "--require-file", self.out / "absent", fail=True)
        self.assertEqual(report["previews"], [])

    def test_budget(self):
        report = self.review("--min-free-bytes", str(2**62), "--audit-only", fail=True)
        self.assertEqual(report["previews"], [])

    def test_negative(self):
        result = blender(self.source, "-P", SCRIPT, "--", "--out", self.out,
                         "--audit-only", "--min-free-bytes", "-1")
        self.assertNotEqual(result.returncode, 0)

    def test_views(self):
        report = self.review("--camera", "Hero", "--camera", "Top", "--frames", "1", "2")
        self.assertEqual([(p["frame"], p["camera"]) for p in report["previews"]],
                         [(1, "Hero"), (1, "Top"), (2, "Hero"), (2, "Top")])
        self.assertEqual(report["size"], [32, 16])
        for p in report["previews"]:
            self.assertEqual((self.out / p["file"]).read_bytes()[:8], b"\x89PNG\r\n\x1a\n")

    def test_pressure(self):
        report = self.review("--min-free-bytes", "50", "--frames", "1", "2",
                             pressure=True, fail=True)
        self.assertEqual(len(report["previews"]), 1)

    def test_implicit_camera_cut(self):
        report = self.review("--frames", "1", "2")
        self.assertEqual([p["camera"] for p in report["previews"]], ["Hero", "Top"])

    def test_repeat(self):
        report = self.review("--frames", "1", "1")
        self.assertEqual(report["expected_previews"], 2)
        self.assertIn(report["previews"][1]["file"], report["warnings"])

    def test_bad_camera(self):
        report = self.review("--camera", "Hero", "--camera", "Cube", fail=True)
        self.assertIn("Cube", report["error"])
        self.assertEqual(report["previews"], [])

    def test_bad_frame(self):
        report = self.review("--frames", "1", "999999999", fail=True)
        self.assertIn("Frame", report["error"])
        self.assertEqual(report["previews"], [])

    def test_existing_output(self):
        self.review("--audit-only")
        original = (self.out / "review.json").read_bytes()
        self.review(fail=True)
        self.assertEqual(original, (self.out / "review.json").read_bytes())

    def test_engine_selection(self):
        code = (
            f"import bpy, runpy; select = runpy.run_path({str(SCRIPT)!r})['select_engine']; "
            "r = bpy.context.scene.render; select(r, 'eevee'); "
            "assert r.engine in ('BLENDER_EEVEE', 'BLENDER_EEVEE_NEXT')"
        )
        result = blender("--python-expr", code)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_launcher(self):
        result = subprocess.run(
            [SCRIPT.parent / "preview", self.source, "--out", self.out, "--audit-only"],
            text=True, capture_output=True, timeout=60,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual(json.loads((self.out / "review.json").read_text())["previews"], [])
