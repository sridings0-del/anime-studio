"""Draw the crossroads plan and a silent overhead rehearsal of the first clash, revision r1.

Needs Python 3.11 with numpy and opencv-python. Run from anywhere:
    python build_rehearsal.py
Writes ../../design/plan/crossroads-plan_v1.png, and in this folder
first-clash-r1_overhead.mp4 (24 fps, 135 s, silent) and contact-sheet.jpg.

World positions are proposals in metres: origin on the white cross, x east, y north.
Shot captions come from ../prompts/scene-{3,4,5}_r1.txt; blocking follows Fight-Plan-r1.md.
The scale (8 m roads) is assumed. The look and the light come from the locked crossroads looks.
"""
import math
import pathlib
import re

import cv2
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
PROJECT = HERE.parents[1]
PLAN_OUT = PROJECT / "design" / "plan" / "crossroads-plan_v1.png"
VIDEO_OUT = HERE / "first-clash-r1_overhead.mp4"
SHEET_OUT = HERE / "contact-sheet.jpg"

FPS, TOTAL = 24, 135.0
ROAD, PAVE, DOME_R = 4.0, 6.0, 10.5
POLE = (4.8, -4.8)
SUN_AZ = 20.0                                   # low sun, about 20 degrees east of north
SUN = (math.sin(math.radians(SUN_AZ)), math.cos(math.radians(SUN_AZ)))
SH = (-SUN[0], -SUN[1])                         # shadows fall away from the sun
FONT = cv2.FONT_HERSHEY_SIMPLEX
AA = cv2.LINE_AA
C = dict(road=(92, 92, 96), pave=(170, 175, 180), kerb=(228, 228, 228), zebra=(245, 245, 245),
         tactile=(40, 200, 235), SW=(170, 215, 235), NW=(150, 190, 225), NE=(60, 90, 130),
         SE=(150, 150, 150), pole=(30, 30, 30), shadow=(30, 30, 36), ink=(20, 20, 20),
         ren=(200, 60, 160), mara=(70, 170, 60), acc=(110, 20, 90), dec=(255, 120, 230),
         steel=(215, 215, 220), white=(255, 255, 255))

# ---------------------------------------------------------------- blocking (unit seconds)
REN = [(0.0, -6.0, -6.0, 45), (0.4, -6.0, -6.0, 45), (2.8, 1.0, 1.0, 45), (3.3, 1.1, 1.1, 45),
       (5.5, 1.6, 1.6, 45), (7.5, 2.2, 2.4, 75), (9.0, 2.8, 3.0, 20), (10.5, 3.2, 3.2, 45),
       (13.0, 4.4, 4.3, 45), (15.0, 4.6, 4.6, 45), (16.0, 4.8, 4.8, 45), (17.5, 4.8, 4.8, 45),
       (19.0, 4.6, 4.7, 40), (20.5, 4.2, 4.5, 70), (22.0, 4.1, 4.3, 45), (24.0, 3.6, 3.6, 45),
       (26.0, 2.4, 2.4, 45), (28.0, -1.6, -1.6, 45), (29.6, -4.4, -4.4, 45), (30.0, -4.5, -4.5, 45),
       (32.0, -5.0, -5.0, 45), (33.0, -4.7, -4.7, 45), (39.0, -4.9, -4.9, 45), (42.0, -4.2, -4.2, 45),
       (50.5, -4.2, -4.2, 45), (52.0, 0.5, -0.3, 40), (53.5, 0.8, -0.1, 40), (55.5, 1.1, 0.2, 40),
       (57.5, 1.3, 0.4, 40), (58.6, 4.6, 3.6, 40), (60.0, 6.4, 4.6, 40), (61.0, 6.4, 4.6, 225),
       (66.3, 6.4, 4.6, 225), (69.5, -6.4, -6.4, 45), (77.5, -6.4, -6.4, 45), (80.0, 3.0, 0.3, 40),
       (82.5, 7.4, 3.4, 40), (86.0, 7.4, 3.4, 40), (88.0, 7.4, 3.4, 215), (92.0, 7.4, 3.4, 215),
       (94.0, 6.8, 3.0, 215), (96.0, 5.0, 2.3, 215), (98.5, 2.2, 1.2, 200), (100.5, 1.6, 1.0, 215),
       (102.5, 1.6, 1.0, 120), (104.0, 1.6, 1.0, 60), (105.4, 1.6, 1.0, 170), (107.2, 1.6, 1.0, 170),
       (107.8, 2.1, 1.0, 100), (108.4, 2.3, 1.6, 30),
       (110.0, 2.9, 3.1, 20), (111.0, 3.0, 3.3, 20), (114.3, 3.0, 3.3, 20), (114.6, 3.0, 3.3, 200),
       (118.6, 3.0, 3.3, 200), (119.3, 2.8, 2.4, 200), (119.6, 2.8, 2.3, 200), (135.0, 2.8, 2.3, 200)]
