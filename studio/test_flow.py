"""Fight flow regressions on small generated timelines."""
import copy
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import flow

HERE = Path(__file__).resolve().parent


def passing(project="p", unit="u", revision="r1", fighters=("a", "b")):
    """A fight-flow/v1 record: eight contested exchanges of 36 frames, 14 frames apart, at 24 fps.
    Strikes alternate and wait their turn, which only a clip plan can catch."""
    a, b = fighters
    acts = []
    for k in range(8):
        t = 24 + 50 * k
        acts += [dict(id=f"x{k}a", fighter=a, kind="attack", start=t, end=t + 20, beat="B1", what="swing"),
                 dict(id=f"x{k}b", fighter=b, kind="block", start=t + 8, end=t + 20, beat="B1", what="guard"),
                 dict(id=f"x{k}c", fighter=b, kind="counter", start=t + 20, end=t + 36, beat="B1", what="reply"),
                 dict(id=f"x{k}d", fighter=a, kind="evade", start=t + 24, end=t + 36, beat="B1", what="duck")]
    return dict(schema=flow.LEGACY, project_id=project, unit_id=unit, revision=revision,
                picture_id="test-plan", basis="planned", fps="24", total_frames=480,
                fighters=list(fighters), window=dict(start=24, end=420), actions=acts, breathers=[])


def passing_v2(project="p", unit="u", revision="r1", fighters=("a", "b")):
    """A fight-flow/v2 record in two 10 s clips: in each of eight exchanges, a strikes three times while
    b evades, then b cuts in during the third strike."""
    a, b = fighters
    acts = []
    for k in range(8):
        t = 24 + 50 * k
        acts += [dict(id=f"s{k}a", fighter=a, kind="attack", start=t, end=t + 6, beat="B1", what="one"),
                 dict(id=f"s{k}b", fighter=b, kind="evade", start=t + 1, end=t + 6, beat="B1", what="sway"),
                 dict(id=f"s{k}c", fighter=a, kind="attack", start=t + 7, end=t + 13, beat="B1", what="two"),
                 dict(id=f"s{k}d", fighter=b, kind="evade", start=t + 8, end=t + 13, beat="B1", what="step"),
                 dict(id=f"s{k}e", fighter=a, kind="attack", start=t + 14, end=t + 20, beat="B1", what="three"),
                 dict(id=f"s{k}f", fighter=b, kind="counter", start=t + 17, end=t + 33, beat="B1", what="cuts in"),
                 dict(id=f"s{k}g", fighter=a, kind="evade", start=t + 24, end=t + 33, beat="B1", what="duck")]
    return dict(schema=flow.SCHEMA, project_id=project, unit_id=unit, revision=revision,
                picture_id="test-plan", basis="planned", fps="24", total_frames=480,
                fighters=list(fighters), window=dict(start=24, end=420), clips=[0, 240],
                actions=acts, breathers=[])


def drop_exchange(doc, k):
    doc["actions"] = [x for x in doc["actions"] if x["id"][1:-1] != str(k)]
    return doc


def pause(key, start, end):
    return dict(id=key, start=start, end=end, beat="B1", purpose="reveal", tension="eyes locked")


