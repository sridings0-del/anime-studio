"""Delivery check regressions using only generated fixtures."""
import copy
import os
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import unittest
from unittest import mock
import wave

import numpy as np

import canon
import delivery

SHAPE = (27, 48)
IDENTITY = dict(project_id="p1", unit_id="u1", revision="r1", source_step="final-export")


# Bitstream and MP4 builders -----------------------------------------------------------------

class BitWriter:
    def __init__(self):
        self.bits = []

    def u(self, n, value):
        self.bits += [(value >> (n - 1 - i)) & 1 for i in range(n)]

    def ue(self, value):
        value += 1
        self.bits += [0] * (value.bit_length() - 1)
        self.u(value.bit_length(), value)

    def se(self, value):
        self.ue(2 * value - 1 if value > 0 else -2 * value)

    def data(self):
        bits = self.bits + [1]
        bits += [0] * (-len(bits) % 8)
        return bytes(int("".join(map(str, bits[i:i + 8])), 2) for i in range(0, len(bits), 8))


def escape(data):
    out, zeros = bytearray(), 0
    for b in data:
        if zeros >= 2 and b <= 3:
            out.append(3)
            zeros = 0
        out.append(b)
        zeros = zeros + 1 if b == 0 else 0
    return bytes(out)


def sps(profile=100, progressive=True, full_range=False, colour=(1, 1, 1), sar=1, scaling=False):
    w = BitWriter()
    w.u(8, profile)
    w.u(8, 0)
    w.u(8, 30)
    w.ue(0)
    if profile in delivery.HIGH:
        w.ue(1)
        w.ue(0)
        w.ue(0)
        w.u(1, 0)
        w.u(1, int(scaling))
        if scaling:
            for i in range(8):
                w.u(1, int(i in (0, 6)))
                if i == 0:
                    w.se(-8)            # next scale becomes zero, so no more deltas follow
                elif i == 6:
                    for _ in range(64):
                        w.se(0)
    w.ue(0)
    w.ue(0)
    w.ue(0)
    w.ue(4)
    w.u(1, 0)
    w.ue(53)
    w.ue(29)
    w.u(1, int(progressive))
    if not progressive:
        w.u(1, 0)
    w.u(1, 1)
    w.u(1, 1)
    for crop in (0, 5, 0, 0):
        w.ue(crop)
    w.u(1, 1)
    w.u(1, 1)
    w.u(8, sar)
    if sar == 255:
        w.u(16, 4)
        w.u(16, 3)
    w.u(1, 0)
    w.u(1, 1)
    w.u(3, 5)
    w.u(1, int(full_range))
    w.u(1, int(colour is not None))
    for c in colour or ():
        w.u(8, c)
    w.u(1, 0)
    return b"\x67" + escape(w.data())


def pps(cabac=True):
    w = BitWriter()
    w.ue(0)
    w.ue(0)
    w.u(1, int(cabac))
    return b"\x68" + escape(w.data())


def box(kind, *parts):
    payload = b"".join(parts)
    return struct.pack(">I4s", 8 + len(payload), kind.encode("latin-1")) + payload


def full(version=0, flags=0):
    return struct.pack(">I", version << 24 | flags)


def avc1(width=854, height=480, sps_nal=None, pps_nal=None, extra=()):
    sps_nal, pps_nal = sps_nal or sps(), pps_nal or pps()
    config = box("avcC", bytes([1, sps_nal[1], 0, sps_nal[3], 0xFF, 0xE1]), struct.pack(">H", len(sps_nal)),
                 sps_nal, b"\x01", struct.pack(">H", len(pps_nal)), pps_nal)
    fixed = (bytes(6) + struct.pack(">H", 1) + bytes(16) + struct.pack(">HHII", width, height, 0x480000, 0x480000)
             + bytes(4) + struct.pack(">H", 1) + bytes(32) + struct.pack(">Hh", 24, -1))
    return box("avc1", fixed, config, *extra)


