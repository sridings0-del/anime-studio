"""Make Kujo Arata's base sheet: sheet E1 with the Rigor veins removed from all four gloves.

No generation and no credits. The veins are painted out locally and everything else stays identical.

For each hand, a zone polygon covers the back of the hand, from the cuff line down to just above the
knuckles. Inside it, thin dark lines are found with a black top-hat (9 x 9 closing minus the image, above
30, and darker than grey 150) and replaced, with a 2 px halo. Three kinds of line are kept:
  * the glove outline: on each row, the first ink met scanning inward from outside the glove, 4 px wide;
  * the cuff line: a hand-placed polyline, 3 px wide;
  * the hand-edge and finger contours: the zone's edge runs beside them.
Replaced pixels are refilled by Telea inpainting. The only sources are glove pixels inside the zone, clear
of the outline and of any line, so the fill takes the glove's own white and lavender shading.

Needs Python 3.11 with numpy and opencv-python (novel-studio/.venvs/anime-studio-tools).
Run from anywhere:  python remove_glove_veins.py   (add --check to verify without writing)
"""
import hashlib
import pathlib
import sys

import cv2
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE.parent / "arata-hair-r3" / "E1_navy_7032528f.png"
DEST = HERE / "arata-base_v1.png"
SRC_SHA256 = "37b6981c8e025a0df228d1df5e65beafeb2225201f8adb53c6736d64e3db4988"

# Scan start points outside each glove, to find the outline on each row ("L" scans right, "R" scans left).
SCAN = {"front-right": {"L": 130, "R": 205}, "front-left": {"L": 553, "R": 618},
        "back-left": {"L": 860}, "back-right": {"L": 1272, "R": 1346}}
HANDS = {
    "front-right": {
        "cuff": [(157, 686.5), (165, 687), (168, 688), (171, 689), (174.5, 690), (178, 691), (181, 692), (184, 693),
                 (187, 694), (190, 695), (193, 696), (195.5, 697), (197, 698), (199, 699), (201, 699.5)],
        "zone": [(155, 685.5), (165, 687), (168, 688), (171, 689), (174.5, 690), (178, 691), (181, 692), (184, 693),
                 (187, 694), (190, 695), (193, 696), (195.5, 697), (197, 698), (199, 699), (202, 699.5),
                 (196, 701), (195.5, 737.5), (176, 737.5), (166, 738.2), (160, 738.5), (151, 740.5),
                 (148.5, 740.5), (148.5, 737.5), (149.6, 737.5), (149.6, 726.6), (143, 726.4), (147, 714),
                 (152, 700), (155, 690)],
    },
    "front-left": {
        "cuff": [(603, 694.6), (598.5, 695), (595.5, 696), (588.5, 697), (582, 698), (576.5, 699), (570, 700),
                 (564, 701), (560, 701.6)],
        "zone": [(606, 693.5), (603, 694.6), (598.5, 695), (595.5, 696), (588.5, 697), (582, 698), (576.5, 699),
                 (570, 700), (564, 701), (560, 701.6), (555, 702), (554, 737.5), (597.6, 737.5), (597.6, 729.5),
                 (612, 729.5), (609, 712), (606, 700)],
    },
    "back-left": {
        "cuff": [(875, 699.5), (877.5, 700), (880, 701), (883, 702), (886, 703), (889.5, 704), (894, 705), (900, 706)],
        "zone": [(873, 699), (875, 699.5), (877.5, 700), (880, 701), (883, 702), (886, 703), (888.5, 703.8),
                 (888.5, 737.5), (874.6, 737.5), (874.6, 734.5), (866, 734.5), (868, 725), (871, 712), (873, 700)],
    },
    "back-right": {
        "cuff": [(1316, 689.5), (1315, 690), (1313.5, 691), (1312.5, 692), (1310, 693), (1308.5, 694), (1306, 695),
                 (1303.5, 696), (1301.5, 697), (1299, 698), (1296.5, 699), (1293, 700), (1289.5, 701),
                 (1284.5, 702), (1279.5, 703), (1276, 703.5)],
        "zone": [(1319, 688), (1316, 689.5), (1315, 690), (1313.5, 691), (1312.5, 692), (1310, 693), (1308.5, 694),
                 (1306, 695), (1303.5, 696), (1301.5, 697), (1299, 698), (1296.5, 699), (1293, 700),
                 (1289.5, 701), (1284.5, 702), (1279.5, 703), (1276, 703.5), (1276, 720.5), (1284.7, 720.5),
                 (1285.6, 727), (1286.5, 731), (1287.6, 734), (1288.2, 736.5), (1322.5, 736.5), (1322.5, 727.5),
                 (1334, 727.5), (1330, 715), (1326, 705), (1322, 697), (1320, 690)],
    },
}
SHIFT = 4   # sub-pixel precision for the polygons and polylines
INK = 160   # grey level that counts as ink when finding the outline


