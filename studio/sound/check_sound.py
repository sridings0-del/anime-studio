"""Check a project's voice sheet or music menu. No network or writes.

The voice sheet gives every line and vocalisation its character, emotion, intensity and
context. The music menu orders each cue by its use and feeling, and records its source
and rights. Statuses show what is approved, recorded, placed or cut.
"""
import argparse
import csv
from pathlib import Path, PurePosixPath, PureWindowsPath
import re
import sys

VOICE = "project_id unit_id line_id character kind text emotion intensity context direction status take notes".split()
MUSIC = "project_id cue_id use feeling length sync motif source rights status file notes".split()
KINDS = ("line", "shout", "breath", "effort", "reaction")
VOICE_STATUS = ("draft", "approved", "recorded", "selected", "cut")
MUSIC_STATUS = ("draft", "ordered", "demo", "approved", "placed", "cut")
SOURCES = ("original", "licensed", "library", "generated", "supplied")
NAME = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]*\Z")
LENGTH = re.compile(r"\d+(\.\d+)?(-\d+(\.\d+)?)?\Z")
PLACEHOLDERS = {"-", "?", "unknown", "todo", "tbd", "pending", "n/a", "none"}


def given(value):
    return bool(value) and value.casefold() not in PLACEHOLDERS


def rows_of(path, fields, label):
    with Path(path).open("r", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        if reader.fieldnames != fields:
            raise ValueError(f"use the exact {label} header")
        rows = list(reader)
    if not rows:
        raise ValueError(f"empty {label}, nothing to check")
    project = None
    for i, row in enumerate(rows, 2):
        if None in row or None in row.values():
            raise ValueError(f"record {i} — wrong number of columns")
        for key in row:
            row[key] = row[key].strip()
        if project is None:
            project = row["project_id"]
            if not given(project):
                raise ValueError(f"record {i} — missing project_id")
        elif row["project_id"] != project:
            raise ValueError(f"record {i} — use one project per sheet")
    return rows


def check_voice(path):
    rows, seen = rows_of(path, VOICE, "Voice-Sheet.csv"), set()
    for i, row in enumerate(rows, 2):
        def fail(msg):
            raise ValueError(f"record {i} — {msg}")
        key = (row["unit_id"], row["line_id"])
        if not NAME.match(row["unit_id"]) or not NAME.match(row["line_id"]) or key in seen:
            fail("unit_id and line_id must be unique letters, digits, - or _")
        seen.add(key)
        if not given(row["character"]):
            fail("name the character")
        if row["kind"] not in KINDS:
            fail("kind must be line, shout, breath, effort or reaction")
        if not given(row["text"]) or not given(row["emotion"]):
            fail("give the words or the sound, and the emotion")
        if row["intensity"] not in ("1", "2", "3", "4", "5"):
            fail("intensity must be 1 to 5")
        if row["kind"] == "line" and not given(row["context"]):
            fail("spoken lines need the context: what just happened and why it is said")
        if row["status"] not in VOICE_STATUS:
            fail("status must be draft, approved, recorded, selected or cut")
        if row["status"] == "selected" and not given(row["take"]):
            fail("selected lines need the take or job ID")
        if row["status"] == "cut" and not given(row["notes"]):
            fail("cut lines need the reason in notes")
    return rows


def check_music(path):
    rows, seen = rows_of(path, MUSIC, "Music-Menu.csv"), set()
    cues = {r["cue_id"] for r in rows}
    for i, row in enumerate(rows, 2):
        def fail(msg):
            raise ValueError(f"record {i} — {msg}")
        if not NAME.match(row["cue_id"]) or row["cue_id"] in seen:
            fail("cue_id must be unique letters, digits, - or _")
        seen.add(row["cue_id"])
        if not given(row["use"]) or not given(row["feeling"]):
            fail("give where the cue plays and the feeling it needs")
        if not LENGTH.match(row["length"]):
            fail("length is seconds, or a range such as 40-60")
        if row["motif"] and row["motif"] not in cues:
            fail("motif must name another cue on the menu")
        if row["source"] not in SOURCES:
            fail("source must be original, licensed, library, generated or supplied")
        if not given(row["rights"]):
            fail("record the rights: who made it and under which licence or terms")
        if row["status"] not in MUSIC_STATUS:
            fail("status must be draft, ordered, demo, approved, placed or cut")
        if row["status"] in ("demo", "approved", "placed"):
            name = row["file"]
            if not name or "://" in name or PureWindowsPath(name).anchor or PurePosixPath(name).is_absolute():
                fail(f"{row['status']} cues need the audio file as a relative path")
        if row["status"] == "cut" and not given(row["notes"]):
            fail("cut cues need the reason in notes")
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sheet", choices=("voice", "music"))
    parser.add_argument("csv_file")
    args = parser.parse_args()
    try:
        rows = (check_voice if args.sheet == "voice" else check_music)(args.csv_file)
    except (OSError, ValueError, csv.Error) as exc:
        print(f"Check failed — {exc}", file=sys.stderr)
        return 1
    statuses = VOICE_STATUS if args.sheet == "voice" else MUSIC_STATUS
    counts = ", ".join(f"{sum(r['status'] == s for r in rows)} {s}" for s in statuses)
    print(f"Structure OK. {len(rows)} {'lines' if args.sheet == 'voice' else 'cues'}: {counts}.")
    print("No performance, mix, licence or spend was verified.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
