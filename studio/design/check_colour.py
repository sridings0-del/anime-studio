"""Check a colour design and colour script, and measure picture against them. No network.

Colour design rows set measurable targets for each lighting: the grade (lightness,
contrast, chroma, warmth and tint in CIELAB) and the colours of key parts such as hair
or a coat. The colour script gives every shot its lighting and intent. The check measures
the actual frames, the joins between shots and any sampled parts. It writes only --out.
"""
import argparse
import csv
from datetime import date
import hashlib
import json
import math
from pathlib import Path
import re
import sys

import numpy as np

SCHEMA = "colour-check/v1"
DESIGN = "project_id revision lighting target value tolerance status source approved_by approved_on".split()
SCRIPT = "project_id unit_id revision shot_id first last lighting intent".split()
SAMPLES = "project_id unit_id revision frame x y target".split()
GRADE = {"lightness": (0, 100), "contrast": (0, 100), "chroma": (0, 200), "warmth": (-128, 128), "tint": (-128, 128)}
NAME = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]*\Z")
PART = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]*\.[A-Za-z0-9][A-Za-z0-9_-]*\Z")
HEX = re.compile(r"#[0-9A-Fa-f]{6}\Z")
PLACEHOLDERS = {"-", "?", "unknown", "todo", "tbd", "pending", "n/a", "none"}
WIDTH = 320       # analysis width for grade statistics
PATCH = 2         # a sample is the median of a 5 x 5 patch


def given(value):
    return bool(value) and value.casefold() not in PLACEHOLDERS


def number(value, low, high, label):
    try:
        x = float(value)
    except ValueError:
        raise ValueError(f"{label} must be a number") from None
    if not math.isfinite(x) or not low <= x <= high:
        raise ValueError(f"{label} must be between {low} and {high}")
    return x


def whole(value, label):
    if not (value.isascii() and value.isdigit()):
        raise ValueError(f"{label} must be a whole number from 0")
    return int(value)


