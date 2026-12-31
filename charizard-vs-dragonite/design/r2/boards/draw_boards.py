"""Draw rough r2 boards v1 and a timed silent animatic for charizard-vs-dragonite.

Rough shapes only, drawn locally with no generation. One panel per shot in Shot-List.md (r2),
46 shots over 3,600 frames at 24 fps. Charizard and Dragonite only: no trainers, nobody else.
The location plan is the locked plan v3 (../../boards/location-plan-v3.png); it is not redrawn.
Run from any directory:
    python draw_boards.py [--ffmpeg PATH]
"""
import argparse
import math
from pathlib import Path
import shutil
import subprocess

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
VERSION = "r2-v1"
W, H = 640, 360
FPS = 24
TOTAL = 3600
try:
    FONT = ImageFont.truetype("arial.ttf", 15)
    SMALL = ImageFont.truetype("arial.ttf", 12)
except OSError:
    FONT = SMALL = ImageFont.load_default()

SKY, GRASS, FAR, WATER, TRENCH, TURF = (150, 200, 240), (95, 170, 80), (150, 195, 95), (70, 130, 200), (95, 70, 45), (120, 90, 60)
FENCE, BRIDGE, BARN_WALL, BARN_ROOF, BLADE = (150, 110, 60), (190, 150, 90), (240, 240, 235), (225, 120, 50), (240, 210, 40)
ORANGE, TEAL, CREAM, TAN, GREEN_WING = (240, 130, 40), (40, 140, 150), (250, 230, 180), (240, 170, 70), (60, 150, 120)
BEAM, FIRE, GLOW, WIND, WHITE = (170, 220, 255), (255, 150, 30), (120, 230, 200), (235, 245, 255), (255, 255, 255)


# Place ----------------------------------------------------------------------------------------

def lab_block(d, x, y, s=1.0):
    d.rectangle([x, y - 45 * s, x + 90 * s, y], fill=(245, 245, 235))
    d.polygon([(x - 8 * s, y - 45 * s), (x + 45 * s, y - 75 * s), (x + 98 * s, y - 45 * s)], fill=(190, 60, 50))
    mx, my = x + 115 * s, y - 95 * s  # the windmill tower stands at the lab's east end
    d.line([(mx, y), (mx, my)], fill=(150, 150, 160), width=max(2, int(7 * s)))
    for k in range(4):
        a = math.radians(45 + 90 * k)
        d.line([(mx, my), (mx + 24 * s * math.cos(a), my + 24 * s * math.sin(a))], fill=BLADE, width=max(2, int(5 * s)))


def barn(d, x, y, s=1.0):
    d.rectangle([x - 20 * s, y - 22 * s, x + 20 * s, y], fill=BARN_WALL)
    d.polygon([(x - 25 * s, y - 22 * s), (x, y - 36 * s), (x + 25 * s, y - 22 * s)], fill=BARN_ROOF)
    d.rectangle([x - 6 * s, y - 14 * s, x + 6 * s, y], fill=(120, 80, 50))


def field(trench=False, turf=False, horizon=0.55, lab=True, deep=False):
    """Main camera, looking north: the lab frame left, the stream frame right, the far field in depth."""
    img = Image.new("RGB", (W, H), SKY)
    d = ImageDraw.Draw(img)
    y = int(H * horizon)
    d.rectangle([0, y, W, H], fill=GRASS)
    d.rectangle([0, y, W, y + 26], fill=FAR)
    barn(d, int(W * 0.4), y + 2, 0.7)  # north-west, outside the far fence
    d.line([(0, y + 4), (int(W * 0.86), y + 4)], fill=FENCE, width=2)
    for x in range(0, int(W * 0.86), 16):
        d.line([(x, y), (x, y + 8)], fill=FENCE, width=2)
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
        d.ellipse([W * 0.42, y + 70, W * 0.56, y + 92], fill=TURF)
    if trench:  # a cut in the ground running north into the far field, ending short of the fence
        w = 34 if deep else 22
        near, far = y + 96, y + 12
        d.polygon([(430 - w - 6, near + 3), (430 + w + 6, near + 3), (433, far), (427, far)], fill=(150, 125, 85))
        d.polygon([(430 - w, near), (430 + w, near), (432, far + 2), (428, far + 2)], fill=TRENCH)
    return img, d


