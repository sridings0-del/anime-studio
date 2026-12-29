"""Synthetic isolation tests for the research compiler. No project material."""
import copy
import os
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import canon


def sample(project="test-one"):
    brief = dict(schema="studio-input/v1", project_id=project, unit_id="unit", revision="r1",
                 subjects=[project + "-1", project + "-2"], intent="Scope test", source_step="selection",
                 next_step="production-review", format=dict(fps=24, aspect="4:3", target_frames=10),
                 continuity=dict(mode="continuation", source_id="join", entry="verified in test"),
                 references=[dict(project_id=project, id="join", revision="v3", role="endpoint", locator="fixture")])
    data = canon.initialise(brief)
    for obj in (data["story"], data["direction"], *data["fighters"].values()):
        for key in obj:
            obj[key] = obj[key] or "test-" + key
    data["story"]["mode"] = "what_if"
    data["sources"][0].update(authority="project", work_edition="fixture", locator="p1",
                              checked="2026-01-01", observation="test only",
                              window={"A": "in", "B": "in", "world": "in"})
    for r in data["findings"]:
        r.update(kind="proposal" if r["topic"] == "trigger" else "fact", evidence=["S1"],
                 claim="test-" + r["id"], on_screen="check-" + r["id"])
    for m in data["abilities"]:
        m.update(evidence=["S1"], state="conditional", condition="test condition", name=m["who"] + " move",
                 tell="test tell", effect="test effect", cost="test cost", limits="test limit",
                 counter="test answer", reason="test only")
    for row, (a, b) in zip(data["matchups"], (("A", "B"), ("B", "A"))):
        row.update(attack=a+"1", answer=b+"1", knowledge=b+"-knowledge", rule="world-rule",
                   attacker_motive=a+"-motive", responder_motive=b+"-motive", knowledge_after="test",
                   opportunity="test", visible_cue="test", setup="test", consequence="test", alternative="test")
    return brief, data