def read_rows(path, fields, label):
    with Path(path).open("r", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        if reader.fieldnames != fields:
            raise ValueError(f"use the exact {label} header")
        rows = list(reader)
    if not rows:
        raise ValueError(f"empty {label}, nothing to check")
    for i, row in enumerate(rows, 2):
        if None in row or None in row.values():
            raise ValueError(f"{label} record {i} — wrong number of columns")
        for key in row:
            row[key] = row[key].strip()
    return rows


def target_value(target, value):
    if target in GRADE:
        return number(value, *GRADE[target], target)
    if PART.match(target):
        if not HEX.match(value):
            raise ValueError("part colours must be #RRGGBB")
        return value.upper()
    raise ValueError("target must be lightness, contrast, chroma, warmth, tint or ASSET.part")


def read_design(path):
    """Return the project, the colour design revision and the targets for each lighting."""
    lightings, ident = {}, None
    for i, row in enumerate(read_rows(path, DESIGN, "Colour-Design.csv"), 2):
        def fail(msg):
            raise ValueError(f"Colour-Design.csv record {i} — {msg}")
        here = (row["project_id"], row["revision"])
        if ident is None:
            if not all(given(v) for v in here):
                fail("missing project_id or revision")
            ident = here
        elif here != ident:
            fail("use one project and revision per colour design")
        if not NAME.match(row["lighting"]):
            fail("lighting must be letters, digits, - or _")
        try:
            value = target_value(row["target"], row["value"])
            tolerance = number(row["tolerance"], 0, 100, "tolerance")
        except ValueError as exc:
            fail(str(exc))
        if tolerance <= 0:
            fail("tolerance must be above zero")
        if row["status"] not in ("draft", "locked"):
            fail("status must be draft or locked")
        if not given(row["source"]):
            fail("give the source of the value")
        if row["status"] == "locked":
            if not given(row["approved_by"]):
                fail("locked targets need approved_by")
            try:
                date.fromisoformat(row["approved_on"])
            except ValueError:
                fail("locked targets need approved_on as YYYY-MM-DD")
        targets = lightings.setdefault(row["lighting"], {})
        if row["target"] in targets:
            fail("duplicate lighting and target")
        targets[row["target"]] = dict(value=value, tolerance=tolerance, status=row["status"])
    return dict(project_id=ident[0], revision=ident[1], lightings=lightings)


def read_script(path, design, total=None):
    """Return the unit identity and shots. Shots run in order from frame 0 without gaps."""
    shots, ident, following = [], None, 0
    for i, row in enumerate(read_rows(path, SCRIPT, "Colour-Script.csv"), 2):
        def fail(msg):
            raise ValueError(f"Colour-Script.csv record {i} — {msg}")
        here = (row["project_id"], row["unit_id"], row["revision"])
        if ident is None:
            if not all(given(v) for v in here):
                fail("missing project_id, unit_id or revision")
            if row["project_id"] != design["project_id"]:
                fail("project differs from the colour design")
            ident = here
        elif here != ident:
            fail("use one project, unit and revision per colour script")
        if not NAME.match(row["shot_id"]) or any(s["shot_id"] == row["shot_id"] for s in shots):
            fail("shot_id must be unique letters, digits, - or _")
        try:
            first, last = whole(row["first"], "first"), whole(row["last"], "last")
        except ValueError as exc:
            fail(str(exc))
        if first != following or last < first:
            fail("shots must run in order from frame 0 without gaps or overlaps")
        following = last + 1
        targets = design["lightings"].get(row["lighting"])
        if targets is None:
            fail("lighting is missing from the colour design")
        if not GRADE.keys() & targets.keys():
            fail("lighting has no grade targets in the colour design")
        if not given(row["intent"]):
            fail("give the colour intent for the shot")
        shots.append(dict(shot_id=row["shot_id"], first=first, last=last, lighting=row["lighting"],
                          intent=row["intent"]))
    if total is not None and following != total:
        raise ValueError(f"the colour script covers {following} frames but the picture has {total}")
    return dict(project_id=ident[0], unit_id=ident[1], revision=ident[2], shots=shots)


def read_samples(path, script, design):
    """Return part samples. Each names a part colour defined for its shot's lighting."""
    out = []
    for i, row in enumerate(read_rows(path, SAMPLES, "Colour-Samples.csv"), 2):
        def fail(msg):
            raise ValueError(f"Colour-Samples.csv record {i} — {msg}")
        if (row["project_id"], row["unit_id"], row["revision"]) != (
                script["project_id"], script["unit_id"], script["revision"]):
            fail("project, unit or revision differs from the colour script")
        try:
            frame, x, y = (whole(row[k], k) for k in ("frame", "x", "y"))
        except ValueError as exc:
            fail(str(exc))
        shot = next((s for s in script["shots"] if s["first"] <= frame <= s["last"]), None)
        if shot is None:
            fail("frame is outside the colour script")
        if not PART.match(row["target"]) or row["target"] not in design["lightings"][shot["lighting"]]:
            fail(f"target is not a part colour for {shot['lighting']}")
        out.append(dict(frame=frame, x=x, y=y, target=row["target"], shot_id=shot["shot_id"],
                        lighting=shot["lighting"]))
    return out


# Colour measurement ------------------------------------------------------------------------

def _linear():
    v = np.arange(256) / 255.0
    return np.where(v <= 0.04045, v / 12.92, ((v + 0.055) / 1.055) ** 2.4).astype(np.float32)


LINEAR = _linear()
SRGB_TO_XYZ = np.array([[0.4124564, 0.3575761, 0.1804375],
                        [0.2126729, 0.7151522, 0.0721750],
                        [0.0193339, 0.1191920, 0.9503041]])
WHITE = SRGB_TO_XYZ.sum(axis=1)   # D65 white for this matrix, so white maps to L* 100, a* 0, b* 0


def lab_from_linear(rgb):
    """CIELAB (D65) from linear sRGB values in R, G, B order."""
    xyz = np.asarray(rgb, np.float64) @ SRGB_TO_XYZ.T / WHITE
    f = np.where(xyz > (6 / 29) ** 3, np.cbrt(xyz), xyz / (3 * (6 / 29) ** 2) + 4 / 29)
    return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], axis=-1)


def lab_from_hex(value):
    return lab_from_linear(LINEAR[[int(value[i:i + 2], 16) for i in (1, 3, 5)]])


