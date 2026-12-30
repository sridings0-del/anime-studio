"""Draw rough boards v3, the location plan and a timed silent animatic for charizard-vs-dragonite.

Rough shapes only, drawn locally with no generation. Run from any directory:
    python draw_boards.py [--ffmpeg PATH]

v2 (2026-12-29): Hyper Beam fires north into the empty far field, away from Ash (west), Lance (east)
and the lab. Shots 9 and 13b look west over Lance's shoulder, so north is frame right.
v3 (2026-12-29): the place follows the approved ranch board (v2, from the director's references).
The pond is gone. A stream runs north to south along the east side, behind Lance, with a
footbridge. The lab and windmill stand at the field's west edge, not on a hill. The barn stands
north-west, outside the far fence and clear of the beam lane. Timings are unchanged.
"""
import argparse
import math
from pathlib import Path
import shutil
import subprocess

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
VERSION = "v3"
W, H = 640, 360
FPS = 24
try:
    FONT = ImageFont.truetype("arial.ttf", 15)
    SMALL = ImageFont.truetype("arial.ttf", 12)
except OSError:
    FONT = SMALL = ImageFont.load_default()

SKY, GRASS, FAR, WATER, TRENCH, TURF = (150, 200, 240), (95, 170, 80), (150, 195, 95), (70, 130, 200), (95, 70, 45), (120, 90, 60)
FENCE, BRIDGE, BARN_WALL, BARN_ROOF, BLADE = (150, 110, 60), (190, 150, 90), (240, 240, 235), (225, 120, 50), (240, 210, 40)
ORANGE, TEAL, CREAM, TAN, GREEN_WING = (240, 130, 40), (40, 140, 150), (250, 230, 180), (240, 170, 70), (60, 150, 120)
BEAM, FIRE, GLOW = (170, 220, 255), (255, 150, 30), (120, 230, 200)


def lab_block(d, x, y, s=1.0):
    d.rectangle([x, y - 45 * s, x + 90 * s, y], fill=(245, 245, 235))
    d.polygon([(x - 8 * s, y - 45 * s), (x + 45 * s, y - 75 * s), (x + 98 * s, y - 45 * s)], fill=(190, 60, 50))
    mx, my = x + 115 * s, y - 95 * s  # the windmill tower stands at the lab's east end
    d.line([(mx, y), (mx, my)], fill=(150, 150, 160), width=max(2, int(7 * s)))
    for k in range(4):
        a = math.radians(45 + 90 * k)
        d.line([(mx, my), (mx + 24 * s * math.cos(a), my + 24 * s * math.sin(a))], fill=BLADE, width=max(2, int(5 * s)))


def barn(d, x, y, s=1.0):
    """The barn, standing on ground line y and centred on x."""
    d.rectangle([x - 20 * s, y - 22 * s, x + 20 * s, y], fill=BARN_WALL)
    d.polygon([(x - 25 * s, y - 22 * s), (x, y - 36 * s), (x + 25 * s, y - 22 * s)], fill=BARN_ROOF)
    d.rectangle([x - 6 * s, y - 14 * s, x + 6 * s, y], fill=(120, 80, 50))


def scene(trench=False, turf=False, horizon=0.55, lab=True, trench_x=430):
    """Main camera: looking north. West (lab, Ash) frame left, east (Lance, the stream) frame right, north is depth."""
    img = Image.new("RGB", (W, H), SKY)
    d = ImageDraw.Draw(img)
    y = int(H * horizon)
    d.rectangle([0, y, W, H], fill=GRASS)
    d.rectangle([0, y, W, y + 26], fill=FAR)  # the far field lies north, towards the horizon
    barn(d, int(W * 0.4), y + 2, 0.7)  # north-west, outside the far fence, clear of the beam lane
    d.line([(0, y + 4), (int(W * 0.86), y + 4)], fill=FENCE, width=2)  # the far fence closes the field
    for x in range(0, int(W * 0.86), 16):
        d.line([(x, y), (x, y + 8)], fill=FENCE, width=2)
    # The stream runs north to south along the east side, behind Lance, with a footbridge.
    left = lambda t: W * 0.86 + (W * 0.95 - W * 0.86) * t
    right = lambda t: W * 0.89 + (W + 40 - W * 0.89) * t
    d.polygon([(left(0), y), (right(0), y), (right(1), H), (left(1), H)], fill=WATER)
    t = 0.35
    by = y + (H - y) * t
    d.rectangle([left(t) - 8, by - 3, right(t) + 8, by + 3], fill=BRIDGE)
    d.line([(left(t) - 8, by - 9), (right(t) + 8, by - 9)], fill=BRIDGE, width=2)
    if lab:
        lab_block(d, 20, y + 30)
    if turf:
        d.ellipse([W * 0.5, y + 55, W * 0.6, y + 75], fill=TURF)
    if trench:  # runs north from Dragonite's mark into the far field
        d.polygon([(trench_x - 24, y + 50), (trench_x + 24, y + 50), (trench_x + 4, y + 2), (trench_x - 4, y + 2)],
                  fill=TRENCH)
    return img, d


