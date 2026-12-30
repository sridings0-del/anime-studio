"""Synthetic paths and clocks. These fixtures never release a design or supply character timings."""
from copy import deepcopy
import math
from pathlib import Path
import unittest

import check_evasion as m
import test_adaptation as tactics
import test_condition as body
import test_mechanics as rig


def trial(branch="near"):
    header = dict(project_id="evasion-fixture", unit_id="path", revision="r1")
    board = dict(header, schema="studio-input/v1", subjects=["a", "b"], source_step="combat-design-review",
                 references=[dict(project_id=header["project_id"], revision="r1",
                                  id="fixture", role="combat-design-pass")])
    key = dict(header, picture_id=branch, basis="planned", source_step="layout",
               fps="24", total_frames=48, design_ref="fixture")
    reply, brush = branch == "clear", branch == "graze"
    turn = 5 if reply else 10
    signals = [("gap","@world",0), ("old","a",1), ("tell","a",3), ("drive","a",7),
               ("trail","a",16), ("past","b",17), ("return","b",24)]
    clues = [dict(id=k, exchange=k, source=n, signal=k, frame=f, seen_by=dict(a=f,b=f),
                  viewer_frame=f, evidence="test marker") for k,n,f in signals]
    fighters = [dict(name=n, signature=n, limit="test", entry=tactics.state(0), exit=tactics.state(i))
                for n,i in [("a",1),("b",2 if reply else 1)]]
    actions = [("strike","a","probe",7,"gap","trail"),
               ("avoid","b","exploit" if reply else "revision",turn,"tell" if reply else "drive","past")]
    if reply:
        actions.append(("return","b","counter",20,"trail","return"))
    decisions, efforts = [], {"a":[],"b":[]}
    for k, who, kind, t, cue, result in actions:
        i = len(efforts[who])
        decisions.append(dict(id=k, fighter=who, kind=kind, prior=["old"] if k=="avoid" else [],
                              trigger=cue, prediction="test line", commit=t, axis="range",
                              before=tactics.state(i), action=k, result=result, cost="movement",
                              alternative="wait", after=tactics.state(i+1)))
        efforts[who].append(body.action(t,k))
    history = dict(key, fighters=fighters, clues=clues, decisions=decisions, traps=[])
    condition = dict(key, fighters=[body.side(n, e, 3-len(e)) for n,e in efforts.items()])
    s = rig.stroke()
    s.update(id="incoming", actor="a", receiver="b", decision="strike", load=0, commit=7,
             encounter=16, follow=18, ready=28, response=17 if brush else None,
             receiver_ready=22 if brush else None, impact=None, outcome="hit" if brush else "miss",
             samples=[], pins=[dict(point="left", first=0, last=28)])
    s["measurements"].update(tip_radius=.084,target_radius=.126,contact_error=.0005,compression=.014)
    rec = dict(strike="incoming", defence="avoid", move="duck" if reply else "slip",
               read="prediction" if reply else "reaction", outcome=branch, near_m=.04, graze_m=.010,
               ready=23 if brush else 18, brush=16 if brush else None,
               counter=dict(decision="return",hand="R",support="left") if reply else None,
               nearby=[], route="outer lane", cost="surrenders centre", next_threat="track the new line",
               evidence="synthetic positions", samples=[],
               pins=[dict(point=k,first=0,last=28) for k in m.FEET])
    # Fixed head proxy, approaching sphere and two rigid links for the geometry unit test.
    near = [0]*10+[.006,.025,.06,.108,.153,.2,.233,.248,.243,.225,.202,.163,.13,.102,.078,.057,.032,.019,.009]
    grazed = [0]*10+[.005,.02,.055,.105,.152,.18,.204,.212,.211,.204,.193,.17,.14,.1,.077,.06,.04,.022,.012]
    drop = [0]*5+[.005,.013,.026,.048,.076,.111,.156,.203,.247,.28,.304,.310,.3,.279,.251,.221,
                    .195,.169,.136,.106,.081,.062,.045,.031]
    for t in range(29):
        pos = [.16*(t-16),1.56,0.]
        dst = [0.,1.56-drop[t],0.] if reply else [0.,1.56,(grazed if brush else near)[t]]
        point = rig.sample(t, pos[0])
        point.update(tip=pos, joint=[pos[0]-.3,1.56,0], root=[pos[0]-.6,1.56,0],
                     target=dst, pelvis_deg=0,chest_deg=0)
        s["samples"].append(point)
        rec["samples"].append(dict(frame=t, reference=[0.,1.56,0.], left=[.1,0,.15], right=[-.2,0,-.15]))
    return dict(key,passes=[rec]), dict(key,strikes=[s]), board, condition, history


