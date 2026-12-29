"""Check one credit ledger: quotes, approvals, spend, refunds and balances. No network or writes.

Every paid run needs an approved quote before it starts. Net spend against an approval
(spend less its refunds) can't exceed what was approved, refunds can't exceed what was
spent, and each observed balance must match the entries since the previous one.
"""
import argparse
import csv
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path
import re
import sys

import check_tracker

FIELDS = "project_id entry_id date kind credits unit_id shot_id job_id ref by evidence notes".split()
KINDS = ("quote", "approval", "spend", "refund", "top-up", "balance")
NAME = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]*\Z")
CENT = Decimal("0.01")
given = check_tracker.given


def amount(value):
    try:
        x = Decimal(value)
    except InvalidOperation:
        raise ValueError("credits must be a number") from None
    if not x.is_finite() or x < 0 or x != x.quantize(CENT):
        raise ValueError("credits must be zero or more, with at most two decimals")
    return x


def check(path, expect=None, tracker=None):
    """Return the entries and totals. Raise ValueError at the first broken rule."""
    with Path(path).open("r", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        if reader.fieldnames != FIELDS:
            raise ValueError("use the exact Ledger.csv header")
        rows = list(reader)
    if not rows:
        raise ValueError("empty template, no entries to check")
    tracked = None
    if tracker is not None:
        tracked = {}
        for r in check_tracker.check(tracker, expect):
            tracked.setdefault(r["unit_id"], set()).update(check_tracker.jobs(r["job_id"]))
    entries, used, balance, observed, last = {}, {}, None, [], None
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
            fail("use one project per ledger")
        if not NAME.match(row["entry_id"]) or row["entry_id"] in entries:
            fail("entry_id must be unique letters, digits, - or _")
        try:
            day = date.fromisoformat(row["date"])
            credits = amount(row["credits"])
        except ValueError as exc:
            fail(str(exc))
        if last is not None and day < last:
            fail("keep entries in date order")
        last = day
        kind = row["kind"]
        if kind not in KINDS:
            fail("kind must be quote, approval, spend, refund, top-up or balance")
        if kind in ("quote", "approval", "spend", "top-up") and not given(row["by"]):
            fail(f"{kind} entries need by")
        if kind in ("approval", "refund", "top-up", "balance") and not given(row["evidence"]):
            fail(f"{kind} entries need evidence")
        source = entries.get(row["ref"])
        wanted = {"approval": "quote", "spend": "approval", "refund": "spend"}.get(kind)
        if wanted:
            if source is None or source["kind"] != wanted:
                fail(f"{kind} entries refer to an earlier {wanted} in ref")
            if row["unit_id"] and row["unit_id"] != source["unit_id"]:
                fail(f"unit differs from the {wanted}")
            row["unit_id"] = source["unit_id"]
            total = used.get(row["ref"], Decimal(0)) + credits
            if total > source["credits"]:
                fail({"approval": "approvals exceed the quote", "spend": "spend exceeds the approval",
                      "refund": "refunds exceed the spend"}[kind])
            used[row["ref"]] = total
            if kind == "refund":  # a refunded job gives its credits back to the approval it spent
                used[source["ref"]] -= credits
        elif row["ref"]:
            fail(f"{kind} entries take no ref")
        if kind == "quote":
            if not NAME.match(row["unit_id"]):
                fail("quotes need the unit_id")
            if not given(row["notes"]):
                fail("quotes need the basis in notes, for example takes, seconds and rate")
        if kind == "spend":
            ids = check_tracker.jobs(row["job_id"])
            if not ids or any(not NAME.match(j) for j in ids):
                fail("spend needs the job IDs, separated by semicolons")
            if tracked is not None and not set(ids) <= tracked.get(row["unit_id"], set()):
                fail("spend job IDs are missing from the tracker for this unit")
        elif kind != "refund" and row["job_id"]:
            fail(f"{kind} entries take no job_id")
        if kind == "refund" and not given(row["notes"]):
            fail("refunds need the reason in notes")
        if kind == "balance":
            if balance is not None and balance != credits:
                fail(f"observed balance {credits} differs from the ledger's {balance}; find the missing entries")
            balance = credits
            observed.append(row["date"])
        elif balance is not None:
            balance += {"spend": -credits, "refund": credits, "top-up": credits}.get(kind, Decimal(0))
        row["credits"] = credits
        entries[row["entry_id"]] = row
    totals = {k: sum((r["credits"] for r in entries.values() if r["kind"] == k), Decimal(0))
              for k in ("quote", "approval", "spend", "refund")}
    units = {}
    for r in entries.values():
        if r["kind"] in ("spend", "refund"):
            units[r["unit_id"]] = units.get(r["unit_id"], Decimal(0)) + (r["credits"] if r["kind"] == "spend"
                                                                         else -r["credits"])
    return dict(entries=list(entries.values()), totals=totals, units=units, balance=balance, observed=observed)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", help="Ledger.csv for one project")
    parser.add_argument("--expect", metavar="PROJECT", help="project_id the ledger must belong to")
    parser.add_argument("--tracker", help="the project's Tracker.csv; every spent job must appear in it")
    args = parser.parse_args()
    try:
        result = check(args.csv_file, args.expect, args.tracker)
    except (OSError, ValueError, csv.Error) as exc:
        print(f"Check failed — {exc}", file=sys.stderr)
        return 1
    t = result["totals"]
    print(f"Structure OK. {len(result['entries'])} entries. Quoted {t['quote']}, approved {t['approval']}, "
          f"spent {t['spend']}, refunded {t['refund']}, net spend {t['spend'] - t['refund']} credits.")
    for unit, net in result["units"].items():
        print(f"  {unit}: net spend {net}")
    if result["balance"] is None:
        print("No observed balance yet. Record one from the provider to start reconciling.")
    else:
        print(f"Balance {result['balance']} credits after the last entry; reconciled with "
              f"{len(result['observed'])} observed balances, the last on {result['observed'][-1]}.")
    print("A recorded approval covers only its quote. It never authorises new work.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
