"""Measure one video export against a delivery profile. No network, uploads or edits.

The tool reads the actual file: container and stream facts, photosensitive flashing
and loudness. A named reviewer then signs off what needs eyes and ears. A pass is
evidence for delivery only. It never authorises publishing or spending.
"""
import argparse
from collections import deque
from datetime import date
from fractions import Fraction
import hashlib
import math
import os
from pathlib import Path
import shutil
import struct
import subprocess
import sys

if __name__ == "__main__":
    # Isolated Python (-I) omits the script directory.
    sys.path.insert(0, str(Path(__file__).resolve().parent))

import numpy as np

import canon

SCHEMA = "delivery/v1"
TOOL = "delivery.py/1"
IDENTITY = canon.IDENTITY
REQ, REC = "required", "recommended"
MP4_BRANDS = {"isom", "iso2", "iso3", "iso4", "iso5", "iso6", "mp41", "mp42"}
GRID = 48         # analysis cells across the picture
FIELD = 3         # a 10-degree field is about a third of the width and height (WCAG 341 x 256 at 1024 x 768)
AREA = 0.25       # flashing counts when it covers more than a quarter of the screen or of that field
BITRATE_ALLOWANCE = 0.95  # YouTube's bitrates are references; encoders average slightly under their target
PAD = 32          # samples of context either side of each true-peak chunk
CHUNK = 480000    # samples per loudness chunk
SIGNOFF = ("playback", "sync", "patterns", "captions", "rights", "ai_disclosure", "warnings")
PLACEHOLDERS = {"-", "?", "unknown", "todo", "tbd", "pending", "n/a", "none"}

PROFILES = {
    "youtube": dict(
        video_codecs=("avc1", "avc3"), audio_codecs=("aac-lc", "opus"), audio_rate=48000, channels=2,
        # Recommended SDR upload bitrates in bit/s by the shorter picture side: (24-30 fps, 48-60 fps).
        video_bitrate={2160: (35e6, 53e6), 1440: (16e6, 24e6), 1080: (8e6, 12e6), 720: (5e6, 7.5e6),
                       480: (2.5e6, 4e6), 360: (1e6, 1.5e6)},
        audio_bitrate={1: 128000, 2: 384000, 6: 512000},
        aspect="16:9", loudness=-14.0, tolerance=1.0, true_peak=-1.0),
}

HIGH = {100, 110, 122, 244, 44, 83, 86, 118, 128, 138, 139, 134, 135}
SAR = {1: [1, 1], 2: [12, 11], 3: [10, 11], 4: [16, 11], 5: [40, 33], 6: [24, 11], 7: [20, 11],
       8: [32, 11], 9: [80, 33], 10: [18, 11], 11: [15, 11], 12: [64, 33], 13: [160, 99],
       14: [4, 3], 15: [3, 2], 16: [2, 1]}


# Container ---------------------------------------------------------------------------------

class Bits:
    """Read a bit string MSB first, with H.264 exp-Golomb codes."""

    def __init__(self, data):
        self.data, self.pos = bytes(data), 0

    def u(self, n):
        value = 0
        for _ in range(n):
            byte = self.pos >> 3
            canon.require(byte < len(self.data), "Truncated parameter set")
            value = value << 1 | (self.data[byte] >> (7 - (self.pos & 7))) & 1
            self.pos += 1
        return value

    def ue(self):
        zeros = 0
        while not self.u(1):
            zeros += 1
            canon.require(zeros <= 31, "Bad exp-Golomb code")
        return (1 << zeros) - 1 + self.u(zeros)

    def se(self):
        k = self.ue()
        return (k + 1) // 2 if k & 1 else -(k // 2)


def rbsp(nal):
    """Drop the NAL header byte and emulation-prevention bytes (00 00 03)."""
    out, zeros = bytearray(), 0
    for b in nal[1:]:
        if zeros >= 2 and b == 3:
            zeros = 0
            continue
        out.append(b)
        zeros = zeros + 1 if b == 0 else 0
    return bytes(out)


def parse_sps(nal):
    """Read the H.264 sequence parameter set as far as the VUI colour description."""
    r = Bits(rbsp(nal))
    profile, _, level = r.u(8), r.u(8), r.u(8)
    r.ue()
    chroma, depth = 1, 8
    if profile in HIGH:
        chroma = r.ue()
        if chroma == 3:
            r.u(1)
        depth = 8 + r.ue()
        r.ue()
        r.u(1)
        if r.u(1):
            for i in range(12 if chroma == 3 else 8):
                if r.u(1):
                    last = nxt = 8
                    for _ in range(16 if i < 6 else 64):
                        if nxt:
                            nxt = (last + r.se()) % 256
                        last = nxt or last
    r.ue()
    poc = r.ue()
    if poc == 0:
        r.ue()
    elif poc == 1:
        r.u(1)
        r.se()
        r.se()
        for _ in range(r.ue()):
            r.se()
    r.ue()
    r.u(1)
    r.ue()
    r.ue()
    progressive = r.u(1)
    if not progressive:
        r.u(1)
    r.u(1)
    if r.u(1):
        for _ in range(4):
            r.ue()
    out = dict(profile=profile, level=level, chroma=chroma, bit_depth=depth,
               progressive=bool(progressive), sar=None, full_range=None, colour=None)
    if r.u(1):
        if r.u(1):
            idc = r.u(8)
            out["sar"] = [r.u(16), r.u(16)] if idc == 255 else SAR.get(idc)
        if r.u(1):
            r.u(1)
        if r.u(1):
            r.u(3)
            out["full_range"] = bool(r.u(1))
            if r.u(1):
                out["colour"] = [r.u(8), r.u(8), r.u(8)]
    return out


