"""Check one production tracker: stages, statuses, sign-offs and lock gates. No network or writes.

One row per unit or shot and stage. The tracker is the single record of where the work
stands, who owns it, which version and evidence it rests on, and which retakes are open.
"""
import argparse
import csv
from datetime import date
from pathlib import Path
import re
import sys

FIELDS = ("project_id unit_id shot_id stage status owner version evidence job_id priority fix "
          "signed_by updated_on notes").split()
STAGES = ("brief", "research", "combat-review", "design", "boards", "layout", "pilot", "generate",
          "select", "check-direction", "check-model", "check-motion", "check-technical",
          "effects", "edit", "sound", "colour", "lock", "delivery", "publish")
CHECKS = ("check-direction", "check-model", "check-motion", "check-technical")
PAID = ("pilot", "generate")
UNIT_ONLY = ("lock", "delivery", "publish")
STATUSES = ("waiting", "ready", "in-progress", "review", "retake", "approved", "on-hold", "omitted")
ACTIVE = ("in-progress", "review", "retake", "approved")
PRIORITIES = ("high", "normal", "low")
FIXES = ("trim", "retime", "splice", "repair", "re-render")
NAME = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]*\Z")
PLACEHOLDERS = {"-", "?", "unknown", "todo", "tbd", "pending", "n/a", "none"}


def given(value):
    return bool(value) and value.casefold() not in PLACEHOLDERS


def jobs(value):
    """Job IDs, separated by semicolons."""
    return [j.strip() for j in value.split(";")] if value else []