def delta_e(lab1, lab2):
    """CIEDE2000 colour difference with kL = kC = kH = 1 (Sharma, Wu and Dalal, 2005)."""
    (l1, a1, b1), (l2, a2, b2) = (map(float, lab1), map(float, lab2))
    c7 = ((math.hypot(a1, b1) + math.hypot(a2, b2)) / 2) ** 7
    g = 0.5 * (1 - math.sqrt(c7 / (c7 + 25 ** 7)))
    a1, a2 = (1 + g) * a1, (1 + g) * a2
    c1, c2 = math.hypot(a1, b1), math.hypot(a2, b2)
    h1 = math.degrees(math.atan2(b1, a1)) % 360 if c1 else 0.0
    h2 = math.degrees(math.atan2(b2, a2)) % 360 if c2 else 0.0
    dl, dc = l2 - l1, c2 - c1
    if c1 * c2 == 0:
        dh, hbar = 0.0, h1 + h2
    else:
        dh = h2 - h1
        dh -= 360 if dh > 180 else -360 if dh < -180 else 0
        hbar = (h1 + h2) / 2 if abs(h1 - h2) <= 180 else (h1 + h2 + 360) / 2 if h1 + h2 < 360 else (h1 + h2 - 360) / 2
    dh = 2 * math.sqrt(c1 * c2) * math.sin(math.radians(dh / 2))
    lbar, cbar = (l1 + l2) / 2, (c1 + c2) / 2
    t = (1 - 0.17 * math.cos(math.radians(hbar - 30)) + 0.24 * math.cos(math.radians(2 * hbar))
         + 0.32 * math.cos(math.radians(3 * hbar + 6)) - 0.20 * math.cos(math.radians(4 * hbar - 63)))
    sl = 1 + 0.015 * (lbar - 50) ** 2 / math.sqrt(20 + (lbar - 50) ** 2)
    sc, sh = 1 + 0.045 * cbar, 1 + 0.015 * cbar * t
    rt = -math.sin(math.radians(60 * math.exp(-((hbar - 275) / 25) ** 2))) * 2 * math.sqrt(cbar ** 7 / (cbar ** 7 + 25 ** 7))
    return math.sqrt((dl / sl) ** 2 + (dc / sc) ** 2 + (dh / sh) ** 2 + rt * (dc / sc) * (dh / sh))


def grade(bgr):
    """Lightness, contrast, chroma, warmth and tint of one 8-bit BGR frame, in GRADE order."""
    import cv2
    h, w = bgr.shape[:2]
    lin = LINEAR[bgr]
    if w > WIDTH:
        lin = cv2.resize(lin, (WIDTH, max(1, round(h * WIDTH / w))), interpolation=cv2.INTER_AREA)
    lab = lab_from_linear(lin[..., ::-1]).reshape(-1, 3)
    p5, p50, p95 = np.percentile(lab[:, 0], [5, 50, 95])
    return np.array([p50, p95 - p5, np.median(np.hypot(lab[:, 1], lab[:, 2])), np.median(lab[:, 2]),
                     np.median(lab[:, 1])])


def sample(bgr, x, y):
    """The median sRGB colour of the patch around (x, y), as #RRGGBB."""
    h, w = bgr.shape[:2]
    if not (x < w and y < h):
        raise ValueError(f"sample point {x},{y} is outside the {w}x{h} picture")
    patch = bgr[max(0, y - PATCH):y + PATCH + 1, max(0, x - PATCH):x + PATCH + 1].reshape(-1, 3)
    b, g, r = (int(np.median(patch[:, c])) for c in range(3))
    return f"#{r:02X}{g:02X}{b:02X}"


def frames(path):
    import cv2
    cap = cv2.VideoCapture(str(path))
    if not cap.isOpened():
        raise ValueError("OpenCV cannot open the video")
    fps = float(cap.get(cv2.CAP_PROP_FPS) or 0)

    def read():
        try:
            while True:
                ok, frame = cap.read()
                if not ok:
                    return
                yield frame
        finally:
            cap.release()
    return fps, read()


def scan(path, points=()):
    """Grade statistics for every frame, and the colour at each (frame, x, y) point."""
    fps, stream = frames(path)
    wanted, stats, found = {}, [], {}
    for point in points:
        wanted.setdefault(point[0], []).append(point)
    for index, bgr in enumerate(stream):
        stats.append(grade(bgr))
        for point in wanted.get(index, ()):
            found[point] = sample(bgr, point[1], point[2])
    if not stats:
        raise ValueError("No decodable frames")
    return fps, np.vstack(stats), found


def compare(names, values, targets, drafts, lighting):
    rows = []
    for name, value in zip(names, values):
        t = targets.get(name)
        if t is None:
            continue
        if t["status"] != "locked":
            drafts.add(f"{lighting} {name}")
        rows.append(dict(target=name, measured=round(float(value), 2), expected=t["value"],
                         tolerance=t["tolerance"], ok=abs(float(value) - t["value"]) <= t["tolerance"]))
    return rows


