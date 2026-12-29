"""Abstract timing fixtures for the adaptive choreography checker."""
from pathlib import Path
import tempfile
import unittest

import check_adaptation as m


def state(n):
    return dict(belief="idea"+str(n), tactic="move"+str(n))


class AdaptationTests(unittest.TestCase):
    def setUp(self):
        header = dict(project_id="fixture", unit_id="test", revision="r1")
        ref = dict(project_id="fixture", revision="r1", role="combat-design-pass", id="pass-id")
        self.board = dict(header, schema="studio-input/v1", source_step="combat-design-review",
                          references=[ref], subjects=["a", "b"])
        cast = [dict(name=n, signature="s", limit="l", entry=state(0), exit=state(i))
                for n, i in [("a", 3), ("b", 1)]]
        self.clues = [
            dict(id=str(i), exchange=str(i), source=actor, signal=signal, frame=i*5,
                 seen_by=dict(a=i*5, b=i*5), viewer_frame=i*5, evidence="frame "+str(i*5))
            for i, (actor, signal) in enumerate([
                ("b", "x"), ("b", "x"), ("b", "y"), ("a", "test"),
                ("b", "z"), ("a", "offer"), ("b", "reply"), ("a", "answer")])]
        self.choices = [
            dict(id=key, fighter=actor, kind=kind, prior=prior, trigger=cue,
                 prediction="forecast", commit=t, axis="range", before=state(n),
                 action="change", result=result, cost="risk", alternative="alternative", after=state(n+1))
            for key, actor, kind, prior, cue, t, result, n in [
                ("one", "a", "pattern", ["0", "1"], "2", 12, "3", 0),
                ("two", "a", "bait", ["1"], "4", 23, "6", 1),
                ("three", "b", "counter", [], "5", 28, "6", 0),
                ("four", "a", "exploit", ["4"], "6", 32, "7", 2)]]
        self.link = dict(bait="two", offer="5", response="6", branch="taken", follow="four")
        self.doc = dict(header, source_step="layout", picture_id="v1", basis="planned", fps="24",
                        total_frames=40, design_ref="pass-id", fighters=cast, clues=self.clues,
                        decisions=self.choices, traps=[self.link])

    def reject(self, why):
        with self.assertRaisesRegex(ValueError, why):
            m.check(self.doc, self.board)

    def test_chain(self):
        self.assertEqual(m.check(self.doc, self.board)["exit"], {"a": state(3), "b": state(1)})

    def test_late_viewer_reveal(self):
        self.clues[0]["viewer_frame"] = 38
        self.clues[1]["viewer_frame"] = None
        self.assertEqual(m.check(self.doc, self.board)["decisions"], 4)

    def test_refusal_with_fallback(self):
        self.link["branch"] = "declined"
        self.choices[-1]["kind"] = "revision"
        self.assertEqual(m.check(self.doc, self.board)["traps"], 1)

    def test_stale_design(self):
        self.doc["design_ref"] = "other"
        self.reject("design reference")

    def test_cross_project(self):
        self.board["project_id"] = "other"
        self.reject("wrong identity")

    def test_private_clue(self):
        del self.clues[0]["seen_by"]["a"]
        self.reject("lacks")

    def test_future_clue(self):
        self.clues[2]["seen_by"]["a"] = 12
        self.reject("lacks")

    def test_viewer_before_evidence(self):
        self.clues[2]["viewer_frame"] = 9
        self.reject("viewer sees future")

    def test_two_views_one_event(self):
        self.clues[1]["exchange"] = "0"
        self.reject("distinct earlier")

    def test_one_sample(self):
        self.choices[0]["prior"] = ["1"]
        self.reject("distinct earlier")

    def test_unrelated_signals(self):
        self.clues[0]["signal"] = "y"
        self.reject("rival signal")

    def test_own_signal(self):
        self.clues[0]["source"] = self.clues[1]["source"] = "a"
        self.reject("rival signal")

    def test_unavailable_result(self):
        self.clues[3]["seen_by"]["a"] = 23
        self.reject("unavailable")

    def test_stale_read(self):
        self.choices[1]["before"] = state(0)
        self.reject("stale belief")

    def test_empty_change(self):
        self.choices[0]["after"] = state(0)
        self.reject("nothing learned")

    def test_unpaid_cost(self):
        self.choices[2]["cost"] = "pending"
        self.reject("placeholder")

    def test_no_branch(self):
        self.doc["traps"] = []
        self.reject("every bait")

    def test_rival_cannot_see_offer(self):
        self.choices[2]["trigger"] = "3"
        del self.clues[5]["seen_by"]["b"]
        self.reject("missed the offer")

    def test_follow_without_response(self):
        self.choices[-1]["trigger"] = "5"
        self.reject("follow-up")

    def test_refusal_ignored(self):
        self.link["branch"] = "declined"
        self.reject("fallback")

    def test_exit_reset(self):
        self.doc["fighters"][1]["exit"] = state(0)
        self.reject("exit belief")

    def test_missing_rival(self):
        del self.choices[2]
        self.reject("each fighter")

    def test_frame_after_edit(self):
        self.doc["total_frames"] = 35
        self.reject("outside picture")

    def test_duplicate_key(self):
        with tempfile.TemporaryDirectory() as directory:
            file = Path(directory) / "bad.json"
            file.write_text('{"id":1,"id":2}', encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "duplicate JSON"):
                m.read(file)


if __name__ == "__main__":
    unittest.main()
