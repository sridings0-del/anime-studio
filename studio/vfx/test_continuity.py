"""Synthetic tests for the read-only continuity checker. Run with unittest."""
import csv
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

if __package__:
    from . import check_continuity as cc
else:
    import check_continuity as cc


class Continuity(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.record = Path(tmp.name) / "check.json"
        self.csv = Path(tmp.name) / "cues.csv"
        ids = dict(zip(cc.IDENTITY, ("test", "unit", "r", "layout", "board", "planned", "24")))
        self.rows = []
        for role, event, prefix, start in (("destruction", "d", "D", 1),
                                          ("environment", "e", "E", 4)):
            for i, (a, b, c) in enumerate([(start, 7, 9), (10, 13, 16)]):
                self.rows.append(dict(ids, event_id=event, cue_id=prefix+str(i), shot_id=str(i),
                                      role=role, method="base", start=a, peak=b, end=c,
                                      source="x", action="x", protect="x", exit_state="x",
                                      carry_to="" if i else prefix+"1", evidence="ref"))
        fixed = dict(fracture="axis", attachment="P", blocked=["b"])
        self.d = dict(kind="damage", event_id="d", anchor="X", cause="force", cause_frame=0,
                      after="", **fixed, states=[
                          dict(cue_id="D0", anchor="X", entry="yielding", peak="failed",
                               exit="settling", **fixed, plants=[]),
                          dict(cue_id="D1", anchor="X", entry="settling", peak="settled",
                               exit="settled", **fixed, plants=["a"])])
        self.e = dict(kind="impulse", event_id="e", anchor="Y", cause="response",
                      cause_frame=3, after="d", states=[
                          dict(cue_id="E0", anchor="Y", entry="rising", peak="crest", exit="falling"),
                          dict(cue_id="E1", anchor="Y", entry="falling", peak="falling", exit="settled")])
        self.doc = dict(ids, total_frames=17, cuts=["0=0", "1=10"], tracks=[self.d, self.e])

    def run_check(self):
        self.record.write_text(json.dumps(self.doc), encoding="utf-8")
        with self.csv.open("w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=cc.check_cues.FIELDS)
            w.writeheader()
            w.writerows(self.rows)
        return cc.check(self.record, self.csv)

    def fail_with(self, reason):
        with self.assertRaisesRegex(ValueError, reason):
            self.run_check()

    def test_join(self):
        self.assertEqual(self.run_check(), (2, 4, "planned"))

    def test_flow(self):
        self.e["kind"] = "flow"
        for r in self.e["states"]:
            r.update(entry="flowing", peak="flowing", exit="flowing")
        self.assertEqual(self.run_check(), (2, 4, "planned"))

    def test_replay(self):
        self.e["states"][1]["entry"] = "rising"
        self.fail_with("falling to rising")

    def test_healing(self):
        self.d["states"][1]["peak"] = "yielding"
        self.fail_with("damage reverses")

    def test_changed_support(self):
        self.d["states"][1]["attachment"] = "free"
        self.fail_with("attachment free")

    def test_missing_proof(self):
        self.d["states"][0]["attachment"] = "unknown"
        self.fail_with("HOLD")

    def test_wrong_axis(self):
        self.d["states"][0]["fracture"] = "other"
        self.fail_with("fracture other")

    def test_slip(self):
        self.d["states"][1]["anchor"] = "Z"
        self.fail_with("anchor Z")

    def test_plant(self):
        self.d["states"][1]["plants"].append("b")
        self.fail_with("excluded support")

    def test_removed_block(self):
        self.d["states"][1]["blocked"] = []
        self.fail_with("blocked zones changed")

    def test_missing_link(self):
        self.rows[2]["carry_to"] = ""
        self.fail_with("carry_to")

    def test_missing_state(self):
        self.e["states"].pop()
        self.fail_with("unrecorded continuation")

    def test_missing_track(self):
        self.doc["tracks"].pop()
        self.fail_with("untracked physical cues")

    def test_wrong_picture(self):
        self.doc["picture_id"] = "stale"
        self.fail_with("differs")

    def test_early(self):
        self.e["cause_frame"] = 6
        self.fail_with("precedes its cause")

    def test_early_parent(self):
        self.e["cause_frame"] = 0
        self.fail_with("precedes proof")

    def test_unknown_parent(self):
        self.e["after"] = "self"
        self.fail_with("preceding track")

    def test_same_frame(self):
        self.rows[2]["peak"] = 4
        self.fail_with("two phases")

    def test_non_adjacent_return(self):
        self.rows[0].update(carry_to="", end=8)
        self.assertEqual(self.run_check(), (2, 4, "planned"))

    def test_typo(self):
        self.d["states"][0]["attachent"] = "x"
        self.fail_with("unexpected fields")

    def test_same_role_event(self):
        self.e["event_id"] = "d"
        self.fail_with("unique event")

    def test_unknown_phase(self):
        self.e["states"][0]["peak"] = "show"
        self.fail_with("invalid impulse phase")

    def test_out_of_bounds(self):
        self.doc["total_frames"] = 16
        self.fail_with("outside picture")

    def test_blank(self):
        self.doc = json.loads(Path(__file__).with_name("Continuity.json").read_text(encoding="utf8"))
        self.fail_with("missing or unverified")

    def test_duplicate_key(self):
        self.record.write_text('{"a":1,"a":1}', encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "duplicate JSON key"):
            cc.check(self.record, self.csv)


if __name__ == "__main__":
    unittest.main()