def measure(video, design, script, samples=()):
    """Measure every shot, each join between shots in the same lighting, and each part sample."""
    fps, stats, found = scan(video, [(s["frame"], s["x"], s["y"]) for s in samples])
    covered = script["shots"][-1]["last"] + 1
    if covered != len(stats):
        raise ValueError(f"the colour script covers {covered} frames but the picture has {len(stats)}")
    names, drafts, edge = list(GRADE), set(), max(1, round(fps / 4)) if fps else 1
    shots = []
    for s in script["shots"]:
        values = np.median(stats[s["first"]:s["last"] + 1], axis=0)
        shots.append(dict(shot_id=s["shot_id"], first=s["first"], last=s["last"], lighting=s["lighting"],
                          checks=compare(names, values, design["lightings"][s["lighting"]], drafts, s["lighting"])))
    joins = []
    for a, b in zip(script["shots"], script["shots"][1:]):
        join = dict(out=a["shot_id"], into=b["shot_id"], change=a["lighting"] != b["lighting"], checks=[])
        if not join["change"]:
            before = np.median(stats[max(a["first"], a["last"] - edge + 1):a["last"] + 1], axis=0)
            after = np.median(stats[b["first"]:min(b["last"], b["first"] + edge - 1) + 1], axis=0)
            for name, x, y in zip(names, before, after):
                t = design["lightings"][a["lighting"]].get(name)
                if t is not None:
                    join["checks"].append(dict(target=name, before=round(float(x), 2), after=round(float(y), 2),
                                               difference=round(float(y - x), 2), tolerance=t["tolerance"],
                                               ok=abs(float(y - x)) <= t["tolerance"]))
        joins.append(join)
    points = []
    for s in samples:
        key = (s["frame"], s["x"], s["y"])
        if key not in found:
            raise ValueError(f"sample frame {s['frame']} is beyond the picture")
        t = design["lightings"][s["lighting"]][s["target"]]
        if t["status"] != "locked":
            drafts.add(f"{s['lighting']} {s['target']}")
        difference = delta_e(lab_from_hex(found[key]), lab_from_hex(t["value"]))
        points.append(dict(frame=s["frame"], x=s["x"], y=s["y"], target=s["target"], measured=found[key],
                           expected=t["value"], delta_e=round(difference, 2), tolerance=t["tolerance"],
                           ok=difference <= t["tolerance"]))
    failed = (any(not c["ok"] for x in shots + joins for c in x["checks"]) or any(not p["ok"] for p in points))
    return dict(fps=round(fps, 3), frames=len(stats), shots=shots, joins=joins, samples=points,
                drafts=sorted(drafts), result="REWORK" if failed else "HOLD" if drafts else "PASS")


# Command line ------------------------------------------------------------------------------