def reverse_scene(trench=False):
    """Over Lance's shoulder, looking west: north is frame right, the lab and barn are far in the background."""
    img = Image.new("RGB", (W, H), SKY)
    d = ImageDraw.Draw(img)
    y = int(H * 0.5)
    d.rectangle([0, y, W, H], fill=GRASS)
    lab_block(d, 200, y + 4, 0.45)
    d.rectangle([W * 0.62, y, W, H], fill=FAR)
    barn(d, 540, y + 2, 0.5)  # north-west, beyond the far fence
    if trench:
        d.polygon([(330, y + 95), (W, y + 70), (W, y + 92), (330, y + 108)], fill=TRENCH)
    return img, d


def charizard(d, x, y, s=1.0, flame=1.0, tail_glow=False, facing=1):
    d.polygon([(x - 10 * s, y), (x - 60 * s * facing, y - 35 * s), (x - 20 * s * facing, y - 5 * s)], fill=TEAL)
    d.polygon([(x + 10 * s, y), (x + 40 * s * facing, y - 40 * s), (x + 20 * s * facing, y - 5 * s)], fill=TEAL)
    d.ellipse([x - 18 * s, y - 25 * s, x + 18 * s, y + 25 * s], fill=ORANGE)
    d.ellipse([x - 10 * s, y - 10 * s, x + 10 * s, y + 22 * s], fill=CREAM)
    d.ellipse([x + (6 * facing - 12) * s, y - 45 * s, x + (6 * facing + 12) * s, y - 22 * s], fill=ORANGE)
    tx, ty = x - 30 * s * facing, y + 25 * s
    d.line([(x - 10 * s * facing, y + 18 * s), (tx, ty)], fill=GLOW if tail_glow else ORANGE, width=max(2, int(7 * s)))
    r = 9 * s * flame
    d.ellipse([tx - r, ty - 2 * r, tx + r, ty], fill=FIRE)


def dragonite(d, x, y, s=1.0, frozen=False):
    d.polygon([(x - 25 * s, y - 15 * s), (x - 55 * s, y - 35 * s), (x - 30 * s, y)], fill=GREEN_WING)
    d.polygon([(x + 25 * s, y - 15 * s), (x + 55 * s, y - 35 * s), (x + 30 * s, y)], fill=GREEN_WING)
    d.ellipse([x - 30 * s, y - 35 * s, x + 30 * s, y + 35 * s], fill=TAN)
    d.ellipse([x - 18 * s, y - 15 * s, x + 18 * s, y + 30 * s], fill=CREAM)
    d.ellipse([x - 18 * s, y - 62 * s, x + 18 * s, y - 30 * s], fill=TAN)
    d.line([(x - 6 * s, y - 60 * s), (x - 14 * s, y - 80 * s)], fill=TAN, width=max(2, int(3 * s)))
    d.line([(x + 6 * s, y - 60 * s), (x + 14 * s, y - 80 * s)], fill=TAN, width=max(2, int(3 * s)))
    if frozen:
        d.text((x - 22 * s, y + 38 * s), "frozen", fill=(30, 30, 30), font=SMALL)