MARA = [(0.0, 6.0, 6.0, 225), (0.6, 6.0, 6.0, 225), (2.8, 2.2, 2.2, 225), (3.3, 2.2, 2.2, 225),
        (4.8, 3.0, 3.0, 225), (7.5, 3.6, 3.7, 225), (9.0, 4.4, 4.4, 225), (10.5, 4.9, 4.7, 200),
        (13.0, 6.1, 6.0, 225), (16.0, 6.0, 6.0, 225), (17.5, 6.0, 6.0, 225), (19.0, 5.3, 5.1, 225),
        (20.5, 5.0, 4.9, 250), (22.0, 6.6, 6.2, 225), (24.0, 4.6, 4.6, 225), (26.0, 3.4, 3.4, 225),
        (28.0, -0.6, -0.6, 225), (29.6, -3.2, -3.2, 225), (33.0, -3.2, -3.2, 225), (34.5, 0.8, 0.6, 225),
        (36.0, 1.2, 0.6, 225), (39.0, 1.6, -0.2, 215), (42.0, 1.4, 0.3, 225), (53.8, 1.4, 0.3, 225),
        (55.5, 4.6, 3.6, 225), (61.0, 4.6, 3.6, 225), (63.0, 7.4, 5.6, 225), (66.4, 7.4, 5.6, 225),
        (67.5, 6.8, 5.0, 225), (74.0, 2.5, 0.8, 225), (80.0, 2.5, 0.8, 225), (81.0, 2.5, 0.8, 60),
        (83.0, 2.5, 0.8, 40), (86.0, 2.5, 0.8, 40), (89.0, -0.6, -1.6, 40), (104.5, -0.6, -1.6, 40),
        (105.0, 3.4, -8.6, 20), (108.0, 3.4, -8.6, 20), (110.5, 2.3, 1.4, 20), (115.0, 2.3, 1.4, 20),
        (119.3, 2.5, 1.7, 20), (119.6, 2.5, 1.7, 20), (121.0, -1.0, -4.0, 20), (135.0, -1.0, -4.0, 20)]
HIDDEN = [(58.4, 63.0), (99.3, 111.0)]          # MARA inside a shadow
EYES = (105.0, 107.0, (3.4, -8.6))              # her eyes in the pole's shadow
ACC = (47.0, 88.0)                              # REN's acceleration outline
AIR = (66.3, 69.5)
WALL = (69.5, 77.5)
DEC = (115.0, 119.6)
MARK = (80.0, 129.5)
LIFT = (123.0, 126.0)
CRACKS = [(11.0, (2.4, 2.9), 30), (11.8, (3.1, 3.7), 120), (12.6, (3.9, 4.2), 70),
          (32.9, (-2.6, -2.2), 40), (98.0, (3.2, 0.7), 150)]