def fingerprint(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return dict(name=Path(path).name, sha256=h.hexdigest())


def frame_range(text):
    first, sep, last = text.partition("-")
    if not sep:
        raise argparse.ArgumentTypeError("use FIRST-LAST")
    try:
        a, b = whole(first, "first"), whole(last, "last")
    except ValueError as exc:
        raise argparse.ArgumentTypeError(str(exc)) from None
    if b < a:
        raise argparse.ArgumentTypeError("last frame before first")
    return a, b


def point(text):
    frame, sep, rest = text.partition(":")
    x, comma, y = rest.partition(",")
    try:
        if not sep or not comma:
            raise ValueError("use FRAME:X,Y")
        return whole(frame, "frame"), whole(x, "x"), whole(y, "y")
    except ValueError as exc:
        raise argparse.ArgumentTypeError(str(exc)) from None


def report(record, video):
    lines = [f"Colour check: {Path(video).name}, {record['frames']} frames at {record['fps']} fps, "
             f"colour design {record['colour_revision']}"]

    def mark(c):
        return "ok" if c["ok"] else f"FAIL (target {c['expected']} +/- {c['tolerance']})"
    for s in record["shots"]:
        lines.append(f"  {s['shot_id']} frames {s['first']}-{s['last']} {s['lighting']}: "
                     + ", ".join(f"{c['target']} {c['measured']} {mark(c)}" for c in s["checks"]))
    for j in record["joins"]:
        if j["change"]:
            lines.append(f"  join {j['out']} > {j['into']}: lighting changes, not compared")
        else:
            lines.append(f"  join {j['out']} > {j['into']}: " + ", ".join(
                f"{c['target']} {c['difference']:+} {'ok' if c['ok'] else 'FAIL (tolerance ' + str(c['tolerance']) + ')'}"
                for c in j["checks"]))
    for p in record["samples"]:
        lines.append(f"  sample frame {p['frame']} at {p['x']},{p['y']} {p['target']}: {p['measured']} vs "
                     f"{p['expected']}, delta E {p['delta_e']} {'ok' if p['ok'] else 'FAIL'} (limit {p['tolerance']})")
    if record["drafts"]:
        lines.append("  Draft targets, not yet locked: " + "; ".join(record["drafts"]) + ".")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    one = sub.add_parser("design", help="Check a Colour-Design.csv")
    one.add_argument("design")
    two = sub.add_parser("script", help="Check a Colour-Script.csv against its colour design")
    two.add_argument("script")
    two.add_argument("--design", required=True)
    two.add_argument("--total-frames", type=int)
    three = sub.add_parser("measure", help="Print grade values and sample colours from approved frames")
    three.add_argument("video")
    three.add_argument("--frames", type=frame_range, help="FIRST-LAST, inclusive; default the whole picture")
    three.add_argument("--point", type=point, action="append", default=[], metavar="FRAME:X,Y")
    four = sub.add_parser("check", help="Measure a picture against its colour script and design")
    four.add_argument("video")
    four.add_argument("--design", required=True)
    four.add_argument("--script", required=True)
    four.add_argument("--samples")
    four.add_argument("--out", help="New JSON record for the project folder")
    args = parser.parse_args()
    try:
        if args.command == "design":
            design = read_design(args.design)
            targets = [t for d in design["lightings"].values() for t in d]
            drafts = sum(t["status"] == "draft" for d in design["lightings"].values() for t in d.values())
            print(f"Structure OK. {len(design['lightings'])} lightings, {sum(t in GRADE for t in targets)} grade "
                  f"targets and {sum(t not in GRADE for t in targets)} part colours; {drafts} drafts.")
        elif args.command == "script":
            design = read_design(args.design)
            script = read_script(args.script, design, args.total_frames)
            used = sorted({s["lighting"] for s in script["shots"]})
            print(f"Structure OK. {len(script['shots'])} shots over {script['shots'][-1]['last'] + 1} frames; "
                  f"lightings {', '.join(used)}.")
        elif args.command == "measure":
            fps, stats, found = scan(args.video, args.point)
            a, b = args.frames or (0, len(stats) - 1)
            if b >= len(stats):
                raise ValueError(f"the picture has {len(stats)} frames")
            values = np.median(stats[a:b + 1], axis=0)
            print(f"{Path(args.video).name} frames {a}-{b} ({b - a + 1} frames at {fps:.3f} fps)")
            print("  " + "  ".join(f"{n} {v:.2f}" for n, v in zip(GRADE, values)))
            for p in args.point:
                if p not in found:
                    raise ValueError(f"frame {p[0]} is beyond the picture")
                lab = lab_from_hex(found[p])
                print(f"  point {p[0]}:{p[1]},{p[2]}  {found[p]}  L {lab[0]:.2f}  a {lab[1]:.2f}  b {lab[2]:.2f}")
            print("Cite the file, frames and date in the source column of any target taken from these values.")
        else:
            if args.out and Path(args.out).exists():
                raise ValueError("Record exists. Use a new record for each check")
            design = read_design(args.design)
            script = read_script(args.script, design)
            samples = read_samples(args.samples, script, design) if args.samples else []
            record = dict(schema=SCHEMA, project_id=script["project_id"], unit_id=script["unit_id"],
                          revision=script["revision"], colour_revision=design["revision"],
                          measured_on=date.today().isoformat(),
                          files=dict(video=fingerprint(args.video), design=fingerprint(args.design),
                                     script=fingerprint(args.script),
                                     samples=fingerprint(args.samples) if args.samples else None),
                          **measure(args.video, design, script, samples))
            if args.out:
                with Path(args.out).open("x", encoding="utf-8", newline="\n") as f:
                    f.write(json.dumps(record, indent=2, ensure_ascii=False) + "\n")
            print(report(record, args.video))
            print(f"Result: {record['result']}. Colour only; recheck after any regrade or re-render. "
                  "No spend is authorised.")
            return 0 if record["result"] == "PASS" else 1
    except (OSError, ValueError, csv.Error) as exc:
        print(f"Check failed — {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
