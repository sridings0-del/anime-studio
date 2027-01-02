"""Assemble Kujo Arata's turnaround (front, side, back) and face sheet (front, three-quarter).

The front, back and three-quarter views come from the locked main look (arata-base_v1.png) unchanged.
The side view and front close-up are the chosen GPT Image 2.6 views. Each figure is cut out of its
near-white background and placed on pure white; the side view is scaled to the locked figures' height
and stands on the same ground line. No generation and no credits.

Needs Python 3.11 with numpy and opencv-python (novel-studio/.venvs/anime-studio-tools).
Run from anywhere:  python build_sheets.py
"""
import hashlib
import pathlib

import cv2
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
LOCKED = HERE.parent / "arata-base" / "arata-base_v1.png"
LOCKED_SHA256 = "2a02b483c782dd53262c9add880bbfba9e6d6135e6d312f76221cc48a5aac1fe"
SIDE = HERE / "side-A_01de595c.png"
FACE = HERE / "face-A_b91ee826.png"
OUT_TURN = HERE / "arata-turnaround_v2.png"
OUT_FACE = HERE / "arata-face_v2.png"
BG = 245  # a pixel whose three channels are all at least this is paper


def read(p):
    img = cv2.imdecode(np.fromfile(str(p), dtype=np.uint8), cv2.IMREAD_COLOR)
    if img is None:
        raise SystemExit(f"cannot read {p}")
    return img


def bbox(img):
    ys, xs = np.where(img.min(axis=2) < BG)
    return xs.min(), ys.min(), xs.max(), ys.max()


def paste(canvas, img, x, y):
    """Place img on a white canvas at (x, y); its paper becomes the canvas white, with a soft 1 px edge."""
    h, w = img.shape[:2]
    X0, Y0, X1, Y1 = max(0, x), max(0, y), min(canvas.shape[1], x + w), min(canvas.shape[0], y + h)
    src = img[Y0 - y:Y1 - y, X0 - x:X1 - x].astype(np.float32)
    ink = (src.min(axis=2) < BG).astype(np.float32)
    alpha = cv2.GaussianBlur(cv2.dilate(ink, np.ones((3, 3), np.uint8)), (3, 3), 0)[..., None]
    dst = canvas[Y0:Y1, X0:X1].astype(np.float32)
    canvas[Y0:Y1, X0:X1] = (src * alpha + dst * (1 - alpha)).round().clip(0, 255).astype(np.uint8)


def save(img, path):
    ok, buf = cv2.imencode(".png", img, [cv2.IMWRITE_PNG_COMPRESSION, 6])
    buf.tofile(str(path))
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    if hashlib.sha256(LOCKED.read_bytes()).hexdigest() != LOCKED_SHA256:
        raise SystemExit("arata-base_v1.png is not the locked main look")
    locked, side, face = read(LOCKED), read(SIDE), read(FACE)
    H, W = locked.shape[:2]

    # Turnaround: three equal cells of the locked sheet's size, figures centred, same head and ground lines.
    # The locked sheet's empty column bands are x 0-110, 633-859 and 1370-1473: cut in the middle of each.
    front, back = locked[:, 0:746], locked[:, 746:1421]
    fx0, fy0, fx1, fy1 = bbox(front)
    bx0, by0, bx1, by1 = bbox(back)
    sx0, sy0, sx1, sy1 = bbox(side)
    scale = (fy1 - fy0) / (sy1 - sy0)
    side_s = cv2.resize(side, (round(side.shape[1] * scale), round(side.shape[0] * scale)), interpolation=cv2.INTER_AREA)
    tx0, ty0, tx1, ty1 = bbox(side_s)
    turn = np.full((H, W, 3), 255, np.uint8)
    cell = W // 3
    paste(turn, front, (cell - (fx1 - fx0)) // 2 - fx0, 0)
    paste(turn, side_s, cell + (cell - (tx1 - tx0)) // 2 - tx0, fy1 - ty1)
    paste(turn, back, 2 * cell + (cell - (bx1 - bx0)) // 2 - bx0, 0)
    print(f"turnaround: side view scaled by {scale:.4f} to {ty1 - ty0 + 1} px (locked front {fy1 - fy0 + 1} px)")
    print(f"wrote {OUT_TURN.name} {W}x{H}, sha256 {save(turn, OUT_TURN)}")

    # Face sheet: front close-up beside the locked three-quarter portrait, both at the sheet's height.
    portrait = locked[:, 1421:W]
    face_s = cv2.resize(face, (round(face.shape[1] * H / face.shape[0]), H), interpolation=cv2.INTER_AREA)
    gap = 8
    sheet = np.full((H, face_s.shape[1] + gap + portrait.shape[1], 3), 255, np.uint8)
    sheet[:, :face_s.shape[1]] = face_s
    sheet[:, face_s.shape[1]:face_s.shape[1] + gap] = 225
    sheet[:, face_s.shape[1] + gap:] = portrait
    print(f"wrote {OUT_FACE.name} {sheet.shape[1]}x{H}, sha256 {save(sheet, OUT_FACE)}")


if __name__ == "__main__":
    main()