CRACKS_GONE = 127.0
THROWS = [(90.6, 92.2, "M", "R"), (91.3, 92.9, "M", "R"), (94.0, 94.6, "B", "M"), (94.0, 94.6, "B2", "M"),
          (95.0, 96.2, "M", "R"), (95.6, 96.8, "M", "R"), (97.0, 98.0, "M", "R"), (97.8, 98.8, "M", "R"),
          (99.0, 100.8, "M", "R"), (107.3, 107.9, "E", "R")]
EVENTS = [(2.9, 4.0, "Attack 1: overhead arc, blocked; her boots skid"), (11.0, 13.0, "Three arcs crack the asphalt"),
          (14.0, 15.0, "Second dagger forms"), (16.0, 17.5, "Crossed-dagger bind: impact frames"),
          (17.5, 19.0, "His free left hand; she releases first"), (24.8, 26.0, "Sleeve slit"),
          (29.6, 30.6, "Heels hit the kerb"), (32.8, 34.0, "Breakout arc gashes the asphalt"),
          (42.0, 45.0, "Thumb on the dark hourglass"), (45.0, 47.0, "Hourglass lights dark purple"),
          (53.8, 55.5, "Hip blow lands"), (58.4, 61.0, "MARA sinks into her shadow"),
          (61.0, 63.0, "Her shadow slides under him"), (63.0, 64.5, "MARA rises behind REN"),
          (64.5, 66.0, "Hiss of smoke: eye flick"), (66.3, 69.5, "Super jump"), (69.5, 77.5, "On the dome wall, high"),
          (77.5, 80.0, "Dive"), (80.0, 81.6, "Tag: mark on her left shoulder; sides swap"),
          (90.6, 99.3, "Throw, recall, throw"), (99.3, 100.8, "MARA sinks; last dagger flies"),
          (102.5, 105.0, "Every shadow ripples"), (105.0, 107.0, "Eyes in the pole's shadow"),
          (107.3, 110.0, "Dagger from the pole's shadow: he twists aside and lurches away towards the sun (fake stumble)"),
          (110.0, 111.0, "His back to the pole's shadow; his own shadow behind him"),
          (111.0, 112.5, "MARA rises from REN's own shadow"), (113.0, 114.6, "Small smile"),
          (115.0, 119.6, "Deceleration through the mark"), (119.6, 121.0, "Decisive strike"),
          (121.0, 123.0, "MARA HP 0%"), (123.0, 126.0, "The dome lifts; colour returns"),
          (126.0, 129.5, "Damage, weapons and mark dissolve"), (130.5, 132.5, "LEVEL UP"),
          (132.5, 135.0, 'MARA (off screen): "Well... I didn\'t think anyone with time alteration was left."')]


def on(t, span):
    return span[0] <= t < span[1]


def interp(keys, t):
    if t <= keys[0][0]:
        return keys[0][1:]
    for (t0, x0, y0, f0), (t1, x1, y1, f1) in zip(keys, keys[1:]):
        if t0 <= t <= t1:
            u = 0.0 if t1 == t0 else (t - t0) / (t1 - t0)
            u = u * u * (3 - 2 * u)
            df = ((f1 - f0 + 180) % 360) - 180
            return x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, (f0 + df * u) % 360
    return keys[-1][1:]


def heading(f):
    return math.sin(math.radians(f)), math.cos(math.radians(f))


class Map:
    def __init__(self, scale, size):
        self.s, self.n = scale, size

    def p(self, x, y):
        return int(round(self.n / 2 + x * self.s)), int(round(self.n / 2 - y * self.s))

    def m(self, metres):
        return max(1, int(round(metres * self.s)))


