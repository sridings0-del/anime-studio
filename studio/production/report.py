"""Report production metrics from a project's tracker, its ledger and the tracker's git history.

Per unit: credits per finished second, paid jobs, retakes raised per finished minute,
checks passed first time and the oldest review still waiting. Reads only.
"""
import argparse
import csv
from datetime import date
from decimal import Decimal
import io
from pathlib import Path
import subprocess
import sys

import check_ledger
import check_tracker


def history(path):
    """Statuses at every commit that changed the tracker, oldest first, then the working copy."""
    path = Path(path).resolve()
    texts = []
    try:
        top = subprocess.run(["git", "-C", str(path.parent), "rev-parse", "--show-toplevel"],
                             capture_output=True, text=True, check=True).stdout.strip()
        rel = path.relative_to(Path(top).resolve()).as_posix()
        for commit in subprocess.run(["git", "-C", top, "log", "--format=%H", "--reverse", "--", rel],
                                     capture_output=True, text=True, check=True).stdout.split():
            shown = subprocess.run(["git", "-C", top, "show", f"{commit}:{rel}"], capture_output=True)
            if shown.returncode == 0:
                texts.append(shown.stdout.decode("utf-8-sig", "replace"))
    except (OSError, ValueError, subprocess.CalledProcessError):
        texts = []     # not in a git repository: the working copy is the only state
    texts.append(path.read_text(encoding="utf-8-sig"))
    states = []
    for text in texts:
        reader = csv.DictReader(io.StringIO(text))
        if reader.fieldnames == check_tracker.FIELDS:
            states.append({(r["unit_id"].strip(), r["shot_id"].strip(), r["stage"].strip()): r["status"].strip()
                           for r in reader if r["unit_id"]})
    return states


def raised(states):
    """How many times each row entered retake."""
    counts, previous = {}, {}
    for state in states:
        for key, status in state.items():
            if status == "retake" and previous.get(key) != "retake":
                counts[key] = counts.get(key, 0) + 1
        previous = state
    return counts


def report(tracker, ledger=None, seconds=None, today=None):
    rows = check_tracker.check(tracker)
    money = check_ledger.check(ledger, rows[0]["project_id"], tracker) if ledger else None
    counts, today, seconds = raised(history(tracker)), today or date.today(), seconds or {}
    units = list(dict.fromkeys(r["unit_id"] for r in rows))
    unknown = set(seconds) - set(units)
    if unknown:
        raise ValueError("no tracker rows for " + ", ".join(sorted(unknown)))
    out = []
    for unit in units:
        here = [r for r in rows if r["unit_id"] == unit]
        checks = [r for r in here if r["stage"] in check_tracker.CHECKS and r["status"] == "approved"]
        first = sum(not counts.get((unit, r["shot_id"], r["stage"])) for r in checks)
        waits = [(today - date.fromisoformat(r["updated_on"])).days for r in here if r["status"] == "review"]
        spend = money["units"].get(unit, Decimal(0)) if money else None
        length = seconds.get(unit)
        retakes = sum(n for (u, _, _), n in counts.items() if u == unit)
        out.append(dict(
            unit=unit,
            locked=any(r["stage"] == "lock" and r["status"] == "approved" for r in here),
            pilot_jobs=sum(len(check_tracker.jobs(r["job_id"])) for r in here if r["stage"] == "pilot"),
            take_jobs=sum(len(check_tracker.jobs(r["job_id"])) for r in here if r["stage"] == "generate"),
            spend=spend, seconds=length,
            credits_per_second=(spend / Decimal(str(length))).quantize(Decimal("0.01")) if spend is not None and length else None,
            retakes=retakes, retakes_per_minute=round(retakes * 60 / length, 2) if length else None,
            open_retakes=sum(r["status"] == "retake" for r in here),
            first_pass=(first, len(checks)), oldest_review_days=max(waits) if waits else None))
    return out


def seconds_arg(text):
    unit, sep, value = text.partition("=")
    try:
        length = float(value)
    except ValueError:
        length = 0
    if not sep or not unit or not length > 0:
        raise argparse.ArgumentTypeError("use UNIT=SECONDS, for example scene-1=39.4")
    return unit, length


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tracker", help="the project's Tracker.csv")
    parser.add_argument("--ledger", help="the project's Ledger.csv")
    parser.add_argument("--seconds", type=seconds_arg, action="append", default=[], metavar="UNIT=SECONDS",
                        help="finished length of a locked unit")
    args = parser.parse_args()
    try:
        lines = report(args.tracker, args.ledger, dict(args.seconds))
    except (OSError, ValueError, csv.Error) as exc:
        print(f"Report failed — {exc}", file=sys.stderr)
        return 1
    for m in lines:
        parts = [f"{m['unit']}{' (locked)' if m['locked'] else ''}:",
                 f"{m['pilot_jobs']} pilot and {m['take_jobs']} take jobs"]
        if m["spend"] is not None:
            parts.append(f"{m['spend']} credits net")
        if m["credits_per_second"] is not None:
            parts.append(f"{m['credits_per_second']} credits per finished second")
        parts.append(f"{m['retakes']} retakes raised" + (f" ({m['retakes_per_minute']} a minute)"
                                                           if m["retakes_per_minute"] is not None else ""))
        parts.append(f"{m['open_retakes']} open")
        parts.append(f"checks passed first time {m['first_pass'][0]}/{m['first_pass'][1]}")
        if m["oldest_review_days"] is not None:
            parts.append(f"oldest review waiting {m['oldest_review_days']} days")
        print(" ".join(parts[:1]) + " " + "; ".join(parts[1:]) + ".")
    print("Counts come from the tracker's committed history. Commit the tracker whenever a status changes.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