class StudyTests(unittest.TestCase):
    def setUp(self):
        self.brief, self.data = sample()

    def rejects(self):
        with self.assertRaises(ValueError):
            canon.compile_pack(self.brief, self.data)

    def test_output(self):
        pages = canon.compile_pack(self.brief, self.data)
        self.assertEqual(set(pages), {*canon.FILES, "Handoff.json"})
        export = json.loads(pages["Handoff.json"])
        self.assertEqual(set(export), set(canon.read(canon.HERE / "Handoff.json")))
        self.assertEqual(export["source_step"], "character-research")
        self.assertEqual(export["next_step"], self.brief["next_step"])
        self.assertEqual(export["continuity"]["source_id"], "join")
        self.assertEqual(export["format"]["target_frames"], 10)
        self.assertEqual([r["locator"] for r in export["references"][1:]], list(canon.FILES))
        self.assertEqual(self.brief, sample()[0])
        with self.assertRaises(ValueError):
            canon.initialise(export)

    def test_identity_and_reuse(self):
        fresh = canon.compile_pack(*sample("test-two"))
        self.assertNotIn("test-one", str(fresh))
        for key, value in (("project_id", "different"), ("unit_id", "other"), ("revision", "r2"),
                           ("intent", "changed"), ("subjects", list(reversed(self.brief["subjects"])))):
            with self.subTest(key=key), self.assertRaises(ValueError):
                canon.compile_pack({**self.brief, key: value}, self.data)
        self.data["fighters"]["A"]["name"] = "foreign"
        self.rejects()

    def test_missing_and_foreign_inputs(self):
        for update in ({"subjects": ["a"]}, {"subjects": ["a", "a"]}, {"format": {"fps": -1}},
                       {"panels": [dict(project_id="other", unit_id="unit", revision="r1",
                                        id="P", frames=1, label="x")]},
                       {"references": [{**self.brief["references"][0], "project_id": "other"}]}):
            with self.subTest(update=update), self.assertRaises(ValueError):
                canon.initialise({**self.brief, **update})
        self.data = canon.initialise(self.brief)
        self.rejects()

    def test_story_windows_and_authority(self):
        for slot in ("A", "B", "world"):
            for window in ("later", "other", "unclear", "unused"):
                with self.subTest(slot=slot, window=window):
                    self.data["sources"][0]["window"][slot] = window
                    self.rejects()
                    self.data["sources"][0]["window"][slot] = "in"
        self.data["sources"][0]["authority"] = "secondary"
        self.rejects()

    def test_director_waiver_for_secondary_sources(self):
        second = copy.deepcopy(self.data["sources"][0])
        for row, sid, url in ((self.data["sources"][0], "S1", "https://wiki-one.example/a"),
                              (second, "S2", "https://www.wiki-two.example/b")):
            row.update(id=sid, authority="secondary", locator=url)
        self.data["sources"].append(second)
        for r in [*self.data["findings"], *self.data["abilities"]]:
            r["evidence"] = ["S1", "S2"]
        self.rejects()

        def under(constraints, data):
            brief = {**self.brief, "constraints": constraints}
            data = copy.deepcopy(data)
            data["brief_sha256"] = canon.fingerprint(brief)
            return brief, data
        brief, data = under([canon.WAIVER], self.data)
        pages = canon.compile_pack(brief, data)
        self.assertTrue(all("Evidence waiver" in pages[f] for f in canon.FILES))
        self.assertIn("## Resting on the waiver", pages["06-Evidence.md"])
        self.assertIn(canon.WAIVER, json.loads(pages["Handoff.json"])["constraints"])
        same_site = copy.deepcopy(data)
        same_site["sources"][1]["locator"] = "https://wiki-one.example/c"
        single = copy.deepcopy(data)
        for r in [*single["findings"], *single["abilities"]]:
            r["evidence"] = ["S1"]
        for case in (same_site, single):
            with self.subTest(case=case["sources"][1]["locator"]), self.assertRaises(ValueError):
                canon.compile_pack(brief, case)
        with self.assertRaises(ValueError):
            canon.compile_pack(*under(["Director waiver: anything goes"], self.data))
        self.assertNotIn("Evidence waiver", canon.compile_pack(*sample())["01-Story.md"])

    def test_exclusion_and_spoiler_isolation(self):
        future = copy.deepcopy(self.data["sources"][0])
        future.update(id="S2", observation="private-future", window=dict(A="later", B="unused", world="later"))
        self.data["sources"].append(future)
        move = dict(self.data["abilities"][0], id="A2", state="excluded",
                    name="private-upgrade", evidence=["S2"])
        self.data["abilities"].append(move)
        pages = canon.compile_pack(self.brief, self.data)
        evidence = pages.pop("06-Evidence.md")
        self.assertIn("private-upgrade", evidence)
        self.assertNotIn("private-", str(pages))
        self.data["matchups"][0]["attack"] = "A2"
        self.rejects()
        move["state"] = "available"
        self.rejects()
        move.update(state="unresolved", evidence=[])
        self.rejects()

    def test_matchup_integrity(self):
        for field, bad in (("answer", "A1"), ("rule", "A-knowledge"), ("attack", "absent"),
                           ("knowledge", "A-knowledge"), ("visible_cue", ""), ("setup", ""),
                           ("attacker_motive", "B-motive"), ("responder_motive", "A-motive"),
                           ("knowledge_after", "")):
            with self.subTest(field=field):
                self.data = sample()[1]
                self.data["matchups"][0][field] = bad
                self.rejects()
        self.data = sample()[1]
        self.data["matchups"].pop()
        self.rejects()

    def test_evidence_and_conditions(self):
        for section, key, value in (("abilities", "state", "unresolved"), ("abilities", "condition", ""),
                                    ("findings", "evidence", []), ("findings", "evidence", ["absent"]),
                                    ("findings", "kind", "proposal"), ("matchups", "id", "S1")):
            with self.subTest(section=section, key=key):
                self.data = sample()[1]
                self.data[section][0][key] = value
                self.rejects()

    def test_claiming_invented_meeting_and_blockers(self):
        self.data["story"]["mode"] = "documented"
        self.rejects()
        self.data["story"]["mode"] = "insertion"
        self.data["issues"] = [dict(question="conflict", decision="hold", instruction="resolve")]
        self.rejects()
        self.data["issues"][0].update(decision="omit", instruction="leave out")
        self.assertIn("leave out", canon.compile_pack(self.brief, self.data)["Handoff.json"])

    def test_cli_and_no_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            source, study, output = folder/"input.json", folder/"study.json", folder/"pack"
            source.write_text(canon.dump(self.brief), encoding="utf-8")

            def run(cmd, success):
                args = [sys.executable, "-B", str(canon.HERE/"canon.py"), cmd, str(source), str(study)]
                if cmd != "new":
                    args.append(str(output))
                p = subprocess.run(args, capture_output=True, text=True,
                                   env=dict(os.environ, ANIME_STUDIO_INDEX=str(folder/"test.sqlite3")))
                self.assertEqual(p.returncode == 0, success, p.stderr)
                if not success:
                    self.assertIn("HOLD", p.stderr)

            run("new", True)
            run("new", False)
            run("build", False)
            self.assertFalse(output.exists())
            study.write_text(canon.dump(self.data), encoding="utf-8")
            run("build", True)
            run("build", False)
            run("check", True)
            (output/"05-Board-Brief.md").write_text("stale", encoding="utf-8")
            run("check", False)


if __name__ == "__main__":
    unittest.main()
