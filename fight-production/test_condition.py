"""Offline physical continuity regressions using the shared tactical fixture."""
from copy import deepcopy
import unittest

import check_condition as m
import test_psychology as fixtures


def action(frame, decision, move="short", power=1):
    return dict(frame=frame, kind="act", decision=decision, move=move, output=power,
                adjustment="replant", evidence="stance", breath="out", support="left")


def side(who, events, reserve):
    rules = dict(power=[0, 1, 2, 3], frames_per_point=2,
                 moves={"long": dict(cost=1, minimum=2, reset=4),
                        "short": dict(cost=1, minimum=1, reset=2)})
    return dict(fighter=who, rules=rules, events=events,
                entry=dict(reserve=3, breath="in", support="both", wait=0, injuries={}),
                exit=dict(reserve=reserve, breath="out", support="left", wait=0, injuries={}))


class ConditionTests(unittest.TestCase):
    def setUp(self):
        x = fixtures.PerformanceTests()
        x.setUp()
        self.history, self.board, self.acting = x.history, x.board, x.record
        self.long = action(12, "one", "long", 3)
        self.second = action(23, "two")
        self.third = action(32, "four")
        self.limit = dict(site="right wrist", sign="low grip", blocks=["long"], cap=1, delay=2)
        self.hit = dict(kind="injury", frame=15, id="i1", clue="3", limit=self.limit,
                        breath="caught", support="left", evidence="contact")
        self.a = side("a", [self.long, self.hit, self.second, self.third], 0)
        self.a["exit"]["injuries"]["i1"] = deepcopy(self.limit)
        self.b = side("b", [action(28, "three")], 2)
        self.doc = {k: self.history[k] for k in m.HEADER}
        self.doc.update(fighters=[self.a, self.b])
        self.previous = None

    def result(self):
        return m.check(self.doc, self.history, self.board, self.acting, self.previous)

    def rejects(self, reason):
        with self.assertRaisesRegex(ValueError, reason):
            self.result()

    def test_chain(self):
        z = self.result()
        self.assertEqual([r["frame"] for r in z["trace"]], [12, 15, 23, 28, 32])
        self.assertEqual(z["exit"]["a"]["ceiling"], 0)
        self.assertEqual(z["trace"][2]["feeling"], self.acting["performances"][0]["exit"]["feeling"])
        self.assertEqual(z["exit"]["b"]["ceiling"], 2)
        self.assertEqual(z, self.result())

    def test_tactics_only(self):
        self.acting = None
        self.assertNotIn("performance", self.result()["exit"]["a"])

    def test_injury_on_commit(self):
        self.hit["frame"] = self.history["clues"][3]["frame"] = 12
        self.result()

    def test_reset(self):
        self.a["exit"]["injuries"].clear()
        self.rejects("consequence")

    def test_wrong_side(self):
        self.a["exit"]["injuries"]["i1"]["site"] = "left wrist"
        self.rejects("consequence")

    def test_lost_breath(self):
        self.a["exit"]["breath"] = "even"
        self.rejects("consequence")

    def test_relabelled_rival(self):
        self.second["decision"] = "three"
        self.rejects("wrong decision")

    def test_missing_decision(self):
        self.second["decision"] = ""
        self.rejects("every fighter and decision")

    def test_block(self):
        self.second["move"] = "long"
        self.rejects("lost to injury")

    def test_mistyped_restriction(self):
        self.limit["blocks"] = ["typo"]
        self.rejects("blocked move")

    def test_cap(self):
        self.second["output"] = 2
        self.rejects("outside available")

    def test_floor(self):
        self.long["output"] = 1
        self.rejects("outside available")

    def test_exhaustion(self):
        self.a["events"].append(action(37, ""))
        self.rejects("insufficient")

    def test_fatigue_alone(self):
        self.a["events"].pop(1)
        self.third["output"] = 2
        self.rejects("outside available")

    def test_unearned_action(self):
        self.a["rules"]["moves"]["short"]["reset"] = 8
        self.rejects("still recovering")

    def test_unknown_cause(self):
        self.hit["clue"] = "5"
        self.rejects("physical cause")

    def test_injury_reused(self):
        self.a["events"].insert(2, deepcopy(self.hit))
        self.rejects("already used")

    def add_rest(self, start=36):
        self.b["events"].append(dict(kind="rest", start=start, frame=39, gain=1, price="lost space",
                                      evidence="gap", breath="out", support="left"))
        self.b["exit"]["reserve"] = 3

    def test_recovery(self):
        self.add_rest()
        self.result()

    def test_short_rest(self):
        self.add_rest(39)
        self.rejects("unearned")

    def test_overlapping_rest(self):
        self.add_rest(30)
        self.rejects("overlaps")

    def test_overflow(self):
        self.add_rest()
        self.b["events"][-1]["gain"] = 2
        self.rejects("beyond capacity")

    def test_boolean(self):
        self.a["entry"]["reserve"] = True
        self.rejects("integer")

    def test_bad_curve(self):
        self.a["rules"]["power"] = [0, 3, 2]
        self.rejects("curve")

    def test_stale_acting(self):
        self.acting["picture_id"] = "other"
        self.rejects("different cut")

    def test_planned_observed(self):
        self.doc["basis"] = "observed"
        self.rejects("different cut")

    def test_off_board(self):
        self.board["format"] = dict(fps=30)
        self.rejects("rate")

    def test_wait_at_end(self):
        self.b["rules"]["moves"]["short"]["reset"] = 15
        self.rejects("consequence")
        self.b["exit"]["wait"] = 3
        self.result()

    def test_relief(self):
        self.a["events"].append(dict(kind="relief", frame=35, clue="7", id="i1",
                                     evidence="seal", rule="seal releases the grip",
                                     breath="out", support="left"))
        self.a["exit"]["injuries"].clear()
        self.board["rules"] = ["seal releases the grip"]
        self.rejects("restoration")
        self.board["references"].append(dict(role="condition-relief", id="relief/a/i1",
                                             project_id="fixture", revision="r1"))
        self.result()

    def join(self):
        self.board["continuity"] = dict(mode="continuation", source_id="intro")
        self.board["references"].append(dict(role="endpoint", id="intro",
                                             project_id="fixture", revision="r0"))
        self.previous = dict(schema="condition-exit/v1", picture_id="intro", project_id="fixture",
                             revision="r0", basis="observed", fps="24",
                             exit={s["fighter"]: dict(condition=deepcopy(s["entry"]), rules=deepcopy(s["rules"]))
                                   for s in (self.a, self.b)})

    def test_join(self):
        self.join()
        self.result()
        self.previous["exit"]["b"]["condition"]["reserve"] -= 1
        self.rejects("reset")

    def test_wrong_project(self):
        self.join()
        self.previous["project_id"] = "other"
        self.rejects("wrong source")

    def test_rate_change(self):
        self.join()
        self.previous["fps"] = "30"
        self.rejects("wrong source")

    def test_missing_previous(self):
        self.join()
        self.previous = None
        self.rejects("previous")

    def test_rule_drift(self):
        self.join()
        self.b["rules"]["frames_per_point"] += 1
        self.rejects("changed rules")


if __name__ == "__main__":
    unittest.main()
