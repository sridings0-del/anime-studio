"""Combat review regressions using only generated fixtures and temporary indexes."""
import copy
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import canon
import combat
from test_canon import sample
import test_flow


def flow_for(brief, **change):
    doc = test_flow.passing_v2(brief["project_id"], brief["unit_id"], brief["revision"], tuple(brief["subjects"]))
    doc.update(change)
    return doc


def slow_for(brief):
    return test_flow.drop_exchange(flow_for(brief), 3)


def write(path, data):
    path.write_bytes(canon.dump(data).encode("utf-8"))
    return path


def completed(brief, study):
    form = combat.blank(brief, study)
    form.update(reviewer="test reviewer", design_version="trial-1", scope_and_intent="test window",
                research_check="PASS")
    form["pace"].update(seconds=10, first_threat_s=0, attacks=3, strikes=2, landed=1,
                        guarded=1, offensive_specials=1, comparison="current test reference")
    for i, fighter in enumerate(form["fighters"]):
        fighter.update(signature_id=chr(65+i)+"1", use_and_response="test response",
                       adjustment="test observation", limit_and_cost="test limit")
    for name, row in form["criteria"].items():
        row.update(decision="PASS", evidence="beat for " + name, next_test="recheck " + name)
    return form


class CombatTests(unittest.TestCase):
    def setUp(self):
        self.raw, self.study = sample()
        self.pages = canon.compile_pack(self.raw, self.study)
        self.brief = json.loads(self.pages["Handoff.json"])
        self.record = completed(self.brief, self.study)
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.flow = write(self.tmp / "flow.json", flow_for(self.brief))

    def output(self, record, texts=None):
        return combat.board_input(self.brief, self.study, record, "review.json",
                                  [self.flow] if texts is None else texts)

    def test_pass_preserves_scope_and_never_grants_payment(self):
        out = self.output(self.record)
        self.assertEqual(out["source_step"], "combat-design-review")
        self.assertEqual(set(out), set(self.brief))
        for key in ("project_id", "unit_id", "revision", "subjects", "format", "next_step", "continuity"):
            self.assertEqual(out[key], self.brief[key])
        self.assertEqual(out["references"][:-1], self.brief["references"])
        digest = {"flow.json": hashlib.sha256(self.flow.read_bytes()).hexdigest()}
        self.assertEqual(out["references"][-1]["id"], "combat-pass-" + canon.fingerprint([self.record, digest]))
        self.assertEqual(self.brief, json.loads(self.pages["Handoff.json"]))
        with self.assertRaises(ValueError):
            canon.intake(out)

    def test_six_independent_decisions(self):
        self.assertEqual(len(self.record["criteria"]), 6)
        for field in combat.CRITERIA:
            for change in (None, dict(evidence=" "), dict(next_test="TBD"), dict(decision="REWORK"),
                           dict(decision="HOLD"), dict(decision="SKIP")):
                form = copy.deepcopy(self.record)
                if change is None:
                    del form["criteria"][field]
                else:
                    form["criteria"][field].update(change)
                with self.subTest(field=field, change=change), self.assertRaises(ValueError):
                    self.output(form)

    def test_no_inherited_decisions(self):
        for key, val in (("reviewer", ""), ("research_check", "HOLD"), ("input_sha256", "old"),
                         ("project_id", "other"), ("unit_id", "other"), ("revision", "r2"),
                         ("fighters", self.record["fighters"][::-1]), ("design_version", "")):
            with self.subTest(key=key), self.assertRaises(ValueError):
                self.output({**self.record, key: val})
        self.study["sources"][0]["observation"] = "changed without a revision"
        with self.assertRaises(ValueError):
            self.output(self.record)

    def test_wrong_fighter_or_unusable_signature(self):
        for field, value in (("signature_id", "B1"), ("signature_id", "missing"),
                             ("adjustment", ""), ("limit_and_cost", "unknown")):
            form = copy.deepcopy(self.record)
            form["fighters"][0][field] = value
            with self.subTest(field=field, value=value), self.assertRaises(ValueError):
                self.output(form)
        self.study["abilities"][0]["state"] = "excluded"
        with self.assertRaises(ValueError):
            self.output(completed(self.brief, self.study))

    def test_invalid_counts_and_no_minimum_quota(self):
        for change in (dict(seconds=0), dict(strikes=True), dict(attacks=-1), dict(guarded=2),
                       dict(first_threat_s=10), dict(offensive_specials=4), dict(comparison="")):
            form = copy.deepcopy(self.record)
            form["pace"].update(change)
            with self.subTest(change=change), self.assertRaises(ValueError):
                self.output(form)
        self.record["pace"].update(attacks=0, strikes=0, landed=0, guarded=0,
                                   first_threat_s=None, offensive_specials=0)
        self.output(self.record)

    def test_ensemble_cards(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "group.json"
            group = copy.deepcopy(self.raw)
            group.update(source_step="ensemble-research", subjects=["one", "two", "three"])
            for i in range(3):
                group["references"].append(dict(project_id=group["project_id"], revision="r1",
                       role="fighter-card", id="card"+str(i), locator=str(i)+".md"))
            path.write_text(canon.dump(group))
            brief, _, study = combat.research(path, None, None)
            self.assertEqual(len(completed(brief, study)["fighters"]), 3)
            self.assertFalse(combat.assess(brief, study, completed(brief, study)))
            group["references"].pop()
            path.write_text(canon.dump(group))
            with self.assertRaises(ValueError):
                combat.research(path, None, None)
            group["subjects"].pop()
            path.write_text(canon.dump(group))
            with self.assertRaises(ValueError):
                combat.research(path, None, None)

    def test_cli_release_and_verify(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            def put(name, data):
                (root/name).write_bytes(canon.dump(data).encode("utf-8"))

            def call(command, *extra, ok=True):
                result = subprocess.run([sys.executable, "-I", "-B", str(canon.HERE/"combat.py"),
                    command, "Handoff.json", "review.json", "--selection", "selection.json",
                    "--study", "study.json", *extra], cwd=root, capture_output=True, text=True,
                    env=dict(os.environ, ANIME_STUDIO_INDEX=str(root/"index.db")))
                self.assertEqual(result.returncode, 0 if ok else 1, result.stdout+result.stderr)
                if not ok:
                    self.assertIn("HOLD", result.stderr)
                return result.stdout+result.stderr

            put("selection.json", self.raw)
            put("study.json", self.study)
            put("flow.json", flow_for(self.brief))
            for name, data in self.pages.items():
                (root/name).write_bytes(data.encode("utf-8"))
            call("new")
            call("new", ok=False)
            self.assertEqual(json.loads((root/"review.json").read_text())["schema"], combat.SCHEMA)
            call("check", "--text", "flow.json", "--out", "board.json", ok=False)
            self.assertFalse((root/"board.json").exists())
            put("review.json", self.record)
            self.assertIn("Attach exactly one", call("check", "--out", "board.json", ok=False))
            self.assertIn("PASS", call("check", "--text", "flow.json", "--out", "board.json"))
            call("check", "--text", "flow.json", "--out", "board.json", ok=False)
            call("check", "--text", "flow.json", "--verify", "board.json")
            plan = root/"plan.md"
            plan.write_text("opening movement")
            call("check", "--text", "flow.json", "--text", "plan.md", "--out", "with-plan.json")
            call("check", "--text", "flow.json", "--text", "plan.md", "--verify", "with-plan.json")
            plan.write_text("different movement")
            call("check", "--text", "flow.json", "--text", "plan.md", "--verify", "with-plan.json", ok=False)
            call("check", "--text", "flow.json", "--verify", "with-plan.json", ok=False)
            put("flow.json", slow_for(self.brief))
            self.assertIn("Flow check failed", call("check", "--text", "flow.json", "--verify", "board.json",
                                                    ok=False))
            put("flow.json", flow_for(self.brief))
            self.record["reviewer"] = "new reviewer"
            put("review.json", self.record)
            call("check", "--text", "flow.json", "--verify", "board.json", ok=False)
            self.record["criteria"]["action_density"]["decision"] = "REWORK"
            put("review.json", self.record)
            self.assertIn("REWORK", call("check", "--out", "another.json", ok=False))
            self.assertFalse((root/"another.json").exists())
            (root/"02-Fighter-A.md").write_text("foreign")
            self.assertIn("differs", call("check", ok=False))

    def test_flow_gate(self):
        with self.assertRaisesRegex(ValueError, "Attach exactly one"):
            self.output(self.record, texts=[])
        with self.assertRaisesRegex(ValueError, "Attach exactly one"):
            self.output(self.record, texts=[self.flow, write(self.tmp / "again.json", flow_for(self.brief))])
        other = write(self.tmp / "other.json", flow_for(self.brief, revision="r9"))
        with self.assertRaisesRegex(ValueError, "different project"):
            self.output(self.record, texts=[other])
        with self.assertRaisesRegex(ValueError, "undeclared gap"):
            self.output(self.record, texts=[write(self.tmp / "slow.json", slow_for(self.brief))])
        old = test_flow.passing(self.brief["project_id"], self.brief["unit_id"], self.brief["revision"],
                                tuple(self.brief["subjects"]))
        with self.assertRaisesRegex(ValueError, "Attach exactly one"):
            self.output(self.record, texts=[write(self.tmp / "old.json", old)])
        turns = dict(old, schema=test_flow.flow.SCHEMA, clips=[0, 240])
        with self.assertRaisesRegex(ValueError, "wait their turn"):
            self.output(self.record, texts=[write(self.tmp / "turns.json", turns)])
        notes = self.tmp / "cards.json"
        notes.write_text('{"schema": "other"}')
        self.assertEqual(self.output(self.record, texts=[self.flow, notes])["source_step"], combat.STAGE)

    def test_legacy_review_verifies_but_cannot_release(self):
        old = dict(self.record, schema=combat.LEGACY)
        board = self.output(old, texts=[])
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write(root / "selection.json", self.raw)
            write(root / "study.json", self.study)
            write(root / "review.json", old)
            write(root / "board.json", board)
            for name, data in self.pages.items():
                (root/name).write_bytes(data.encode("utf-8"))

            def call(*extra):
                return subprocess.run([sys.executable, "-I", "-B", str(canon.HERE/"combat.py"), "check",
                    "Handoff.json", "review.json", "--selection", "selection.json", "--study", "study.json",
                    *extra], cwd=root, capture_output=True, text=True,
                    env=dict(os.environ, ANIME_STUDIO_INDEX=str(root/"index.db")))
            self.assertEqual(call("--verify", "board.json").returncode, 0)
            refused = call("--out", "again.json")
            self.assertEqual(refused.returncode, 1)
            self.assertIn("verified but not released", refused.stderr)
            self.assertFalse((root/"again.json").exists())

    def test_correct_ids_do_not_hide_copied_prose(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            env = dict(os.environ, ANIME_STUDIO_INDEX=str(root/"index.db"))
            phrase = "A broken window reveals the courier under the painted arch."
            for name, data in self.pages.items():
                (root/name).write_bytes(data.encode("utf-8"))
            other = {**self.raw, "project_id":"other", "intent":phrase}
            self.record["criteria"]["combat_intelligence"]["evidence"] = phrase
            for key, value in (("other", other), ("in", self.raw), ("study", self.study),
                               ("review.json", self.record)):
                (root/key).write_text(canon.dump(value), encoding="utf-8")
            subprocess.run([sys.executable, "-B", str(canon.HERE/"canon.py"), "scan", "other"],
                           env=env, cwd=root, capture_output=True, check=True)
            result = subprocess.run([sys.executable, "-B", str(canon.HERE/"combat.py"), "check",
                "Handoff.json", "review.json", "--selection", "in", "--study", "study", "--out",
                "board.json"], env=env, cwd=root, capture_output=True, text=True)
            self.assertEqual(result.returncode, 1)
            self.assertIn("combat_intelligence.evidence", result.stdout)
            self.assertIn("Possible carryover", result.stderr)
            self.assertFalse((root/"board.json").exists())


if __name__ == "__main__":
    unittest.main()