def parse_pps(nal):
    r = Bits(rbsp(nal))
    r.ue()
    r.ue()
    return dict(cabac=bool(r.u(1)))


def parse_avcc(body):
    canon.require(len(body) >= 7 and body[0] == 1, "Damaged avcC box")
    pos, sets = 6, []
    for count in (body[5] & 31, None):
        if count is None:
            count = body[pos]
            pos += 1
        found = []
        for _ in range(count):
            size = struct.unpack_from(">H", body, pos)[0]
            found.append(body[pos + 2:pos + 2 + size])
            pos += 2 + size
        sets.append(found)
    canon.require(sets[0] and sets[1] and pos <= len(body), "avcC lacks parameter sets")
    info = parse_sps(sets[0][0])
    info.update(parse_pps(sets[1][0]))
    return info


def descriptor(body, pos):
    tag, size = body[pos], 0
    pos += 1
    for _ in range(4):
        b = body[pos]
        pos += 1
        size = size << 7 | b & 0x7F
        if not b & 0x80:
            break
    return tag, pos, pos + size


def parse_esds(body):
    """Return the audio format name and average bitrate from an MPEG-4 elementary stream descriptor."""
    tag, pos, _ = descriptor(body, 4)
    canon.require(tag == 3, "Damaged esds box")
    flags = body[pos + 2]
    pos += 3
    if flags & 0x80:
        pos += 2
    if flags & 0x40:
        pos += 1 + body[pos]
    if flags & 0x20:
        pos += 2
    tag, start, end = descriptor(body, pos)
    canon.require(tag == 4, "Damaged esds box")
    oti = body[start]
    bitrate = struct.unpack_from(">I", body, start + 9)[0]
    aot = None
    if start + 13 < end:
        tag, s, e = descriptor(body, start + 13)
        if tag == 5 and e > s:
            r = Bits(body[s:e])
            aot = r.u(5)
            if aot == 31:
                aot = 32 + r.u(6)
    if oti == 0x67 or (oti == 0x40 and aot == 2):
        name = "aac-lc"
    elif oti == 0x40:
        name = f"aac-{aot}"
    else:
        name = f"mp4a-{oti:#04x}"
    return name, bitrate or None


def children(data, start=0, end=None):
    end = len(data) if end is None else end
    pos = start
    while pos < end:
        canon.require(end - pos >= 8, "Damaged MP4 box")
        size, kind = struct.unpack_from(">I4s", data, pos)
        head = 8
        if size == 1:
            canon.require(end - pos >= 16, "Damaged MP4 box")
            size, head = struct.unpack_from(">Q", data, pos + 8)[0], 16
        elif size == 0:
            size = end - pos
        canon.require(head <= size <= end - pos, "Damaged MP4 box")
        yield kind.decode("latin-1"), data[pos + head:pos + size]
        pos += size


def find(data, *path):
    for kind in path:
        data = next((body for k, body in children(data) if k == kind), None)
        if data is None:
            return None
    return data


def top_level(path):
    size = path.stat().st_size
    order, ftyp, moov, pos = [], b"", None, 0
    with path.open("rb") as f:
        while pos < size:
            f.seek(pos)
            header = f.read(16)
            canon.require(len(header) >= 8, "Damaged MP4 file")
            n, kind = struct.unpack_from(">I4s", header)
            head = 8
            if n == 1:
                canon.require(len(header) == 16, "Damaged MP4 file")
                n, head = struct.unpack_from(">Q", header, 8)[0], 16
            elif n == 0:
                n = size - pos
            canon.require(head <= n <= size - pos, "Damaged MP4 file")
            kind = kind.decode("latin-1")
            order.append(kind)
            if kind in ("ftyp", "moov"):
                canon.require(kind != "moov" or moov is None, "More than one moov box")
                canon.require(n - head <= 1 << 26, "moov box too large to read")
                f.seek(pos + head)
                body = f.read(n - head)
                if kind == "ftyp":
                    ftyp = body
                else:
                    moov = body
            pos += n
    return size, order, ftyp, moov


