"""Motion check regressions on small generated videos."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import cv2
import numpy as np

import flow
import motion

HERE = Path(__file__).resolve().parent
W, H = motion.SIZE


def video(path, still=(), flash=(), frames=288, fps=24):
    """A square sliding 8 px a frame on black. It stops for frames in `still`; frames in `flash` are white."""
    out = cv2.VideoWriter(str(path), cv2.VideoWriter_fourcc(*"MJPG"), fps, (W, H))
    held = None
    for i in range(frames):
        img = np.zeros((H, W, 3), np.uint8)
        if i in flash:
            img[:] = 255
        else:
            if i in still:
                held = held if held is not None else i
                x = (held * 8) % (W - 30)
            else:
                held = None
                x = (i * 8) % (W - 30)
            img[45:75, x:x + 30] = 255
        out.write(img)
    out.release()
    return path


def record(frames=288, fps="24", pauses=()):
    return dict(schema=flow.SCHEMA, project_id="p", unit_id="u", revision="r1", picture_id="test-cut",
                basis="observed", fps=fps, total_frames=frames, fighters=["a", "b"],
                window=dict(start=24, end=frames - 24),
                actions=[dict(id="x1", fighter="a", kind="attack", start=24, end=40, beat="B1", what="swing"),
                         dict(id="x2", fighter="b", kind="block", start=30, end=40, beat="B1", what="guard")],
                breathers=[dict(id=f"r{i}", start=a, end=b, beat="B2", purpose="reveal", tension="eyes locked")
                           for i, (a, b) in enumerate(pauses, 1)])


class MotionTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)

    def test_moving_picture_passes(self):
        m, bad = motion.measure(video(self.tmp / "a.avi"), record())
        self.assertEqual(bad, [])
        self.assertEqual((m["seconds"], m["still_seconds"]), (11, 0))

    def test_still_stretch_fails(self):
        m, bad = motion.measure(video(self.tmp / "a.avi", still=range(96, 192)), record())
        self.assertEqual(m["longest_still"], dict(seconds=4, start_s=4, end_s=8))
        self.assertIn("still for 4 s (4–8 s)", " / ".join(bad))

    def test_declared_pause_may_be_still(self):
        m, bad = motion.measure(video(self.tmp / "a.avi", still=range(96, 192)), record(pauses=[(96, 192)]))
        self.assertEqual(bad, [])
        self.assertEqual(m["still_seconds"], 4)

    def test_opening_and_aftermath_may_be_still(self):
        clip = video(self.tmp / "a.avi", still=set(range(0, 24)) | set(range(240, 288)))
        rec = record()
        rec["window"]["end"] = 240
        m, bad = motion.measure(clip, rec)
        self.assertEqual(bad, [])
        self.assertEqual((m["still_seconds"], m["still_counted"]), (2, 0))

    def test_many_short_holds_fail_on_share(self):
        clip = video(self.tmp / "a.avi", still=set(range(48, 96)) | set(range(144, 192)))
        m, bad = motion.measure(clip, record())
        self.assertEqual(m["longest_still"]["seconds"], 2)
        self.assertEqual(bad, [f"4 of {m['counted_seconds']} fight seconds still, 40.0% (limit 10%)"])

    def test_flash_is_not_motion(self):
        clip = video(self.tmp / "a.avi", still=range(96, 192), flash={140})
        m, _ = motion.measure(clip, record())
        self.assertGreaterEqual(m["cuts_removed"], 2)
        self.assertEqual(m["longest_still"]["seconds"], 4)

    def test_record_must_match_the_picture(self):
        clip = video(self.tmp / "a.avi")
        with self.assertRaisesRegex(ValueError, "frames"):
            motion.measure(clip, record(frames=300))
        with self.assertRaisesRegex(ValueError, "fps"):
            motion.measure(clip, record(fps="25"))
        bad = record()
        bad["actions"][1]["start"] = 41
        bad["actions"][1]["end"] = 45
        with self.assertRaisesRegex(ValueError, "block answers no attack"):
            motion.measure(clip, bad)

    def test_cli(self):
        clip = video(self.tmp / "a.avi", still=range(96, 192))
        path = self.tmp / "flow.json"

        def run(*extra):
            return subprocess.run([sys.executable, "-B", str(HERE / "motion.py"), str(clip), str(path), *extra],
                                  capture_output=True, text=True, env=dict(os.environ))
        path.write_text(json.dumps(record(pauses=[(96, 192)])), encoding="utf-8")
        ok = run()
        self.assertEqual(ok.returncode, 0, ok.stderr)
        self.assertIn("PASS", ok.stdout)
        path.write_text(json.dumps(record()), encoding="utf-8")
        failed = run("--json")
        self.assertEqual(failed.returncode, 1)
        self.assertEqual(json.loads(failed.stdout)["longest_still"]["seconds"], 4)


if __name__ == "__main__":
    unittest.main()