def mp4a(channels=2, rate=48000, bitrate=384000, aot=2):
    fixed = bytes(6) + struct.pack(">H", 1) + bytes(8) + struct.pack(">HHHHI", channels, 16, 0, 0, rate << 16)
    asc = bytes([aot << 3 | 1, 1 << 7 | channels << 3])
    dsi = bytes([5, len(asc)]) + asc
    dcd = bytes([0x40, 0x15]) + bytes(3) + struct.pack(">II", bitrate, bitrate) + dsi
    es = struct.pack(">HB", 1, 0) + bytes([4, len(dcd)]) + dcd + bytes([6, 1, 2])
    return box("mp4a", fixed, box("esds", full(), bytes([3, len(es)]) + es))


def trak(handler, entry, scale, runs, size, sync=None, edits=0, reorder=False):
    count = sum(c for c, _ in runs)
    tables = [box("stsd", full(), struct.pack(">I", 1), entry),
              box("stts", full(), struct.pack(">I", len(runs)), *(struct.pack(">II", c, d) for c, d in runs)),
              box("stsz", full(), struct.pack(">II", size, count))]
    if sync is not None:
        tables.append(box("stss", full(), struct.pack(">I", len(sync)), *(struct.pack(">I", s) for s in sync)))
    if reorder:
        tables.append(box("ctts", full(), struct.pack(">I", 0)))
    mdhd = box("mdhd", full(), struct.pack(">IIII", 0, 0, scale, sum(c * d for c, d in runs)), bytes(4))
    hdlr = box("hdlr", full(), bytes(4), handler.encode(), bytes(12), b"\x00")
    parts = [box("tkhd", full(), bytes(80))]
    if edits:
        parts.append(box("edts", box("elst", full(), struct.pack(">I", edits), bytes(12 * edits))))
    parts.append(box("mdia", mdhd, hdlr, box("minf", box("stbl", *tables))))
    return box("trak", *parts)


def video_trak(entry=None, runs=((96, 512),), size=14000, sync=tuple(range(1, 97, 12)), edits=0):
    return trak("vide", entry or avc1(), 12288, runs, size, list(sync), edits, reorder=True)


def audio_trak(entry=None, edits=0):
    return trak("soun", entry or mp4a(), 48000, [(188, 1024)], 1100, edits=edits)


def mp4(*tracks, faststart=True, brands=("isom", "iso2", "avc1", "mp41"), extra=b""):
    ftyp = box("ftyp", brands[0].encode(), struct.pack(">I", 512), *(b.encode() for b in brands))
    moov = box("moov", box("mvhd", full(), bytes(96)), *tracks)
    mdat = box("mdat", b"")
    return ftyp + (moov + mdat if faststart else mdat + moov) + extra


def calm(frames=96, value=0.2):
    return [(np.full(SHAPE, value), np.zeros(SHAPE)) for _ in range(frames)]


def sine(db, seconds, rate=48000, freq=1000.0, channels=2, phase=0.0):
    t = np.arange(round(seconds * rate)) / rate
    x = 10 ** (db / 20) * np.sin(2 * np.pi * freq * t + phase)
    return np.repeat(x[:, None], channels, axis=1)


def write_wav(path, samples, rate=48000, width=2):
    scale = {2: 32767, 3: 8388607}[width]
    ints = np.round(np.clip(samples, -1, 1) * scale).astype(np.int32)
    raw = ints.astype("<i2").tobytes() if width == 2 else b"".join(
        int(v).to_bytes(3, "little", signed=True) for v in ints.reshape(-1))
    with wave.open(str(path), "wb") as w:
        w.setnchannels(samples.shape[1])
        w.setsampwidth(width)
        w.setframerate(rate)
        w.writeframes(raw)


def facts_for(data):
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "f.mp4"
        path.write_bytes(data)
        return delivery.probe(path)


def results(findings):
    return {f["id"]: f["result"] for f in findings}


GOOD_LOUD = dict(integrated=-14.2, momentary_max=-8.0, true_peak=-1.5, sample_peak=-1.8,
                 rate=48000, channels=2, seconds=4.0)