def track(trak):
    hdlr, mdhd = find(trak, "mdia", "hdlr"), find(trak, "mdia", "mdhd")
    stbl = find(trak, "mdia", "minf", "stbl")
    canon.require(hdlr is not None and mdhd is not None and stbl is not None, "Incomplete MP4 track")
    kind = hdlr[8:12].decode("latin-1")
    scale, length = struct.unpack_from(">IQ" if mdhd[0] == 1 else ">II", mdhd, 20 if mdhd[0] == 1 else 12)
    elst = find(trak, "edts", "elst")
    stts, stsz, stsd = find(stbl, "stts"), find(stbl, "stsz"), find(stbl, "stsd")
    canon.require(stts is not None and stsz is not None and stsd is not None and scale > 0,
                  "Track lacks timing or sample tables")
    runs = [struct.unpack_from(">II", stts, 8 + 8 * i) for i in range(struct.unpack_from(">I", stts, 4)[0])]
    fixed, count = struct.unpack_from(">II", stsz, 4)
    stored = fixed * count if fixed else int(np.frombuffer(stsz, ">u4", count, 12).sum(dtype=np.int64))
    seconds = length / scale
    codec, entry = next(children(stsd, 8))
    info = dict(kind=kind, codec=codec, edits=struct.unpack_from(">I", elst, 4)[0] if elst else 0,
                duration_s=round(seconds, 3), samples=count,
                bitrate=round(stored * 8 / seconds) if seconds else None)
    if kind == "vide":
        body = runs[:-1] if len(runs) > 1 and runs[-1][0] == 1 else runs
        deltas = sorted({d for n, d in body if n})
        info.update(constant=len(deltas) == 1,
                    fps=str(Fraction(scale, deltas[0])) if len(deltas) == 1 and deltas[0] else None,
                    fps_range=[round(scale / deltas[-1], 3), round(scale / deltas[0], 3)] if deltas and deltas[0] else None)
        stss = find(stbl, "stss")
        if stss is None:
            info["keyframe_max"] = 1
        else:
            sync = np.frombuffer(stss, ">u4", struct.unpack_from(">I", stss, 4)[0], 8).astype(np.int64)
            gaps = np.diff(np.r_[sync, count + 1]) if sync.size else np.array([count])
            info["keyframe_max"] = int(gaps.max()) if sync.size and sync[0] == 1 else None
        info["reorder"] = find(stbl, "ctts") is not None
        width, height = struct.unpack_from(">HH", entry, 24)
        info.update(width=width, height=height, sar=None, colour=None, full_range=None, avc=None)
        boxes = dict(children(entry, 78))
        if "avcC" in boxes:
            avc = parse_avcc(boxes["avcC"])
            info.update(sar=avc.pop("sar"), colour=avc.pop("colour"), full_range=avc.pop("full_range"), avc=avc)
        if "pasp" in boxes:
            info["sar"] = list(struct.unpack_from(">II", boxes["pasp"]))
        colr = boxes.get("colr", b"")
        if colr[:4] in (b"nclx", b"nclc"):
            info["colour"] = list(struct.unpack_from(">HHH", colr, 4))
            if colr[:4] == b"nclx":
                info["full_range"] = bool(colr[10] >> 7)
    elif kind == "soun":
        version = struct.unpack_from(">H", entry, 8)[0]
        channels, rate, skip = struct.unpack_from(">H", entry, 16)[0], struct.unpack_from(">I", entry, 24)[0] >> 16, 28
        if version == 1:
            skip = 44
        elif version == 2:
            rate, channels, skip = round(struct.unpack_from(">d", entry, 32)[0]), struct.unpack_from(">I", entry, 40)[0], 64
        name, declared = codec.lower(), None
        boxes = dict(children(entry, skip))
        esds = boxes.get("esds") or (find(boxes["wave"], "esds") if "wave" in boxes else None)
        if esds is not None:
            name, declared = parse_esds(esds)
        info.update(format=name, rate=rate, channels=channels, declared_bitrate=declared)
    return info


def probe(path):
    """Read container and stream facts from an MP4 file without decoding media."""
    path = Path(path)
    try:
        size, order, ftyp, moov = top_level(path)
        canon.require(moov is not None, "No moov box. Export a complete MP4")
        brands = [ftyp[0:4].decode("latin-1")] if len(ftyp) >= 8 else []
        brands += [ftyp[i:i + 4].decode("latin-1") for i in range(8, len(ftyp) - 3, 4)]
        return dict(bytes=size, brands=brands, boxes=order[:12],
                    faststart="mdat" in order and order.index("moov") < order.index("mdat"),
                    fragmented="moof" in order or find(moov, "mvex") is not None,
                    tracks=[track(body) for kind, body in children(moov) if kind == "trak"])
    except (struct.error, IndexError, StopIteration) as exc:
        raise ValueError(f"Damaged or unsupported MP4 structure ({type(exc).__name__})") from None


# Picture -----------------------------------------------------------------------------------

def _linear():
    v = np.arange(256) / 255.0
    return np.where(v <= 0.04045, v / 12.92, ((v + 0.055) / 1.055) ** 2.4).astype(np.float32)


LINEAR = _linear()


def cells(bgr):
    """Average linear relative luminance and the IRIS red measure over a grid of cells."""
    import cv2
    h, w = bgr.shape[:2]
    size = (GRID, max(1, round(GRID * h / w)))
    lin = LINEAR[bgr]
    b, g, r = lin[..., 0], lin[..., 1], lin[..., 2]
    y = 0.2126 * r + 0.7152 * g + 0.0722 * b
    red = np.where(r >= 0.8 * (r + g + b), 320.0 * np.maximum(r - g - b, 0.0), 0.0).astype(np.float32)
    return (cv2.resize(y, size, interpolation=cv2.INTER_AREA).astype(np.float64),
            cv2.resize(red, size, interpolation=cv2.INTER_AREA).astype(np.float64))


def decoded(path):
    import cv2
    cap = cv2.VideoCapture(str(path))
    canon.require(cap.isOpened(), "OpenCV cannot open the video")
    try:
        while True:
            ok, frame = cap.read()
            if not ok:
                return
            yield cells(frame)
    finally:
        cap.release()


class Transitions:
    """Per-cell changes between adjacent peaks and valleys (WCAG 2.3.1, note 2)."""

    def __init__(self, first, threshold, dark=None):
        self.th, self.dark = threshold, dark
        self.lo, self.hi, self.start, self.ext = (first.copy() for _ in range(4))
        self.dir = np.zeros(first.shape, np.int8)
        self.done = np.zeros(first.shape, bool)

    def step(self, v):
        """Return the cells that complete a transition at this frame."""
        th, d, ext = self.th, self.dir, self.ext
        idle = d == 0
        self.lo = np.where(idle, np.minimum(self.lo, v), self.lo)
        self.hi = np.where(idle, np.maximum(self.hi, v), self.hi)
        rise = idle & (v - self.lo >= th)
        fall = idle & ~rise & (self.hi - v >= th)
        flip_down = (d == 1) & (ext - v >= th)
        flip_up = (d == -1) & (v - ext >= th)
        extend = ((d == 1) & (v > ext)) | ((d == -1) & (v < ext))
        begin = rise | fall | flip_down | flip_up
        self.start = np.where(rise, self.lo, np.where(fall, self.hi, np.where(begin, ext, self.start)))
        self.ext = np.where(begin | extend, v, ext)
        self.dir = np.where(rise | flip_up, 1, np.where(fall | flip_down, -1, d)).astype(np.int8)
        self.done &= ~begin
        new = (self.dir != 0) & ~self.done & (np.abs(self.ext - self.start) >= th)
        if self.dark is not None:
            new &= np.minimum(self.ext, self.start) < self.dark
        self.done |= new
        return new