def band(mp, img, start, direction, length, width, colour, alpha):
    perp = (-direction[1], direction[0])
    x, y = start
    tip = (x + direction[0] * length, y + direction[1] * length)
    pts = [(x + perp[0] * width / 2, y + perp[1] * width / 2), (tip[0] + perp[0] * width / 4, tip[1] + perp[1] * width / 4),
           (tip[0] - perp[0] * width / 4, tip[1] - perp[1] * width / 4), (x - perp[0] * width / 2, y - perp[1] * width / 2)]
    layer = img.copy()
    cv2.fillPoly(layer, [np.array([mp.p(*q) for q in pts], np.int32)], colour, AA)
    cv2.addWeighted(layer, alpha, img, 1 - alpha, 0, img)


def base(mp, labels):
    img = np.full((mp.n, mp.n, 3), C["pave"], np.uint8)
    far = mp.n / mp.s
    for key, (sx, sy) in {"SW": (-1, -1), "NW": (-1, 1), "NE": (1, 1), "SE": (1, -1)}.items():
        cv2.rectangle(img, mp.p(sx * PAVE, sy * PAVE), mp.p(sx * far, sy * far), C[key], -1)
    cv2.rectangle(img, mp.p(-ROAD, far), mp.p(ROAD, -far), C["road"], -1)
    cv2.rectangle(img, mp.p(-far, ROAD), mp.p(far, -ROAD), C["road"], -1)
    for sx in (-1, 1):
        for sy in (-1, 1):
            cv2.line(img, mp.p(sx * ROAD, sy * ROAD), mp.p(sx * ROAD, sy * far), C["kerb"], mp.m(0.12))
            cv2.line(img, mp.p(sx * ROAD, sy * ROAD), mp.p(sx * far, sy * ROAD), C["kerb"], mp.m(0.12))
            for q in ((sx * 4.4, sy * 5.6), (sx * 5.6, sy * 4.4)):
                cv2.rectangle(img, mp.p(q[0] - 0.3, q[1] - 0.3), mp.p(q[0] + 0.3, q[1] + 0.3), C["tactile"], -1)
    for i in range(-3, 4):
        a, b = i - 0.3, i + 0.3
        for x0, y0, x1, y1 in ((a, 4.6, b, 6.6), (a, -6.6, b, -4.6), (4.6, a, 6.6, b), (-6.6, a, -4.6, b)):
            cv2.rectangle(img, mp.p(x0, y0), mp.p(x1, y1), C["zebra"], -1)
    cv2.rectangle(img, mp.p(-1.0, 0.12), mp.p(1.0, -0.12), C["white"], -1)
    cv2.rectangle(img, mp.p(-0.12, 1.0), mp.p(0.12, -1.0), C["white"], -1)
    band(mp, img, POLE, SH, 14.0, 0.45, C["shadow"], 0.45)
    cv2.circle(img, mp.p(*POLE), mp.m(0.3), C["pole"], -1, AA)
    cv2.line(img, mp.p(*POLE), mp.p(POLE[0] - 1.3, POLE[1] + 0.7), C["pole"], mp.m(0.1), AA)
    if labels:
        for text, q in (("APARTMENT, curved balconies", (-13.5, -7.2)), ("CORNER SHOP, three awnings", (-13.5, 7.6)),
                        ("WOODEN HOUSE, tiled roof", (6.6, 7.6)), ("UTILITY POLE + street light", (5.4, -6.0))):
            cv2.putText(img, text, mp.p(*q), FONT, 0.42 * mp.s / 16, C["ink"], 1, AA)
    return img


def grey_inside(img, mp, amount):
    if amount <= 0:
        return img
    grey = cv2.cvtColor(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR)
    mask = np.zeros(img.shape[:2], np.uint8)
    cv2.circle(mask, mp.p(0, 0), mp.m(DOME_R), 255, -1, AA)
    mix = cv2.addWeighted(grey, 0.82 * amount, img, 1 - 0.82 * amount, 0)
    out = img.copy()
    out[mask > 0] = mix[mask > 0]
    return out