def west_view(trench=False):
    """Side-on, looking west: north is frame right. The lab and windmill are far off ahead, the barn far right."""
    img = Image.new("RGB", (W, H), SKY)
    d = ImageDraw.Draw(img)
    y = int(H * 0.5)
    d.rectangle([0, y, W, H], fill=GRASS)
    lab_block(d, 150, y + 4, 0.45)
    d.rectangle([W * 0.6, y, W, H], fill=FAR)
    barn(d, 560, y + 2, 0.5)  # north-west, beyond the far fence
    if trench:
        d.polygon([(330, y + 95), (W, y + 70), (W, y + 92), (330, y + 108)], fill=TRENCH)
    return img, d


def sky(ground=True, stream=False, trench=False):
    """In the air: sky with clouds, and the ranch far below at the bottom of frame."""
    img = Image.new("RGB", (W, H), SKY)
    d = ImageDraw.Draw(img)
    for cx, cy in ((90, 70), (300, 40), (520, 95), (420, 160)):
        d.ellipse([cx - 45, cy - 14, cx + 45, cy + 14], fill=WHITE)
    if ground:
        y = int(H * 0.82)
        d.rectangle([0, y, W, H], fill=FAR)
        if stream:
            d.polygon([(260, y), (300, y), (360, H), (300, H)], fill=WATER)
        if trench:
            d.polygon([(380, y + 4), (520, y + 2), (530, y + 12), (380, y + 16)], fill=TRENCH)
    return img, d


def stream_bank():
    """Close on the shallow stream by the footbridge, looking north. The west bank is frame left."""
    img = Image.new("RGB", (W, H), SKY)
    d = ImageDraw.Draw(img)
    y = int(H * 0.45)
    d.rectangle([0, y, W, H], fill=GRASS)
    d.polygon([(200, y), (380, y), (520, H), (160, H)], fill=WATER)
    d.rectangle([150, y + 35, 450, y + 45], fill=BRIDGE)
    d.line([(150, y + 25), (450, y + 25)], fill=BRIDGE, width=3)
    return img, d


def trench_view(up=False):
    """Inside the trench: looking down into it, or up from its floor at the sky."""
    img = Image.new("RGB", (W, H), TRENCH)
    d = ImageDraw.Draw(img)
    if up:
        d.polygon([(160, 0), (480, 0), (420, 150), (220, 150)], fill=SKY)
        d.polygon([(0, H), (220, 150), (0, 150)], fill=(80, 60, 40))
        d.polygon([(W, H), (420, 150), (W, 150)], fill=(80, 60, 40))
    else:
        d.rectangle([0, 0, 150, H], fill=GRASS)
        d.rectangle([490, 0, W, H], fill=GRASS)
        d.rectangle([150, 0, 175, H], fill=(80, 60, 40))
        d.rectangle([465, 0, 490, H], fill=(80, 60, 40))
    return img, d


# Characters and effects -------------------------------------------------------------------------