def box_sums(mask, ww, wh):
    """Totals of every ww x wh block of cells."""
    c = np.pad(np.asarray(mask, np.int32), ((1, 0), (1, 0))).cumsum(0).cumsum(1)
    return c[wh:, ww:] - c[:-wh, ww:] - c[wh:, :-ww] + c[:-wh, :-ww]


class Concurrent:
    """Transitions of whole areas, counted over the last second for every block position.

    An area transition needs more than a quarter of the block to complete a cell transition
    in the same direction in the same frame. Directions alternate, so a flash is two of them.
    """

    def __init__(self, shape, ww, wh, frames):
        self.ww, self.wh, self.frames = ww, wh, frames
        size = (shape[0] - wh + 1, shape[1] - ww + 1)
        self.last = np.zeros(size, np.int8)
        self.count = np.zeros(size, np.int32)
        self.ring = deque()

    def push(self, rise, fall):
        """Return the most area transitions in the last second and this frame's largest same-way share."""
        cells = self.ww * self.wh
        up, down = box_sums(rise, self.ww, self.wh) / cells, box_sums(fall, self.ww, self.wh) / cells
        go_up = (up > AREA) & (self.last != 1)
        go_down = (down > AREA) & (self.last != -1) & ~go_up
        event = go_up | go_down
        self.last = np.where(go_up, 1, np.where(go_down, -1, self.last)).astype(np.int8)
        self.ring.append(event)
        self.count += event
        if len(self.ring) > self.frames:
            self.count -= self.ring.popleft()
        return int(self.count.max()), float(np.maximum(up, down).max())


def trailing(values, frames):
    """Sum of each value and the ones before it, over the given number of frames."""
    if not len(values):
        return np.zeros(0, np.int64)
    return np.convolve(values, np.ones(frames, np.int64))[:len(values)]


def spans(flags, peak, area, frames, rate):
    """Merge flagged one-second windows and locate the frames inside that change the most area."""
    out, idx = [], np.flatnonzero(flags)
    if not idx.size:
        return out
    breaks = np.flatnonzero(np.diff(idx) > 1)
    for lo, hi in zip(np.r_[idx[0], idx[breaks + 1]], np.r_[idx[breaks], idx[-1]]):
        first = max(0, lo - frames + 1)
        inside = first + np.flatnonzero(area[first:hi + 1] > AREA)
        a, b = (inside[0], inside[-1]) if inside.size else (first, hi)
        out.append(dict(start_s=round((a + 1) / rate, 3), end_s=round((b + 1) / rate, 3),
                        peak=int(peak[lo:hi + 1].max())))
    return out


def flashes(frames, fps):
    """Count luminance and red transitions in every one-second window of decoded cells."""
    rate = float(fps)
    span = max(1, round(rate))
    frames = iter(frames)
    first = next(frames, None)
    canon.require(first is not None, "No decodable frames")
    y, red = first
    gh, gw = y.shape
    ww, wh = max(1, round(gw / FIELD)), max(1, round(gh / FIELD))
    general, strong, redness = Transitions(y, 0.1, 0.8), Transitions(y, 0.2, 0.8), Transitions(red, 20.0)
    areas = dict(general=Concurrent(y.shape, ww, wh, span), red=Concurrent(y.shape, ww, wh, span),
                 screen=Concurrent(y.shape, gw, gh, span), strong=Concurrent(y.shape, gw, gh, span))
    series = {k: [] for k in ("general", "red", "screen", "strong", "area", "area_red", "area_screen", "abrupt")}
    prev, total = y, 1
    for y, red in frames:
        total += 1
        g, s, r = general.step(y), strong.step(y), redness.step(red)
        for key, tracker, done, area in (("general", general, g, "area"), ("screen", general, g, "area_screen"),
                                         ("strong", strong, s, None), ("red", redness, r, "area_red")):
            n, share = areas[key].push(done & (tracker.dir == 1), done & (tracker.dir == -1))
            series[key].append(n)
            if area:
                series[area].append(share)
        # JBA rule 2: the screen brightness jumps by over 20 percent, or most of the screen inverts.
        series["abrupt"].append(abs(float(y.mean() - prev.mean())) > 0.2 or float((np.abs(y - prev) > 0.2).mean()) > 0.5)
        prev = y
    a = {k: np.asarray(v, dtype=float if k.startswith("area") else np.int64) for k, v in series.items()}
    n, nr, ns = a["general"], a["red"], a["screen"]
    cuts = trailing(a["abrupt"], span)
    over, run, length = ns > 6, np.zeros(len(ns), np.int64), 0
    for i, flag in enumerate(over):
        length = length + 1 if flag else 0
        run[i] = length
    jba = over & ((ns > 10) | (a["strong"] > 0) | (run > 2 * span))

    def peak(x):
        return int(x.max()) if x.size else 0

    def extended(x):
        return trailing(((x >= 4) & (x <= 6)).astype(np.int64), 5 * span) > 4 * span

    def summary(x, area):
        return dict(peak=peak(x), fail=spans(x > 6, x, area, span, rate),
                    warn=spans((x > 4) & (x <= 6), x, area, span, rate),
                    extended=spans(extended(x), x, area, span, rate))

    return dict(frames=total, fps=str(Fraction(fps).limit_denominator(1001)), window_frames=span,
                grid=[gw, gh], field_cells=[ww, wh],
                general=summary(n, a["area"]), red=summary(nr, a["area_red"]),
                jba=dict(flash_peak=peak(ns), flash=spans(jba, ns, a["area_screen"], span, rate),
                         cut_peak=peak(cuts), cuts=spans(cuts > 3, cuts, a["abrupt"].astype(float), span, rate)))


