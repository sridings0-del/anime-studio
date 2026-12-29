"""Check timing and continuity references in one VFX cue CSV. No network or writes."""
import argparse
import csv
from fractions import Fraction
from pathlib import Path
import sys

FIELDS = ("project_id unit_id revision source_step picture_id basis fps "
          "event_id cue_id shot_id role method start peak end source action "
          "protect exit_state carry_to sound_id evidence").split()
ROLES = "impact ability environment motion secondary destruction atmosphere compositing".split()
METHODS = "base post mixed".split()


def nonnegative(value):
    if not value.isascii() or not value.isdigit():
        raise ValueError("supply a non-negative whole frame number")
    return int(value)


def check(path, total=None, expect=None, cuts=None):
    with Path(path).open("r", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        if reader.fieldnames != FIELDS:
            raise ValueError("use the exact VFX-Cues.csv header")
        data = list(reader)
    if not data:
        raise ValueError("empty template, no cues to validate")
    ids = {}
    next_ids = set()
    shots = {}
    for i, row in enumerate(data, 2):
        def fail(msg):
            raise ValueError(f"record {i} — {msg}")
        if None in row or None in row.values():
            fail("wrong number of columns")
        for key, val in row.items():
            val = val.strip()
            row[key] = val
            if not val and key not in ('carry_to', 'sound_id'):
                fail(f"missing {key}")
        identity = tuple(row[k] for k in FIELDS[:7])
        if i == 2:
            first = identity
            if expect and list(expect) != list(first):
                fail("expected project, unit, revision, source, picture, basis or fps differs")
            try:
                rate = Fraction(row['fps'])
            except (ValueError, ZeroDivisionError):
                fail("invalid fps")
            if rate <= 0:
                fail("fps must be positive")
        elif identity != first:
            fail("use one project, unit, revision, source, picture, basis and fps per file")
        if row["basis"] not in ('planned', 'observed'):
            fail("basis must be planned or observed")
        if row['basis'] == 'observed' and row['evidence'].casefold() in (
                'pending', 'planned', 'unknown', 'untested', 'none', 'n/a', '-'):
            fail("observations need a real evidence reference")
        if row['role'] not in ROLES or row['method'] not in METHODS:
            fail("unknown role or method")
        if row['cue_id'] in ids:
            fail("duplicate cue_id")
        ids[row['cue_id']] = row
        try:
            a, b, c = (nonnegative(row[k]) for k in ('start','peak','end'))
        except ValueError as exc:
            fail(str(exc))
        if not (a <= b <= c) or (total is not None and c >= total):
            fail("start, peak, end out of order or outside picture")
        u, v = shots.get(row['shot_id'], (a, c))
        shots[row['shot_id']] = (min(u, a), max(v, c))
    if cuts is not None:
        boundaries = {}
        for spec in cuts:
            label, eq, raw = spec.partition('=')
            if not label or not eq or label in boundaries:
                raise ValueError("cut list needs unique SHOT=FIRST_FRAME entries")
            pos = nonnegative(raw)
            if total is not None and pos >= total:
                raise ValueError("cut after picture")
            if (not boundaries and pos != 0) or (boundaries and pos <= max(boundaries.values())):
                raise ValueError("start cut list at zero and increase in order")
            boundaries[label] = pos
        for label, (lo, hi) in shots.items():
            if label not in boundaries or lo < boundaries[label]:
                raise ValueError(f"{label} — unknown shot or cue begins too early")
            if any(boundaries[label] < p <= hi for p in boundaries.values()):
                raise ValueError(f"{label} — cue extends across cut")
    ordered = sorted(shots.items(), key=lambda item: item[1][0])
    for (old, (_, end)), (new, (start, _)) in zip(ordered, ordered[1:]):
        if end >= start:
            raise ValueError(f"overlapping shot ranges {old} and {new}, split cues at cuts")
    for key, row in ids.items():
        target = row['carry_to']
        if not target:
            continue
        if target not in ids or target in next_ids:
            raise ValueError(f"{key} — missing or multiply referenced continuation {target}")
        nxt = ids[target]
        if (row['role'] != nxt['role'] or row['event_id'] != nxt['event_id']
                or row['shot_id'] == nxt['shot_id']
                or int(row['end']) + 1 != int(nxt['start'])):
            raise ValueError(f"{key} — continuation must match role, event and next frame in a new shot")
        next_ids.add(target)
    return data, rate


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('csv_file')
    parser.add_argument('--total-frames', type=nonnegative)
    parser.add_argument('--expect', nargs=7, metavar=('PROJECT','UNIT','REV','SOURCE','PICTURE','BASIS','FPS'))
    parser.add_argument('--cuts', nargs='+', metavar='SHOT=FIRST_FRAME',
                        help='include every shot in order starting at zero')
    parser.add_argument('--film-offset', type=nonnegative, help="print peak frame numbers in a same-rate, unretimed edit")
    args = parser.parse_args()
    try:
        rows, rate = check(args.csv_file, args.total_frames, args.expect, args.cuts)
    except (OSError, ValueError, csv.Error) as exc:
        print(f"Check failed — {exc}", file=sys.stderr)
        return 1
    print(f"Structure OK. {len(rows)} {rows[0]['basis']} cues, {len(set(r['event_id'] for r in rows))} events at {rate} fps.")
    if args.film_offset is not None:
        for r in sorted(rows, key=lambda r: int(r['peak'])):
            p = args.film_offset + int(r['peak'])
            print(f"{r['cue_id']}  film frame {p}  {float(p/rate):.3f}s")
    print('No picture, audio, rights, approval or creative decision was verified.')
    return 0


if __name__ == "__main__":
    sys.exit(main())