def charizard(d, x, y, s=1.0, flame=1.0, tail_glow=False, facing=1, wings_glow=False, claws=False):
    wing = GLOW if wings_glow else TEAL
    d.polygon([(x - 10 * s, y), (x - 60 * s * facing, y - 35 * s), (x - 20 * s * facing, y - 5 * s)], fill=wing)
    d.polygon([(x + 10 * s, y), (x + 40 * s * facing, y - 40 * s), (x + 20 * s * facing, y - 5 * s)], fill=wing)
    d.ellipse([x - 18 * s, y - 25 * s, x + 18 * s, y + 25 * s], fill=ORANGE)
    d.ellipse([x - 10 * s, y - 10 * s, x + 10 * s, y + 22 * s], fill=CREAM)
    d.ellipse([x + (6 * facing - 12) * s, y - 45 * s, x + (6 * facing + 12) * s, y - 22 * s], fill=ORANGE)
    tx, ty = x - 30 * s * facing, y + 25 * s
    d.line([(x - 10 * s * facing, y + 18 * s), (tx, ty)], fill=GLOW if tail_glow else ORANGE, width=max(2, int(7 * s)))
    r = 9 * s * flame
    d.ellipse([tx - r, ty - 2 * r, tx + r, ty], fill=FIRE)
    if claws:
        cx = x + 24 * s * facing
        for k in (-6, 0, 6):
            d.line([(cx, y + k * s), (cx + 14 * s * facing, y + (k - 6) * s)], fill=WHITE, width=2)


def dragonite(d, x, y, s=1.0, frozen=False, arm=False, glow=False):
    d.polygon([(x - 25 * s, y - 15 * s), (x - 55 * s, y - 35 * s), (x - 30 * s, y)], fill=GREEN_WING)
    d.polygon([(x + 25 * s, y - 15 * s), (x + 55 * s, y - 35 * s), (x + 30 * s, y)], fill=GREEN_WING)
    d.ellipse([x - 30 * s, y - 35 * s, x + 30 * s, y + 35 * s], fill=TAN)
    d.ellipse([x - 18 * s, y - 15 * s, x + 18 * s, y + 30 * s], fill=CREAM)
    d.ellipse([x - 18 * s, y - 62 * s, x + 18 * s, y - 30 * s], fill=TAN)
    d.line([(x - 6 * s, y - 60 * s), (x - 14 * s, y - 80 * s)], fill=TAN, width=max(2, int(3 * s)))
    d.line([(x + 6 * s, y - 60 * s), (x + 14 * s, y - 80 * s)], fill=TAN, width=max(2, int(3 * s)))
    if glow:
        d.ellipse([x - 10 * s, y - 48 * s, x + 10 * s, y - 34 * s], fill=BEAM)
    if arm:  # the hurt right arm, tucked (Dragonite's right is frame left when it faces camera)
        d.ellipse([x - 34 * s, y - 8 * s, x - 18 * s, y + 10 * s], fill=(200, 130, 60))
    if frozen:
        d.text((x - 22 * s, y + 38 * s), "frozen", fill=(30, 30, 30), font=SMALL)


def shadow(d, x, y, w):
    d.ellipse([x - w, y - w * 0.18, x + w, y + w * 0.18], fill=(60, 110, 50))


def arrow(d, a, b, colour=WHITE):
    d.line([a, b], fill=colour, width=3)
    ang = math.atan2(b[1] - a[1], b[0] - a[0])
    for k in (2.6, -2.6):
        d.line([b, (b[0] + 12 * math.cos(ang + k), b[1] + 12 * math.sin(ang + k))], fill=colour, width=3)


def stream_of(d, a, b, colour, width):
    d.line([a, b], fill=colour, width=width)
    d.ellipse([b[0] - width, b[1] - width, b[0] + width, b[1] + width], fill=colour)


def vortex(d, x, y, s=1.0):
    for k in range(5):
        r = (12 + 10 * k) * s
        d.arc([x - r, y - r * 1.6, x + r, y + r * 0.4], 200, 520, fill=WIND, width=3)


def spray(d, x0, x1, y0, y1):
    for i in range(60):
        px = x0 + (x1 - x0) * ((i * 37) % 100) / 100
        py = y0 + (y1 - y0) * ((i * 61) % 100) / 100
        d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=WHITE)


def caption(img, shot, frames, text):
    d = ImageDraw.Draw(img, "RGBA")
    d.rectangle([0, 0, W, 44], fill=(0, 0, 0, 150))
    a, b = frames
    d.text((8, 5), f"{shot}  {a / FPS:.1f}-{(b + 1) / FPS:.1f} s  frames {a}-{b}   boards {VERSION}",
           fill=(255, 230, 120), font=FONT)
    d.text((8, 24), text, fill=WHITE, font=SMALL)
    return img


