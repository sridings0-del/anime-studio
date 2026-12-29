"""Voice sheet and music menu regressions using generated files only."""
import csv
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import check_sound

HERE = Path(__file__).resolve().parent


def write(path, fields, rows):
    with Path(path).open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    return path


class SoundTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.voice = [dict(project_id="p1", unit_id="scene-3", line_id="v1", character="REN", kind="shout",
                           text="sharp shout on the first strike", emotion="resolve", intensity="4", context="",
                           direction="short, no words", status="selected", take="job-1", notes=""),
                      dict(project_id="p1", unit_id="scene-3", line_id="v2", character="MARA", kind="line",
                           text="Not yet.", emotion="contempt", intensity="2", context="she has just parried him",
                           direction="quiet", status="draft", take="", notes="")]
        self.music = [dict(project_id="p1", cue_id="m1", use="main theme", feeling="restless, never settles",
                           length="40-60", sync="", motif="", source="original", rights="composed for the film",
                           status="ordered", file="", notes=""),
                      dict(project_id="p1", cue_id="m2", use="the first clash", feeling="the theme, faster",
                           length="20", sync="hit at 12.0 s", motif="m1", source="licensed",
                           rights="licence 123 from the composer", status="placed", file="music/m2.wav", notes="")]

    def fails(self, check, fields, rows, text):
        with self.assertRaisesRegex(ValueError, text):
            check(write(self.root / "sheet.csv", fields, rows))

    def test_valid_sheets(self):
        self.assertEqual(len(check_sound.check_voice(write(self.root / "v.csv", check_sound.VOICE, self.voice))), 2)
        self.assertEqual(len(check_sound.check_music(write(self.root / "m.csv", check_sound.MUSIC, self.music))), 2)

    def test_voice_rules(self):
        cases = [(dict(kind="scream"), "kind must be"), (dict(emotion=""), "the emotion"),
                 (dict(intensity="6"), "1 to 5"), (dict(kind="line"), "context"),
                 (dict(take=""), "take or job ID"), (dict(status="cut"), "reason in notes"),
                 (dict(status="done"), "status must be"), (dict(character="TBD"), "character"),
                 (dict(line_id="v2"), "unique"), (dict(project_id="p2"), "one project")]
        for change, text in cases:
            with self.subTest(change=change):
                self.fails(check_sound.check_voice, check_sound.VOICE, [self.voice[1], dict(self.voice[0], **change)], text)

    def test_music_rules(self):
        cases = [(dict(feeling=""), "feeling"), (dict(length="about a minute"), "length"),
                 (dict(motif="m9"), "another cue"), (dict(source="internet"), "source must be"),
                 (dict(rights=""), "rights"), (dict(file=""), "relative path"),
                 (dict(file="C:/music/m2.wav"), "relative path"), (dict(status="cut"), "reason in notes"),
                 (dict(cue_id="m1"), "unique")]
        for change, text in cases:
            with self.subTest(change=change):
                self.fails(check_sound.check_music, check_sound.MUSIC, [self.music[0], dict(self.music[1], **change)], text)

    def test_command_line_and_templates(self):
        path = write(self.root / "m.csv", check_sound.MUSIC, self.music)
        out = subprocess.run([sys.executable, "-B", str(HERE / "check_sound.py"), "music", str(path)],
                             capture_output=True, text=True)
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertIn("2 cues: 0 draft, 1 ordered", out.stdout)
        for name, fields in (("Voice-Sheet.csv", check_sound.VOICE), ("Music-Menu.csv", check_sound.MUSIC)):
            with (HERE / name).open(encoding="utf-8-sig", newline="") as f:
                self.assertEqual(next(csv.reader(f)), fields, name)


if __name__ == "__main__":
    unittest.main()
