"""Design pack regressions using generated files only."""
import csv
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import check_pack

HERE = Path(__file__).resolve().parent


class PackTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        (self.root / "sheets").mkdir()
        for name in ("ren.png", "sword.png", "stop.png"):
            (self.root / "sheets" / name).write_bytes(name.encode() * 10)
        self.rows = [
            self.row("REN", "character", "turnaround", file="sheets/ren.png"),
            self.row("REN", "character", "face", file="sheets/ren.png"),
            self.row("REN", "character", "hands", file="sheets/ren.png", notes="sword in the right hand"),
            self.row("sword", "prop", "views", file="sheets/sword.png"),
            self.row("sword", "prop", "scale", status="waived", file="", notes="always held, REN's sheet shows scale"),
            self.row("bus-stop", "location", "board", file="sheets/stop.png"),
            self.row("bus-stop", "location", "plan", status="draft", file="", approved_by="", approved_on=""),
        ]

    def row(self, asset, kind, item, version="1", status="locked", file="", approved_by="director",
            approved_on="2026-12-22", notes="", model_ref=""):
        sha = check_pack.digest(self.root / file) if status == "locked" and file else ""
        return dict(project_id="p1", asset_id=asset, kind=kind, item=item, version=version, status=status,
                    file=file, sha256=sha, model_ref=model_ref, approved_by=approved_by,
                    approved_on=approved_on, notes=notes)

    def write(self, rows=None, fields=check_pack.FIELDS):
        path = self.root / "Design-Pack.csv"
        with path.open("w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=fields)
            writer.writeheader()
            writer.writerows(self.rows if rows is None else rows)
        return path

    def fails(self, rows, text):
        with self.assertRaisesRegex(ValueError, text):
            check_pack.check(self.write(rows))

    def test_complete_pack_and_readiness(self):
        rows, kinds, missing = check_pack.check(self.write(), "p1")
        self.assertEqual(kinds, {"REN": "character", "sword": "prop", "bus-stop": "location"})
        self.assertEqual(missing, ["bus-stop plan"])
        self.rows[-1] = self.row("bus-stop", "location", "plan", file="sheets/stop.png")
        self.assertEqual(check_pack.check(self.write())[2], [])

    def test_locked_files_are_frozen(self):
        (self.root / "sheets" / "sword.png").write_bytes(b"repainted")
        with self.assertRaisesRegex(ValueError, "locked file changed: sheets/sword.png is now "
                                    + check_pack.digest(self.root / "sheets" / "sword.png")):
            check_pack.check(self.write())
        (self.root / "sheets" / "sword.png").unlink()
        self.fails(self.rows, "locked file not found")

    def test_versions_and_change_control(self):
        new = self.row("REN", "character", "face", version="2", file="sheets/ren.png")
        self.fails(self.rows + [new], "more than one locked")
        old = dict(self.rows[1], status="superseded")
        check_pack.check(self.write(self.rows[:1] + [old, new] + self.rows[2:]))
        self.fails(self.rows[:1] + [dict(old, status="draft"), new] + self.rows[2:], "mark version 1 superseded")
        later = self.row("REN", "character", "face", version="2", status="superseded")
        newest = self.row("REN", "character", "face", version="3", status="draft", approved_by="", approved_on="")
        self.fails(self.rows + [later, newest], "only drafts may follow")
        alone = [dict(self.rows[1], status="superseded")]
        self.fails(alone, "nothing newer exists")
        draft = self.row("REN", "character", "face", version="2", status="draft", approved_by="", approved_on="")
        check_pack.check(self.write(self.rows + [draft]))
        self.fails(self.rows + [dict(self.rows[0])], "duplicate asset, item and version")

    def test_row_rules(self):
        cases = [
            (dict(kind="creature"), "kind must be"),
            (dict(kind="prop"), "one kind per asset"),
            (dict(item="Turn Around"), "item must be"),
            (dict(version="0"), "version must be"),
            (dict(status="approved"), "status must be"),
            (dict(file="C:/sheets/ren.png"), "relative path"),
            (dict(file="/sheets/ren.png"), "relative path"),
            (dict(file="https://example.com/ren.png"), "relative path"),
            (dict(sha256="ABC"), "64 lower-case"),
            (dict(approved_by="TBD"), "approved_by"),
            (dict(approved_on="22/12/2026"), "approved_on"),
            (dict(project_id="p2"), "one project"),
            (dict(asset_id="REN vs"), "asset_id"),
        ]
        for change, text in cases:
            with self.subTest(change=change):
                self.fails(self.rows[:1] + [dict(self.rows[1], **change)] + self.rows[2:], text)
        self.fails([dict(self.rows[4], notes="")], "reason in notes")
        self.fails([dict(self.rows[4], file="sheets/sword.png")], "waived items have no file")
        self.fails([dict(self.rows[0], sha256="")], "need a file and its sha256")
        with self.assertRaisesRegex(ValueError, "expected project"):
            check_pack.check(self.write(), "p2")
        with self.assertRaisesRegex(ValueError, "exact Design-Pack.csv header"):
            check_pack.check(self.write(fields=check_pack.FIELDS[::-1]))
        self.fails([], "empty template")

    def test_command_line(self):
        path = self.write()

        def call(*args):
            return subprocess.run([sys.executable, "-B", str(HERE / "check_pack.py"), *args],
                                  capture_output=True, text=True)
        ok = call(str(path))
        self.assertEqual(ok.returncode, 0, ok.stderr)
        self.assertIn("Lock or waive: bus-stop plan", ok.stdout)
        self.assertEqual(call(str(path), "--ready").returncode, 1)
        broken = call(str(path), "--expect", "p2")
        self.assertEqual(broken.returncode, 1)
        self.assertIn("Check failed", broken.stderr)
        sheet = self.root / "sheets" / "ren.png"
        self.assertIn(check_pack.digest(sheet), call("--digest", str(sheet)).stdout)

    def test_template_is_the_exact_header(self):
        with (HERE / "Design-Pack.csv").open(encoding="utf-8-sig", newline="") as f:
            self.assertEqual(next(csv.reader(f)), check_pack.FIELDS)


if __name__ == "__main__":
    unittest.main()