# Sound -------------------------------------------------------------------------------------

def k_weighting(rate):
    """ITU-R BS.1770-4 K-weighting biquads for any sample rate (the libebur128 derivation)."""
    f0, gain, q = 1681.974450955533, 3.999843853973347, 0.7071752369554196
    k = math.tan(math.pi * f0 / rate)
    vh = 10 ** (gain / 20)
    vb = vh ** 0.4996667741545416
    a0 = 1 + k / q + k * k
    shelf = ([(vh + vb * k / q + k * k) / a0, 2 * (k * k - vh) / a0, (vh - vb * k / q + k * k) / a0],
             [1.0, 2 * (k * k - 1) / a0, (1 - k / q + k * k) / a0])
    f0, q = 38.13547087602444, 0.5003270373238773
    k = math.tan(math.pi * f0 / rate)
    a0 = 1 + k / q + k * k
    return shelf, ([1.0, -2.0, 1.0], [1.0, 2 * (k * k - 1) / a0, (1 - k / q + k * k) / a0])


def loudness(samples, rate):
    """Gated integrated loudness, maximum momentary loudness and true peak (ITU-R BS.1770-4)."""
    from scipy.signal import lfilter, resample_poly
    x = np.asarray(samples)
    x = x[:, None] if x.ndim == 1 else x
    n, ch = x.shape
    canon.require(n and ch and rate >= 8000, "No usable audio samples")
    weights = np.array([1, 1, 1, 0, 1.41, 1.41]) if ch == 6 else np.ones(ch)
    (b1, a1), (b2, a2) = k_weighting(rate)
    z1, z2 = np.zeros((2, ch)), np.zeros((2, ch))
    seg = round(rate / 10)
    factor = 4 if rate < 96000 else 2 if rate < 192000 else 1
    energy, carry, peak, true = [], np.zeros((0, ch)), 0.0, 0.0
    for s in range(0, n, CHUNK):
        chunk = x[s:s + CHUNK].astype(np.float64)
        peak = max(peak, float(np.abs(chunk).max()))
        if factor > 1:
            lo, hi = max(0, s - PAD), min(n, s + CHUNK + PAD)
            up = resample_poly(x[lo:hi].astype(np.float64), factor, 1, axis=0)
            true = max(true, float(np.abs(up[(s - lo) * factor:(s - lo + len(chunk)) * factor]).max()))
        y, z1 = lfilter(b1, a1, chunk, axis=0, zi=z1)
        y, z2 = lfilter(b2, a2, y, axis=0, zi=z2)
        y = np.vstack([carry, y])
        whole = len(y) // seg * seg
        energy.append((y[:whole] ** 2).reshape(-1, seg, ch).mean(axis=1))
        carry = y[whole:]
    e = np.vstack(energy)
    integrated = momentary = None
    if len(e) >= 4:
        # 400 ms blocks with 75 percent overlap are four consecutive 100 ms segments.
        power = ((e[:-3] + e[1:-2] + e[2:-1] + e[3:]) / 4) @ weights
        with np.errstate(divide="ignore"):
            level = -0.691 + 10 * np.log10(power)
        momentary = float(level.max())
        gated = level > -70
        if gated.any():
            relative = -0.691 + 10 * math.log10(power[gated].mean()) - 10
            integrated = -0.691 + 10 * math.log10(power[gated & (level > relative)].mean())

    def db(v):
        return round(20 * math.log10(v), 2) if v > 0 else None

    def r2(v):
        return round(v, 2) if v is not None and math.isfinite(v) else None

    return dict(integrated=r2(integrated), momentary_max=r2(momentary), true_peak=db(max(true, peak)),
                sample_peak=db(peak), rate=int(rate), channels=int(ch), seconds=round(n / rate, 3))