def touch(doc):
    pose = {k:dict(base="both", balance="set", mark=k) for k in ("a","b")}
    pose0 = dict(poses=pose, wait={"a":0,"b":0}, holds=[])
    ev = dict(frame=20, actor="b", phase="counter", decision="return", answers="strike", use=["R"],
              via=[], take=[], convert={}, release=[], poses=pose, recovery={}, action="answer",
              reaction="turn", evidence="fixture")
    return {k:doc[k] for k in m.HEADER} | dict(entry=pose0, events=[ev], exit=pose0,
                                                strike_hands={"incoming":"L"})


class EvasionTests(unittest.TestCase):
    def setUp(self):
        self.load("near")

    def load(self, mode):
        self.args = trial(mode)
        self.doc, self.mech, self.board, self.body, self.history = self.args
        self.s, self.r = self.mech["strikes"][0], self.doc["passes"][0]
        self.p, self.b = self.s["samples"], self.r["samples"]
        self.d = self.history["decisions"][1]
        self.contacts = None

    def passed(self):
        return m.check(*self.args, contacts=self.contacts)["passes"][0]

    def rejects(self, message):
        with self.assertRaisesRegex(ValueError, message):
            self.passed()

    def test_matched(self):
        snapshot = deepcopy(self.args)
        r = self.passed()
        self.assertAlmostEqual(r["gap_m"], .018197, places=6)
        self.assertAlmostEqual(r["delayed_gap_m"], -.018108, places=6)
        self.assertTrue(r["one_frame_late"])
        self.assertAlmostEqual(r["reference_contact"],14.6875)
        self.assertIsNone(r["contact"])
        self.assertEqual(self.args,snapshot)

    def test_template(self):
        t = m.timing.read(Path(m.__file__).with_name("Evasion.json"))
        for a,b in [(t,self.doc),(t["passes"][0],self.r),
                    (t["passes"][0]["samples"][0],self.b[0])]:
            self.assertEqual(set(a),set(b))

    def test_graze(self):
        self.load("graze")
        r = self.passed()
        self.assertAlmostEqual(r["gap_m"],-.008257,places=6)
        self.assertLess(15,r["contact"])
        self.assertLess(r["contact"],16)
        self.assertIsNone(r["one_frame_late"])

    def test_counter(self):
        self.load("clear")
        r = self.passed()
        self.assertEqual(r["counter"],20)
        self.assertTrue(r["reply_before_attacker_ready"])
        self.assertFalse(r["one_frame_late"])
        self.assertAlmostEqual(r["gap_m"],.099396,places=6)

    def test_contact(self):
        self.load("clear")
        self.contacts = touch(self.doc)
        self.passed()

    def test_wrong_counter_hand(self):
        self.load("clear")
        self.contacts = touch(self.doc)
        self.r["counter"]["hand"]="L"
        self.rejects("not cleared")

    def test_crossed_hand(self):
        self.load("clear")
        self.contacts = touch(self.doc)
        self.contacts["entry"]["holds"]=[dict(id="p",kind="trap",owner="a",hand="R",site="R.forearm")]
        self.rejects("occupied")

    def test_clean_does_not_touch(self):
        self.r["brush"]=16
        self.rejects("cannot carry contact")

    def test_forced_hit(self):
        self.p[16]["target"][2]=.2
        self.rejects("intersects")

    def test_false_danger(self):
        for q in self.b[12:]:
            q["reference"][2]=.4
        self.rejects("never convincingly threatened")

    def test_already_moving(self):
        for p,b in zip(self.p,self.b):
            p["target"][1]+= .004*(p["frame"]-16)
            b["reference"][1]+= .004*(p["frame"]-16)
        self.assertTrue(self.passed()["one_frame_late"])

    def test_occluded_cue(self):
        self.history["clues"][3]["seen_by"].pop("b")
        self.rejects("lacks")

    def test_same_frame_cue(self):
        self.history["clues"][3]["seen_by"]["b"]=10
        self.rejects("lacks")

    def test_cheating_prediction(self):
        self.r["read"]="prediction"
        self.rejects("prediction needs")

    def test_pattern_missing(self):
        self.load("clear")
        self.d.update(kind="probe", prior=[])
        self.rejects("prediction needs")

    def test_no_prior_rival(self):
        self.load("clear")
        self.d.update(prior=["gap"])
        self.rejects("prediction needs")

    def test_premature_reaction(self):
        self.d["trigger"]="tell"
        self.rejects("post-launch")

    def test_future_success(self):
        self.d["result"]="drive"
        self.rejects("unearned")

    def test_late_onset(self):
        self.p[10]["target"][2]=0.
        self.rejects("first departure")

    def test_pre_displacement(self):
        self.p[8]["target"][2]=.05
        self.rejects("first departure")

    def test_false_graze(self):
        self.r["outcome"]="graze"
        self.rejects("class")

    def test_false_near_miss(self):
        self.r["near_m"]=.01
        self.rejects("class")

    def test_graze_is_not_strike_accent(self):
        self.load("graze")
        self.s["impact"]=16
        self.rejects("brush at touch")

    def test_brush_mark(self):
        self.load("graze")
        self.r["brush"]=15
        self.rejects("brush at touch")

    def test_too_deep(self):
        self.load("graze")
        self.r["graze_m"]=.006
        self.rejects("shallow travelling")

    def test_nearly_tangent(self):
        self.load("graze")
        self.p[15]["target"][2]=.21
        self.p[16]["target"][2]=.21
        self.rejects("uncertain contact")

    def test_onward_path(self):
        self.load("graze")
        for p in self.p[17:]:
            for k in ("root","joint","tip"):
                p[k][0]-=.32*(p["frame"]-16)
        self.rejects("shallow travelling")

    def test_graze_error(self):
        self.r["graze_m"]=.025
        self.rejects("tolerance")

    def test_wide_world(self):
        self.load("clear")
        self.r["near_m"]=.2
        self.rejects("class")

    def test_absent_pin(self):
        self.r["pins"]=[dict(point="left",first=1,last=12)]
        self.rejects("marked support")

    def test_foot_slide(self):
        self.b[14]["left"][2]+=.08
        self.rejects("slides")

    def test_footwork(self):
        self.r["move"]="step"
        self.r["pins"].pop()
        for q in self.b[11:]:
            q["right"][2]+=.02*(q["frame"]-10)
        self.passed()
        self.r["move"]="pivot"
        self.passed()

    def test_pivot_unpinned(self):
        self.r.update(move="pivot",pins=[dict(point="left",first=15,last=16)])
        self.b[16]["right"][2]+=.15
        self.rejects("pivot")

    def test_stationary_step(self):
        self.r["move"]="step"
        self.rejects("travelling foot")

    def test_level_change(self):
        self.r["move"]="duck"
        self.rejects("level change")

    def test_lateral_change(self):
        self.load("clear")
        self.r["move"]="slip"
        self.rejects("lateral slip")

    def test_weave_missing_exit(self):
        self.load("clear")
        self.r["move"]="weave"
        self.rejects("low crossing")

    def test_weave(self):
        self.load("clear")
        self.r["move"]="weave"
        for p in self.p[6:]:
            p["target"][2]=.012*(p["frame"]-16)
        self.passed()

    def test_mislabelled_guard(self):
        self.s["measurements"]["guard_radius"]=.1
        for p in self.p:
            p["guard"]=[0.,1.56,.183]
        self.rejects("intersects")

    def test_nearer_guard(self):
        self.s["measurements"]["guard_radius"]=.1
        for p in self.p:
            p["guard"]=[0.,1.56,.19]
        self.rejects("guard is as close")

    def test_clear_guard(self):
        self.s["measurements"]["guard_radius"]=.1
        for p in self.p:
            p["guard"]=[0.,1.56,.38]
        self.passed()

    def patch(self):
        row = dict(patch="shoulder", radius_m=.07, centres=[[.01, 1.25, .04] for _ in self.b])
        self.r["nearby"].append(row)
        return row

    def test_nearby_clear(self):
        self.patch()
        self.assertGreater(self.passed()["nearby_gaps_m"]["shoulder"], .15)

    def test_shoulder_touches(self):
        self.patch()["centres"][16] = [0., 1.53, .04]
        self.rejects("nearby surface")

    def test_shoulder_between_drawings(self):
        row = self.patch()
        row["centres"][15:17] = [[.02, 1.56, .4], [.02, 1.56, -.4]]
        self.rejects("nearby surface")

    def test_nearer_than_cheek(self):
        self.patch()["centres"][16] = [0., 1.4, 0.]
        self.rejects("competes")

    def test_graze_needs_other_surfaces_clear(self):
        self.load("graze")
        self.patch()["centres"][16] = [0., 1.56, .1541]
        self.rejects("nearby surface")

    def test_duplicate_patch(self):
        self.patch()
        self.patch()
        self.rejects("duplicate or incomplete")

    def test_untracked_joint(self):
        self.patch()["centres"].pop()
        self.rejects("incomplete nearby")

    def test_bad_patch_radius(self):
        self.patch()["radius_m"] = -.01
        self.rejects("finite")

    def test_unseen_history(self):
        self.load("clear")
        self.history["clues"][1]["seen_by"]["b"] = 4
        self.rejects("earlier rival evidence")

    def test_graze_limit_too_close(self):
        self.load("graze")
        self.r["graze_m"] = .0085
        self.rejects("shallow travelling")

    def test_duplicate(self):
        self.doc["passes"].append(deepcopy(self.r))
        self.rejects("repeated pairing")

    def test_opponent(self):
        self.r["defence"]="strike"
        self.rejects("wrong defender")

    def test_missing_arm(self):
        self.load("clear")
        self.r["counter"]["hand"]="either"
        self.rejects("support and hand")

    def test_missing_post(self):
        self.load("clear")
        self.r["pins"][0]["last"]=19
        self.rejects("support and hand")

    def test_before_reset(self):
        self.load("clear")
        self.r["ready"]=21
        self.rejects("defensive recovery")

    def test_self_stimulus(self):
        self.load("clear")
        self.history["decisions"][2]["trigger"]="past"
        self.rejects("not earned")

    def test_early_counter_cue(self):
        self.load("clear")
        self.history["decisions"][2]["trigger"]="drive"
        self.rejects("not earned")

    def test_no_premature_returns(self):
        self.r["ready"]=15
        self.rejects("before encounter")

    def test_missing_carry(self):
        self.r["ready"]=51
        self.rejects("lost over cut")

    def test_carry(self):
        self.r["ready"]=51
        b=self.body["fighters"][1]
        b["rules"]["moves"]["short"]["reset"]=41
        b["exit"]["wait"]=3
        self.assertEqual(self.passed()["earliest_physical_return"],51)

    def test_mixed_clock(self):
        self.doc["basis"]="observed"
        self.rejects("different cut")

    def test_false_fps(self):
        self.doc["fps"]="30"
        self.rejects("different cut")

    def test_unverified_design(self):
        self.board["references"][0]["id"]="other"
        self.rejects("stale or missing")

    def test_missing_point(self):
        self.b.pop()
        self.rejects("samples")

    def test_duplicate_frame(self):
        self.b[8]["frame"]=7
        self.rejects("sample frame")

    def test_bad_vector(self):
        self.b[8]["left"]=[0.,0.]
        self.rejects("XYZ")

    def test_nonfinite(self):
        self.b[2]["reference"][0]=math.nan
        self.rejects("finite")

    def test_no_boolean_timing(self):
        self.r["ready"]=True
        self.rejects("integer")

    def test_between_drawings(self):
        gap,at,touch,_=m.sweep([[-2.,0.,0.],[2.,0.,0.]],1.)
        self.assertEqual((gap,at,touch),(-1.,.5,.25))

    def test_stationary(self):
        gap,at,touch,_=m.sweep([[2.,0.,0.]]*2,1.)
        self.assertEqual((gap,at,touch),(1.,0.,None))

    def test_motionless_hard_shell(self):
        self.s["measurements"]["compression"]=0
        self.r["graze_m"]=None
        self.passed()

    def test_ambiguous_near_threshold(self):
        self.r["near_m"]=.018
        self.rejects("uncertain near")

    def test_recovery_consumes_rest(self):
        side=self.body["fighters"][1]
        side["events"].append(dict(kind="rest", start=18, frame=19, gain=1, breath="out", support="left",
                                    evidence="pause", price="room"))
        side["exit"]["reserve"]+=1
        self.r["ready"]=21
        self.rejects("rest during evasion")

    def test_peak_not_free(self):
        self.load("clear")
        self.body["fighters"][1]["rules"]["moves"]["short"]["reset"]=16
        self.rejects("still recovering")

    def test_unresolved_contact_requires_previous(self):
        with self.assertRaisesRegex(ValueError, "unresolved contact"):
            m.check(*self.args,previous={"schema":"contact-exit/v1","exit":{"holds":["prior"]}})

    def test_counter_cannot_be_the_first_move(self):
        self.load("clear")
        self.r["counter"]["decision"]="avoid"
        self.rejects("wrong counter")

    def test_unknown_source(self):
        self.history["clues"][3]["source"]="@world"
        self.rejects("attacking cue")

    def test_without_current_proof(self):
        self.r["evidence"]="pending"
        self.rejects("placeholder")

    def test_no_second_touch(self):
        self.load("graze")
        self.p[25]["tip"]=[0.,1.56,.26]
        self.p[25]["joint"]=[-.3,1.56,.26]
        self.p[25]["root"]=[-.6,1.56,.26]
        self.rejects("separate contacts")


if __name__=="__main__":
    unittest.main()
