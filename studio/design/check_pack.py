"""Check one design pack manifest: versions, locks and file fingerprints. No network or writes.

A row is one design item, such as a character turnaround, a prop view or a location plan.
A locked item is frozen: its file must still match the recorded SHA-256. With --ready,
every asset needs each required item locked, or waived with a reason, before paid shot work.
"""
import argparse
import csv
from datetime import date
import hashlib
from pathlib import Path, PurePosixPath, PureWindowsPath
import re
import sys

FIELDS = ("project_id asset_id kind item version status file sha256 model_ref "
          "approved_by approved_on notes").split()
REQUIRED = {"character": ("turnaround", "face", "hands"),
            "prop": ("views", "scale"),
            "location": ("board", "plan")}
STATUSES = ("draft", "locked", "waived", "superseded")
CURRENT = ("locked", "waived")
NAME = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]*\Z")
ITEM = re.compile(r"[a-z0-9][a-z0-9-]*\Z")
DIGEST = re.compile(r"[0-9a-f]{64}\Z")
PLACEHOLDERS = {"-", "?", "unknown", "todo", "tbd", "pending", "n/a", "none"}


def digest(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def given(value):
    return bool(value) and value.casefold() not in PLACEHOLDERS


def relative(value):
    """A portable path inside the project: relative, without a drive letter or URL."""
    return ("://" not in value and not PureWindowsPath(value).anchor
            and not PurePosixPath(value).is_absolute())


def check(path, expect=None):
    """Return the rows, the kind of each asset and the required items not yet locked or waived."""
    path = Path(path)
    with path.open("r", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        if reader.fieldnames != FIELDS:
            raise ValueError("use the exact Design-Pack.csv header")
        rows = list(reader)
    if not rows:
        raise ValueError("empty template, no design items to check")
    kinds, groups = {}, {}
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
            fail("use one project per design pack")
        if not NAME.match(row["asset_id"]):
            fail("asset_id must be letters, digits, - or _")
        if row["kind"] not in REQUIRED:
            fail("kind must be character, prop or location")
        if kinds.setdefault(row["asset_id"], row["kind"]) != row["kind"]:
            fail("use one kind per asset")
        if not ITEM.match(row["item"]):
            fail("item must be lower-case letters, digits or -")
        if not (row["version"].isascii() and row["version"].isdigit() and int(row["version"]) > 0):
            fail("version must be a whole number from 1")
        status = row["status"]
        if status not in STATUSES:
            fail("status must be draft, locked, waived or superseded")
        if row["file"] and not relative(row["file"]):
            fail("file must be a relative path inside the project")
        if row["sha256"] and not DIGEST.match(row["sha256"]):
            fail("sha256 must be 64 lower-case hex digits")
        if status in CURRENT:
            if not given(row["approved_by"]):
                fail(f"{status} items need approved_by")
            try:
                date.fromisoformat(row["approved_on"])
            except ValueError:
                fail(f"{status} items need approved_on as YYYY-MM-DD")
        if status == "locked":
            if not row["file"] or not row["sha256"]:
                fail("locked items need a file and its sha256")
            target = path.parent / row["file"]
            if not target.is_file():
                fail(f"locked file not found: {row['file']}")
            actual = digest(target)
            if actual != row["sha256"]:
                fail(f"locked file changed: {row['file']} is now {actual}")
        if status == "waived":
            if row["file"] or row["sha256"]:
                fail("waived items have no file")
            if not given(row["notes"]):
                fail("waived items need the reason in notes")
        versions = groups.setdefault((row["asset_id"], row["item"]), {})
        version = int(row["version"])
        if version in versions:
            fail("duplicate asset, item and version")
        versions[version] = status
    for (asset, item), versions in groups.items():
        label = f"{asset} {item}"
        current = [v for v, s in versions.items() if s in CURRENT]
        if len(current) > 1:
            raise ValueError(f"{label} — more than one locked or waived version")
        for version, status in sorted(versions.items()):
            if status == "superseded" and not any(v > version for v in versions):
                raise ValueError(f"{label} — version {version} is superseded but nothing newer exists")
            if current and version < current[0] and status != "superseded":
                raise ValueError(f"{label} — mark version {version} superseded, it is older than the current one")
            if current and version > current[0] and status != "draft":
                raise ValueError(f"{label} — only drafts may follow the current version")
    missing = [f"{asset} {item}" for asset, kind in kinds.items() for item in REQUIRED[kind]
               if not any(s in CURRENT for s in groups.get((asset, item), {}).values())]
    return rows, kinds, missing


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", nargs="?", help="Design-Pack.csv for one project")
    parser.add_argument("--expect", metavar="PROJECT", help="project_id the pack must belong to")
    parser.add_argument("--ready", action="store_true", help="fail unless every required item is locked or waived")
    parser.add_argument("--digest", nargs="+", metavar="FILE", help="print SHA-256 digests for new rows, then stop")
    args = parser.parse_args()
    if args.digest:
        try:
            for name in args.digest:
                print(f"{digest(name)}  {name}")
        except OSError as exc:
            print(f"Check failed — {exc}", file=sys.stderr)
            return 1
        return 0
    if not args.csv_file:
        parser.error("give a Design-Pack.csv")
    try:
        rows, kinds, missing = check(args.csv_file, args.expect)
    except (OSError, ValueError, csv.Error) as exc:
        print(f"Check failed — {exc}", file=sys.stderr)
        return 1
    count = {s: sum(r["status"] == s for r in rows) for s in STATUSES}
    print(f"Structure OK. {len(kinds)} assets; {count['locked']} locked, {count['waived']} waived, "
          f"{count['draft']} draft and {count['superseded']} superseded items. Every locked file matches.")
    if missing:
        print("Not ready for paid shot work. Lock or waive: " + "; ".join(missing) + ".")
    else:
        print("Every required item is locked or waived.")
    print("No likeness, rights, prompt or spend was verified.")
    return 1 if args.ready and missing else 0


if __name__ == "__main__":
    sys.exit(main())
