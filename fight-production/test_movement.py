"""Synthetic cards reuse only the shared condition fixture."""
from copy import deepcopy
import unittest

import check_movement as m
import test_condition as fixture


def card(name, side):
    sequence = ["long", "short", "short"] if name == "a" else ["short"]
    opt = dict(id="home", moves=sequence, gaps=[[10, 12], [9, 9]] if name == "a" else [],
               retain="reset", action="lead", if_denied="leave", cost="space")
    return dict(fighter=name, finding=side, signature=sequence[0], fatigue_at=1,
                options=[opt], **{k: name+" "+k for k in m.TRAITS + m.REACTIONS})


def person(who, keys, t):
    pose = dict(lead="right", guard="low", phase="start")
    return dict(fighter=who, entry=pose, exit=dict(pose, phase="catch"),
                beats=[dict(option="home", decisions=keys, visible_frame=t, evidence="left heel",
                            interrupted="", injury="", fatigue=False, pressure="")])


class MovementTests(unittest.TestCase):
    def setUp(self):
        x = self.x = fixture.ConditionTests()
        x.setUp()
        base = {k: x.history[k] for k in m.tactics.IDENTITY}
        self.doc = dict(base, source_step="character-research", fps="24",
                        fighters=[card("a", "A"), card("b", "B")])
        self.brief = dict(base, source_step="character-research", format={"fps": 24},
                          subjects=["a", "b"])
        self.study = dict(findings=[dict(who=v, id=v, topic="movement") for v in "AB"],
                          abilities=[dict(who=v, id=k, state="conditional") for v, k in
                                     [("A", "long"), ("A", "short"), ("B", "short")]])
        self.opts = self.doc["fighters"][0]["options"]
        self.beats = {k: x.history[k] for k in m.physical.HEADER}
        self.a = person("a", ["one", "two", "four"], 12)
        self.b = person("b", ["three"], 28)
        self.seq = self.a["beats"][0]
        self.seq["pressure"] = "two"
        self.beats.update(fighters=[self.a, self.b])
        self.prior = None

    def check(self):
        cards = m.check_cards(self.doc, self.brief, self.study)
        x = self.x
        return m.replay(cards, self.beats, x.history, x.board, x.doc, x.acting, self.prior)

    def fails(self, msg):
        with self.assertRaisesRegex(ValueError, msg):
            self.check()

    def test_checked_spacing(self):
        out = self.check()
        self.assertEqual(out["trace"][0]["gaps"], [11, 9])
        self.assertEqual(out["trace"][0]["retained"], "a reset")
        self.assertEqual(out["warnings"] + out["unscored"], [])
        self.assertEqual(self.check(), out)

    def test_group(self):
        self.study = None
        self.brief.update(source_step="ensemble-research",
                          references=[dict(id=v, role="fighter-card") for v in "AB"])
        self.doc["source_step"] = "ensemble-research"
        self.check()
        self.doc["fighters"][1]["finding"] = "A"
        self.fails("card reference")

    def test_shared_school_warns(self):
        self.doc["fighters"][1]["rhythm"] = "A   RHYTHM"
        self.assertIn("share rhythm", self.check()["warnings"][0])

    def test_missing_style(self):
        self.doc["fighters"][0]["pressure"] = "TBD"
        self.fails("placeholder")

    def test_wrong_finding(self):
        self.study["findings"][0]["topic"] = "motive"
        self.fails("movement finding")

    def test_cast(self):
        self.doc["fighters"].reverse()
        self.fails("cast")

    def test_missing_actor(self):
        self.beats["fighters"].pop()
        self.fails("cover the cast")

    def test_mismatched_input(self):
        self.doc["revision"] = "v3"
        self.fails("match this research")

    def test_wrong_rate(self):
        self.doc["fps"] = "25"
        self.fails("timebase")

    def test_borrowed_move(self):
        self.opts[0]["moves"][1] = "rival"
        self.study["abilities"].append(dict(who="B", id="rival", state="available"))
        self.fails("unavailable")

    def test_excluded(self):
        self.study["abilities"][0]["state"] = "excluded"
        self.fails("unavailable")

    def test_signature_absent(self):
        self.doc["fighters"][0]["signature"] = "absent"
        self.fails("include the signature")

    def test_duplicate_option(self):
        self.opts.extend(deepcopy(self.opts))
        self.fails("duplicate option")

    def test_trait(self):
        self.opts[0]["retain"] = "coat"
        self.fails("surviving trait")

    def test_gaps(self):
        for gap in ([True, 12], [0, 4], [4, 3], [5], "later"):
            self.opts[0]["gaps"][0] = gap
            self.fails("ordered frame")

    def test_extra_gaps(self):
        self.opts[0]["gaps"].append([10, 15])
        self.fails("one gap")

    def test_early_or_late(self):
        for gap in ([12, 15], [1, 10]):
            self.opts[0]["gaps"][0] = gap
            self.fails("11 frames outside")

    def test_different_cut(self):
        self.beats["basis"] = "observed"
        self.fails("different cut")

    def test_rival_action(self):
        self.seq["decisions"][1] = "three"
        self.fails("wrong fighter")

    def test_reused_action(self):
        self.seq["decisions"][2] = "two"
        self.fails("reused decision")

    def test_skip(self):
        self.seq["decisions"].remove("two")
        self.fails("skipped action")

    def test_new_sequence(self):
        self.opts[0]["moves"][2] = "long"
        self.fails("different move")

    def test_abort(self):
        self.seq["decisions"].pop()
        self.fails("interruption")
        self.seq["interrupted"] = "line closed"
        self.assertEqual(self.check()["unscored"], ["four"])

    def test_fake_abort(self):
        self.seq["interrupted"] = "stopped"
        self.fails("complete sequence")

    def test_offscreen_gap(self):
        self.seq["visible_frame"] = 19
        self.fails("outside this decision")

    def test_prior_damage(self):
        self.seq["injury"] = "i1"
        self.fails("injury absent")

    def test_late_option(self):
        self.opts.append(dict(self.opts[0], id="late", moves=["short"], gaps=[]))
        self.seq.update(option="late", decisions=["four"], visible_frame=32,
                        injury="i1", fatigue=True, pressure="")
        self.assertTrue(self.check()["trace"][-1]["fatigue"])

    def test_fake_fatigue(self):
        self.seq["fatigue"] = True
        self.fails("entry reserve")

    def test_threshold(self):
        self.doc["fighters"][1]["fatigue_at"] = 3
        self.fails("below full")

    def test_unlinked_pressure(self):
        self.seq["pressure"] = "four"
        self.fails("acting turn")

    def test_condition_rechecked(self):
        self.x.second["move"] = "long"
        self.fails("lost to injury")

    def test_join(self):
        self.x.join()
        self.fails("previous condition")
        self.prior = dict(schema="movement-exit/v1", condition=self.x.previous,
                          poses={r["fighter"]: deepcopy(r["entry"]) for r in (self.a, self.b)})
        self.check()
        for k in m.POSE:
            with self.subTest(field=k):
                self.prior["poses"]["b"][k] = "changed"
                self.fails("phase reset")
                self.prior["poses"]["b"][k] = self.b["entry"][k]

    def test_join_cost(self):
        self.x.join()
        self.prior = dict(schema="movement-exit/v1", condition=self.x.previous,
                          poses={r["fighter"]: r["entry"] for r in (self.a, self.b)})
        self.x.previous["exit"]["a"]["condition"]["wait"] = 1
        self.fails("physical reset")