def person(d, x, y, s=1.0, cap=(220, 40, 40), cape=False):
    if cape:
        d.polygon([(x - 8 * s, y - 25 * s), (x + 8 * s, y - 25 * s), (x + 14 * s, y + 10 * s), (x - 14 * s, y + 10 * s)],
                  fill=(40, 40, 60))
    d.line([(x, y - 25 * s), (x, y + 5 * s)], fill=(30, 30, 30), width=3)
    d.line([(x, y + 5 * s), (x - 7 * s, y + 25 * s)], fill=(30, 30, 30), width=3)
    d.line([(x, y + 5 * s), (x + 7 * s, y + 25 * s)], fill=(30, 30, 30), width=3)
    d.line([(x - 10 * s, y - 15 * s), (x + 10 * s, y - 15 * s)], fill=(30, 30, 30), width=3)
    d.ellipse([x - 7 * s, y - 40 * s, x + 7 * s, y - 26 * s], fill=(250, 220, 190))
    d.rectangle([x - 8 * s, y - 42 * s, x + 8 * s, y - 36 * s], fill=cap)


def arrow(d, a, b, colour=(255, 255, 255)):
    d.line([a, b], fill=colour, width=3)
    ang = math.atan2(b[1] - a[1], b[0] - a[0])
    for k in (2.6, -2.6):
        d.line([b, (b[0] + 12 * math.cos(ang + k), b[1] + 12 * math.sin(ang + k))], fill=colour, width=3)


def caption(img, shot, time, text, line=""):
    d = ImageDraw.Draw(img, "RGBA")
    d.rectangle([0, 0, W, 44], fill=(0, 0, 0, 150))
    d.text((8, 5), f"{shot}  {time}   boards {VERSION}", fill=(255, 230, 120), font=FONT)
    d.text((8, 24), text, fill=(255, 255, 255), font=SMALL)
    if line:
        d.rectangle([0, H - 26, W, H], fill=(0, 0, 0, 150))
        d.text((8, H - 21), line, fill=(255, 255, 255), font=SMALL)
    return img