class ContainerTests(unittest.TestCase):
    def expect(self, **kw):
        base = dict(profile="youtube", fps="24", frames=None, size=None, aspect=None)
        base.update(kw)
        return base

    def check(self, data, flash=None, loud=GOOD_LOUD, **kw):
        flash = flash or delivery.flashes(calm(), 24)
        return results(delivery.spec(facts_for(data), delivery.PROFILES["youtube"], self.expect(**kw), flash, loud))

    def test_reads_stream_facts(self):
        facts = facts_for(mp4(video_trak(), audio_trak()))
        self.assertEqual(facts["brands"][0], "isom")
        self.assertTrue(facts["faststart"])
        v, a = facts["tracks"]
        self.assertEqual((v["codec"], v["width"], v["height"], v["fps"], v["constant"]), ("avc1", 854, 480, "24", True))
        self.assertEqual((v["samples"], v["keyframe_max"], v["duration_s"], v["edits"]), (96, 12, 4.0, 0))
        self.assertEqual(v["avc"], dict(profile=100, level=30, chroma=1, bit_depth=8, progressive=True, cabac=True))
        self.assertEqual((v["sar"], v["colour"], v["full_range"]), ([1, 1], [1, 1, 1], False))
        self.assertEqual((a["format"], a["rate"], a["channels"], a["declared_bitrate"]), ("aac-lc", 48000, 2, 384000))
        self.assertEqual(v["bitrate"], 96 * 14000 * 8 // 4)

    def test_clean_export_passes_every_objective_check(self):
        found = self.check(mp4(video_trak(), audio_trak()), frames=96, size="854x480", aspect="16:9")
        self.assertEqual({r for r in found.values()}, {"pass"}, found)

    def test_emulation_prevention_and_scaling_lists(self):
        raw = bytes([0, 0, 1, 0, 0, 0, 0, 2, 0, 0, 3, 7])
        self.assertEqual(delivery.rbsp(b"\x67" + escape(raw)), raw)
        self.assertEqual(len(escape(raw)), len(raw) + 4)
        info = delivery.parse_sps(sps(scaling=True, colour=(0, 0, 0)))
        self.assertEqual((info["colour"], info["progressive"], info["chroma"]), ([0, 0, 0], True, 1))
        self.assertEqual(delivery.parse_sps(sps(profile=77))["profile"], 77)
        self.assertEqual(delivery.parse_sps(sps(sar=255))["sar"], [4, 3])
        with self.assertRaises(ValueError):
            delivery.parse_sps(sps()[:4])

    def test_required_failures_need_rework(self):
        cases = {
            "video.progressive": mp4(video_trak(avc1(sps_nal=sps(progressive=False))), audio_trak()),
            "video.frame_rate": mp4(video_trak(runs=((48, 512), (48, 500))), audio_trak()),
            "audio.track": mp4(video_trak()),
            "video.track": mp4(audio_trak()),
            "container.mp4": mp4(video_trak(), audio_trak(), brands=("qt  ", "qt  ")),
        }
        for key, data in cases.items():
            with self.subTest(key=key):
                rows = delivery.spec(facts_for(data), delivery.PROFILES["youtube"], self.expect(),
                                     delivery.flashes(calm(), 24), GOOD_LOUD)
                self.assertEqual(results(rows)[key], "fail")
                self.assertEqual(delivery.verdict(rows), "REWORK")
        self.assertEqual(self.check(mp4(video_trak(), audio_trak()), fps="12")["video.frame_rate"], "fail")
        self.assertEqual(self.check(mp4(video_trak(), audio_trak()), frames=95)["video.frames"], "fail")
        self.assertEqual(self.check(mp4(video_trak(), audio_trak()), size="1920x1080")["video.size"], "fail")
        self.assertEqual(self.check(mp4(video_trak(), audio_trak()), aspect="9:16")["video.aspect"], "fail")
        frag = mp4(video_trak(), audio_trak(), extra=box("moof", b""))
        self.assertEqual(self.check(frag)["container.mp4"], "fail")

    def test_recommendations_only_warn(self):
        cases = {
            "container.faststart": mp4(video_trak(), audio_trak(), faststart=False),
            "container.edit_lists": mp4(video_trak(edits=1), audio_trak(edits=1)),
            "video.profile": mp4(video_trak(avc1(sps_nal=sps(profile=77))), audio_trak()),
            "video.cabac": mp4(video_trak(avc1(pps_nal=pps(cabac=False))), audio_trak()),
            "video.colour": mp4(video_trak(avc1(sps_nal=sps(full_range=True))), audio_trak()),
            "video.square_pixels": mp4(video_trak(avc1(sps_nal=sps(sar=255))), audio_trak()),
            "video.keyframes": mp4(video_trak(sync=(1, 50)), audio_trak()),
            "video.bitrate": mp4(video_trak(size=5000), audio_trak()),
            "audio.codec": mp4(video_trak(), audio_trak(mp4a(aot=5))),
            "audio.rate": mp4(video_trak(), audio_trak(mp4a(rate=44100))),
            "audio.channels": mp4(video_trak(), audio_trak(mp4a(channels=1))),
        }
        for key, data in cases.items():
            with self.subTest(key=key):
                found = self.check(data)
                self.assertEqual(found[key], "warn")
                self.assertNotIn("fail", found.values())

    def test_bitrate_allows_encoder_averages_just_under_the_reference(self):
        near = trak("soun", mp4a(), 48000, [(188, 1024)], 1013)    # about 380 kbit/s
        low = trak("soun", mp4a(), 48000, [(188, 1024)], 900)      # about 338 kbit/s
        self.assertEqual(self.check(mp4(video_trak(), near))["audio.bitrate"], "pass")
        self.assertEqual(self.check(mp4(video_trak(), low))["audio.bitrate"], "warn")

    def test_unmeasured_loudness_holds(self):
        found = self.check(mp4(video_trak(), audio_trak()), loud=None)
        self.assertEqual(found["audio.loudness"], "unmeasured")
        rows = delivery.spec(facts_for(mp4(video_trak(), audio_trak())), delivery.PROFILES["youtube"],
                             self.expect(), delivery.flashes(calm(), 24), None)
        self.assertEqual(delivery.verdict(rows), "HOLD")
        quiet = dict(GOOD_LOUD, integrated=-19.0)
        self.assertEqual(self.check(mp4(video_trak(), audio_trak()), loud=quiet)["audio.loudness"], "fail")
        hot = dict(GOOD_LOUD, true_peak=-0.3)
        self.assertEqual(self.check(mp4(video_trak(), audio_trak()), loud=hot)["audio.true_peak"], "fail")

    def test_damaged_files_hold(self):
        data = mp4(video_trak(), audio_trak())
        for broken in (data[:40], b"\x00\x00\x00\x09ftyp", data[:-9] + b"\x00\x00\x00\x50mdat\x00"):
            with self.subTest(size=len(broken)), self.assertRaises(ValueError):
                facts_for(broken)


class FlashTests(unittest.TestCase):
    def run_values(self, values, red=None):
        red = red or [0.0] * len(values)
        return delivery.flashes([(np.full(SHAPE, v), np.full(SHAPE, r)) for v, r in zip(values, red)], 24)

    def test_cells_use_relative_luminance(self):
        white = delivery.cells(np.full((54, 96, 3), 255, np.uint8))
        red = delivery.cells(np.dstack([np.zeros((54, 96)), np.zeros((54, 96)), np.full((54, 96), 255)]).astype(np.uint8))
        grey = delivery.cells(np.full((54, 96, 3), 128, np.uint8))
        self.assertEqual(white[0].shape, SHAPE)
        self.assertAlmostEqual(float(white[0].mean()), 1.0, places=5)
        self.assertAlmostEqual(float(red[0].mean()), 0.2126, places=4)
        self.assertAlmostEqual(float(red[1].mean()), 320.0, places=3)
        self.assertAlmostEqual(float(grey[0].mean()), 0.2158, places=3)
        self.assertEqual(float(grey[1].max()), 0.0)

    def test_burst_of_alternating_frames_fails(self):
        values = [0.2] * 24 + [0.9, 0.02] * 3 + [0.9] + [0.2] * 24
        result = self.run_values(values)
        self.assertEqual(result["general"]["peak"], 8)
        self.assertEqual(result["general"]["fail"], [dict(start_s=1.0, end_s=1.292, peak=8)])
        self.assertTrue(result["jba"]["flash"] and result["jba"]["cuts"])

    def test_three_flashes_pass_with_a_warning(self):
        six = self.run_values([0.2] * 24 + [0.9, 0.02, 0.9, 0.02, 0.9] + [0.2] * 24)
        self.assertEqual((six["general"]["peak"], six["general"]["fail"]), (6, []))
        self.assertTrue(six["general"]["warn"])
        four = self.run_values([0.2] * 24 + [0.9, 0.02, 0.9] + [0.2] * 24)
        self.assertEqual((four["general"]["peak"], four["general"]["warn"]), (4, []))

    def test_bright_flicker_fades_and_small_changes_are_not_flashes(self):
        self.assertEqual(self.run_values([0.85, 0.97] * 24)["general"]["peak"], 0)
        self.assertEqual(self.run_values(list(np.linspace(0, 1, 48)))["general"]["peak"], 1)
        self.assertEqual(self.run_values([0.3, 0.37] * 24)["general"]["peak"], 0)

    def test_small_area_fails_inside_a_ten_degree_field(self):
        def frames(rows, cols):
            out = []
            for i in range(60):
                y = np.full(SHAPE, 0.1)
                if 24 <= i < 32 and i % 2 == 0:
                    y[:rows, :cols] = 0.9
                out.append((y, np.zeros(SHAPE)))
            return out
        small = delivery.flashes(frames(6, 8), 24)       # 48 cells: a third of one field, 4 percent of the screen
        self.assertGreater(small["general"]["peak"], 6)
        self.assertEqual(small["jba"]["flash_peak"], 0)
        tiny = delivery.flashes(frames(4, 7), 24)        # 28 cells: under a quarter of any field
        self.assertEqual(tiny["general"]["peak"], 0)

    def test_red_flash_without_luminance_change(self):
        values = [0.2126] * 48
        red = [0.0] * 20 + [320.0, 0.0] * 5 + [0.0] * 18
        result = self.run_values(values, red)
        self.assertEqual(result["general"]["peak"], 0)
        self.assertGreater(result["red"]["peak"], 6)
        self.assertTrue(result["red"]["fail"])

    def test_sustained_flashing_is_extended_failure(self):
        values = ([0.9] * 5 + [0.05] * 5) * 18
        result = self.run_values(values)
        self.assertFalse(result["general"]["fail"])
        self.assertTrue(result["general"]["extended"])
        short = self.run_values(([0.9] * 5 + [0.05] * 5) * 6 + [0.05] * 48)
        self.assertFalse(short["general"]["extended"])

    def test_broadcast_guideline_exceptions(self):
        soft = ([0.4] * 3 + [0.55] * 3) * 4          # 4 flashes a second at a 15 percent change
        brief = self.run_values([0.4] * 24 + soft + [0.4] * 24)
        self.assertTrue(brief["general"]["fail"])
        self.assertEqual(brief["jba"]["flash"], [])
        long = self.run_values([0.4] * 24 + soft * 3 + [0.4] * 24)
        self.assertTrue(long["jba"]["flash"])
        cuts = self.run_values(([0.1] * 6 + [0.5] * 6) * 4)
        self.assertEqual((cuts["general"]["peak"], cuts["jba"]["cut_peak"]), (4, 4))
        self.assertTrue(cuts["jba"]["cuts"])

    def test_moving_objects_are_not_flashes(self):
        # High-contrast stripes sliding across the frame change every cell often, but never together.
        cols = np.arange(SHAPE[1])
        stripes = [(np.tile(np.where((cols + i) // 3 % 2, 0.9, 0.05), (SHAPE[0], 1)), np.zeros(SHAPE))
                   for i in range(48)]
        result = delivery.flashes(stripes, 24)
        self.assertEqual((result["general"]["peak"], result["jba"]["flash_peak"], result["jba"]["cut_peak"]), (0, 0, 0))
        # A half-screen inversion is a flash in every field that straddles it, and a JBA inversion.
        half = np.zeros(SHAPE, bool)
        half[:, :24] = True
        flips = [(np.where(half ^ bool(i % 2), 0.9, 0.05), np.zeros(SHAPE)) for i in range(24)]
        result = delivery.flashes([(np.full(SHAPE, 0.475), np.zeros(SHAPE))] * 12 + flips, 24)
        self.assertGreater(result["general"]["peak"], 6)
        self.assertGreater(result["jba"]["cut_peak"], 3)

    def test_single_frame_and_empty_input(self):
        self.assertEqual(self.run_values([0.5])["general"]["peak"], 0)
        with self.assertRaises(ValueError):
            delivery.flashes([], 24)


class LoudnessTests(unittest.TestCase):
    def test_k_weighting_matches_bs1770_at_48k(self):
        (b1, a1), (b2, a2) = delivery.k_weighting(48000)
        for got, want in zip(b1 + a1 + b2 + a2, [1.53512485958697, -2.69169618940638, 1.19839281085285,
                                                 1.0, -1.69065929318241, 0.73248077421585,
                                                 1.0, -2.0, 1.0, 1.0, -1.99004745483398, 0.99007225036621]):
            self.assertAlmostEqual(got, want, places=7)

    def test_ebu_tech_3341_integrated_cases(self):
        cases = [
            ([(-23, 20)], -23.0),
            ([(-33, 20)], -33.0),
            ([(-36, 10), (-23, 60), (-36, 10)], -23.0),
            ([(-72, 10), (-36, 10), (-23, 60), (-36, 10), (-72, 10)], -23.0),
            ([(-26, 20), (-20, 20.1), (-26, 20)], -23.0),
        ]
        for parts, want in cases:
            with self.subTest(parts=parts):
                x = np.vstack([sine(db, s) for db, s in parts])
                self.assertAlmostEqual(delivery.loudness(x, 48000)["integrated"], want, delta=0.1)

    def test_true_peak_finds_peaks_between_samples(self):
        result = delivery.loudness(sine(-6.02, 5, freq=12000, phase=np.pi / 4), 48000)
        self.assertAlmostEqual(result["sample_peak"], -9.03, delta=0.05)
        self.assertAlmostEqual(result["true_peak"], -6.02, delta=0.15)
        self.assertIsNone(delivery.loudness(np.zeros((48000, 2)), 48000)["integrated"])

    def test_wav_reader(self):
        x = sine(-6, 1)
        with tempfile.TemporaryDirectory() as tmp:
            for width in (2, 3):
                path = Path(tmp) / f"{width}.wav"
                write_wav(path, x, width=width)
                got, rate = delivery.read_wav(path)
                self.assertEqual((rate, got.shape), (48000, x.shape))
                self.assertLess(float(np.abs(got - x).max()), 1e-4)
            path = Path(tmp) / "f.wav"
            pcm = x.astype("<f4").tobytes()
            fmt = struct.pack("<HHIIHH", 3, 2, 48000, 48000 * 8, 8, 32)
            path.write_bytes(b"RIFF" + struct.pack("<I", 36 + len(pcm)) + b"WAVEfmt " + struct.pack("<I", 16)
                             + fmt + b"data" + struct.pack("<I", len(pcm)) + pcm)
            got, _ = delivery.read_wav(path)
            self.assertLess(float(np.abs(got - x).max()), 1e-6)
            path.write_bytes(b"RIFX" + bytes(40))
            with self.assertRaises(ValueError):
                delivery.read_wav(path)


class RecordTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.video = self.root / "export.mp4"
        self.video.write_bytes(mp4(video_trak(), audio_trak()))
        self.mix = self.root / "mix.wav"
        write_wav(self.mix, sine(-14, 4.0))
        self.expect = delivery.expectation("youtube", "24", 96, "854x480", "16:9")
        patcher = mock.patch.object(delivery, "decoded", lambda path: iter(calm()))
        patcher.start()
        self.addCleanup(patcher.stop)
        self.addCleanup(self.tmp.cleanup)

    def signed(self, record):
        record = copy.deepcopy(record)
        record["signoff"].update(reviewer="test reviewer", date=record["measured_on"])
        for row in record["signoff"]["checks"].values():
            row.update(decision="PASS", evidence="observed in test")
        return record

    def test_pass_needs_a_complete_current_sign_off(self):
        record = delivery.build(self.video, IDENTITY, self.expect, self.mix)
        self.assertEqual(record["result"], "PASS", [f for f in record["findings"] if f["result"] != "pass"])
        self.assertAlmostEqual(record["loudness"]["integrated"], -14.0, delta=0.1)
        self.assertEqual(len(delivery.verify(self.video, record, self.mix)), len(delivery.SIGNOFF) + 2)
        signed = self.signed(record)
        self.assertEqual(delivery.verify(self.video, signed, self.mix), [])
        for name, change in (("playback", dict(decision="HOLD")), ("rights", dict(evidence="TBD")),
                             ("sync", dict(decision="REWORK"))):
            form = copy.deepcopy(signed)
            form["signoff"]["checks"][name].update(change)
            with self.subTest(name=name):
                self.assertTrue(delivery.verify(self.video, form, self.mix))
        early = copy.deepcopy(signed)
        early["signoff"]["date"] = "2000-01-01"
        self.assertIn("sign-off dated before the measurement", delivery.verify(self.video, early, self.mix))

    def test_edited_records_and_changed_files_hold(self):
        record = self.signed(delivery.build(self.video, IDENTITY, self.expect, self.mix))
        for key, value in (("result", "PASS "), ("tool", "old"), ("schema", "x")):
            with self.subTest(key=key), self.assertRaises(ValueError):
                delivery.verify(self.video, {**record, key: value}, self.mix)
        forged = copy.deepcopy(record)
        forged["loudness"]["integrated"] = -13.5
        with self.assertRaisesRegex(ValueError, "loudness"):
            delivery.verify(self.video, forged, self.mix)
        with self.assertRaisesRegex(ValueError, "same mix"):
            delivery.verify(self.video, record)
        original = self.video.read_bytes()
        self.video.write_bytes(mp4(video_trak(edits=1), audio_trak()))
        with self.assertRaisesRegex(ValueError, "file differs"):
            delivery.verify(self.video, record, self.mix)
        self.video.write_bytes(original)
        write_wav(self.mix, sine(-20, 4.0))
        with self.assertRaisesRegex(ValueError, "mix differs"):
            delivery.verify(self.video, record, self.mix)

    def test_identity_and_expectations_are_explicit(self):
        for key in delivery.IDENTITY:
            with self.subTest(key=key), self.assertRaises(ValueError):
                delivery.build(self.video, {**IDENTITY, key: " "}, self.expect, self.mix)
        for args in (("vimeo", "24"), ("youtube", "0"), ("youtube", "x"), ("youtube", "24", 0),
                     ("youtube", "24", None, "854*480"), ("youtube", "24", None, None, "16x9")):
            with self.subTest(args=args), self.assertRaises(ValueError):
                delivery.expectation(*args)

    def test_mix_must_match_picture_length(self):
        write_wav(self.mix, sine(-14, 6.0))
        record = delivery.build(self.video, IDENTITY, self.expect, self.mix)
        self.assertEqual(results(record["findings"])["audio.mix_length"], "fail")
        self.assertEqual(record["result"], "REWORK")


class CommandTests(unittest.TestCase):
    def test_cli_measures_a_real_encode(self):
        import cv2
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            writer = cv2.VideoWriter(str(root / "v.mp4"), cv2.VideoWriter_fourcc(*"mp4v"), 24, (96, 54))
            for i in range(48):
                frame = np.full((54, 96, 3), 60, np.uint8)
                if 20 <= i < 28 and i % 2:
                    frame[:] = 250
                writer.write(frame)
            writer.release()

            def call(*args, ok=False):
                result = subprocess.run([sys.executable, "-I", "-B", str(canon.HERE / "delivery.py"), *args],
                                        cwd=root, capture_output=True, text=True,
                                        env=dict(os.environ, ANIME_STUDIO_FFMPEG=str(root / "missing-ffmpeg")))
                self.assertEqual(result.returncode, 0 if ok else 1, result.stdout + result.stderr)
                return result.stdout + result.stderr

            ident = ("--project", "p1", "--unit", "u1", "--revision", "r1", "--source-step", "final-export",
                     "--fps", "24", "--frames", "48")
            out = call("check", "v.mp4", "rec.json", *ident)
            self.assertIn("REWORK", out)
            self.assertIn("general flashing over the limit", out)
            record = canon.read(root / "rec.json")
            self.assertEqual(record["facts"]["tracks"][0]["codec"], "mp4v")
            self.assertEqual(record["flash"]["frames"], 48)
            self.assertIn("Record exists", call("check", "v.mp4", "rec.json", *ident))
            self.assertIn("REWORK", call("verify", "v.mp4", "rec.json"))
            record["findings"] = record["findings"][:-1]
            (root / "rec.json").write_text(canon.dump(record), encoding="utf-8")
            self.assertIn("Measure again", call("verify", "v.mp4", "rec.json"))
            self.assertIn("HOLD", call("check", "v.mp4", "x.txt", *ident))


if __name__ == "__main__":
    unittest.main()