class FlowTests(unittest.TestCase):
    def setUp(self):
        self.doc = passing()

    def drop(self, *ks):
        self.doc["actions"] = [x for x in self.doc["actions"] if int(x["id"][1]) not in ks]

    def act(self, key):
        return next(x for x in self.doc["actions"] if x["id"] == key)

    def failures(self):
        return " / ".join(flow.measure(self.doc)[1])

    def broken(self, text):
        with self.assertRaisesRegex(ValueError, text):
            flow.measure(self.doc)

    def test_dense_contested_fight_passes(self):
        m, bad = flow.measure(self.doc)
        self.assertEqual(bad, [])
        self.assertEqual((m["attacks"], m["exchanges"], m["contested"], m["one_sided"]), (16, 8, 8, 0))
        self.assertEqual(m["dead_s"], 0)
        self.assertEqual(m["waits"]["a"]["seconds"], round(30 / 24, 3))
        self.assertEqual(m["clip_rule"], "not checked: no clip plan")

    def test_short_resets_are_not_dead_time(self):
        m = flow.measure(self.doc)[0]
        self.assertEqual(m["longest_gap"]["seconds"], round(14 / 24, 3))
        self.assertEqual(m["quiet_s"], round(70 / 24, 3))  # the 1 s opening is not over 1 s; the end is

    def test_long_gap_fails(self):
        self.drop(3)
        self.assertIn("undeclared gap 2.67 s", self.failures())

    def test_declared_pause_covers_a_story_beat(self):
        self.drop(3)
        self.doc["breathers"] = [pause("r1", 165, 215)]
        m, bad = flow.measure(self.doc)
        self.assertEqual(bad, [])
        self.assertEqual(m["longest_held"]["seconds"], round(64 / 24, 3))

    def test_chained_pauses_are_one_held_moment(self):
        self.drop(3, 4)
        self.doc["breathers"] = [pause("r1", 162, 218), pause("r2", 218, 272)]
        text = self.failures()
        self.assertIn("held pause", text)
        self.assertIn("declared pauses", text)

    def test_pause_cannot_hide_action(self):
        self.doc["breathers"] = [pause("r1", 30, 60)]
        self.broken("cannot overlap")

    def test_overlapping_pauses(self):
        self.drop(3, 4)
        self.doc["breathers"] = [pause("r1", 162, 220), pause("r2", 218, 272)]
        self.broken("breathers overlap")

    def test_your_turn_my_turn_fails(self):
        acts = []
        for k in range(8):
            t, who = 24 + 50 * k, "ab"[k % 2]
            acts += [dict(id=f"t{k}", fighter=who, kind="attack", start=t, end=t + 30, beat="B1", what="hit")]
        self.doc["actions"] = acts
        text = self.failures()
        for part in ("one-sided", "contested", "handovers"):
            self.assertIn(part, text)

    def test_block_needs_an_attack(self):
        self.act("x0b").update(start=45, end=47)
        self.broken("block answers no attack")

    def test_late_counter(self):
        self.act("x0c").update(start=60, end=70)
        self.broken("counter answers no attack")

    def test_pursuit_must_lead_somewhere(self):
        self.doc["actions"].append(dict(id="p1", fighter="a", kind="pursue", start=400, end=410,
                                        beat="B2", what="closes in"))
        self.broken("pursuit leads to no attack")

    def test_clash_and_feint_need_a_partner(self):
        self.act("x0c").update(start=40)
        self.act("x0a").update(kind="clash")
        flow.measure(self.doc)
        self.act("x0c").update(start=44)
        self.broken("clash meets no attack")

    def test_feint_needs_a_reaction(self):
        self.act("x1a").update(kind="feint")
        flow.measure(self.doc)
        self.act("x1b").update(start=150, end=160)
        self.act("x1c").update(start=150, end=160)
        self.broken("feint draws no reaction")

    def passive(self, first):
        """From exchange `first` on, b only parries and a has nothing to evade."""
        keep = []
        for x in self.doc["actions"]:
            k, part = int(x["id"][1]), x["id"][2]
            if k >= first and part == "c":
                x.update(kind="parry", start=x["start"] - 12)
            if not (k >= first and part == "d"):
                keep.append(x)
        self.doc["actions"] = keep

    def test_slow_attacks_fail(self):
        self.drop(4, 5, 6, 7)
        self.passive(0)
        self.assertIn("attacks a second", self.failures())

    def test_long_wait_fails(self):
        self.passive(2)
        self.assertIn("b waits 12.92 s", self.failures())

    def test_long_action_and_pursuit(self):
        self.act("x7d").update(start=300)
        self.doc["actions"].append(dict(id="p1", fighter="a", kind="pursue", start=300, end=374,
                                        beat="B2", what="chases"))
        text = self.failures()
        self.assertIn("one action lasts 4.58 s", text)
        self.assertIn("one pursuit lasts 3.08 s", text)

    def test_long_opening_and_aftermath(self):
        for x in self.doc["actions"]:
            x["start"] += 100
            x["end"] += 100
        self.doc.update(total_frames=800)
        self.doc["window"].update(start=124, end=520)
        text = self.failures()
        self.assertIn("opening 5.17 s", text)
        self.assertIn("aftermath 11.67 s", text)

    def test_malformed_records(self):
        cases = [(("schema",), "other", "schema"), (("fps",), 24, "fps"), (("fps",), "0", "timebase"),
                 (("total_frames",), True, "timebase"), (("basis",), "guess", "basis"),
                 (("fighters",), ["a", "a"], "fighters"), (("picture_id",), "TBD", "placeholder"),
                 (("window", "end"), 481, "window")]
        for path, value, text in cases:
            doc = copy.deepcopy(self.doc)
            target = doc
            for key in path[:-1]:
                target = target[key]
            target[path[-1]] = value
            with self.subTest(path=path), self.assertRaisesRegex(ValueError, text):
                flow.measure(doc)
        for change, text in ((dict(fighter="c"), "unknown fighter"), (dict(kind="taunt"), "unknown kind"),
                             (dict(start=True), "outside"), (dict(end=421), "outside"),
                             (dict(what="?"), "placeholder"), (dict(id="x1a"), "duplicate")):
            doc = copy.deepcopy(self.doc)
            doc["actions"][0].update(change)
            with self.subTest(change=change), self.assertRaisesRegex(ValueError, text):
                flow.measure(doc)
        doc = copy.deepcopy(self.doc)
        doc["actions"][0]["extra"] = 1
        with self.assertRaisesRegex(ValueError, "extra fields"):
            flow.measure(doc)

    def test_brief_must_match(self):
        brief = dict(project_id="p", unit_id="u", revision="r1", subjects=["a", "b"])
        doc = passing_v2()
        self.assertEqual(flow.verify(doc, brief)["attacks"], 32)
        for key, value in (("revision", "r2"), ("subjects", ["b", "a"])):
            with self.subTest(key=key), self.assertRaisesRegex(ValueError, "differ"):
                flow.verify(doc, {**brief, key: value})
        with self.assertRaisesRegex(ValueError, "Flow check failed"):
            flow.verify(drop_exchange(doc, 3), brief)
        with self.assertRaisesRegex(ValueError, "clip plan"):
            flow.verify(self.doc, brief)

    def test_clip_plan_passes_the_clip_rule(self):
        m, bad = flow.measure(passing_v2())
        self.assertEqual(bad, [])
        self.assertEqual(m["clip_rule"], "checked")
        clips = m["turns_by_clip"]
        self.assertEqual([(c["clip"], c["cut_strings"], c["waiting_run"]["strikes"]) for c in clips],
                         [(1, 4, 2), (2, 3, 2)])
        self.assertEqual(m["turns"]["switch_share"], round(1 / 3, 3))

    def test_turn_taking_fails_the_clip_rule(self):
        doc = dict(self.doc, schema=flow.SCHEMA, clips=[0, 240])
        text = " / ".join(flow.measure(doc)[1])
        self.assertIn("clip 1 (0.00–10.00 s): 0 strings of 3 or more ending in a cut-in (at least 2)", text)
        self.assertIn("clip 1 (0.00–10.00 s): 9 attacks wait their turn in a row, x0a–x4a (limit 6)", text)
        self.assertIn("clip 2", text)

    def test_clips_outside_the_fight_are_not_checked(self):
        doc = passing_v2()
        doc["clips"] = [0, 240, 430]
        m, bad = flow.measure(doc)
        self.assertEqual(bad, [])
        self.assertFalse(m["turns_by_clip"][2]["in_fight"])

    def test_clip_plan_is_checked(self):
        for clips in ([], [24, 240], [0, 240, 240], [0, 480], [0, 240.0], "0"):
            doc = passing_v2()
            doc["clips"] = clips
            with self.subTest(clips=clips), self.assertRaisesRegex(ValueError, "clips"):
                flow.measure(doc)
        with self.assertRaisesRegex(ValueError, "own clip plan"):
            flow.measure(passing_v2(), clip_s=10)
        doc = passing_v2()
        del doc["clips"]
        with self.assertRaisesRegex(ValueError, "missing or extra"):
            flow.measure(doc)
        with self.assertRaisesRegex(ValueError, "missing or extra"):
            flow.measure(dict(self.doc, clips=[0]))

    def test_turn_taking_is_reported(self):
        t = flow.measure(self.doc)[0]["turns"]
        self.assertEqual((t["changes_inside"], t["switch_share"], t["replies"], t["cut_in"]), (8, 1.0, 15, 0))
        self.assertEqual((t["longest_string"], t["openers"], t["opener_changes"]), (1, 8, 0))
        self.assertEqual(t["resets"], dict(count=7, min_s=round(14 / 24, 3), median_s=round(14 / 24, 3),
                                           max_s=round(14 / 24, 3)))
        # Exchange 0 becomes a string: a strikes three times, b only defends, then b cuts in mid-strike.
        acts = [x for x in self.doc["actions"] if x["id"][1] != "0"]
        acts += [dict(id="s1", fighter="a", kind="attack", start=24, end=32, beat="B1", what="one"),
                 dict(id="s2", fighter="a", kind="attack", start=33, end=41, beat="B1", what="two"),
                 dict(id="s3", fighter="a", kind="attack", start=42, end=52, beat="B1", what="three"),
                 dict(id="s4", fighter="b", kind="evade", start=25, end=41, beat="B1", what="ducks"),
                 dict(id="s5", fighter="b", kind="counter", start=46, end=60, beat="B1", what="cuts in")]
        self.doc["actions"] = acts
        m, bad = flow.measure(self.doc)
        self.assertEqual(bad, [])
        t = m["turns"]
        self.assertEqual((t["longest_string"], t["cut_in"], t["cut_strings"]), (3, 1, 1))
        self.assertLess(t["switch_share"], 1.0)
        self.assertIn("turn-taking (reported, no limit)", flow.report(m))

    def test_waiting_runs_and_clips(self):
        # Every reply starts when the strike before it ends, and nothing pauses, so all 16 strikes wait in turn.
        m = flow.measure(self.doc, clip_s=10)[0]
        w = m["turns"]["waiting_run"]
        self.assertEqual((w["strikes"], w["first"], w["last"]), (16, "x0a", "x7c"))
        clips = m["turns_by_clip"]
        self.assertEqual([(c["clip"], c["attacks"], c["waiting_run"]["strikes"]) for c in clips], [(1, 9, 9), (2, 7, 7)])
        self.assertIn("clip 2 (10.00–20.00 s)", flow.report(m))
        self.assertNotIn("turns_by_clip", flow.measure(self.doc)[0])
        # A declared pause breaks a waiting run; a cut-in does too.
        self.drop(3)
        self.doc["breathers"] = [pause("r1", 165, 215)]
        self.assertEqual(flow.measure(self.doc)[0]["turns"]["waiting_run"]["strikes"], 8)
        self.act("x5c").update(start=self.act("x5a")["end"] - 4)
        self.assertEqual(flow.measure(self.doc)[0]["turns"]["waiting_run"]["strikes"], 6)
        with self.assertRaisesRegex(ValueError, "clip"):
            flow.measure(self.doc, clip_s=0)

    def test_duplicate_json_key(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "flow.json"
            path.write_text('{"schema": 1, "schema": 2}', encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "duplicate JSON key"):
                flow.read(path)

    def test_cli(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "flow.json"

            def run(*extra):
                path.write_text(json.dumps(self.doc), encoding="utf-8")
                return subprocess.run([sys.executable, "-I", "-B", str(HERE / "flow.py"), str(path), *extra],
                                      capture_output=True, text=True, env=dict(os.environ))
            ok = run()
            self.assertEqual(ok.returncode, 0, ok.stderr)
            self.assertIn("PASS on the whole-fight limits only", ok.stdout)
            self.assertEqual(json.loads(run("--json").stdout)["failures"], [])
            self.doc = passing_v2()
            ok = run()
            self.assertEqual(ok.returncode, 0, ok.stderr)
            self.assertIn("PASS within the provisional house limits", ok.stdout)
            self.assertIn("clip 2 (10.00–20.00 s)", ok.stdout)
            drop_exchange(self.doc, 3)
            bad = run()
            self.assertEqual(bad.returncode, 1)
            self.assertIn("Flow check failed", bad.stderr)


if __name__ == "__main__":
    unittest.main()