def panels():
    out = []

    def add(name, frames, img):
        out.append((name, frames, img))

    img, d = scene(horizon=0.7)
    for x in (230, 300, 360):
        d.ellipse([x, 290, x + 14, 304], fill=(240, 240, 240))
    charizard(d, 260, 285, 0.5)
    d.ellipse([360, 250, 520, 275], fill=(60, 110, 60))
    add("s01", 72, caption(img, "Shot 1", "0.0-3.0 s", "High wide of the ranch. Dragonite's shadow sweeps the grass. Heads turn up."))

    img, d = scene()
    person(d, 150, 270)
    charizard(d, 220, 250, 0.9)
    dragonite(d, 470, 245, 1.2)
    person(d, 545, 270, 0.9, cap=(200, 60, 60), cape=True)
    add("s02", 72, caption(img, "Shot 2", "3.0-6.0 s", "Lance lands on Dragonite (east) and steps down. Charizard steps up beside Ash and glares.",
                           'LANCE: "Congratulations, Monarch. One battle, one Pokemon?"'))

    img, d = scene()
    charizard(d, 120, 260, 1.4)
    dragonite(d, 470, 240, 1.0)
    d.polygon([(150, 215), (440, 225), (440, 245), (150, 230)], fill=FIRE)
    add("s03", 96, caption(img, "Shot 3", "6.0-10.0 s", "ATTACK 1: Flamethrower hits Dragonite square. It stands and takes it, barely marked.",
                           'ASH: "Flamethrower!"'))

    img, d = scene()
    dragonite(d, 470, 260, 0.9)
    for r in range(15, 75, 12):
        d.arc([300 - r, 140 - r, 300 + r, 140 + r * 2], 200, 520, fill=(230, 240, 250), width=3)
    charizard(d, 300, 80, 0.7)
    arrow(d, (300, 220), (300, 100))
    add("s04", 96, caption(img, "Shot 4", "10.0-14.0 s", "ATTACK 2: Twister rises. Charizard takes off and rides its edge.", 'LANCE: "Twister."'))

    img, d = scene()
    dragonite(d, 450, 250, 1.0)
    charizard(d, 330, 200, 1.0)
    d.line([(355, 175), (430, 215)], fill=GLOW, width=6)
    arrow(d, (150, 120), (320, 195))
    add("s05", 72, caption(img, "Shot 5", "14.0-17.0 s", "ATTACK 3: Wing Attack strikes Dragonite's shoulder on the pass (profile, left to right)."))

    img, d = scene()
    charizard(d, 330, 250, 1.1)
    dragonite(d, 430, 245, 1.1)
    d.line([(350, 225), (395, 215)], fill=(255, 255, 255), width=4)
    add("s06a", 36, caption(img, "Shot 6a", "17.0-18.5 s", "ATTACK 4: Slash. Dragonite guards with its forearm."))

    img, d = scene(turf=True)
    charizard(d, 340, 300, 1.0)
    dragonite(d, 390, 240, 1.2)
    arrow(d, (390, 180), (350, 270))
    add("s06b", 36, caption(img, "Shot 6b", "18.5-20.0 s", "ATTACK 5: Body Press slams Charizard down on the open grass. Turf tears up."))

    img, d = scene(turf=True)
    person(d, 90, 300, 1.6)
    charizard(d, 360, 210, 0.8, flame=0.8)
    arrow(d, (360, 260), (380, 110))
    add("s07", 120, caption(img, "Shot 7", "20.0-25.0 s", "Over Ash's shoulder. Charizard rises from the torn turf and takes off.",
                           'ASH: "Up, Charizard. Make it come to you."'))

    img, d = scene(turf=True)
    person(d, 540, 290, 1.4, cap=(200, 60, 60), cape=True)
    dragonite(d, 330, 250, 0.9)
    charizard(d, 360, 120, 0.35)
    d.arc([230, 90, 470, 240], 200, 340, fill=(255, 255, 255), width=2)
    arrow(d, (300, 150), (350, 125))
    add("s08", 120, caption(img, "Shot 8", "25.0-30.0 s", "Charizard circles over Dragonite into the northern sky (into depth). Lance smiles, holds the beam."))

    img, d = reverse_scene()
    person(d, 70, 300, 2.0, cap=(200, 60, 60), cape=True)
    dragonite(d, 300, 250, 1.0)
    charizard(d, 560, 255, 0.8, facing=-1)
    arrow(d, (630, 258), (520, 258))
    d.ellipse([310, 195, 340, 220], fill=BEAM)
    add("s09a", 48, caption(img, "Shot 9a", "30.0-32.0 s", "Over Lance's shoulder, looking west. Charizard charges low from the north (frame right).",
                            'LANCE: "Hyper Beam!"'))

    img, d = reverse_scene(trench=True)
    person(d, 70, 300, 2.0, cap=(200, 60, 60), cape=True)
    dragonite(d, 300, 250, 1.0, frozen=True)
    charizard(d, 300, 90, 0.7)
    d.polygon([(330, 205), (W, 225), (W, 245), (330, 218)], fill=BEAM)
    arrow(d, (430, 200), (320, 110))
    add("s09b", 48, caption(img, "Shot 9b", "32.0-34.0 s", "ATTACK 6: Charizard pulls up over Dragonite. The beam misses north and ploughs a trench."))

    img, d = scene(trench=True, turf=True, trench_x=370)
    dragonite(d, 360, 245, 1.2, frozen=True)
    charizard(d, 230, 230, 1.1, tail_glow=True)
    d.arc([250, 180, 370, 300], 300, 60, fill=GLOW, width=6)
    add("s10", 96, caption(img, "Shot 10", "34.0-38.0 s", "ATTACK 7: Dragon Tail lands in the recharge. Dragonite reels, clutching its right arm.",
                           'ASH: "Now! Dragon Tail!"'))

    img, d = scene(trench=True, turf=True, horizon=0.45, trench_x=380)
    dragonite(d, 300, 225, 0.8)
    for r in range(15, 60, 11):
        d.arc([380 - r, 190 - r, 380 + r, 190 + r], 0, 300, fill=(230, 240, 250), width=3)
    charizard(d, 385, 185, 0.45)
    arrow(d, (330, 200), (378, 172))
    add("s11", 120, caption(img, "Shot 11", "38.0-43.0 s", "ATTACK 8: High wide. Twister carries Charizard north and down into the trench.",
                            'LANCE: "Twister, push it into the trench."'))

    img, d = scene(trench=True, turf=True, horizon=0.3)
    d.rectangle([0, 200, W, H], fill=TRENCH)
    charizard(d, 300, 270, 1.2, flame=0.4)
    dragonite(d, 430, 140, 1.0)
    arrow(d, (430, 170), (330, 240))
    add("s12", 120, caption(img, "Shot 12", "43.0-48.0 s", "ATTACK 9: Body Press clips Charizard in the trench. His tail flame gutters."))

    img, d = scene(trench=True, turf=True, horizon=0.3)
    dragonite(d, 330, 210, 1.6)
    d.ellipse([330, 115, 380, 150], fill=BEAM)
    add("s13a", 60, caption(img, "Shot 13a", "48.0-50.5 s", "Close on Dragonite. Light gathers again, very close.", 'LANCE: "Hyper Beam."'))

    img, d = reverse_scene(trench=True)
    person(d, 70, 300, 2.0, cap=(200, 60, 60), cape=True)
    dragonite(d, 300, 250, 1.0, frozen=True)
    d.polygon([(330, 230), (W, 262), (W, 282), (330, 242)], fill=BEAM)
    charizard(d, 470, 110, 0.8, flame=0.5)
    arrow(d, (470, 260), (470, 140))
    add("s13b", 60, caption(img, "Shot 13b", "50.5-53.0 s", "ATTACK 10: Over Lance's shoulder. The beam fires north down the trench. Charizard launches up."))

    img, d = scene(trench=True, turf=True, horizon=0.2)
    d.rectangle([0, 72, W, H], fill=GRASS)
    dragonite(d, 330, 250, 1.0, frozen=True)
    charizard(d, 330, 110, 1.0, tail_glow=True)
    arrow(d, (330, 150), (330, 200), GLOW)
    add("s14", 72, caption(img, "Shot 14", "53.0-56.0 s", "ATTACK 11: High, looking down. The final Dragon Tail lands. Dragonite falls.",
                           'ASH: "Finish it, Dragon Tail!"'))

    img, d = scene(trench=True, turf=True)
    dragonite(d, 380, 290, 0.8)
    person(d, 400, 260, 1.0, cap=(200, 60, 60), cape=True)
    person(d, 320, 260, 1.0)
    charizard(d, 220, 240, 1.0)
    d.polygon([(215, 190), (235, 190), (240, 60), (210, 60)], fill=FIRE)
    add("s15", 96, caption(img, "Shot 15", "56.0-60.0 s", "Lance thanks Dragonite and shakes Ash's hand. Charizard roars a flame at the sky."))
    return out