# Panels -------------------------------------------------------------------------------------------

def p01():
    img, d = field()
    shadow(d, 330, 290, 120)
    arrow(d, (150, 300), (520, 260))
    return img, "Wide. A huge shadow sweeps across the ranch."


def p02():
    img, d = field()
    charizard(d, 130, 290, 1.6, facing=1)
    dragonite(d, 420, 170, 0.9)
    arrow(d, (420, 90), (420, 150))
    return img, "Over Charizard's shoulder: Dragonite lands in the middle of the field."


def p03():
    img = Image.new("RGB", (W, H), SKY)
    d = ImageDraw.Draw(img)
    charizard(d, 300, 230, 3.2, facing=1)
    return img, "Close-up, low: Charizard steps forward and roars a challenge."


def p04():
    img, d = field(lab=False)
    dragonite(d, 330, 250, 2.0)
    return img, "Medium: Dragonite meets the glare, sets its feet and waits."


def p05():
    img, d = field()
    charizard(d, 200, 270, 2.2, flame=1.5, facing=1)
    stream_of(d, (250, 200), (330, 195), FIRE, 10)
    return img, "Low, fast push-in: Charizard plants; fire leaves his jaws."


def p06():
    img, d = field()
    charizard(d, 90, 300, 2.0, facing=1)
    dragonite(d, 470, 240, 1.3)
    stream_of(d, (130, 230), (450, 230), FIRE, 16)
    return img, "Over the shoulder, travelling with the fire: attack 1 hits; Dragonite takes it, barely marked."


def p07():
    img, d = field()
    dragonite(d, 450, 260, 1.2)
    vortex(d, 230, 230, 1.3)
    charizard(d, 230, 150, 0.9, facing=-1)
    return img, "Medium wide: attack 2, Twister throws Charizard up off balance."


def p08():
    img, d = field()
    dragonite(d, 450, 260, 1.2)
    vortex(d, 230, 230, 1.0)
    charizard(d, 360, 190, 1.1, facing=1, wings_glow=True)
    arrow(d, (250, 140), (400, 210))
    return img, "Tracking left to right: attack 3, Wing Attack across Dragonite's shoulder."


def p09():
    img, d = field()
    charizard(d, 290, 270, 1.6, facing=1, claws=True)
    dragonite(d, 400, 260, 1.6)
    return img, "Medium, low: attack 4, Slash meets Dragonite's raised left forearm and is guarded."


def p10():
    img, d = field(turf=True)
    dragonite(d, 330, 250, 1.6)
    charizard(d, 260, 320, 1.4, facing=-1)
    arrow(d, (360, 280), (280, 320))
    return img, "Low, side-on: attack 5, Body Press slams Charizard down; the turf tears up."


def p11():
    img, d = field(turf=True)
    charizard(d, 300, 260, 2.6, flame=1.5, facing=1)
    return img, "Close, low: Charizard gets up roaring, tail flame flaring."


def p12():
    img, d = field(turf=True)
    dragonite(d, 360, 270, 1.0)
    vortex(d, 470, 180, 0.9)
    charizard(d, 520, 90, 0.8, facing=1)
    arrow(d, (300, 220), (560, 70))
    return img, "Wide, rising: attack 6, Twister misses; both climb east over the stream."


def p13():
    img, d = sky(stream=True)
    charizard(d, 260, 170, 1.2, facing=1, wings_glow=True)
    dragonite(d, 390, 170, 1.2)
    return img, "Aerial, side-on: they cross; attack 7, the pass glances off Dragonite's raised arm."


def p14():
    img, d = sky(stream=False)
    charizard(d, 220, 200, 1.3, facing=1, wings_glow=True)
    dragonite(d, 470, 110, 0.9)
    arrow(d, (300, 200), (600, 240))
    return img, "Flying with Charizard: attack 8, Dragonite rolls away; he overshoots and turns back."