def crack(mp, img, centre, angle, gash=False):
    d = heading(angle)
    perp = (-d[1], d[0])
    length = 2.4 if gash else 1.3
    pts = []
    for k in range(7):
        u = -0.5 + k / 6
        jag = 0.12 * (1 if k % 2 else -1)
        pts.append(mp.p(centre[0] + d[0] * u * length + perp[0] * jag, centre[1] + d[1] * u * length + perp[1] * jag))
    cv2.polylines(img, [np.array(pts, np.int32)], False, (15, 15, 15), mp.m(0.07 if not gash else 0.1), AA)


def fighter(mp, img, pos, facing, colour, name, katana=False, daggers=0, ring=None, dashed=False):
    x, y = pos
    d = heading(facing)
    right = (d[1], -d[0])
    centre = mp.p(x, y)
    if ring:
        cv2.circle(img, centre, mp.m(0.85), ring, mp.m(0.12), AA)
    if katana:
        hand = (x + right[0] * 0.35, y + right[1] * 0.35)
        cv2.line(img, mp.p(*hand), mp.p(hand[0] + d[0] * 1.1 + right[0] * 0.3, hand[1] + d[1] * 1.1 + right[1] * 0.3),
                 C["steel"], mp.m(0.09), AA)
    for k in range(daggers):
        side = 1 if k == 0 else -1
        hand = (x + right[0] * 0.33 * side, y + right[1] * 0.33 * side)
        cv2.line(img, mp.p(*hand), mp.p(hand[0] - d[0] * 0.45, hand[1] - d[1] * 0.45), C["ink"], mp.m(0.1), AA)
    if dashed:
        for a in range(0, 360, 40):
            cv2.ellipse(img, centre, (mp.m(0.5), mp.m(0.5)), 0, a, a + 22, colour, mp.m(0.12), AA)
    else:
        cv2.circle(img, centre, mp.m(0.45), colour, -1, AA)
        cv2.circle(img, centre, mp.m(0.45), C["white"], max(1, mp.m(0.06)), AA)
    cv2.arrowedLine(img, centre, mp.p(x + d[0] * 1.2, y + d[1] * 1.2), C["white"], max(1, mp.m(0.06)), AA, tipLength=0.35)
    cv2.putText(img, name, mp.p(x + 0.6, y + 0.6), FONT, 0.45, C["white"], 2, AA)
    cv2.putText(img, name, mp.p(x + 0.6, y + 0.6), FONT, 0.45, colour, 1, AA)


def hourglass(mp, img, pos, colour):
    x, y = pos
    a, b = mp.p(x - 0.18, y + 0.25), mp.p(x + 0.18, y + 0.25)
    c, d = mp.p(x - 0.18, y - 0.25), mp.p(x + 0.18, y - 0.25)
    mid = mp.p(x, y)
    cv2.fillPoly(img, [np.array([a, b, mid], np.int32), np.array([c, d, mid], np.int32)], colour, AA)


def wrap(text, width):
    words, lines, line = text.split(), [], ""
    for w in words:
        if len(line) + len(w) + 1 > width:
            lines.append(line)
            line = w
        else:
            line = (line + " " + w).strip()
    return lines + ([line] if line else [])


def shots():
    out = {}
    for scene in (3, 4, 5):
        text = (HERE.parent / "prompts" / f"scene-{scene}_r1.txt").read_text(encoding="utf-8")
        rows = re.findall(r"^(\d+) \(([\d.]+)-([\d.]+)s\) (.*)$", text, re.M)
        out[scene] = [(int(n), float(a), float(b), body) for n, a, b, body in rows]
    return out