def plan():
    img = Image.new("RGB", (640, 640), (235, 235, 225))
    d = ImageDraw.Draw(img)
    d.rectangle([20, 60, 620, 620], outline=(60, 60, 60), width=2)
    d.rectangle([22, 62, 618, 230], fill=(205, 225, 175))
    # The far fence closes the field to the north. The barn stands outside it, north-west.
    d.line([(22, 100), (562, 100)], fill=FENCE, width=3)
    for x in range(30, 560, 20):
        d.line([(x, 95), (x, 105)], fill=FENCE, width=2)
    d.text((430, 82), "far fence", fill=(0, 0, 0), font=SMALL)
    d.rectangle([60, 66, 140, 92], fill=BARN_ROOF, outline=(60, 60, 60))
    d.text((148, 72), "Barn (NW, outside the fence)", fill=(0, 0, 0), font=SMALL)
    d.text((70, 205), "Far field (N): open, empty", fill=(0, 0, 0), font=SMALL)
    # The stream runs north to south along the east side, behind Lance, with a footbridge.
    d.polygon([(565, 62), (595, 62), (602, 250), (592, 450), (612, 618), (582, 618), (562, 450), (572, 250)],
              fill=WATER)
    d.rectangle([548, 448, 618, 466], fill=BRIDGE, outline=(90, 60, 30))
    d.text((470, 470), "footbridge", fill=(0, 0, 0), font=SMALL)
    d.text((500, 540), "Stream (E)", fill=(0, 0, 0), font=SMALL)
    d.polygon([(300, 360), (340, 360), (330, 120), (310, 120)], fill=TRENCH)
    d.text((345, 125), "trench (shot 9 on)", fill=(0, 0, 0), font=SMALL)
    d.text((345, 140), "ends short of the fence", fill=(0, 0, 0), font=SMALL)
    arrow(d, (320, 330), (320, 250), (90, 150, 230))
    d.text((345, 260), "beam lane N only", fill=(40, 80, 180), font=SMALL)
    # The lab and its windmill stand at the field's west edge.
    d.rectangle([40, 340, 120, 410], fill=(250, 250, 245), outline=(60, 60, 60))
    d.ellipse([124, 336, 140, 352], fill=(150, 150, 160))
    for k in range(4):
        a = math.radians(45 + 90 * k)
        d.line([(132, 344), (132 + 14 * math.cos(a), 344 + 14 * math.sin(a))], fill=BLADE, width=2)
    d.text((32, 415), "Oak's Laboratory and windmill (W)", fill=(0, 0, 0), font=SMALL)
    d.ellipse([360, 440, 392, 460], fill=TURF)
    d.text((398, 443), "torn turf (shot 6)", fill=(0, 0, 0), font=SMALL)
    d.line([(200, 380), (500, 380)], fill=(200, 40, 40), width=2)
    d.text((375, 360), "trainer axis W-E", fill=(200, 40, 40), font=SMALL)
    d.ellipse([200, 370, 216, 386], fill=(30, 30, 30))
    d.text((180, 345), "Ash", fill=(0, 0, 0), font=SMALL)
    d.ellipse([492, 370, 508, 386], fill=(40, 40, 60))
    d.text((486, 345), "Lance", fill=(0, 0, 0), font=SMALL)
    d.ellipse([305, 365, 335, 395], fill=TAN)
    d.text((300, 400), "Dragonite", fill=(0, 0, 0), font=SMALL)
    d.ellipse([250, 372, 266, 388], fill=ORANGE)
    d.text((228, 400), "Charizard", fill=(0, 0, 0), font=SMALL)
    cams = {"main 1-8, 10-12, 14-15 (faces N)": ((320, 600), (332, 600)),
            "9, 13b (faces W)": ((532, 392), (432, 410))}
    for label, ((x, y), at) in cams.items():
        d.polygon([(x, y), (x - 8, y + 14), (x + 8, y + 14)], fill=(40, 40, 160))
        d.text(at, label, fill=(40, 40, 160), font=SMALL)
    arrow(d, (45, 160), (45, 115), (0, 0, 0))
    d.text((39, 165), "N", fill=(0, 0, 0), font=FONT)
    d.line([(40, 600), (140, 600)], fill=(0, 0, 0), width=3)
    d.text((40, 580), "10 m (rough)", fill=(0, 0, 0), font=SMALL)
    d.text((30, 10), "Location plan v3: ranch behind Professor Oak's Laboratory, Pallet Town", fill=(0, 0, 0), font=FONT)
    d.text((30, 32), "Hyper Beam fires north only, away from Ash, Lance, the lab and the barn.", fill=(0, 0, 0), font=SMALL)
    return img


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ffmpeg", default=shutil.which("ffmpeg"))
    args = parser.parse_args()
    out = HERE / VERSION
    out.mkdir(exist_ok=True)
    plan().save(HERE / f"location-plan-{VERSION}.png")
    rows, total = [], 0
    for name, frames, img in panels():
        img.save(out / f"{name}.png")
        rows.append((name, frames))
        total += frames
    assert total == 1440, total
    concat = out / "animatic.txt"
    concat.write_text("".join(f"file '{n}.png'\nduration {f / FPS:.6f}\n" for n, f in rows)
                      + f"file '{rows[-1][0]}.png'\n", encoding="utf-8")
    if args.ffmpeg:
        subprocess.run([args.ffmpeg, "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(concat),
                        "-vf", f"fps={FPS},format=yuv420p", "-frames:v", "1440", "-c:v", "libx264", "-crf", "20",
                        str(out / f"animatic-{VERSION}.mp4")], check=True)
    print(f"{len(rows)} panels, {total} frames ({total / FPS:.1f} s)")


if __name__ == "__main__":
    main()
