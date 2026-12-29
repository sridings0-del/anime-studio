"""Tracker and credit ledger regressions using generated files only."""
import csv
from decimal import Decimal
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import check_ledger
import check_tracker

HERE = Path(__file__).resolve().parent


def write(path, fields, rows):
    with Path(path).open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    return path


def task(unit, shot, stage, status="approved", **kw):
    row = dict(project_id="p1", unit_id=unit, shot_id=shot, stage=stage, status=status, owner="", version="",
               evidence="", job_id="", priority="", fix="", signed_by="", updated_on="2026-12-29", notes="")
    if status in check_tracker.ACTIVE:
        row["owner"] = "Kiro"
    if status in ("review", "approved"):
        row.update(version="v1", evidence="edit-v1.mp4")
    if status == "approved":
        row["signed_by"] = "director"
    row.update(kw)
    return row


def entry(entry_id, kind, credits, **kw):
    row = dict(project_id="p1", entry_id=entry_id, date="2026-12-24", kind=kind, credits=credits, unit_id="",
               shot_id="", job_id="", ref="", by="", evidence="", notes="")
    row.update(kw)
    return row


class TrackerTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name) / "Tracker.csv"
        checks = [task("scene-1", shot, stage) for shot in ("s1", "s2") for stage in check_tracker.CHECKS]
        self.rows = ([task("scene-1", "", "boards"), task("scene-1", "", "generate", job_id="a1;a2")] + checks
                     + [task("scene-1", "", "lock"), task("scene-1", "", "sound"), task("scene-1", "", "delivery"),
                        task("scene-3", "", "generate", "review", job_id="c1;c2;c3;c4"),
                        task("scene-3", "s4", "check-motion", "retake", priority="normal", fix="splice",
                             notes="stray dark flash at 2.23 s, use take C frames"),
                        task("scene-3", "s9", "check-direction", "retake", priority="high", fix="trim",
                             notes="last shot is weak, end on the parry"),
                        task("scene-3", "", "sound", "on-hold", notes="one score for the finished film")])

    def run_check(self, rows=None):
        return check_tracker.check(write(self.path, check_tracker.FIELDS, self.rows if rows is None else rows), "p1")

    def fails(self, rows, text):
        with self.assertRaisesRegex(ValueError, text):
            self.run_check(rows)

    def test_board_and_retake_sheet(self):
        rows = self.run_check()
        board = check_tracker.board(rows)
        self.assertEqual(board[0], "scene-1: delivery approved; 2 shots; checks signed 8/8; "
                                   "0 retakes, 0 in review, 0 in progress, 0 on hold")
        self.assertIn("scene-3: nothing approved; 2 shots; checks signed 0/2; 2 retakes, 1 in review", board[1])
        sheet = check_tracker.retakes(rows)
        self.assertTrue(sheet[0].startswith("high   scene-3 s9 check-direction: trim"))
        self.assertTrue(sheet[1].startswith("normal scene-3 s4 check-motion: splice"))

    def test_row_rules(self):
        base = task("scene-2", "s1", "boards", "review")
        cases = [(dict(stage="animatic"), "unknown stage"), (dict(status="done"), "unknown status"),
                 (dict(stage="lock"), "whole unit"), (dict(updated_on="29/12/2026"), "updated_on"),
                 (dict(owner=""), "need an owner"), (dict(evidence=""), "version and its evidence"),
                 (dict(status="approved", signed_by="director", owner="Kiro", version="v1", evidence="x"), None),
                 (dict(status="approved", signed_by=""), "signed_by"),
                 (dict(status="retake", priority="urgent", fix="trim", notes="x"), "priority"),
                 (dict(status="retake", priority="high", fix="redo", notes="x"), "smallest fix"),
                 (dict(status="retake", priority="high", fix="trim", notes=""), "note in notes"),
                 (dict(priority="high"), "for retakes only"),
                 (dict(status="on-hold", notes=""), "reason in notes"),
                 (dict(stage="pilot", job_id=""), "job IDs"), (dict(job_id="a1, a2"), "semicolons"),
                 (dict(project_id="p2"), "one project"), (dict(shot_id="shot 1"), "shot_id must be")]
        for change, text in cases:
            rows = self.rows + [dict(base, **change)]
            with self.subTest(change=change):
                if text is None:
                    self.run_check(rows)
                else:
                    self.fails(rows, text)
        self.fails(self.rows + [self.rows[0]], "duplicate unit, shot and stage")
        with self.assertRaisesRegex(ValueError, "exact Tracker.csv header"):
            check_tracker.check(write(self.path, check_tracker.FIELDS[::-1], self.rows))
        self.fails([], "empty template")

    def test_lock_delivery_and_publish_gates(self):
        retake = task("scene-1", "s2", "edit", "retake", priority="low", fix="retime", notes="hold two frames")
        self.fails(self.rows + [retake], "picture locked with 1 open retakes")
        missing = [r for r in self.rows if not (r["shot_id"] == "s2" and r["stage"] == "check-model")]
        self.fails(missing, "s2 — check-model must be approved before picture lock")
        omitted = missing + [task("scene-1", "s2", "check-model", "omitted", notes="no character in shot")]
        self.run_check(omitted)
        unlocked = [dict(r, status="review") if r["stage"] == "lock" else r for r in self.rows]
        self.fails(unlocked, "delivery approved before picture lock")
        quiet = [dict(r, status="in-progress") if r["unit_id"] == "scene-1" and r["stage"] == "sound" else r
                 for r in self.rows]
        self.fails(quiet, "sound must be approved before delivery")
        self.run_check(self.rows + [task("scene-1", "", "publish")])
        early = [r for r in self.rows if r["stage"] != "delivery"] + [task("scene-1", "", "publish")]
        self.fails(early, "published before the delivery check passed")
        bare = [task("u", "", "lock")]
        self.fails(bare, "u unit — check-direction must be approved")

    def test_command_line_and_template(self):
        path = write(self.path, check_tracker.FIELDS, self.rows)
        out = subprocess.run([sys.executable, "-B", str(HERE / "check_tracker.py"), str(path), "--retakes"],
                             capture_output=True, text=True)
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertIn("Retakes:", out.stdout)
        bad = subprocess.run([sys.executable, "-B", str(HERE / "check_tracker.py"), str(path), "--expect", "p2"],
                             capture_output=True, text=True)
        self.assertEqual(bad.returncode, 1)
        self.assertIn("Check failed", bad.stderr)
        for name, fields in (("Tracker.csv", check_tracker.FIELDS), ("Ledger.csv", check_ledger.FIELDS)):
            with (HERE / name).open(encoding="utf-8-sig", newline="") as f:
                self.assertEqual(next(csv.reader(f)), fields, name)


class LedgerTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.rows = [
            entry("L1", "balance", "400", evidence="provider account page"),
            entry("L2", "quote", "160", unit_id="scene-1", by="Kiro", notes="4 takes x 40 s at 480p, 1 credit a second"),
            entry("L3", "approval", "160", ref="L2", by="director", evidence="chat: run the batch of four"),
            entry("L4", "spend", "160", ref="L3", job_id="a1;a2;a3;a4", by="Kiro"),
            entry("L5", "refund", "40", ref="L4", job_id="a4", evidence="provider history", notes="a4 failed moderation",
                  date="2026-12-25"),
            entry("L6", "top-up", "100.50", by="director", evidence="receipt 2026-12-26", date="2026-12-26"),
            entry("L7", "balance", "380.50", evidence="provider account page", date="2026-12-26"),
        ]

    def run_check(self, rows=None, tracker=None):
        path = write(self.root / "Ledger.csv", check_ledger.FIELDS, self.rows if rows is None else rows)
        return check_ledger.check(path, "p1", tracker)

    def fails(self, rows, text, tracker=None):
        with self.assertRaisesRegex(ValueError, text):
            self.run_check(rows, tracker)

    def test_totals_and_reconciled_balance(self):
        result = self.run_check()
        self.assertEqual(result["totals"], dict(quote=Decimal(160), approval=Decimal(160), spend=Decimal(160),
                                                refund=Decimal(40)))
        self.assertEqual((result["units"], result["balance"], result["observed"]),
                         ({"scene-1": Decimal(120)}, Decimal("380.50"), ["2026-12-24", "2026-12-26"]))

    def test_balance_must_reconcile(self):
        self.fails(self.rows[:-1] + [dict(self.rows[-1], credits="381.50")], "differs from the ledger's 380.50")

    def test_spend_needs_an_approved_quote(self):
        r = self.rows
        cases = [([r[0], r[1], dict(r[2], credits="170")] + r[3:], "approvals exceed the quote"),
                 (r[:3] + [dict(r[3], credits="170")] + r[4:], "spend exceeds the approval"),
                 (r[:3] + [dict(r[3], ref="L2")] + r[4:], "refer to an earlier approval"),
                 (r[:2] + [dict(r[2], ref="L9")] + r[3:], "refer to an earlier quote"),
                 (r[:4] + [dict(r[4], credits="200")] + r[5:], "refunds exceed the spend"),
                 (r[:3] + [dict(r[3], unit_id="scene-2")] + r[4:], "unit differs"),
                 (r[:3] + [dict(r[3], job_id="")] + r[4:], "job IDs"),
                 (r[:2] + [dict(r[2], evidence="")] + r[3:], "need evidence"),
                 (r[:2] + [dict(r[2], by="")] + r[3:], "need by"),
                 ([r[0], dict(r[1], notes="")] + r[2:], "basis in notes"),
                 ([r[0], dict(r[1], unit_id="")] + r[2:], "unit_id"),
                 (r[:4] + [dict(r[4], notes="")] + r[5:], "reason in notes"),
                 (r[:5] + [dict(r[5], date="2026-12-20")] + r[6:], "date order"),
                 (r[:5] + [dict(r[5], credits="1.005")] + r[6:], "two decimals"),
                 (r[:5] + [dict(r[5], credits="-5")] + r[6:], "zero or more"),
                 (r[:5] + [dict(r[5], kind="grant")] + r[6:], "kind must be"),
                 (r[:5] + [dict(r[5], ref="L1")] + r[6:], "take no ref"),
                 (r + [dict(r[1], entry_id="L1")], "unique")]
        for rows, text in cases:
            with self.subTest(text=text):
                self.fails(rows, text)

    def test_refunds_restore_approval_capacity(self):
        rerun = entry("L8", "spend", "40", ref="L3", job_id="a5", by="Kiro", date="2026-12-26")
        result = self.run_check(self.rows + [rerun])
        self.assertEqual(result["units"], {"scene-1": Decimal(160)})
        self.fails(self.rows + [dict(rerun, credits="40.01")], "spend exceeds the approval")
        self.fails(self.rows[:5] + [dict(self.rows[4], entry_id="L8", credits="120.01")], "refunds exceed the spend")

    def test_spent_jobs_must_be_tracked(self):
        tracker = write(self.root / "Tracker.csv", check_tracker.FIELDS,
                        [task("scene-1", "", "generate", "review", job_id="a1;a2;a3")])
        self.fails(self.rows, "missing from the tracker", tracker)
        write(tracker, check_tracker.FIELDS, [task("scene-1", "", "generate", "review", job_id="a1;a2;a3;a4")])
        self.run_check(tracker=tracker)

    def test_report_counts_retakes_from_git_history(self):
        import report
        repo = self.root / "repo"
        repo.mkdir()
        git = ["git", "-C", str(repo), "-c", "user.name=test", "-c", "user.email=test@example.com"]
        subprocess.run(git + ["init", "-q"], check=True)
        tracker, ledger = repo / "Tracker.csv", repo / "Ledger.csv"
        base = [task("scene-1", "", "pilot", "review", job_id="a1", updated_on="2026-12-20"),
                task("scene-1", "", "generate", "approved", job_id="a2;a3;a4")]
        versions = [
            base + [task("scene-1", "s1", "check-motion", "retake", priority="high", fix="splice", notes="flash")],
            base + [task("scene-1", "s1", "check-motion", "approved")],
            base + [task("scene-1", "s1", "check-motion", "retake", priority="low", fix="trim", notes="long"),
                    task("scene-1", "s2", "check-motion", "approved")],
        ]
        for rows in versions:
            write(tracker, check_tracker.FIELDS, rows)
            subprocess.run(git + ["add", "Tracker.csv"], check=True)
            subprocess.run(git + ["commit", "-q", "-m", "status"], check=True)
        write(tracker, check_tracker.FIELDS, base + [task("scene-1", "s1", "check-motion", "approved"),
                                                     task("scene-1", "s2", "check-motion", "approved")])
        money = [dict(r, job_id="a1;a2;a3;a4") if r["kind"] == "spend" else r for r in self.rows]
        write(ledger, check_ledger.FIELDS, money)
        [m] = report.report(tracker, ledger, {"scene-1": 40.0}, today=__import__("datetime").date(2026, 12, 29))
        self.assertEqual((m["pilot_jobs"], m["take_jobs"], m["spend"], m["credits_per_second"]),
                         (1, 3, Decimal(120), Decimal("3.00")))
        self.assertEqual((m["retakes"], m["retakes_per_minute"], m["open_retakes"]), (2, 3.0, 0))
        self.assertEqual((m["first_pass"], m["oldest_review_days"]), ((1, 2), 9))
        with self.assertRaisesRegex(ValueError, "no tracker rows for scene-9"):
            report.report(tracker, None, {"scene-9": 10.0})
        out = subprocess.run([sys.executable, "-B", str(HERE / "report.py"), str(tracker), "--ledger", str(ledger),
                              "--seconds", "scene-1=40"], capture_output=True, text=True)
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertIn("3.00 credits per finished second", out.stdout)
        self.assertIn("2 retakes raised (3.0 a minute)", out.stdout)

    def test_command_line(self):
        path = write(self.root / "Ledger.csv", check_ledger.FIELDS, self.rows)
        out = subprocess.run([sys.executable, "-B", str(HERE / "check_ledger.py"), str(path)],
                             capture_output=True, text=True)
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertIn("net spend 120 credits", out.stdout)
        self.assertIn("Balance 380.50 credits", out.stdout)


if __name__ == "__main__":
    unittest.main()
