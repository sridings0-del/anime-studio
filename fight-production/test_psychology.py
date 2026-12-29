"""Small synthetic performance linked to the existing adaptation fixture."""
import unittest

import check_psychology as m
import test_adaptation as fixtures


def state(i):
    return dict(feeling=f"state {i}", carry=f"cost {i}")


def turn(key, i, f, cue="", response=""):
    return dict(decision=key, before=state(i), after=state(i + 1), pressure="pressure",
                impulse="urge", display="surface", face="look", face_frame=f,
                body="weight", body_frame=f+1, tell=cue, response=response, alternative="other")


class PerformanceTests(unittest.TestCase):
    def setUp(self):
        data = fixtures.AdaptationTests()
        data.setUp()
        self.history, self.board = data.doc, data.board
        self.one, self.two = turn("one", 0, 11), turn("two", 1, 23, "5", "three")
        self.two["body_frame"] = 25
        self.role = dict(fighter="a", stakes="goal", baseline="neutral",
                         entry=state(0), exit=state(2), turns=[self.one, self.two])
        self.record = {k: self.history[k] for k in m.HEADER}
        self.record["performances"] = [self.role]

    def run_check(self):
        return m.check(self.record, self.history, self.board)

    def fail_with(self, text):
        with self.assertRaisesRegex(ValueError, text):
            self.run_check()

    def test_linked_reply(self):
        result = self.run_check()
        self.assertEqual(result["linked_responses"], 1)
        self.assertEqual(result["exit"]["a"]["performance"], state(2))

    def test_no_face_in_wide(self):
        self.one.update(face="out of frame", face_frame=None)
        self.assertEqual(self.run_check()["turns"], 2)

    def test_private_read(self):
        self.two.update(tell="")
        self.fail_with("private")

    def test_other_actor_signal(self):
        self.two.update(tell="6", body_frame=30)
        self.fail_with("tell")

    def test_unrelated_response(self):
        self.two.update(response="four")
        self.fail_with("rival read")

    def test_wrong_speaker(self):
        self.one.update(decision="three")
        self.fail_with("decision")

    def test_stale_feeling(self):
        self.two["before"] = state(0)
        self.fail_with("continuity")

    def test_no_change(self):
        self.two["after"] = state(1)
        self.fail_with("residue")

    def test_premature(self):
        self.one.update(face_frame=9)
        self.fail_with("window")

    def test_late_acting(self):
        self.one.update(face_frame=13, body_frame=14)
        self.fail_with("after the choice")

    def test_no_evidence(self):
        self.one.update(face_frame=None, body_frame=None)
        self.fail_with("window")

    def test_boolean(self):
        self.one.update(face_frame=True)
        self.fail_with("window")

    def test_no_stakes(self):
        self.role.update(stakes="unknown")
        self.fail_with("placeholder")

    def test_no_reset(self):
        self.role.update(exit=state(0))
        self.fail_with("exit")

    def test_wrong_cut(self):
        self.record.update(picture_id="other")
        self.fail_with("different cut")

    def test_mixed_basis(self):
        self.record.update(basis="observed")
        self.fail_with("different cut")

    def test_repeat(self):
        self.role["turns"].append(self.two)
        self.fail_with("duplicate")

    def test_no_access_in_source(self):
        self.history["clues"][5]["seen_by"].pop("b")
        self.fail_with("lacks")


if __name__ == "__main__":
    unittest.main()
