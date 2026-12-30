"""Small synthetic world-space fixtures. No art, project files or external services."""
from copy import deepcopy
import math
from pathlib import Path
import unittest

import check_mechanics as m
import test_condition as fixture


def sample(frame, x):
    return dict(frame=frame, left=[0, 0, 0], right=[0, 0, .4], hip=[x*.15, 1, 0],
                pelvis_deg=170+frame, chest_deg=3*frame, root=[x-.6, 1, 0],
                joint=[x-.3, 1, 0], tip=[x, 1, 0], target=[1, 1, 0], guard=None)


def stroke():
    limits = dict(links=[.3, .3], link_error=.001, pin_error=.002, tip_radius=.08,
                  target_radius=.12, guard_radius=None, contact_error=.001, compression=.01)
    pts = [sample(i, x) for i, x in enumerate([.26, .3, .4, .8, .805, .45, .32], 11)]
    return dict(id="snap", actor="a", receiver="@prop", decision="", outcome="hit",
                load=11, commit=12, encounter=14, follow=15, ready=17, response=14,
                receiver_ready=None, impact=14, measurements=limits, samples=pts,
                pins=[dict(point="left", first=11, last=17)], **{k:"fixture "+k for k in m.NOTES})


class MechanicsTests(unittest.TestCase):
    def setUp(self):
        self.s = stroke()
        self.p = self.s["samples"]
        self.lim = self.s["measurements"]
        key = dict(project_id="test", unit_id="unit", revision="r1", source_step="layout")
        self.doc = dict(key, picture_id="take", basis="planned", fps="24", total_frames=24,
                        design_ref="", strikes=[self.s])
        self.board = dict(key, schema="studio-input/v1", scope=["motion-study"],
                          subjects=["a"], format=dict(fps=24, target_frames=24))
        self.extra = []

    def evaluate(self):
        return m.check(self.doc, self.board, *self.extra)

    def rejects(self, why):
        with self.assertRaisesRegex(ValueError, why):
            self.evaluate()

    def fight(self):
        x = self.fx = fixture.ConditionTests()
        x.setUp()
        self.board = x.board
        self.doc.update({k: x.history[k] for k in m.HEADER})
        self.extra = [x.doc, x.history, x.acting]
        self.s.update(decision="one", receiver="b", receiver_ready=19)

    def miss(self):
        self.s.update(outcome="miss", impact=None, response=None)
        for p in self.p:
            p["target"][0] = 1.2
        self.s["encounter"] = 15
        self.s["follow"] = 16

    def test_kinematics(self):
        r = self.evaluate()["strikes"][0]
        self.assertEqual(r["first_contact"], {"target":14})
        self.assertEqual(r["tip_speed_m_s"], [2.4, 9.6])
        self.assertEqual(r["tip_speed_change_m_s2"], [172.8])
        self.assertEqual(r["peak_intervals_ending"]["tip"], 14)
        self.assertEqual(r["minimum_gap_m"]["target"], -.005)

    def test_template(self):
        t = m.timing.read(Path(m.__file__).with_name("Mechanics.json"))
        for a, b in [(t, self.doc), (t["strikes"][0], self.s),
                     (t["strikes"][0]["samples"][0], self.p[0]),
                     (t["strikes"][0]["measurements"], self.lim)]:
            self.assertEqual(set(a), set(b))

    def test_block(self):
        self.s.update(outcome="block", response=15, impact=None)
        self.lim.update(guard_radius=.12)
        for p in self.p:
            p["guard"], p["target"] = p["target"], [1.4,1,0]
        self.assertEqual(self.evaluate()["strikes"][0]["first_contact"], {"guard":14})
        self.s["outcome"] = "hit"
        self.rejects("surface")

    def test_first_surface(self):
        self.lim.update(guard_radius=.12)
        for p in self.p:
            p["guard"] = p["target"].copy()
        self.rejects("multiple contacts")

    def test_unlisted_guard(self):
        self.p[1]["guard"] = [1,1,0]
        self.rejects("undeclared guard")

    def test_miss(self):
        self.miss()
        self.assertEqual(self.evaluate()["strikes"][0]["first_contact"], {})

    def test_false_miss(self):
        self.s.update(outcome="miss", response=None, impact=None)
        self.rejects("intersects")

    def test_nearest(self):
        self.miss()
        self.s["encounter"] = 14
        self.rejects("nearest miss")

    def test_ghost_hit(self):
        self.miss()
        for k in ("response", "impact", "receiver_ready"):
            self.s[k] = 15
            self.rejects("miss cannot")
            self.s[k] = None

    def test_between_frames(self):
        self.miss()
        for p in self.p:
            p["target"] = [p["tip"][0], 1.195, -.3 if p["frame"] < 14 else .3]
        self.rejects("intersects")

    def test_through_surface(self):
        self.p[3]["target"] = [.8,1,0]
        self.rejects("penetration")

    def test_second_touch(self):
        self.p[5]["target"] = [.85,1,0]
        self.p[6]["target"] = [.52,1,0]
        self.rejects("separate contacts")

    def test_no_drift(self):
        self.p[-1]["left"][0] = .003
        self.rejects("support slides")

    def test_pin_segment_only(self):
        self.s["pins"][0]["last"] = 16
        self.p[-1]["left"][0] = .12
        self.evaluate()

    def test_bad_pin(self):
        self.s["pins"][0]["first"] = 9
        self.rejects("interval")

    def test_stretch(self):
        self.p[1]["joint"][2] += .12
        self.rejects("length drift")

    def test_weightless_response(self):
        self.s["response"] = 13
        self.rejects("response before")

    def test_detached_sound(self):
        self.s["impact"] = 13
        self.rejects("accent")

    def test_jump(self):
        self.p.pop(3)
        self.rejects("repeated frame")

    def test_nonfinite(self):
        self.p[2]["root"][0] = math.nan
        self.rejects("finite")

    def test_yaw_wrap(self):
        self.p[2]["pelvis_deg"] -= 360
        self.evaluate()
        self.p[2]["pelvis_deg"] += 180
        self.p[1]["pelvis_deg"] += 1
        self.rejects("half turn")

    def test_broken_link(self):
        self.lim["links"][0] = False
        self.rejects("finite")

    def test_short_record(self):
        self.p.pop()
        self.s["pins"] = []
        self.rejects("sample to readiness")

    def test_order(self):
        self.s.update(follow=13)
        self.rejects("phase order")

    def test_foreign(self):
        self.doc["project_id"] = "wrong"
        self.rejects("identity")

    def test_rate(self):
        self.doc["fps"] = "24000/1001"
        self.rejects("clock")

    def test_paperwork(self):
        self.doc["strikes"].append(deepcopy(self.s))
        self.rejects("duplicate strike")

    def test_not_solo(self):
        self.board["scope"] = ["fight"]
        self.rejects("single performer")

    def test_fight(self):
        self.fight()
        out = self.evaluate()
        self.assertEqual(out["strikes"][0]["earliest_next_effort"], 17)
        self.assertEqual(out["unmeasured"], ["four", "three", "two"])

    def test_mismatched_cut(self):
        self.fight()
        self.doc["picture_id"] = "other"
        self.rejects("different cut")

    def test_missing_tactics(self):
        self.fight()
        self.extra = []
        self.rejects("condition and tactics")

    def test_wrong_actor(self):
        self.fight()
        self.s["decision"] = "three"
        self.rejects("wrong actor")

    def test_result_too_early(self):
        self.fight()
        self.s.update(encounter=16, follow=17, response=16, impact=16)
        self.rejects("precedes encounter")

    def test_rival_wait(self):
        self.fight()
        self.s["receiver_ready"] = 29
        self.rejects("b commits")

    def test_actor_wait(self):
        self.fight()
        self.s["ready"] = 24
        self.rejects("a commits")

    def test_receiver_exits_early(self):
        self.fight()
        self.s["receiver_ready"] = 13
        self.rejects("before absorption")

    def test_new_cut_is_not_an_extra_reset(self):
        self.fight()
        self.fx.history["total_frames"] = self.fx.doc["total_frames"] = 36
        self.doc["total_frames"] = self.fx.acting["total_frames"] = 36
        self.s.update(actor="a", receiver="@prop", decision="four", load=31, commit=32,
                      encounter=34, follow=35, ready=38, receiver_ready=None, response=35, impact=34)
        self.s["samples"] = self.p[:5]
        self.s["pins"] = []
        for v in self.s["samples"]:
            v["frame"] += 20
        self.rejects("loses recovery")
        self.fx.a["rules"]["moves"]["short"]["reset"] = 4
        self.fx.a["exit"]["wait"] = 2
        self.evaluate()

    def test_recovery_and_rest(self):
        self.fight()
        self.fx.add_rest()
        self.s.update(actor="b", receiver="@prop", decision="three", load=27, commit=28,
                      encounter=30, follow=31, ready=38, receiver_ready=None, response=31, impact=30)
        self.rejects("rest overlaps")

    def test_rotation_is_measured_not_prescribed(self):
        for i, p in enumerate(self.p):
            p["pelvis_deg"] = 5 if i < 3 else 39
            p["chest_deg"] = 2 if i < 2 else 23
        peaks = self.evaluate()["strikes"][0]["peak_intervals_ending"]
        self.assertLess(peaks["chest"], peaks["pelvis"])