def p15():
    img, d = field(lab=False, horizon=0.5)
    dragonite(d, 330, 300, 2.0, glow=True)
    charizard(d, 330, 150, 0.6, facing=1)
    return img, "From behind Dragonite, looking north: Charizard flies straight in; light gathers."


def p16():
    img, d = west_view()
    dragonite(d, 120, 270, 1.2, glow=True)
    stream_of(d, (140, 235), (620, 215), BEAM, 12)
    charizard(d, 520, 140, 1.0, facing=-1)
    return img, "Wide, side-on, looking west (north is frame right): attack 9, he breaks off; the beam passes his wingtip."


def p17():
    img, d = field(trench=True)
    charizard(d, 470, 110, 0.8, facing=-1)
    d.text((440, 70), "tumbling", fill=(30, 30, 30), font=SMALL)
    return img, "High wide, looking north: the beam ploughs a trench, ending short of the far fence."


def p18():
    img, d = field(trench=True, lab=False)
    dragonite(d, 320, 260, 2.0, frozen=True)
    return img, "Medium: Dragonite frozen in the recharge."


def p19():
    img, d = sky(ground=False)
    charizard(d, 320, 210, 2.6, facing=1)
    return img, "Close: Charizard stares at the frozen Dragonite a beat too long."


def p20():
    img, d = field(trench=True, lab=False)
    dragonite(d, 330, 290, 1.4)
    charizard(d, 330, 110, 0.9, facing=1)
    arrow(d, (330, 140), (330, 220))
    return img, "From behind Dragonite: he dives, but it moves again and turns to face him."


def p21():
    img, d = sky(ground=False)
    charizard(d, 270, 200, 1.8, facing=1)
    dragonite(d, 400, 190, 1.8)
    return img, "Medium two-shot: he reaches for its shoulders and hesitates; no hand closes."


def p22():
    img, d = sky(stream=True)
    dragonite(d, 330, 130, 1.4)
    charizard(d, 300, 240, 1.2, facing=-1)
    arrow(d, (330, 180), (300, 300))
    return img, "Low, looking up: attack 10, Body Press drives him down towards the stream."


def p23():
    img, d = stream_bank()
    charizard(d, 330, 300, 1.4, flame=0.6, facing=1)
    spray(d, 260, 400, 240, 300)
    d.text((360, 230), "steam", fill=WHITE, font=SMALL)
    return img, "Wide, side-on: he hits the stream; steam rises; he holds his tail up out of the water."


def p24():
    img, d = stream_bank()
    charizard(d, 320, 280, 2.2, flame=0.4, facing=1)
    dragonite(d, 480, 90, 0.7)
    return img, "Close, tilting up: tail flame small but lit; soaked, he glares up at Dragonite."


def p25():
    img, d = stream_bank()
    dragonite(d, 330, 90, 1.0)
    vortex(d, 330, 240, 1.4)
    spray(d, 220, 450, 180, 330)
    charizard(d, 330, 300, 0.9, flame=0.4, facing=1)
    return img, "High angle: attack 11, Twister spins down over the water and throws up spray."


def p26():
    img, d = stream_bank()
    spray(d, 250, 450, 200, 320)
    charizard(d, 150, 280, 1.4, flame=0.4, facing=-1)
    arrow(d, (230, 290), (90, 290))
    return img, "Medium, low: unable to climb, he scrambles out onto the west bank."


def p27():
    img, d = field(trench=True, turf=True)
    dragonite(d, 360, 250, 1.5)
    charizard(d, 240, 280, 1.2, flame=0.5, facing=1)
    return img, "Medium wide: Dragonite lands on open ground and braces."


def p28():
    img, d = field(trench=True, turf=True)
    dragonite(d, 340, 250, 1.5)
    charizard(d, 420, 290, 1.2, flame=0.5, facing=-1)
    arrow(d, (360, 260), (420, 290))
    return img, "Low, side-on: attack 12, Body Press clips him; he rolls and comes up by the trench."


