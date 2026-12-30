"""Invented timing data for the contact replay. Never a research pass or a production handoff."""
from copy import deepcopy
from pathlib import Path
import unittest

import check_contact as m
import test_adaptation as tactics
import test_condition as body
import test_mechanics as mech


def fixture(saved=False):
    head = dict(project_id="contact-fixture", unit_id="pair", revision="r1")
    board = dict(head, schema="studio-input/v1", subjects=["a", "b"], source_step="combat-design-review",
                 references=[dict(project_id=head["project_id"], revision="r1",
                                  id="test-only", role="combat-design-pass")])
    key = dict(head, picture_id="save" if saved else "fall", basis="planned", source_step="layout",
               fps="24", total_frames=96, design_ref="test-only")
    clues = [dict(id=k, exchange="chain", source=n, signal=k, frame=f, seen_by={"a":f, "b":f},
                  viewer_frame=f, evidence="timing fixture") for k, n, f in [
        ("gap", "@world", 0), ("line", "a", 8), ("deflected", "b", 12),
        ("stop", "b", 15), ("close", "a", 22),
        ("draw", "b", 30), ("tilt", "a", 48), ("step", "b", 54)]]
    fighters = [dict(name=n, signature=n, limit="test", entry=tactics.state(0), exit=tactics.state(3))
                for n in board["subjects"]]
    choices, effort = [], {"a":[], "b":[]}
    for k, n, frame, cue, result in [
            ("enter", "a", 4, "gap", "deflected"), ("redirect", "b", 10, "line", "stop"),
            ("close-in", "a", 18, "stop", "close"), ("guide", "b", 26, "close", "draw"),
            ("reverse", "a", 35, "draw", "tilt"), ("catch", "b", 50, "tilt", "step")]:
        i = len(effort[n])
        choices.append(dict(id=k, fighter=n, kind="counter" if choices else "probe", prior=[],
                            trigger=cue, prediction="fixture", commit=frame, axis="guard",
                            before=tactics.state(i), action=k, result=result, cost="effort",
                            alternative="leave", after=tactics.state(i+1)))
        effort[n].append(body.action(frame, k))
    history = dict(key, fighters=fighters, clues=clues, decisions=choices, traps=[])
    condition = dict(key, fighters=[body.side(n, e, 0) for n,e in effort.items()])
    ab = {"a":dict(base="both", balance="set", mark="inner line"),
          "b":dict(base="both", balance="set", mark="outer line")}
    start = dict(poses=deepcopy(ab), holds=[], wait={"a":0,"b":0})
    seq = []

    def add(f, actor, phase, action, reply, decision="", answers="", use="", via=(), release=(),
            take=(), change=None, wait=None):
        seq.append(dict(frame=f, actor=actor, phase=phase, decision=decision, answers=answers,
                        use=list(use), via=list(via), release=list(release), convert=change or {},
                        take=[dict(id=i, owner=actor, hand=arm, site=site, kind=mode)
                              for i, arm, site, mode in take], poses=deepcopy(ab), recovery=wait or {},
                        action=action, reaction=reply, evidence=f"synthetic key {f}"))

    add(4,"a","entry","Right hand reaches across the gap.","The near guard starts to move.","enter",use="R")
    add(10,"b","counter","Left hand meets the line.","The reach continues into the check.","redirect","enter","L")
    add(12,"b","parry","Left palm redirects the right forearm.","The glove clears its original line.",
        use="L",take=[("p","L","R.forearm","parry")])
    ab["a"].update(balance="pressed",base="L")
    add(15,"b","trap","The palm stays against the forearm.","The right glove cannot return freely.",
        via=["p"],change={"p":"trap"})
    add(18,"a","counter","The free left reaches for cloth.","The gap closes at the shoulder.",
        "close-in","redirect","L")
    add(22,"a","clinch","Left hand gathers the right lapel.","The fabric pulls across the chest.",
        use="L",take=[("cloth","L","R.lapel","grip")])
    add(26,"b","counter","The spare hand joins the exchange.","The far shoulder starts to turn.",
        "guide","close-in","R",via=["p"])
    add(30,"b","joint","Both contacts travel with the bent arm.","The shoulder follows the elbow.",
        use="R",via=["p"],take=[("upper","R","R.upper","grip")],change={"p":"joint"})
    add(35,"a","counter","The lapel stays gathered through a pivot.","The other stance narrows.",
        "reverse","guide",via=["cloth"])
    ab["a"].update(balance="set",base="both",mark="inside arc")
    ab["b"].update(balance="pressed",base="R")
    add(38,"a","grapple","Both torsos turn around the cloth.","The near heel lifts.",via=["cloth"])
    add(41,"b","release","Both hands open to catch balance.","The lapel connection survives.",
        release=["p","upper"])
    add(44,"a","grip","The freed right hand catches a sleeve.","The sleeve goes taut.",
        use="R",via=["cloth"],take=[("cuff","R","L.sleeve","grip")])
    ab["b"].update(balance="broken",mark="edge of line")
    add(48,"a","turn","The cloth and sleeve describe one arc.","The far foot searches for support.",
        via=["cloth","cuff"])
    add(50,"b","counter","The free arm spreads as a step begins.","The turn meets resistance.",
        "catch","reverse","R")
    if saved:
        ab["b"].update(balance="set",base="both",mark="outside arc")
        add(54,"b","save","The searching foot arrives in time.","The rotation stops with both grips visible.")
        add(60,"a","release","The sleeve slackens.","The lapel still connects the pair.",release=["cuff"])
        add(65,"a","release","The cloth drops back.","Both stay on the new side of the line.",release=["cloth"])
    else:
        ab["b"].update(balance="air",base="air",mark="over arc")
        add(56,"a","launch","The lapel opens as both shoes clear.","The sleeve follows the turn.",
            via=["cuff","cloth"],release=["cloth"])
        ab["b"]["mark"]="past line"
        add(61,"b","flight","The silhouette continues across the arc.","The remaining sleeve stays taut.")
        add(63,"a","release","The last sleeve slips free.","The airborne figure keeps travelling.",release=["cuff"])
        ab["b"].update(balance="down",base="ground",mark="outside arc")
        add(68,"b","land","The floor takes the weight.","The standing figure checks its own movement.",
            wait={"b":12})
        ab["b"].update(balance="gathering",base="knee")
        add(76,"b","recover","A knee collects under the body.","The standing figure keeps the gap.")
        ab["b"].update(balance="set",base="both")
        add(80,"b","recover","Both feet are under the guard.","The gap remains wider than at entry.")
    doc = dict(key, entry=start, events=seq, exit=dict(poses=deepcopy(ab), holds=[], wait={"a":0,"b":0}),
               strike_hands={})
    return doc, board, condition, history


