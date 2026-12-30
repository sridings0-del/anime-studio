"""Measure first-clash r1 draft takes: length, frame rate, contact sheets and grade per second.

Usage: python review_takes.py TAKE.mp4 [TAKE.mp4 ...]
Writes TAKE-contact.jpg (one frame per second, labelled) beside each take and prints a summary.
Grade per second uses the studio's own colour measure (studio/design/check_colour.py grade).
"""
import pathlib
import sys

import cv2
import numpy as np

STUDIO = pathlib.Path(__file__).resolve().parents[2] / "studio" / "design"
sys.path.insert(0, str(STUDIO))
import check_colour  # noqa: E402

FONT = cv2.FONT_HERSHEY_SIMPLEX


def review(path):
    cap = cv2.VideoCapture(str(path))
    fps = cap.get(cv2.CAP_PROP_FPS)
    count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    w, h = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)), int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    tiles, grades, prev, cuts, diffs = [], [], None, [], []
    for i in range(count):
        ok, frame = cap.read()
        if not ok:
            break
        small = cv2.resize(frame, (212, 120), interpolation=cv2.INTER_AREA)
        if prev is not None:
            d = float(np.mean(cv2.absdiff(small, prev)))
            diffs.append(d)
            if d > 38:
                cuts.append(round(i / fps, 2))
        prev = small
        if i % round(fps) == round(fps) // 2:
            g = check_colour.grade(frame)
            grades.append((i / fps, g))
            tile = cv2.resize(frame, (256, 144), interpolation=cv2.INTER_AREA)
            cv2.putText(tile, f"{i / fps:4.1f}s", (4, 16), FONT, 0.45, (0, 0, 0), 3, cv2.LINE_AA)
            cv2.putText(tile, f"{i / fps:4.1f}s", (4, 16), FONT, 0.45, (255, 255, 255), 1, cv2.LINE_AA)
            tiles.append(tile)
    cap.release()
    while len(tiles) % 9:
        tiles.append(np.zeros_like(tiles[0]))
    sheet = np.vstack([np.hstack(tiles[r:r + 9]) for r in range(0, len(tiles), 9)])
    out = path.with_name(path.stem + "-contact.jpg")
    cv2.imwrite(str(out), sheet, [cv2.IMWRITE_JPEG_QUALITY, 72])
    still = sum(1 for d in diffs if d < 1.0) / max(1, len(diffs))
    print(f"{path.name}: {count} frames, {fps:.3f} fps, {count / fps:.2f} s, {w}x{h}; hard changes {len(cuts)}; "
          f"near-still frame pairs {100 * still:.0f}%")
    line = " ".join(f"{t:.0f}:{g[2]:.1f}" for t, g in grades)
    print(f"  chroma per second (veil-inside target 2.38 +/- 2.71; town 19.09 +/- 5.01): {line}")
    print(f"  contact sheet {out.name}")


if __name__ == "__main__":
    for arg in sys.argv[1:]:
        review(pathlib.Path(arg))