def p29():
    img, d = field(trench=True)
    charizard(d, 320, 250, 2.6, flame=0.3, facing=1)
    d.text((280, 330), "on one knee", fill=(30, 30, 30), font=SMALL)
    return img, "Close: on one knee, breathing hard, the tail flame guttering."


def p30():
    img, d = field(trench=True)
    dragonite(d, 140, 300, 2.2)
    charizard(d, 430, 240, 1.4, flame=1.0, facing=-1)
    return img, "Over Dragonite's shoulder: he gets back up; the flame flares again."


def p31():
    img, d = sky()
    charizard(d, 320, 90, 0.9, flame=0.8, facing=1)
    arrow(d, (320, 300), (320, 140))
    return img, "Low angle, looking up: he climbs high into the sky."


def p32():
    img, d = sky(ground=False)
    dragonite(d, 320, 320, 1.4, glow=True)
    charizard(d, 320, 80, 0.7, flame=0.8, facing=1)
    arrow(d, (320, 110), (320, 220))
    return img, "From below, past Dragonite: he dives straight down; light gathers at its mouth."


def p33():
    img, d = field(trench=True)
    dragonite(d, 330, 270, 1.3, frozen=True)
    stream_of(d, (330, 220), (330, 0), BEAM, 12)
    charizard(d, 470, 120, 0.9, flame=0.8, facing=-1)
    return img, "Wide: attack 13, he breaks away; the beam goes up into the empty sky; Dragonite freezes."


def p34():
    img, d = field(trench=True)
    dragonite(d, 330, 270, 1.6, frozen=True)
    charizard(d, 220, 170, 1.4, flame=0.8, tail_glow=True, facing=1)
    arrow(d, (250, 200), (300, 245), GLOW)
    return img, "Low angle: attack 14, Dragon Tail comes down on its right shoulder (frame left). Super effective."


def p35():
    img, d = field(trench=True)
    dragonite(d, 330, 280, 1.6, arm=True)
    charizard(d, 160, 230, 0.9, flame=0.8, facing=1)
    return img, "Medium: Dragonite gets up holding its right arm."


def p36():
    img, d = field(trench=True)
    dragonite(d, 420, 260, 1.4, arm=True)
    charizard(d, 220, 260, 1.2, flame=0.8, facing=1)
    arrow(d, (380, 260), (300, 260))
    return img, "Medium wide: Dragonite charges, right arm tucked; Charizard meets it head-on."


def p37():
    img = Image.new("RGB", (W, H), SKY)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 220, W, H], fill=GRASS)
    dragonite(d, 380, 220, 2.0, arm=True)
    charizard(d, 260, 270, 1.5, flame=0.8, facing=1, claws=True)
    return img, "Close two-shot: attack 15, Slash guarded; attack 16, its shoulder check misses as he slips under."


def p38():
    img, d = field(trench=True)
    dragonite(d, 300, 250, 1.3, arm=True)
    charizard(d, 430, 230, 1.1, flame=0.8, facing=1, wings_glow=True)
    arrow(d, (330, 260), (470, 220))
    return img, "Tracking: attack 17, his Wing Attack grazes the hurt arm on the way out."


def p39():
    img, d = field(trench=True)
    dragonite(d, 400, 240, 1.5, arm=True)
    charizard(d, 450, 300, 1.1, flame=0.6, facing=-1)
    arrow(d, (410, 260), (440, 300))
    return img, "Low angle: attack 18, Body Press, left side leading, drives him down into the trench."


def p40():
    img, d = trench_view()
    charizard(d, 320, 230, 1.6, flame=0.3, facing=1)
    shadow(d, 320, 120, 90)
    return img, "High angle into the trench: pinned, walls on both sides, tail flame guttering."


def p41():
    img, d = trench_view()
    dragonite(d, 560, 120, 1.6, arm=True, glow=True)
    charizard(d, 320, 260, 1.0, flame=0.3, facing=1)
    return img, "Over Dragonite's shoulder at the edge: light gathers, closer than ever."