class ContactTests(unittest.TestCase):
    def setUp(self):
        self.doc, self.board, self.body, self.history = fixture()
        self.events = self.doc["events"]
        self.prior = self.stroke = None

    def row(self, f):
        return next(r for r in self.events if r["frame"] == f)

    def run_check(self):
        return m.check(self.doc, self.board, self.body, self.history, previous=self.prior, strikes=self.stroke)

    def rejects(self, why):
        with self.assertRaisesRegex(ValueError, why):
            self.run_check()

    def freeze(self, f):
        self.events[:] = [r for r in self.events if r["frame"] <= f]
        self.doc["exit"] = dict(holds=[], poses=deepcopy(self.events[-1]["poses"]), wait={"a":0,"b":0})

    def test_complete(self):
        doc = deepcopy(self.doc)
        report = self.run_check()
        self.assertEqual([], report["unlinked"])
        self.assertEqual(self.doc, doc)
        self.assertEqual(sum(bool(e["answers"]) for e in report["trace"]), 5)
        self.assertEqual(next(e for e in report["trace"] if e["frame"]==30)["free"], {"a":[], "b":[]})
        self.assertEqual(next(e for e in report["trace"] if e["frame"]==41)["free"], {"a":["R"],"b":["L","R"]})
        self.assertEqual(report["trace"][-1]["ready"]["b"], 80)
        self.assertEqual(report["trace"][-1]["holds"], [])

    def test_catch(self):
        saved = m.check(*fixture(True))
        self.assertEqual(saved["trace"][-3]["phase"], "save")
        self.assertNotIn("land", [e["phase"] for e in saved["trace"]])

    def test_template(self):
        t = m.timing.read(Path(m.__file__).with_name("Contact.json"))
        e, p = self.row(12), t["events"][0]
        for a, b in [(t,self.doc), (t["entry"],self.doc["entry"]), (e,p),
                     (e["take"][0],p["take"][0]), (e["poses"]["a"],p["poses"]["A"])]:
            self.assertEqual(set(a), set(b))

    def test_occupied_target(self):
        self.row(18)["use"] = ["R"]
        self.rejects("occupied")

    def test_double_duty(self):
        self.row(35)["use"] = ["L"]
        self.rejects("occupied")

    def test_phantom_post(self):
        self.row(30)["poses"]["a"]["base"] = "postR"
        self.rejects("cannot post")

    def test_wrong_owner(self):
        self.row(35)["via"] = ["p"]
        self.rejects("rival hold")

    def test_stale_anchor(self):
        self.row(44)["via"] = ["upper"]
        self.rejects("expired")

    def test_reused_identity(self):
        self.row(44)["take"][0]["id"] = "p"
        self.rejects("fresh ID")

    def test_nonexistent_release(self):
        self.row(41)["release"].append("ghost")
        self.rejects("expired")

    def test_no_release(self):
        self.row(41)["release"].clear()
        self.rejects("empty release")

    def test_teleport(self):
        self.row(15)["take"] = [self.row(12)["take"][0]]
        self.rejects("fresh ID")

    def test_wrong_side(self):
        self.row(15)["convert"]["p"] = "grip"
        self.rejects("named contact")

    def test_phantom_joint(self):
        self.row(12)["take"][0]["site"] = "back"
        self.rejects("arm site")

    def test_duplicate_patch(self):
        self.row(30)["take"][0]["site"] = "R.forearm"
        self.rejects("used twice")

    def test_same_hand_twice(self):
        self.row(12)["take"].append(dict(id="q",owner="b",hand="L",site="R.upper",kind="grip"))
        self.rejects("used twice")

    def test_rename_forearm(self):
        self.row(30)["take"][0]["site"] = "screen-left"
        self.rejects("endpoint")

    def test_no_decision(self):
        self.row(26)["decision"] = ""
        self.rejects("commitment")

    def test_skipped_effort(self):
        self.events.remove(self.row(18))
        self.rejects("missing effort")

    def test_future_answer(self):
        self.row(10)["answers"] = "reverse"
        self.rejects("earlier rival")

    def test_wrong_trigger(self):
        self.row(50)["answers"] = "enter"
        self.rejects("trigger outside")

    def test_self_counter(self):
        self.row(35)["answers"] = "close-in"
        self.rejects("earlier rival")

    def test_knowledge(self):
        self.history["clues"][1]["seen_by"]["b"] = 11
        self.rejects("lacks")

    def test_overcommit(self):
        self.row(15)["recovery"] = {"a":4}
        self.rejects("physical return")

    def test_no_balance_break(self):
        self.row(50)["poses"]["b"]["balance"] = "pressed"
        self.rejects("lost balance")

    def test_no_turn_source(self):
        self.row(48)["via"] = []
        self.rejects("established hold")

    def test_floating_throw(self):
        self.row(56)["poses"]["a"].update(balance="broken")
        self.rejects("established hold")

    def test_fake_fall(self):
        self.events.remove(self.row(56))
        self.rejects("without launch")

    def test_no_floor(self):
        self.events.remove(self.row(68))
        self.rejects("landing")

    def test_ground_impact(self):
        self.row(68)["recovery"].clear()
        self.rejects("landing")

    def test_reset(self):
        self.events.remove(self.row(76))
        self.rejects("through recovery")

    def test_too_early(self):
        self.row(80)["frame"] = 79
        self.rejects("before recovery")

    def test_same_frame(self):
        self.row(63)["frame"] = 56
        self.rejects("order")

    def test_bad_clock(self):
        self.doc["fps"] = "60"
        self.rejects("cut or basis")

    def test_mixed_basis(self):
        self.doc["basis"] = "observed"
        self.rejects("cut or basis")

    def test_wrong_board(self):
        self.board["references"][0]["id"] = "different"
        self.rejects("design reference")

    def test_hold_over_cut(self):
        self.freeze(61)
        hold = self.row(44)["take"][0]
        self.rejects("lost contact")
        self.doc["exit"]["holds"] = [hold]
        self.run_check()

    def test_land_over_cut(self):
        self.freeze(68)
        self.row(68)["recovery"] = {"b":33}
        self.rejects("lost contact")
        self.doc["exit"]["wait"]["b"] = 5
        self.run_check()

    def previous(self):
        self.prior = self.run_check()
        self.board["continuity"] = dict(mode="continuation", source_id="first")
        self.board["references"].append(dict(role="endpoint", id="first",
            project_id=self.board["project_id"], revision="r1"))
        for n in self.body["fighters"]:
            self.prior["condition"]["exit"][n["fighter"]]["condition"] = deepcopy(n["entry"])
        self.prior["picture_id"] = self.prior["condition"]["picture_id"] = "first"
        self.prior["exit"] = deepcopy(self.doc["entry"])

    def test_accepted_join(self):
        self.previous()
        self.run_check()

    def test_lost_grip_at_join(self):
        self.previous()
        self.prior["exit"]["holds"] = [deepcopy(self.row(12)["take"][0])]
        self.rejects("changed at cut")

    def test_lost_post_at_join(self):
        self.previous()
        self.prior["exit"]["poses"]["a"]["base"] = "R"
        self.rejects("changed at cut")

    def test_prior_wrong_identity(self):
        self.previous()
        self.prior["unit_id"] = "foreign"
        self.rejects("identity")

    def test_previous_missing(self):
        self.board["continuity"] = dict(mode="continuation")
        self.rejects("previous condition")

    def measure(self):
        hit = mech.stroke()
        hit.update(load=3, commit=4, encounter=12, follow=13, ready=15, actor="a", receiver="b",
                   outcome="block", decision="enter", response=13, receiver_ready=16, impact=None)
        hit["samples"] = [mech.sample(i, x) for i,x in enumerate(
            [.26,.3,.31,.32,.35,.38,.42,.49,.6,.8,.805,.62,.38], 3)]
        hit["pins"][0].update(first=3,last=15)
        hit["measurements"]["guard_radius"] = .12
        for p in hit["samples"]:
            p["target"], p["guard"] = [1.42,1,0], p["target"]
        self.stroke = {k:self.doc[k] for k in m.HEADER} | dict(strikes=[hit])
        self.doc["strike_hands"] = {"snap":"R"}

    def test_measured_parry(self):
        self.measure()
        self.run_check()

    def test_wrong_striking_hand(self):
        self.measure()
        self.doc["strike_hands"]["snap"] = "L"
        self.rejects("different striking")

    def test_unseen_intercept(self):
        self.measure()
        self.row(12)["frame"] = 11
        self.rejects("interception")

    def test_fake_hit(self):
        self.measure()
        h = self.stroke["strikes"][0]
        for p in h["samples"]:
            p["target"],p["guard"] = p["guard"],None
        h["measurements"]["guard_radius"] = None
        h["outcome"] = "hit"
        self.rejects("interception")

    def test_wrong_measurement(self):
        self.doc["strike_hands"] = {"unverified":"R"}
        self.rejects("supply the mechanics")

    def test_parry_on_wrong_arm(self):
        self.measure()
        self.row(12)["take"][0]["site"] = "L.wrist"
        self.row(15)["release"] = []
        self.row(18)["use"] = ["R"]
        self.row(22)["use"] = ["R"]
        self.row(22)["take"][0]["hand"] = "R"
        self.row(44)["use"] = ["L"]
        self.row(44)["take"][0]["hand"] = "L"
        self.rejects("parry on wrong side")

    def test_forged_recovery(self):
        self.row(76)["poses"]["b"]["balance"] = "set"
        self.rejects("through recovery|standing")

    def test_lost_balance_offscreen(self):
        self.row(48)["poses"]["b"]["balance"] = "set"
        self.rejects("contested balance")

    def test_uncharged_rest(self):
        side = self.body["fighters"][0]
        side["events"].insert(2,dict(frame=24, start=23, gain=1, kind="rest", price="space",
                                     breath="in", support="left", evidence="pause"))
        side["exit"]["reserve"] = 1
        self.rejects("rest overlaps pressure")

    def test_active_mismatch(self):
        self.previous()
        self.prior["exit"]["wait"]["a"] = 9
        self.rejects("changed at cut")

    def test_stale_design(self):
        self.doc["design_ref"] = "stale"
        self.rejects("cut or basis")

    def test_conflicting_base(self):
        self.row(61)["poses"]["b"]["base"] = "L"
        self.rejects("base and balance")

    def test_illegal_release_and_swap(self):
        self.row(41)["release"].clear()
        self.row(44)["release"] = ["p", "upper"]
        self.row(41).update(phase="grapple",via=["upper"])
        self.rejects("occupied")

    def test_far_hand_already_spent(self):
        self.row(22)["take"][0]["site"] = "R.sleeve"
        self.rejects("occupied")

    def test_same_frame_reuse(self):
        self.row(44)["frame"] = 41
        self.rejects("occupied")

    def test_hold_until_release(self):
        data = self.run_check()
        self.assertEqual([r["frame"] for r in data["trace"] if r["ended"]], [41,56,63])
        self.assertEqual([x["id"] for x in data["trace"][7]["holds"]], ["p","cloth","upper"])

    def test_no_cut_guess(self):
        self.previous()
        self.prior["basis"] = self.prior["condition"]["basis"] = "planned"
        self.history["basis"] = self.body["basis"] = self.doc["basis"] = "observed"
        self.rejects("basis")

    def test_no_false_save(self):
        doc, board, condition, history = fixture(True)
        doc["events"][-3]["poses"]["b"]["balance"] = "pressed"
        with self.assertRaisesRegex(ValueError, "restored"):
            m.check(doc, board, condition, history)

    def test_no_mutation_after_failed_replay(self):
        self.row(56)["release"] = ["absent"]
        before = deepcopy(self.doc)
        self.rejects("expired")
        self.assertEqual(before, self.doc)

    def test_unmarked_grab(self):
        self.row(41)["recovery"] = {"a":6}
        self.rejects("arm action during contact recovery")

    def test_grounded_interruption(self):
        self.events[:] = [e for e in self.events if not 56 <= e["frame"] <= 63]
        self.row(68).update(release=["cloth","cuff"])
        report = self.run_check()
        self.assertEqual(len(report["trace"][-3]["ended"]), 2)

    def test_fresh_after_release(self):
        r = self.run_check()
        self.assertEqual(r["entry_free"], {"a":["L","R"],"b":["L","R"]})
        self.assertEqual(r["trace"][-1]["free"], r["entry_free"])


if __name__ == "__main__":
    unittest.main()