def read_wav(path):
    """Read 16/24/32-bit PCM or 32/64-bit float WAV. Returns float samples and the rate."""
    data = Path(path).read_bytes()
    canon.require(data[:4] == b"RIFF" and data[8:12] == b"WAVE", "Use a RIFF WAV mix")
    pos, fmt, raw = 12, None, None
    while pos + 8 <= len(data):
        kind, size = data[pos:pos + 4], struct.unpack_from("<I", data, pos + 4)[0]
        if kind == b"fmt ":
            fmt = data[pos + 8:pos + 8 + size]
        elif kind == b"data":
            raw = data[pos + 8:pos + 8 + size]
        pos += 8 + size + (size & 1)
    canon.require(fmt is not None and raw is not None and len(fmt) >= 16, "WAV lacks fmt or data")
    tag, ch, rate, _, align, bits = struct.unpack_from("<HHIIHH", fmt)
    if tag == 0xFFFE and len(fmt) >= 26:
        tag = struct.unpack_from("<H", fmt, 24)[0]
    canon.require(ch >= 1 and bits in (16, 24, 32, 64) and align == ch * bits // 8, "Unsupported WAV layout")
    raw = raw[:len(raw) // align * align]
    if tag == 3 and bits in (32, 64):
        x = np.frombuffer(raw, "<f4" if bits == 32 else "<f8").astype(np.float32)
    elif tag == 1 and bits == 16:
        x = np.frombuffer(raw, "<i2") / np.float32(32768)
    elif tag == 1 and bits == 24:
        b = np.frombuffer(raw, np.uint8).reshape(-1, 3).astype(np.int32)
        v = b[:, 0] | b[:, 1] << 8 | b[:, 2] << 16
        x = np.where(v >= 1 << 23, v - (1 << 24), v) / np.float32(1 << 23)
    elif tag == 1 and bits == 32:
        x = np.frombuffer(raw, "<i4") / np.float32(1 << 31)
    else:
        raise ValueError("Use 16, 24 or 32-bit PCM or float WAV")
    return x.astype(np.float32).reshape(-1, ch), rate


def find_ffmpeg():
    """ANIME_STUDIO_FFMPEG wins when set, then ffmpeg on PATH, then the optional imageio-ffmpeg binary."""
    named = os.environ.get("ANIME_STUDIO_FFMPEG")
    if named:
        return shutil.which(named)
    exe = shutil.which("ffmpeg")
    if exe:
        return exe
    try:
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except Exception:  # optional helper; any failure means no decoder
        return None


def export_audio(path, rate, channels, exe):
    """Decode the first audio track to float samples at its own rate and channel count."""
    result = subprocess.run([exe, "-nostdin", "-v", "error", "-i", str(path), "-map", "0:a:0", "-vn",
                             "-f", "f32le", "-acodec", "pcm_f32le", "-ar", str(rate), "-ac", str(channels),
                             "pipe:1"], capture_output=True, check=False)
    canon.require(result.returncode == 0 and result.stdout,
                  "ffmpeg could not decode the audio: " + result.stderr.decode("utf-8", "replace")[-300:])
    return np.frombuffer(result.stdout, "<f4").reshape(-1, channels)


# Profile checks ----------------------------------------------------------------------------

def spec(facts, profile, expect, flash, loud, mix=None):
    """Compare measurements with the profile. Recommended items warn; required items fail."""
    out = []

    def add(key, level, ok, measured, expected):
        result = "unmeasured" if ok is None else "pass" if ok else "fail" if level == REQ else "warn"
        out.append(dict(id=key, level=level, result=result, measured=measured, expected=expected))

    rate = Fraction(expect["fps"])
    brands = facts["brands"]
    add("container.mp4", REQ, bool(MP4_BRANDS & set(brands)) and not facts["fragmented"],
        dict(brands=brands, fragmented=facts["fragmented"]), "MP4 brand, not fragmented")
    add("container.faststart", REC, facts["faststart"], facts["boxes"], "moov before mdat")
    add("container.edit_lists", REC, not any(t["edits"] for t in facts["tracks"]),
        [t["edits"] for t in facts["tracks"]], "no edit lists")
    videos = [t for t in facts["tracks"] if t["kind"] == "vide"]
    audios = [t for t in facts["tracks"] if t["kind"] == "soun"]
    add("video.track", REQ, len(videos) == 1, len(videos), 1)
    v = videos[0] if len(videos) == 1 else None
    if v:
        avc = v["avc"]
        add("video.codec", REC, v["codec"] in profile["video_codecs"], v["codec"], "H.264 (avc1)")
        if avc:
            add("video.profile", REC, avc["profile"] == 100, avc["profile"], "High (100)")
            add("video.chroma", REC, avc["chroma"] == 1 and avc["bit_depth"] == 8,
                dict(chroma=avc["chroma"], bit_depth=avc["bit_depth"]), "4:2:0 8-bit")
            add("video.cabac", REC, avc["cabac"], avc["cabac"], True)
        add("video.progressive", REQ, avc["progressive"] if avc else None,
            avc["progressive"] if avc else "not read for this codec", "progressive frames")
        fps = Fraction(v["fps"]) if v["fps"] else None
        add("video.frame_rate", REQ, bool(v["constant"] and fps and abs(fps - rate) <= rate / 2000),
            dict(fps=v["fps"], constant=v["constant"], range=v["fps_range"]), str(rate))
        half = max(1, math.ceil(rate / 2))
        add("video.keyframes", REC, v["keyframe_max"] is not None and v["keyframe_max"] <= half,
            v["keyframe_max"], f"keyframe at least every {half} frames, closed GOP")
        frames = flash["frames"] if flash else None
        add("video.decode", REC, None if frames is None else frames == v["samples"],
            dict(stored=v["samples"], decoded=frames), "every stored frame decodes")
        if expect["frames"] is not None:
            add("video.frames", REQ, None if frames is None else frames == expect["frames"],
                frames, expect["frames"])
        w, h, sar = v["width"], v["height"], v["sar"] or [1, 1]
        if expect["size"]:
            add("video.size", REQ, f"{w}x{h}" == expect["size"], f"{w}x{h}", expect["size"])
        add("video.square_pixels", REC, sar[0] == sar[1] and sar[0] > 0, sar, [1, 1])
        aspect = expect["aspect"] or profile["aspect"]
        aw, ah = (int(p) for p in aspect.split(":"))
        shown = w * sar[0] / (h * sar[1]) if h and sar[1] else 0
        add("video.aspect", REQ if expect["aspect"] else REC, abs(shown * ah / aw - 1) <= 0.01,
            round(shown, 4), aspect)
        add("video.colour", REC, (v["colour"] is None or all(c in (1, 2) for c in v["colour"]))
            and not v["full_range"], dict(colour=v["colour"], full_range=v["full_range"]),
            "BT.709 or untagged, limited range")
        ladder = profile["video_bitrate"]
        rungs = [r for r in ladder if r <= min(w, h)]
        if rungs:
            need = int(ladder[max(rungs)][1 if rate > 31 else 0])
            add("video.bitrate", REC, (v["bitrate"] or 0) >= need * BITRATE_ALLOWANCE, v["bitrate"],
                f"at least {need} bit/s, less 5 percent")
    add("audio.track", REQ, len(audios) == 1, len(audios), 1)
    if len(audios) == 1:
        s = audios[0]
        add("audio.codec", REC, s["format"] in profile["audio_codecs"], s["format"], "AAC-LC or Opus")
        add("audio.rate", REC, s["rate"] == profile["audio_rate"], s["rate"], profile["audio_rate"])
        add("audio.channels", REC, s["channels"] == profile["channels"], s["channels"], profile["channels"])
        need = profile["audio_bitrate"].get(s["channels"])
        if need:
            add("audio.bitrate", REC, (s["bitrate"] or 0) >= need * BITRATE_ALLOWANCE, s["bitrate"],
                f"at least {need} bit/s, less 5 percent")
        if v:
            gap = round(s["duration_s"] - v["duration_s"], 3)
            add("audio.length", REQ, abs(gap) <= 0.1, gap, "within 0.1 s of the picture")
    if mix is not None and v:
        gap = round(loud["seconds"] - v["duration_s"], 3)
        add("audio.mix_length", REQ, abs(gap) <= 0.1, gap, "mix within 0.1 s of the picture")
    target, tolerance, ceiling = profile["loudness"], profile["tolerance"], profile["true_peak"]
    level = loud["integrated"] if loud else None
    add("audio.loudness", REQ, None if loud is None else level is not None and abs(level - target) <= tolerance,
        level, f"{target} LUFS +/- {tolerance} LU")
    add("audio.true_peak", REQ, None if loud is None else loud["true_peak"] is None or loud["true_peak"] <= ceiling,
        loud["true_peak"] if loud else None, f"at most {ceiling} dBTP")
    if flash:
        g, r, j = flash["general"], flash["red"], flash["jba"]
        add("flash.general", REQ, not g["fail"], g["peak"], "at most 6 transitions (3 flashes) in any second")
        add("flash.red", REQ, not r["fail"], r["peak"], "at most 6 red transitions in any second")
        add("flash.extended", REQ, not g["extended"] and not r["extended"],
            len(g["extended"]) + len(r["extended"]), "no 2-3 flashes a second for over 4 s of any 5 s")
        add("flash.warning", REC, not g["warn"] and not r["warn"], max(g["peak"], r["peak"]),
            "at most 4 transitions (2 flashes) in any second")
        add("flash.jba_flashes", REC, not j["flash"], j["flash_peak"],
            "JBA 1: at most 6 transitions a second over a quarter of the screen, or 10 below 20 percent for 2 s")
        add("flash.jba_cuts", REC, not j["cuts"], j["cut_peak"], "JBA 2: at most 3 abrupt changes over 20 percent a second")
    return out


def verdict(findings):
    if any(f["result"] == "fail" for f in findings):
        return "REWORK"
    if any(f["result"] == "unmeasured" and f["level"] == REQ for f in findings):
        return "HOLD"
    return "PASS"


# Records -----------------------------------------------------------------------------------

def digest(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return dict(name=Path(path).name, bytes=Path(path).stat().st_size, sha256=h.hexdigest())


def blank_signoff():
    return dict(reviewer="", date="", checks={k: dict(decision="HOLD", evidence="") for k in SIGNOFF})


def expectation(profile, fps, frames=None, size=None, aspect=None):
    canon.require(profile in PROFILES, "Unknown delivery profile")
    try:
        rate = Fraction(fps)
    except (ValueError, ZeroDivisionError):
        raise ValueError("Give --fps as a number such as 24 or 24000/1001") from None
    canon.require(0 < rate <= 1000, "Check the frame rate")
    canon.require(frames is None or canon.positive(frames), "Check the frame count")
    for value, sep, label in ((size, "x", "size"), (aspect, ":", "aspect")):
        if value is not None:
            parts = value.split(sep)
            canon.require(len(parts) == 2 and all(p.isascii() and p.isdigit() and int(p) > 0 for p in parts),
                          f"Give --{label} as W{sep}H")
    return dict(profile=profile, fps=str(rate), frames=frames, size=size, aspect=aspect)


def build(video, identity, expect, mix=None, measured_on=None):
    """Measure the actual export and return a new record with a blank sign-off."""
    video = Path(video)
    for key in IDENTITY:
        complete(identity.get(key), key)
    facts = probe(video)
    videos = [t for t in facts["tracks"] if t["kind"] == "vide"]
    audios = [t for t in facts["tracks"] if t["kind"] == "soun"]
    flash = None
    if len(videos) == 1:
        rate = Fraction(videos[0]["fps"]) if videos[0]["fps"] else Fraction(expect["fps"])
        flash = flashes(decoded(video), rate)
    loud = None
    if mix is not None:
        loud = loudness(*read_wav(mix))
    elif len(audios) == 1 and audios[0]["rate"] and audios[0]["channels"]:
        exe = find_ffmpeg()
        if exe:
            loud = loudness(export_audio(video, audios[0]["rate"], audios[0]["channels"], exe), audios[0]["rate"])
    findings = spec(facts, PROFILES[expect["profile"]], expect, flash, loud, mix)
    return dict(schema=SCHEMA, **{k: identity[k] for k in IDENTITY}, tool=TOOL,
                measured_on=measured_on or date.today().isoformat(), file=digest(video),
                mix=digest(mix) if mix is not None else None, expect=expect, facts=facts, flash=flash,
                loudness=loud, findings=findings, result=verdict(findings), signoff=blank_signoff())


def complete(value, label):
    canon.require(canon.filled(value) and value.strip().casefold() not in PLACEHOLDERS, f"Complete {label}")


def signoff_problems(record):
    form = record["signoff"]
    canon.keys(form, blank_signoff(), "signoff")
    canon.keys(form["checks"], SIGNOFF, "signoff checks")
    problems = []
    if not canon.filled(form["reviewer"]) or form["reviewer"].strip().casefold() in PLACEHOLDERS:
        problems.append("reviewer missing")
    try:
        if date.fromisoformat(form["date"]) < date.fromisoformat(record["measured_on"]):
            problems.append("sign-off dated before the measurement")
    except (TypeError, ValueError):
        problems.append("sign-off date missing or not YYYY-MM-DD")
    for name in SIGNOFF:
        row = form["checks"][name]
        canon.keys(row, ("decision", "evidence"), "signoff." + name)
        canon.require(row["decision"] in ("PASS", "HOLD", "REWORK"), f"Check signoff.{name} decision")
        evidence = row["evidence"]
        if row["decision"] != "PASS":
            problems.append(f"{name} {row['decision']}")
        elif not canon.filled(evidence) or evidence.strip().casefold() in PLACEHOLDERS:
            problems.append(f"{name} needs evidence")
    return problems


def verify(video, record, mix=None):
    """Re-measure the export and confirm the record is current. Returns sign-off problems."""
    canon.require(isinstance(record, dict) and record.get("schema") == SCHEMA, "Use a delivery/v1 record")
    expected_keys = {"schema", *IDENTITY, "tool", "measured_on", "file", "mix", "expect", "facts", "flash",
                     "loudness", "findings", "result", "signoff"}
    canon.keys(record, expected_keys, "delivery record")
    canon.require(record["tool"] == TOOL, "Record made by another tool version. Measure again")
    canon.require((record["mix"] is None) == (mix is None), "Supply the same mix WAV as the record, or none")
    exp = record["expect"]
    canon.keys(exp, ("profile", "fps", "frames", "size", "aspect"), "expect")
    exp = expectation(exp["profile"], exp["fps"], exp["frames"], exp["size"], exp["aspect"])
    fresh = build(video, record, exp, mix, record["measured_on"])
    for key in ("file", "mix"):
        if fresh[key] is not None:
            canon.require(all(fresh[key][k] == record[key][k] for k in ("bytes", "sha256")),
                          f"The {key} differs from the record. Measure the current export again")
    for key in ("expect", "facts", "flash", "loudness", "findings", "result"):
        canon.require(canon.fingerprint(fresh[key]) == canon.fingerprint(record[key]),
                      f"Record differs from a fresh measurement at {key}. Measure again")
    return signoff_problems(record)


def show(record):
    lines = [f"Delivery check: {record['expect']['profile']} profile, {record['file']['name']} "
             f"({record['file']['bytes']:,} bytes)"]
    passed = 0
    for f in record["findings"]:
        if f["result"] == "pass":
            passed += 1
            continue
        label = {"fail": "FAIL", "unmeasured": "HOLD" if f["level"] == REQ else "WARN", "warn": "WARN"}[f["result"]]
        lines.append(f"  {label:<5}{f['id']:<22}measured {f['measured']}; expected {f['expected']}")
    lines.append(f"  {passed} checks passed.")
    flash = record["flash"]
    if flash:
        for name in ("general", "red"):
            for s in flash[name]["fail"]:
                lines.append(f"  {name} flashing over the limit: {s['start_s']:.3f}-{s['end_s']:.3f} s, "
                             f"peak {s['peak']} transitions in one second")
    loud = record["loudness"]
    if loud:
        lines.append(f"  Loudness {loud['integrated']} LUFS integrated, true peak {loud['true_peak']} dBTP, "
                     f"max momentary {loud['momentary_max']} LUFS ({'mix WAV' if record['mix'] else 'export'}).")
    else:
        lines.append("  Loudness not measured. Install ffmpeg or set ANIME_STUDIO_FFMPEG, or pass --mix.")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    new = sub.add_parser("check", help="Measure an export and write a new delivery record")
    new.add_argument("video", type=Path)
    new.add_argument("record", type=Path, help="New project-local JSON record")
    for name in ("--project", "--unit", "--revision", "--source-step"):
        new.add_argument(name, required=True)
    new.add_argument("--fps", required=True, help="Locked picture rate, e.g. 24 or 24000/1001")
    new.add_argument("--frames", type=int, help="Locked picture length in frames")
    new.add_argument("--size", help="Expected WIDTHxHEIGHT")
    new.add_argument("--aspect", help="Aspect W:H from the brief")
    new.add_argument("--profile", default="youtube", choices=sorted(PROFILES))
    new.add_argument("--mix", type=Path, help="Final mix WAV, when ffmpeg cannot decode the export")
    old = sub.add_parser("verify", help="Re-measure the export and confirm a signed record")
    old.add_argument("video", type=Path)
    old.add_argument("record", type=Path)
    old.add_argument("--mix", type=Path)
    args = parser.parse_args()
    canon.require(args.record.suffix.lower() == ".json", "Use a JSON delivery record")
    if args.command == "check":
        canon.require(not args.record.exists(), "Record exists. Use a new record for each export")
        identity = dict(project_id=args.project, unit_id=args.unit, revision=args.revision,
                        source_step=args.source_step)
        record = build(args.video, identity, expectation(args.profile, args.fps, args.frames, args.size, args.aspect),
                       args.mix)
        with args.record.open("x", encoding="utf-8", newline="\n") as f:
            f.write(canon.dump(record))
        print(show(record))
        print(f"Objective result: {record['result']}. Record written to {args.record.name}.")
        print("A named reviewer still signs off: " + ", ".join(SIGNOFF) + ".")
        print("No publishing, upload or spend is authorised.")
        return 0 if record["result"] == "PASS" else 1
    record = canon.read(args.record)
    problems = verify(args.video, record, args.mix)
    print(show(record))
    if record["result"] != "PASS":
        print(f"{record['result']} — the export fails its objective checks.")
        return 1
    if problems:
        print("HOLD — sign-off incomplete: " + "; ".join(problems))
        return 1
    print(f"PASS for {record['expect']['profile']} delivery of this exact file only. "
          "Publishing needs separate direction.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, TypeError, OverflowError, OSError) as exc:
        sys.exit(f"HOLD — {exc}")