def plan_png():
    mp = Map(32, 1400)
    img = base(mp, labels=True)
    cv2.circle(img, mp.p(0, 0), mp.m(DOME_R), (250, 250, 250), 2, AA)
    cv2.putText(img, "The Veil (proposed radius 10.5 m)", mp.p(-4.5, DOME_R + 0.4), FONT, 0.6, (250, 250, 250), 2, AA)
    sun = mp.p(SUN[0] * 19.5, SUN[1] * 19.5)
    cv2.circle(img, sun, 22, (60, 200, 255), -1, AA)
    cv2.arrowedLine(img, sun, mp.p(SUN[0] * 15, SUN[1] * 15), (60, 200, 255), 3, AA, tipLength=0.3)
    cv2.putText(img, "low sun", (sun[0] + 28, sun[1] + 6), FONT, 0.6, C["ink"], 2, AA)
    cv2.putText(img, "pole's long shadow", mp.p(3.2, -15.0), FONT, 0.55, C["white"], 2, AA)
    cams = [((8.6, -9.4), 316, "A: main look; Veil inside, eye level", (-1.0, -1.2)),
            ((11.5, -12.5), 315, "B: high window, first floor; Veil inside high angle; Veil outside", (-21.5, -1.6)),
            ((0.0, -2.0), 0, "C: down the north road into the sun", (-5.0, -1.0))]
    for q, f, label, off in cams:
        d = heading(f)
        cv2.circle(img, mp.p(*q), 9, (0, 0, 200), -1, AA)
        for spread in (-22, 22):
            e = heading(f + spread)
            cv2.line(img, mp.p(*q), mp.p(q[0] + e[0] * 5, q[1] + e[1] * 5), (0, 0, 200), 2, AA)
        cv2.arrowedLine(img, mp.p(*q), mp.p(q[0] + d[0] * 6, q[1] + d[1] * 6), (0, 0, 200), 2, AA, tipLength=0.15)
        cv2.putText(img, label, mp.p(q[0] + off[0], q[1] + off[1]), FONT, 0.55, (0, 0, 160), 2, AA)
    cv2.line(img, mp.p(8.6, -9.4), mp.p(-8.6, 9.4), (0, 0, 200), 1, AA)
    cv2.putText(img, "camera axis of look A", mp.p(-9.5, 10.4), FONT, 0.5, (0, 0, 160), 1, AA)
    n0 = (60, 120)
    cv2.arrowedLine(img, (n0[0], n0[1] + 50), n0, C["ink"], 3, AA, tipLength=0.3)
    cv2.putText(img, "N", (n0[0] - 9, n0[1] - 10), FONT, 0.9, C["ink"], 2, AA)
    x0, y0 = 60, 1340
    cv2.line(img, (x0, y0), (x0 + mp.m(5), y0), C["ink"], 4)
    cv2.putText(img, "5 m (assumed scale: 8 m roads)", (x0, y0 - 12), FONT, 0.55, C["ink"], 2, AA)
    title = ["Small-town crossroads and the Veil: top-down plan, version 1 (draft for the director's lock)",
             "ren-vs-mara / 2026-12-30 / landmarks from sheets/crossroads-2026-12-22/NOTES.md; positions proposed",
             "Entrances: four road arms with zebra crossings. Shadows fall away from the low sun."]
    for i, line in enumerate(title):
        cv2.putText(img, line, (140, 40 + i * 26), FONT, 0.58, C["ink"], 2 if i == 0 else 1, AA)
    PLAN_OUT.parent.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(PLAN_OUT), img)