def pts(points):
    return np.array([[int(round(x * (1 << SHIFT))), int(round(y * (1 << SHIFT)))] for x, y in points], np.int32)


def repair(img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    h, w = gray.shape
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))
    tophat = cv2.morphologyEx(gray, cv2.MORPH_CLOSE, kernel).astype(np.int16) - gray
    line_like = (gray < 150) | ((gray < 185) & (tophat > 45))
    remove, zones, parts = np.zeros((h, w), bool), np.zeros((h, w), bool), {}
    for name, spec in HANDS.items():
        zone = np.zeros((h, w), np.uint8)
        cv2.fillPoly(zone, [pts(spec["zone"])], 1, lineType=cv2.LINE_8, shift=SHIFT)
        cuff = np.zeros((h, w), np.uint8)
        cv2.polylines(cuff, [pts(spec["cuff"])], False, 1, thickness=3, lineType=cv2.LINE_8, shift=SHIFT)
        outline, interior = np.zeros((h, w), bool), np.zeros((h, w), bool)
        for y in np.where(zone.any(axis=1))[0]:
            lo, hi = 0, w
            if "L" in SCAN[name]:
                x0 = SCAN[name]["L"]
                hit = np.where(gray[y, x0:x0 + 80] < INK)[0]
                if hit.size:
                    x = x0 + hit[0]
                    outline[y, x - 1:x + 3] = True
                    lo = x + 3
            if "R" in SCAN[name]:
                x1 = SCAN[name]["R"]
                hit = np.where(gray[y, x1 - 80:x1 + 1][::-1] < INK)[0]
                if hit.size:
                    x = x1 - hit[0]
                    outline[y, x - 2:x + 2] = True
                    hi = x - 2
            interior[y, lo:hi] = True
        allowed = (zone > 0) & ~outline & (cuff == 0)
        core = (tophat > 30) & (gray < 150) & allowed
        ring = cv2.dilate(core.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))) > 0
        hand = core | (ring & (tophat > 6) & allowed)
        remove |= hand
        zones |= zone > 0
        parts[name] = (zone > 0, interior, int(hand.sum()))
    fixed = img.copy()
    for name, (zone, interior, _) in parts.items():
        zy, zx = np.where(zone)
        y0, y1, x0, x1 = max(0, zy.min() - 12), min(h, zy.max() + 13), max(0, zx.min() - 12), min(w, zx.max() + 13)
        known = zone & interior & ~remove & ~line_like
        crop = cv2.inpaint(img[y0:y1, x0:x1], (~known[y0:y1, x0:x1]).astype(np.uint8) * 255, 5, cv2.INPAINT_TELEA)
        r = remove[y0:y1, x0:x1]
        fixed[y0:y1, x0:x1][r] = crop[r]
    return fixed, remove, zones, {n: p[2] for n, p in parts.items()}


def main():
    if hashlib.sha256(SRC.read_bytes()).hexdigest() != SRC_SHA256:
        sys.exit(f"{SRC.name} is not the expected E1 sheet; the zones are placed for that exact file")
    img = cv2.imdecode(np.fromfile(str(SRC), dtype=np.uint8), cv2.IMREAD_COLOR)
    fixed, remove, zones, counts = repair(img)
    changed = np.any(fixed != img, axis=2)
    for name, n in counts.items():
        print(f"{name}: {n} px replaced")
    print(f"changed {int(changed.sum())} px; outside the glove zones {int((changed & ~zones).sum())}")
    if "--check" in sys.argv:
        if DEST.exists():
            old = cv2.imdecode(np.fromfile(str(DEST), dtype=np.uint8), cv2.IMREAD_COLOR)
            print(f"{DEST.name} matches a fresh run: {bool(np.array_equal(old, fixed))}")
        return
    ok, buf = cv2.imencode(".png", fixed, [cv2.IMWRITE_PNG_COMPRESSION, 6])
    buf.tofile(str(DEST))
    print(f"wrote {DEST.name}, sha256 {hashlib.sha256(DEST.read_bytes()).hexdigest()}")


if __name__ == "__main__":
    main()