def p42():
    img, d = trench_view(up=True)
    charizard(d, 320, 120, 1.4, flame=0.5, facing=1)
    stream_of(d, (480, 40), (360, 300), BEAM, 14)
    return img, "From the trench floor: attack 19, he launches up through the beam's edge; Dragonite freezes."


def p43():
    img, d = field(trench=True, deep=True)
    dragonite(d, 330, 260, 1.6, arm=True, frozen=True)
    charizard(d, 230, 200, 1.4, flame=0.5, tail_glow=True, facing=1)
    arrow(d, (250, 220), (310, 250), GLOW)
    return img, "Medium: attack 20, the last Dragon Tail lands on Dragonite's chest."


def p44():
    img, d = field(trench=True, deep=True)
    dragonite(d, 360, 310, 1.1, arm=True)
    d.text((330, 340), "down", fill=(30, 30, 30), font=SMALL)
    charizard(d, 220, 270, 1.1, flame=0.5, facing=1)
    return img, "Wide: Dragonite falls and can't go on; Charizard lands, still on his feet."


def p45():
    img, d = field(trench=True, deep=True)
    dragonite(d, 400, 260, 1.5, arm=True)
    charizard(d, 240, 260, 1.5, flame=0.5, facing=1)
    return img, "Medium two-shot: Dragonite gets up; Charizard lowers his flame; they hold each other's look."


def p46():
    img, d = field(trench=True, deep=True)
    charizard(d, 450, 280, 1.5, flame=0.6, facing=-1)
    stream_of(d, (440, 210), (470, 40), FIRE, 10)
    dragonite(d, 130, 120, 0.5)
    arrow(d, (230, 140), (150, 120))
    return img, "Wide, low: Dragonite flies off towards the lab; Charizard roars a flame into the sky."


# Shot boundaries, from Shot-List.md (r2). Each start frame; the film ends at 3,600.
STARTS = [0, 60, 120, 168, 216, 252, 360, 432, 504, 576, 696, 768,
          900, 984, 1104, 1152, 1212, 1296, 1368, 1404, 1440, 1536, 1656, 1728,
          1800, 1896, 1992, 2076, 2160, 2232, 2304, 2376, 2448, 2520, 2604,
          2700, 2772, 2820, 2880, 2976, 3072, 3144, 3264, 3336, 3408, 3480]
BUILDERS = [globals()[f"p{n:02d}"] for n in range(1, 47)]


def panels(clean=False):
    ends = STARTS[1:] + [TOTAL]
    for n, (builder, a, b) in enumerate(zip(BUILDERS, STARTS, ends), start=1):
        img, text = builder()
        yield f"s{n:02d}", b - a, img if clean else caption(img, f"Shot {n}", (a, b - 1), text)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ffmpeg", default=shutil.which("ffmpeg"))
    args = parser.parse_args()
    # The work copy carries shot, time and action labels. The screening copy has none, for a cold read.
    for folder, clean, film in (("v1", False, f"animatic-{VERSION}.mp4"), ("v1-clean", True, f"animatic-{VERSION}-clean.mp4")):
        out = HERE / folder
        out.mkdir(exist_ok=True)
        rows, total = [], 0
        for name, frames, img in panels(clean):
            img.save(out / f"{name}.png")
            rows.append((name, frames))
            total += frames
        assert total == TOTAL, total
        assert len(rows) == 46, len(rows)
        concat = out / "animatic.txt"
        concat.write_text("".join(f"file '{n}.png'\nduration {f / FPS:.6f}\n" for n, f in rows)
                          + f"file '{rows[-1][0]}.png'\n", encoding="utf-8", newline="\n")
        if args.ffmpeg:
            subprocess.run([args.ffmpeg, "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(concat),
                            "-vf", f"fps={FPS},format=yuv420p", "-frames:v", str(TOTAL), "-c:v", "libx264", "-crf", "20",
                            str(out / film)], check=True)
        print(f"{folder}: {len(rows)} panels, {total} frames ({total / FPS:.1f} s)")


if __name__ == "__main__":
    main()