def render():
    mp = Map(30, 720)
    colour_map = base(mp, labels=False)
    grey_map = grey_inside(colour_map, mp, 1.0)
    shot_list = shots()
    writer = cv2.VideoWriter(str(VIDEO_OUT), cv2.VideoWriter_fourcc(*"mp4v"), FPS, (1280, 720))
    sheet = []
    frames = int(TOTAL * FPS)
    for i in range(frames):
        t = i / FPS
        g = 1.0 if t < LIFT[0] else max(0.0, 1 - (t - LIFT[0]) / (LIFT[1] - LIFT[0]))
        world = cv2.addWeighted(grey_map, g, colour_map, 1 - g, 0) if 0 < g < 1 else (grey_map if g else colour_map).copy()
        if g > 0:
            layer = world.copy()
            cv2.circle(layer, mp.p(0, 0), mp.m(DOME_R), (245, 245, 245), 3, AA)
            cv2.addWeighted(layer, g, world, 1 - g, 0, world)
        if t < CRACKS_GONE:
            for t0, q, ang in CRACKS:
                if t >= t0:
                    crack(mp, world, q, ang, gash=(t0 == 32.9))
        rx, ry, rf = interp(REN, t)
        mx, my, mf = interp(MARA, t)
        hidden = any(on(t, h) for h in HIDDEN)
        ripple = on(t, (102.5, 105.0))
        if not (on(t, AIR) or on(t, WALL)):
            band(mp, world, (rx, ry), SH, 3.2, 0.7, C["shadow"], 0.4)
        if not hidden:
            band(mp, world, (mx, my), SH, 3.0, 0.65, C["shadow"], 0.4)
        else:
            cv2.ellipse(world, mp.p(mx, my), (mp.m(0.9), mp.m(0.55)), 0, 0, 360, (10, 10, 10), -1, AA)
        if ripple:
            k = (t - 102.5) * 3 % 1
            for q in ((rx + SH[0] * 1.6, ry + SH[1] * 1.6), (POLE[0] + SH[0] * 7, POLE[1] + SH[1] * 7), (mx, my)):
                cv2.circle(world, mp.p(*q), mp.m(0.4 + 1.2 * k), (10, 10, 10), 1, AA)
        if on(t, EYES[:2]):
            ex, ey = EYES[2]
            for dx in (-0.18, 0.18):
                cv2.circle(world, mp.p(ex + dx, ey), mp.m(0.1), (60, 230, 60), -1, AA)
        for t0, t1, a, b in THROWS:
            if t0 <= t <= t1:
                def point(tag, when):
                    if tag == "M":
                        return interp(MARA, when)[:2]
                    if tag == "R":
                        return interp(REN, when)[:2]
                    if tag == "E":
                        return EYES[2]
                    ra = interp(REN, when)
                    return ra[0] + (1.8 if tag == "B" else 1.2), ra[1] + (1.0 if tag == "B" else -1.4)
                s0, s1 = point(a, t0), point(b, t1)
                u = (t - t0) / (t1 - t0)
                for back in (0.0, 0.06, 0.12, 0.18):
                    v = max(0.0, u - back)
                    q = (s0[0] + (s1[0] - s0[0]) * v, s0[1] + (s1[1] - s0[1]) * v)
                    cv2.circle(world, mp.p(*q), mp.m(0.16 if back == 0 else 0.1), (10, 10, 10) if back == 0 else (90, 90, 90), -1, AA)
        acc = on(t, ACC)
        if acc:
            for k in (4, 3, 2, 1):
                px, py, _ = interp(REN, t - 0.07 * k)
                if math.hypot(px - rx, py - ry) > 0.2:
                    cv2.circle(world, mp.p(px, py), mp.m(0.42), C["acc"], 1, AA)
        katana = t < 126.5
        n_daggers = 0 if t >= 129.0 else (1 if t < 14.0 else 2)
        if on(t, (90.6, 94.6)) or on(t, (95.0, 99.3)):
            n_daggers = 0
        if not hidden:
            ring = None
            if on(t, DEC):
                k = (t - DEC[0]) * 1.5 % 1
                for r in (0.9, 1.4, 1.9):
                    cv2.circle(world, mp.p(mx, my), mp.m(r + 0.3 * k), C["dec"], 1, AA)
                ring = C["dec"]
            rising = on(t, (63.0, 64.5)) or on(t, (111.0, 112.5))
            fighter(mp, world, (mx, my), mf, C["mara"], "MARA", daggers=n_daggers, ring=ring, dashed=rising)
            if on(t, MARK):
                hourglass(mp, world, (mx - 0.55, my + 0.15), C["dec"])
        fighter(mp, world, (rx, ry), rf, C["ren"], "REN", katana=katana, ring=C["acc"] if acc else None,
                dashed=on(t, AIR) or on(t, WALL))
        if on(t, AIR) or on(t, WALL):
            cv2.putText(world, "AIR" if on(t, AIR) else "ON DOME WALL (high)", mp.p(rx - 1.5, ry - 1.0),
                        FONT, 0.5, C["white"], 2, AA)
        frame = np.full((720, 1280, 3), 248, np.uint8)
        frame[:, :720] = world
        scene = min(5, 3 + int(t // 45))
        local = t - 45 * (scene - 3)
        shot = next((s for s in shot_list[scene] if s[1] <= local < s[2]), shot_list[scene][-1])
        y = 34
        for text, scale, weight in (("REN vs MARA - first clash r1 - overhead rehearsal (silent)", 0.55, 2),
                                    (f"Scene {scene}   local {local:5.2f} s   unit {t:6.2f} s   frame {i}", 0.5, 1),
                                    (f"Shot {shot[0]} ({shot[1]:g}-{shot[2]:g} s)", 0.6, 2)):
            cv2.putText(frame, text, (740, y), FONT, scale, C["ink"], weight, AA)
            y += 30
        for line in wrap(shot[3], 62)[:8]:
            cv2.putText(frame, line, (740, y), FONT, 0.45, (60, 60, 60), 1, AA)
            y += 22
        y += 10
        for t0, t1, text in EVENTS:
            if t0 <= t < t1:
                for line in wrap(text, 52):
                    cv2.putText(frame, line, (740, y), FONT, 0.55, (0, 0, 170), 2, AA)
                    y += 26
        state = [f"REN: {'sleeve slit' if 24.8 <= t < 127 else 'no damage'}"
                 f"{'; ACCELERATED' if acc else ''}{'; katana gone' if not katana else ''}",
                 f"MARA: {n_daggers if t < 129 else 0} dagger(s) in hand{'; coat torn at hip' if 53.8 <= t < 127 else ''}"
                 f"{'; MARK' if on(t, MARK) else ''}{'; in a shadow' if hidden else ''}"
                 f"{'; SLOWED' if on(t, DEC) else ''}{'; HP 0%' if t >= 121 else ''}",
                 f"Cracks: {sum(t >= c[0] for c in CRACKS) if t < CRACKS_GONE else 0}   Dome: "
                 f"{'up, greyed' if t < LIFT[0] else ('lifting' if t < LIFT[1] else 'lifted')}"]
        y = 560
        for line in state:
            cv2.putText(frame, line, (740, y), FONT, 0.47, C["ink"], 1, AA)
            y += 24
        cv2.putText(frame, "Proposed blocking, metres, north up. Arrows show facing. Not a render.", (740, 690),
                    FONT, 0.42, (90, 90, 90), 1, AA)
        cv2.rectangle(frame, (740, 700), (1270, 708), (200, 200, 200), -1)
        cv2.rectangle(frame, (740, 700), (740 + int(530 * t / TOTAL), 708), (120, 60, 160), -1)
        for edge in (45, 90):
            xx = 740 + int(530 * edge / TOTAL)
            cv2.line(frame, (xx, 696), (xx, 712), C["ink"], 1)
        if 16.0 <= t < 16.0 + 2 / FPS:
            frame = 255 - frame
        writer.write(frame)
        if i % int(4.5 * FPS) == 0:
            sheet.append(cv2.resize(frame, (320, 180), interpolation=cv2.INTER_AREA))
    writer.release()
    rows = [np.hstack(sheet[r:r + 6]) for r in range(0, len(sheet), 6)]
    cv2.imwrite(str(SHEET_OUT), np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 80])
    return frames


if __name__ == "__main__":
    plan_png()
    print("plan", PLAN_OUT)
    print("frames", render(), "video", VIDEO_OUT, "sheet", SHEET_OUT)
