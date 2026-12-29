"""Synthetic declarations. No creative assets, production data or external calls."""
import csv
import json
from pathlib import Path
import tempfile
import unittest

import check_battlefield as check


class BattlefieldTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.sheet = self.root / "c.csv"
        identity = ["test", "fixture", "r1", "layout", "v1", "planned", "24"]
        common = dict(zip(check.continuity.IDENTITY, identity))
        header = dict(common, total_frames=20, cuts=["S=0"])
        state = {"P": "base"}
        self.doc = dict(header, fighters=["A", "B"], initial=state, expected_exit={"P": "z2"},
                        beats=[], moves=[])
        self.plan = dict(header, tracks=[])
        self.files = []
        with self.sheet.open("w", newline="", encoding="utf-8") as stream:
            out = csv.writer(stream)
            out.writerow(check.continuity.check_cues.FIELDS)
            for index in (1, 2):
                event = f"e{index}"
                cue = f"c{index}"
                start = (index - 1) * 10
                zone = f"z{index}"
                source = "base" if index == 1 else "z1"
                out.writerow(identity + [event, cue, "S", "destruction", "base", start,
                                         start + 2, start + 9, "s", "a", "p", zone, "", "", "f"])
                fixed = dict(anchor=source, fracture="edge", attachment="free", blocked=[])
                st = dict(fixed, cue_id=cue, entry="failed", peak="settling", exit="settled", plants=[])
                self.plan["tracks"].append(dict(fixed, kind="damage", event_id=event,
                                                cause="force", cause_frame=start, after="", states=[st]))
                contact = dict(frame=start + 6, kind="ground", target="floor", outcome="stop", evidence="f")
                view = dict(cue_id=cue, zone=zone, excludes=[], evidence="f")
                piece = dict(event_id=event, piece_id="P", material="metal", construction="sheet",
                             release=start + 2, drive="force", encounters=[contact], rest=start + 6,
                             zone=zone, excludes=[], next_move="use", returns=[view])
                self.files.append(dict(common, pieces=[piece]))
                self.doc["moves"].append(dict(piece_id="P", event_id=event, launch="l"+cue, land="r"+cue))
                for key, time, parent, before, after in [
                    ("l", start, "" if index == 1 else "rc1", source, "moving"),
                    ("r", start + 4, "l"+cue, "moving", zone)
                ]:
                    self.doc["beats"].append(dict(id=key+cue, actor="AB"[index-1], goal="goal",
                                                  after=parent, seen=time, tell="cue", commit=time+1,
                                                  result=time+2, cue_id=cue, requires={"P": before},
                                                  changes={"P": after}, cost="time", reply="step"))
        self.beats = self.doc["beats"]

    def write(self, filename, data):
        path = self.root / filename
        path.write_text(json.dumps(data), encoding="utf-8")
        return path

    def run_check(self):
        path = self.write("b", self.doc)
        if not self.doc["moves"]:
            return check.check(path, self.sheet)
        return check.check(path, self.sheet, self.write("p", self.plan),
                           [self.write(f"d{i}", d) for i, d in enumerate(self.files)])

    def test_two_distinct_uses(self):
        self.assertEqual(self.run_check()["exit"], {"P": "z2"})

    def test_cues_only(self):
        self.doc["moves"] = []
        self.assertEqual(self.run_check()["beats"], 4)

    def test_wrong_picture(self):
        self.doc["picture_id"] = "v2"
        self.assertRaisesRegex(ValueError, "differs", self.run_check)

    def test_future_knowledge(self):
        self.beats[2]["seen"] = 4
        self.assertRaisesRegex(ValueError, "evidence", self.run_check)

    def test_no_same_frame_reuse(self):
        self.beats[2].update(seen=6, commit=6)
        self.assertRaisesRegex(ValueError, "evidence", self.run_check)

    def test_stale_state(self):
        self.beats[2]["requires"]["P"] = "base"
        self.assertRaisesRegex(ValueError, "needs P=z|needs P=base", self.run_check)

    def test_wrong_exit(self):
        self.doc["expected_exit"]["P"] = "base"
        self.assertRaisesRegex(ValueError, "exit", self.run_check)

    def test_reuse_after_shatter(self):
        self.files[0]["pieces"][0]["encounters"][0]["outcome"] = "shatter"
        self.assertRaisesRegex(ValueError, "intact", self.run_check)

    def test_material_swap(self):
        self.files[1]["pieces"][0]["material"] = "stone"
        self.assertRaisesRegex(ValueError, "material", self.run_check)

    def test_wrong_rest_frame(self):
        self.beats[1]["result"] += 1
        self.assertRaisesRegex(ValueError, "mismatched rest", self.run_check)

    def test_wrong_rest_zone(self):
        self.beats[1]["changes"]["P"] = self.beats[2]["requires"]["P"] = "other"
        self.assertRaisesRegex(ValueError, "declared zone", self.run_check)

    def test_missing_link(self):
        self.doc["moves"].pop()
        self.assertRaisesRegex(ValueError, "unlinked", self.run_check)

    def test_cut_mismatch(self):
        self.doc["cuts"].append("T=7")
        self.assertRaisesRegex(ValueError, "across cut", self.run_check)

    def test_competing_changes(self):
        self.beats.append(dict(self.beats[0], id="another", result=4))
        self.assertRaisesRegex(ValueError, "changed during action", self.run_check)

    def test_conflicting_results(self):
        self.beats.append(dict(self.beats[0], id="another"))
        self.assertRaisesRegex(ValueError, "two results", self.run_check)

    def test_placeholder(self):
        self.beats[2]["tell"] = "unknown"
        self.assertRaisesRegex(ValueError, "unverified", self.run_check)


if __name__ == "__main__":
    unittest.main()