def check(path, expect=None):
    """Return the rows. Raise ValueError at the first broken rule."""
    with Path(path).open("r", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        if reader.fieldnames != FIELDS:
            raise ValueError("use the exact Tracker.csv header")
        rows = list(reader)
    if not rows:
        raise ValueError("empty template, nothing to track")
    seen = {}
    for i, row in enumerate(rows, 2):
        def fail(msg):
            raise ValueError(f"record {i} — {msg}")
        if None in row or None in row.values():
            fail("wrong number of columns")
        for key in row:
            row[key] = row[key].strip()
        if i == 2:
            project = row["project_id"]
            if not given(project):
                fail("missing project_id")
            if expect is not None and expect != project:
                fail("expected project differs")
        elif row["project_id"] != project:
            fail("use one project per tracker")
        if not NAME.match(row["unit_id"]) or (row["shot_id"] and not NAME.match(row["shot_id"])):
            fail("unit_id and shot_id must be letters, digits, - or _")
        stage, status = row["stage"], row["status"]
        if stage not in STAGES:
            fail("unknown stage")
        if status not in STATUSES:
            fail("unknown status")
        if stage in UNIT_ONLY and row["shot_id"]:
            fail(f"{stage} belongs to the whole unit, leave shot_id empty")
        try:
            date.fromisoformat(row["updated_on"])
        except ValueError:
            fail("updated_on must be YYYY-MM-DD")
        if status in ACTIVE and not given(row["owner"]):
            fail(f"{status} rows need an owner")
        if status in ("review", "approved") and not (given(row["version"]) and given(row["evidence"])):
            fail(f"{status} rows need the version and its evidence")
        if status == "approved" and not given(row["signed_by"]):
            fail("approved rows need signed_by")
        if status == "retake":
            if row["priority"] not in PRIORITIES or row["fix"] not in FIXES:
                fail("retakes need a priority (high, normal, low) and the smallest fix "
                     "(trim, retime, splice, repair, re-render)")
            if not given(row["notes"]):
                fail("retakes need the note in notes")
        elif row["priority"] or row["fix"]:
            fail("priority and fix are for retakes only")
        if status in ("on-hold", "omitted") and not given(row["notes"]):
            fail(f"{status} rows need the reason in notes")
        if stage in PAID and status in ("in-progress", "review", "approved") and not row["job_id"]:
            fail("paid stages need the job IDs once they run")
        if any(not NAME.match(j) for j in jobs(row["job_id"])):
            fail("job_id must be IDs separated by semicolons")
        key = (row["unit_id"], row["shot_id"], stage)
        if key in seen:
            fail(f"duplicate unit, shot and stage (also record {seen[key]})")
        seen[key] = i
    for unit in sorted({r["unit_id"] for r in rows}):
        here = [r for r in rows if r["unit_id"] == unit]
        state = {(r["shot_id"], r["stage"]): r["status"] for r in here}

        def done(stage, shot=""):
            return state.get((shot, stage)) == "approved"
        if done("lock"):
            open_retakes = [r for r in here if r["status"] == "retake"]
            if open_retakes:
                raise ValueError(f"{unit} — picture locked with {len(open_retakes)} open retakes")
            for shot in sorted({r["shot_id"] for r in here if r["shot_id"]}) or [""]:
                for stage in CHECKS:
                    if state.get((shot, stage)) not in ("approved", "omitted"):
                        raise ValueError(f"{unit} {shot or 'unit'} — {stage} must be approved before picture lock")
        if done("delivery"):
            if not done("lock"):
                raise ValueError(f"{unit} — delivery approved before picture lock")
            for r in here:
                if r["stage"] in ("sound", "colour") and r["status"] not in ("approved", "omitted"):
                    raise ValueError(f"{unit} — {r['stage']} must be approved before delivery")
        if done("publish") and not done("delivery"):
            raise ValueError(f"{unit} — published before the delivery check passed")
    return rows


def board(rows):
    """One line per unit: furthest approved stage, check sign-offs and open work."""
    lines = []
    for unit in sorted({r["unit_id"] for r in rows}, key=lambda u: min(i for i, r in enumerate(rows) if r["unit_id"] == u)):
        here = [r for r in rows if r["unit_id"] == unit]
        approved = [r["stage"] for r in here if r["status"] == "approved" and not r["shot_id"]]
        furthest = max(approved, key=STAGES.index) if approved else "nothing"
        shots = sorted({r["shot_id"] for r in here if r["shot_id"]})
        checks = [r for r in here if r["stage"] in CHECKS]
        signed = sum(r["status"] in ("approved", "omitted") for r in checks)
        counts = {s: sum(r["status"] == s for r in here) for s in ("retake", "review", "in-progress", "on-hold")}
        lines.append(f"{unit}: {furthest} approved; {len(shots)} shots; checks signed {signed}/{len(checks)}; "
                     f"{counts['retake']} retakes, {counts['review']} in review, "
                     f"{counts['in-progress']} in progress, {counts['on-hold']} on hold")
    return lines


def retakes(rows):
    """The retake sheet, highest priority first."""
    open_rows = sorted((r for r in rows if r["status"] == "retake"),
                       key=lambda r: (PRIORITIES.index(r["priority"]), r["unit_id"], r["shot_id"],
                                      STAGES.index(r["stage"])))
    return [f"{r['priority']:<7}{r['unit_id']} {r['shot_id'] or 'unit'} {r['stage']}: {r['fix']} — {r['notes']} "
            f"({r['owner']}, {r['updated_on']})" for r in open_rows]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", help="Tracker.csv for one project")
    parser.add_argument("--expect", metavar="PROJECT", help="project_id the tracker must belong to")
    parser.add_argument("--retakes", action="store_true", help="print the open retakes, highest priority first")
    args = parser.parse_args()
    try:
        rows = check(args.csv_file, args.expect)
    except (OSError, ValueError, csv.Error) as exc:
        print(f"Check failed — {exc}", file=sys.stderr)
        return 1
    print(f"Structure OK. {len(rows)} rows.")
    for line in board(rows):
        print("  " + line)
    if args.retakes:
        sheet = retakes(rows)
        print("Retakes:" if sheet else "No open retakes.")
        for line in sheet:
            print("  " + line)
    print("No picture, sound, rights, quote or spend was verified.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
