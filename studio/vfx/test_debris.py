"""Synthetic fixtures for the optional debris check. No production records."""
import copy
import csv
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

if __package__:
    from . import check_debris as db
else:
    import check_debris as db


class DebrisTest(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.paths = [self.root / f for f in ("d.json", "c.json", "cues.csv")]
        identity = dict(zip(db.continuity.IDENTITY, ("test", "unit", "1", "edit", "A",
                                                      "observed", "24")))
        fixed = dict(anchor="datum", fracture="axis", attachment="edge", blocked=["source"])
        states = [dict(fixed, cue_id="q1", entry="failed", peak="settling", exit="settled",
                       plants=[]),
                  dict(fixed, cue_id="q2", entry="settled", peak="settled", exit="settled",
                       plants=["free"])]
        self.track = dict(fixed, event_id="e", kind="damage", cause="pulse",
                          cause_frame=1, after="", states=states)
        self.plan = dict(identity, total_frames=24, cuts=["a=0", "b=12"], tracks=[self.track])
        self.guard = dict(frame=5, kind="guard", target="rim", outcome="deflect",
                          evidence="a5", read_frame=1, response_frame=6,
                          actor="actor", response="recoil")
        self.ground = dict(frame=8, kind="ground", target="floor", outcome="bounce",
                           evidence="a8")
        self.piece = dict(piece_id="p", event_id="e", material="metal",
                          construction="bracket", release=3, drive="down",
                          encounters=[self.guard, self.ground], rest=10, zone="pit",
                          excludes=["pit"], next_move="pass outside",
                          returns=[dict(cue_id=q, zone="pit", excludes=["pit"], evidence=q)
                                   for q in ("q1", "q2")])
        self.data = dict(identity, pieces=[self.piece])
        self.rows = []
        for start, peak, end, shot, cue, link in ((2, 6, 11, "a", "q1", "q2"),
                                                  (12, 14, 23, "b", "q2", "")):
            self.rows.append(dict(identity, event_id="e", cue_id=cue, shot_id=shot,
                                  role="destruction", method="base", start=start, peak=peak,
                                  end=end, source="x", action="x", protect="x", exit_state="x",
                                  carry_to=link, evidence=cue))

    def run_check(self):
        a, b, c = self.paths
        a.write_text(json.dumps(self.data), encoding="utf-8")
        b.write_text(json.dumps(self.plan), encoding="utf-8")
        with c.open("w", encoding="utf-8", newline="") as out:
            writer = csv.DictWriter(out, fieldnames=db.continuity.check_cues.FIELDS)
            writer.writeheader()
            writer.writerows(self.rows)
        return db.check(*self.paths)

    def reject(self, pattern):
        with self.assertRaisesRegex(ValueError, pattern):
            self.run_check()

    def test_valid_exit(self):
        result = self.run_check()["pieces"][0]
        self.assertEqual((result["last_cue"], result["anchor"], result["zone"]),
                         ("q2", "datum", "pit"))

    def test_clearance(self):
        self.guard.update(kind="miss", outcome="clear", response_frame=2)
        self.run_check()

    def test_screen(self):
        self.guard.update(kind="screen", outcome="obscure")
        self.run_check()

    def test_catch(self):
        self.guard["outcome"] = "catch"
        self.piece.update(encounters=[self.guard], rest=5)
        self.run_check()

    def test_only_floor(self):
        self.piece["encounters"] = [self.ground]
        self.run_check()

    def test_in_flight_at_cut(self):
        self.ground["frame"] = 15
        self.piece["rest"] = 18
        self.piece["returns"].pop(0)
        self.run_check()

    def test_blank(self):
        self.data = json.loads(Path(__file__).with_name("Debris.json").read_text())
        self.reject("different identity")

    def test_mixed_basis(self):
        self.data["basis"] = "planned"
        self.reject("different identity")

    def test_missing_damage(self):
        self.piece["event_id"] = "foreign"
        self.reject("no matching destruction")

    def test_duplicate_piece(self):
        self.data["pieces"].append(copy.deepcopy(self.piece))
        self.reject("duplicate piece")

    def test_unknown_material(self):
        self.piece["material"] = "glsas"
        self.reject("unknown material")

    def test_early_release(self):
        self.piece["release"] = 1
        self.reject("outside recorded")

    def test_too_late(self):
        self.ground["frame"] = 11
        self.reject("out of order")

    def test_reverse(self):
        self.piece["encounters"].reverse()
        self.reject("out of order")

    def test_phantom_hit(self):
        self.guard["kind"] = "miss"
        self.reject("contradicts")

    def test_ungrounded(self):
        self.piece["encounters"].pop()
        self.reject("no landing")

    def test_early_response(self):
        self.guard["response_frame"] = 4
        self.reject("precedes contact")

    def test_knowledge(self):
        self.guard.update(kind="miss", outcome="clear", read_frame=4, response_frame=3)
        self.reject("prior cue")

    def test_caught_and_bounces(self):
        self.guard["outcome"] = "catch"
        self.reject("after terminal")

    def test_missing_view(self):
        self.piece["returns"].pop()
        self.reject("missing or extra")

    def test_reordered(self):
        self.piece["returns"].reverse()
        self.reject("return cue")

    def test_migration(self):
        self.piece["returns"][1]["zone"] = "away"
        self.reject("resting place")

    def test_healed(self):
        self.piece["returns"][1]["excludes"] = []
        self.reject("excluded route")

    def test_blocked_step(self):
        self.track["states"][1]["plants"].append("pit")
        self.reject("plant on debris")

    def test_unknown(self):
        self.guard["evidence"] = "unknown"
        self.reject("unverified")

    def test_cut_check_still_runs(self):
        self.rows[0]["carry_to"] = ""
        self.reject("carry_to")

    def test_field_typo(self):
        self.piece["place"] = "wrong"
        self.reject("unexpected fields")


if __name__ == "__main__":
    unittest.main()
