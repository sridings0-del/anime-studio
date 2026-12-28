"""Offline, synthetic regressions. Tests never touch a production index."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import canon
from test_canon import sample


class ContentTests(unittest.TestCase):
    sentence = "The courier hides a spare compass inside the bronze skylight."

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)
        self.index = self.base / "private.db"

    def put(self, path, data):
        (self.base / path).write_text(json.dumps(data), encoding="utf-8")

    def cli(self, *args, ok=True):
        result = subprocess.run([sys.executable, "-I", "-B", str(canon.HERE / "canon.py"), *args],
                                cwd=self.base, capture_output=True, text=True,
                                env=dict(os.environ, ANIME_STUDIO_INDEX=str(self.index)))
        self.assertEqual(result.returncode, 0 if ok else 1, result.stdout + result.stderr)
        if not ok:
            self.assertIn("HOLD", result.stderr)
        return result.stdout + result.stderr

    def brief(self, key, line):
        data = dict(schema="studio-input/v1", project_id=key, unit_id="section", revision="r1",
                    source_step="story", next_step="review", intent=line, subjects=[key])
        self.put(key, data)
        return data

    def seed(self):
        self.brief("Northwind", self.sentence)
        self.assertIn("BASELINE", self.cli("scan", "Northwind"))
        self.assertNotIn(b"skylight", self.index.read_bytes())
        self.assertNotIn(b"Northwind", self.index.read_bytes())

    def test_legitimate_repeat_and_new_project(self):
        self.seed()
        self.assertIn("BASELINE", self.cli("scan", "Northwind"))
        self.brief("Lighthouse", "The pier collapses under the bicycle.")
        self.assertIn("compared 1", self.cli("scan", "Lighthouse"))

    def test_relabelled_claim_and_check(self):
        self.seed()
        brief, study = sample("Southbound")
        study["findings"][0]["claim"] = self.sentence
        pages = canon.compile_pack(brief, study)  # Structurally valid, including all identifiers.
        self.put("selection", brief)
        self.put("study", study)
        out = self.cli("build", "selection", "study", "pack", ok=False)
        self.assertIn("study.findings[0].claim", out)
        self.assertNotIn("skylight", out)
        pack = self.base / "pack"
        self.assertFalse(pack.exists())
        pack.mkdir()
        for name, value in pages.items():
            (pack / name).write_bytes(value.encode("utf-8"))
        self.assertIn("findings[0]", self.cli("check", "selection", "study", "pack", ok=False))
        self.assertIn("BASELINE", self.cli("scan", "Northwind"))  # Failed jobs never enrol.

    def test_short_sentence_url_and_name(self):
        self.brief("Orchard", "The suitcase rattles twice. https://example.org/scene/")
        self.cli("scan", "Orchard")
        for line in ("the SUITCASE rattles twice!", "See https://example.org/scene/", "Wait for Orchard."):
            self.brief("Quayside", line)
            self.cli("scan", "Quayside", ok=False)

    def test_normalisation_and_formats(self):
        self.seed()
        self.brief("Quayside", "Deliver the meal before the rain starts.")
        line = "A COURIER hides a spare, com\u200bpass inside the bronze skylight before dawn"
        for name in ("test.md", "test.txt", "test.json", "test.csv"):
            content = json.dumps({"note": line}) if name.endswith("json") else '"'+line+'"'
            (self.base / name).write_text(content, encoding="utf-8")
            self.assertIn(name, self.cli("scan", "Quayside", "--text", name, ok=False))
        self.cli("scan", "Quayside", "--text", "absent.txt", ok=False)
        self.cli("scan", "Quayside", "--text", "binary.mp4", ok=False)

    def test_exceptions_are_local_and_edit_sensitive(self):
        self.seed()
        data = self.brief("Quayside", self.sentence)
        out = self.cli("scan", "Quayside", ok=False)
        uid = out.splitlines()[0].split()[-1]
        review = {k: data[k] for k in canon.IDENTITY}
        review["approved"] = {uid: "Verified current story reference"}
        self.put("review", review)
        args = ("scan", "Quayside", "--review", "review")
        self.assertIn("Reviewed exceptions: 1", self.cli(*args))
        self.put("Quayside", {**data, "revision": "r2"})
        self.cli(*args, ok=False)
        self.put("Quayside", {**data, "intent": self.sentence + " Again."})
        self.cli(*args, ok=False)
        self.put("Quayside", {**data, "intent": "The station is quiet."})
        self.cli(*args, ok=False)

    def test_unavailable_index_fails_closed(self):
        self.seed()
        self.index.write_bytes(b"unreadable")
        self.cli("scan", "Northwind", ok=False)
