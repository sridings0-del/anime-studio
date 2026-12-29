"""Colour design, colour script and colour check regressions using generated fixtures only."""
import csv
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

import numpy as np

import check_colour as cc

HERE = Path(__file__).resolve().parent
GREY, WARM, RED = (128, 128, 128), (110, 128, 146), (0, 0, 255)      # BGR


def target(lighting, name, value, tolerance, status="locked"):
    return dict(project_id="p1", revision="c1", lighting=lighting, target=name, value=value,
                tolerance=tolerance, status=status, source="test frames",
                approved_by="director" if status == "locked" else "", approved_on="2026-12-29" if status == "locked" else "")


def shot(shot_id, first, last, lighting="inside", intent="grey dome, no colour cast"):
    return dict(project_id="p1", unit_id="u1", revision="r1", shot_id=shot_id, first=first, last=last,
                lighting=lighting, intent=intent)


def write(path, fields, rows):
    with Path(path).open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    return path


def picture(colours, size=(48, 64)):
    """Frames of flat colour with a red square in the top-left corner."""
    out = []
    for colour in colours:
        frame = np.zeros((*size, 3), np.uint8)
        frame[:] = colour
        frame[4:14, 4:14] = RED
        out.append(frame)
    return out


class ColourTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        grey = cc.grade(picture([GREY])[0])
        self.targets = [target("inside", "lightness", f"{grey[0]:.2f}", "3"),
                        target("inside", "warmth", "0", "3"), target("inside", "chroma", f"{grey[2]:.2f}", "3"),
                        target("inside", "REN.scarf", "#FF0000", "3"),
                        target("outside", "lightness", "80", "5")]

    def files(self, targets=None, shots=None, samples=None):
        d = write(self.root / "Colour-Design.csv", cc.DESIGN, self.targets if targets is None else targets)
        s = write(self.root / "Colour-Script.csv", cc.SCRIPT, shots or [shot("A", 0, 11), shot("B", 12, 23)])
        p = write(self.root / "Colour-Samples.csv", cc.SAMPLES, samples) if samples else None
        return d, s, p

    def run_check(self, colours, targets=None, shots=None, samples=None):
        d, s, p = self.files(targets, shots, samples)
        design = cc.read_design(d)
        script = cc.read_script(s, design)
        points = cc.read_samples(p, script, design) if p else []
        with mock.patch.object(cc, "frames", lambda path: (24.0, iter(picture(colours)))):
            return cc.measure("video", design, script, points)

    def test_cielab_matches_published_srgb_values(self):
        for colour, want in (("#FFFFFF", (100, 0, 0)), ("#FF0000", (53.2408, 80.0925, 67.2032)),
                             ("#00FF00", (87.7347, -86.1827, 83.1793)), ("#0000FF", (32.2970, 79.1875, -107.8602)),
                             ("#808080", (53.5850, 0, 0))):
            with self.subTest(colour=colour):
                np.testing.assert_allclose(cc.lab_from_hex(colour), want, atol=0.01)

    def test_ciede2000_matches_sharma_test_data(self):
        pairs = [((50, 2.6772, -79.7751), (50, 0, -82.7485), 2.0425),
                 ((50, -1.3802, -84.2814), (50, 0, -82.7485), 1.0000),
                 ((50, 0, 0), (50, -1, 2), 2.3669),
                 ((50, 2.49, -0.001), (50, -2.49, 0.0009), 7.1792),
                 ((50, 2.49, -0.001), (50, -2.49, 0.0011), 7.2195),
                 ((50, 2.5, 0), (73, 25, -18), 27.1492),
                 ((50, 2.5, 0), (61, -5, 29), 22.8977),
                 ((50, 2.5, 0), (56, -27, -3), 31.9030),
                 ((60.2574, -34.0099, 36.2677), (60.4626, -34.1751, 39.4387), 1.2644),
                 ((2.0776, 0.0795, -1.1350), (0.9033, -0.0636, -0.5514), 0.9082)]
        for one, two, want in pairs:
            with self.subTest(one=one, two=two):
                self.assertAlmostEqual(cc.delta_e(one, two), want, places=4)
                self.assertAlmostEqual(cc.delta_e(two, one), want, places=4)

    def test_grade_of_flat_and_split_frames(self):
        flat = cc.grade(np.full((40, 40, 3), 128, np.uint8))
        np.testing.assert_allclose(flat, [53.585, 0, 0, 0, 0], atol=0.01)
        split = np.zeros((40, 40, 3), np.uint8)
        split[:, 20:] = 255
        self.assertAlmostEqual(cc.grade(split)[1], 100, places=3)
        wide = cc.grade(np.full((360, 640, 3), 128, np.uint8))
        np.testing.assert_allclose(wide, flat, atol=1e-6)

    def test_matching_shots_pass_and_drafts_hold(self):
        result = self.run_check([GREY] * 24)
        self.assertEqual(result["result"], "PASS", result)
        self.assertEqual([c["ok"] for j in result["joins"] for c in j["checks"]], [True, True, True])
        draft = [dict(t, status="draft", approved_by="", approved_on="") if t["target"] == "warmth" else t
                 for t in self.targets]
        held = self.run_check([GREY] * 24, targets=draft)
        self.assertEqual((held["result"], held["drafts"]), ("HOLD", ["inside warmth"]))

    def test_a_warmer_shot_fails_its_target_and_the_join(self):
        result = self.run_check([GREY] * 12 + [WARM] * 12)
        self.assertEqual(result["result"], "REWORK")
        warmth = {s["shot_id"]: next(c for c in s["checks"] if c["target"] == "warmth") for s in result["shots"]}
        self.assertTrue(warmth["A"]["ok"])
        self.assertFalse(warmth["B"]["ok"])
        self.assertGreater(warmth["B"]["measured"], 3)
        join = {c["target"]: c for c in result["joins"][0]["checks"]}
        self.assertFalse(join["warmth"]["ok"])
        self.assertGreater(join["warmth"]["difference"], 3)

    def test_lighting_changes_are_not_compared_at_the_join(self):
        result = self.run_check([GREY] * 12 + [(230, 230, 230)] * 12,
                                shots=[shot("A", 0, 11), shot("B", 12, 23, "outside", "bright street")])
        self.assertEqual((result["joins"][0]["change"], result["joins"][0]["checks"]), (True, []))
        self.assertEqual(result["shots"][1]["checks"][0]["target"], "lightness")

    def test_part_samples_use_ciede2000(self):
        samples = [dict(project_id="p1", unit_id="u1", revision="r1", frame=3, x=8, y=8, target="REN.scarf")]
        good = self.run_check([GREY] * 24, samples=samples)
        self.assertEqual((good["samples"][0]["measured"], good["samples"][0]["delta_e"]), ("#FF0000", 0.0))
        dark = [dict(t, value="#B00000") if t["target"] == "REN.scarf" else t for t in self.targets]
        bad = self.run_check([GREY] * 24, targets=dark, samples=samples)
        self.assertEqual(bad["result"], "REWORK")
        self.assertGreater(bad["samples"][0]["delta_e"], 3)
        outside = [dict(samples[0], x=200)]
        with self.assertRaisesRegex(ValueError, "outside the 64x48 picture"):
            self.run_check([GREY] * 24, samples=outside)

    def test_script_must_cover_the_picture(self):
        with self.assertRaisesRegex(ValueError, "covers 24 frames but the picture has 30"):
            self.run_check([GREY] * 30)

    def test_design_rules(self):
        cases = [(dict(target="saturation"), "target must be"), (dict(target="REN.scarf", value="red"), "#RRGGBB"),
                 (dict(value="140"), "warmth must be between -128 and 128"), (dict(tolerance="0"), "above zero"),
                 (dict(status="approved"), "draft or locked"), (dict(source=""), "source"),
                 (dict(approved_by="tbd"), "approved_by"), (dict(approved_on="soon"), "approved_on"),
                 (dict(revision="c2"), "one project and revision"), (dict(lighting="in side"), "lighting must be")]
        for change, text in cases:
            with self.subTest(change=change), self.assertRaisesRegex(ValueError, text):
                cc.read_design(self.files(self.targets[:1] + [dict(self.targets[1], **change)])[0])
        with self.assertRaisesRegex(ValueError, "duplicate lighting and target"):
            cc.read_design(self.files(self.targets + self.targets[:1])[0])

    def test_script_and_sample_rules(self):
        design = cc.read_design(self.files()[0])
        cases = [([shot("A", 0, 11), shot("B", 13, 23)], "without gaps"),
                 ([shot("A", 0, 11), shot("B", 11, 23)], "without gaps"),
                 ([shot("A", 1, 11)], "from frame 0"),
                 ([shot("A", 0, 11), shot("A", 12, 23)], "unique"),
                 ([shot("A", 0, 11, "night")], "missing from the colour design"),
                 ([shot("A", 0, 11, intent="TBD")], "intent"),
                 ([dict(shot("A", 0, 11), project_id="p2")], "project differs"),
                 ([shot("A", 0, 11), dict(shot("B", 12, 23), revision="r2")], "one project, unit and revision")]
        for shots, text in cases:
            with self.subTest(text=text), self.assertRaisesRegex(ValueError, text):
                cc.read_script(self.files(shots=shots)[1], design)
        only_part = [target("inside", "REN.scarf", "#FF0000", "3")]
        with self.assertRaisesRegex(ValueError, "no grade targets"):
            cc.read_script(self.files(targets=only_part)[1], cc.read_design(self.files(targets=only_part)[0]))
        with self.assertRaisesRegex(ValueError, "picture has 30"):
            cc.read_script(self.files()[1], design, 30)
        script = cc.read_script(self.files()[1], design)
        base = dict(project_id="p1", unit_id="u1", revision="r1", frame=3, x=1, y=1, target="REN.scarf")
        for change, text in ((dict(frame=40), "outside the colour script"), (dict(target="lightness"), "not a part"),
                             (dict(target="MARA.coat"), "not a part"), (dict(unit_id="u2"), "differs")):
            with self.subTest(change=change), self.assertRaisesRegex(ValueError, text):
                cc.read_samples(self.files(samples=[dict(base, **change)])[2], script, design)

    def test_command_line_on_a_real_encode(self):
        import cv2
        video = self.root / "v.mp4"
        writer = cv2.VideoWriter(str(video), cv2.VideoWriter_fourcc(*"mp4v"), 24, (64, 48))
        for frame in picture([GREY] * 24):
            writer.write(frame)
        writer.release()
        loose = [dict(t, tolerance="6") for t in self.targets]
        d, s, _ = self.files(targets=loose)

        def call(*args):
            return subprocess.run([sys.executable, "-B", str(HERE / "check_colour.py"), *args],
                                  capture_output=True, text=True)
        self.assertEqual(call("design", str(d)).returncode, 0)
        self.assertEqual(call("script", str(s), "--design", str(d), "--total-frames", "24").returncode, 0)
        out = self.root / "rec.json"
        ok = call("check", str(video), "--design", str(d), "--script", str(s), "--out", str(out))
        self.assertEqual(ok.returncode, 0, ok.stdout + ok.stderr)
        record = json.loads(out.read_text(encoding="utf-8"))
        self.assertEqual((record["schema"], record["result"], record["frames"]), ("colour-check/v1", "PASS", 24))
        self.assertEqual(record["files"]["video"]["sha256"], cc.fingerprint(video)["sha256"])
        again = call("check", str(video), "--design", str(d), "--script", str(s), "--out", str(out))
        self.assertIn("Record exists", again.stderr)
        shown = call("measure", str(video), "--frames", "0-11", "--point", "3:8,8")
        self.assertIn("lightness", shown.stdout)
        self.assertIn("point 3:8,8", shown.stdout)
        self.assertEqual(call("measure", str(video), "--frames", "5-2").returncode, 2)

    def test_templates_are_the_exact_headers(self):
        for name, fields in (("Colour-Design.csv", cc.DESIGN), ("Colour-Script.csv", cc.SCRIPT),
                             ("Colour-Samples.csv", cc.SAMPLES)):
            with (HERE / name).open(encoding="utf-8-sig", newline="") as f:
                self.assertEqual(next(csv.reader(f)), fields, name)


if __name__ == "__main__":
    unittest.main()
