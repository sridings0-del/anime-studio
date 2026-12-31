"""Measure motion second by second in a rendered fight, and fail still stretches outside its declared pauses.

Usage: python -B motion.py VIDEO FLOW.json [--json]. Reads both files. No writes or network.
The measure is the mean absolute grey change between frames on a 212x120 copy, with cuts and flashes left out.
Fight-Flow.md explains the measure and its provisional limits.
"""
import argparse
from fractions import Fraction
import json
from pathlib import Path
from statistics import median
import sys

if __name__ == "__main__":
    # Isolated Python (-I) omits the script directory.
    sys.path.insert(0, str(Path(__file__).resolve().parent))

import flow

SIZE = (212, 120)
LOW = 2.5     # a second whose mean grey change (0-255) is below this counts as still
CUT = 25.0    # a frame change above max(CUT, 6 x the median change) is a cut or flash, not motion
LIMITS = dict(still_s=2, still_share=0.10)  # provisional (Fight-Flow.md)


def changes(path):
    """Return the video's frame rate and the grey change between each pair of adjacent frames."""
    import cv2
    import numpy as np
    cap = cv2.VideoCapture(str(path))
    flow.need(cap.isOpened(), "video", "OpenCV cannot open it")
    rate, prev, out = cap.get(cv2.CAP_PROP_FPS), None, []
    try:
        while True:
            ok, frame = cap.read()
            if not ok:
                break
            grey = cv2.cvtColor(cv2.resize(frame, SIZE, interpolation=cv2.INTER_AREA),
                                cv2.COLOR_BGR2GRAY).astype(np.int16)
            if prev is not None:
                out.append(float(np.mean(np.abs(grey - prev))))
            prev = grey
    finally:
        cap.release()
    flow.need(prev is not None, "video", "no frames")
    return rate, out


def measure(video, record):
    """Return (measurements, failures) for one picture against its flow record."""
    flow.measure(record)  # refuses a malformed or mislabelled record
    fps = Fraction(record["fps"])
    rate, diffs = changes(video)
    flow.need(abs(rate - float(fps)) < 0.01, "video", f"{rate:g} fps, but the record says {record['fps']}")
    flow.need(len(diffs) + 1 == record["total_frames"], "video",
              f"{len(diffs) + 1} frames, but the record says {record['total_frames']}")
    cut = max(CUT, 6 * median(diffs)) if diffs else CUT
    kept = [d if d <= cut else None for d in diffs]
    w0, w1 = record["window"]["start"], record["window"]["end"]
    pauses = [(p["start"], p["end"]) for p in record["breathers"]]
    per = []
    for s in range(int(len(diffs) / fps)):
        values = [d for d in kept[int(s * fps):int((s + 1) * fps)] if d is not None]
        per.append(sum(values) / len(values) if values else None)

    def excused(s):  # opening, aftermath and declared pauses may be still
        mid = (s + Fraction(1, 2)) * fps
        return not w0 <= mid < w1 or any(a <= mid < b for a, b in pauses)

    still = [v is not None and v < LOW for v in per]
    counted = [s for s in range(len(per)) if not excused(s)]
    runs, start = [], None
    for s in range(len(per) + 1):
        flag = s < len(per) and still[s] and not excused(s)
        if flag and start is None:
            start = s
        if not flag and start is not None:
            runs.append((start, s))
            start = None
    longest = max(runs, key=lambda r: (r[1] - r[0], -r[0]), default=(0, 0))
    moving = sorted(v for v in per if v is not None)
    m = dict(picture_id=record["picture_id"], basis=record["basis"], seconds=len(per),
             cuts_removed=sum(d is None for d in kept), quartiles=[
                 round(moving[int(q * (len(moving) - 1))], 2) for q in (0.25, 0.5, 0.75)] if moving else [],
             still_seconds=sum(still), counted_seconds=len(counted),
             still_counted=sum(still[s] for s in counted),
             still_share=round(sum(still[s] for s in counted) / len(counted), 3) if counted else 0.0,
             longest_still=dict(seconds=longest[1] - longest[0], start_s=longest[0], end_s=longest[1]),
             stretches=[[a, b] for a, b in runs if b - a > LIMITS["still_s"]],
             per_second=[None if v is None else round(v, 2) for v in per])
    bad = []
    if m["longest_still"]["seconds"] > LIMITS["still_s"]:
        bad.append(f"still for {m['longest_still']['seconds']} s ({longest[0]}–{longest[1]} s) outside a declared "
                   f"pause (limit {LIMITS['still_s']} s)")
    if m["still_share"] > LIMITS["still_share"]:
        bad.append(f"{m['still_counted']} of {m['counted_seconds']} fight seconds still, {m['still_share']:.1%} "
                   f"(limit {LIMITS['still_share']:.0%})")
    return m, bad


def report(m):
    lines = [f"Motion {m['picture_id']} ({m['basis']} timing): {m['seconds']} whole seconds, "
             f"{m['cuts_removed']} cut or flash frames left out",
             "  mean grey change per second, quartiles: " + ", ".join(f"{q:.2f}" for q in m["quartiles"]),
             f"  still seconds (under {LOW}): {m['still_seconds']} in all; {m['still_counted']} of "
             f"{m['counted_seconds']} inside the fight and outside declared pauses ({m['still_share']:.1%})",
             f"  longest still stretch there: {m['longest_still']['seconds']} s "
             f"({m['longest_still']['start_s']}–{m['longest_still']['end_s']} s)"]
    if m["stretches"]:
        lines.append("  stretches over the limit: " + ", ".join(f"{a}–{b} s" for a, b in m["stretches"]))
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", type=Path)
    parser.add_argument("flow", type=Path, help="The picture's fight-flow record, observed where one exists")
    parser.add_argument("--json", action="store_true", help="Print the measurements as JSON")
    args = parser.parse_args()
    try:
        m, bad = measure(args.video, flow.read(args.flow))
    except (OSError, ValueError, ImportError) as exc:
        print(f"Motion check failed — {exc}", file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps(dict(m, failures=bad), indent=2, ensure_ascii=False))
        return 1 if bad else 0
    print(report(m))
    if bad:
        print("Motion check failed — " + "; ".join(bad), file=sys.stderr)
        return 1
    print("PASS within the provisional motion limits. A person still watches the draft.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
