# Pre-production decision record: first clash, r1

## Input identity

Project `ren-vs-mara` · unit `first-clash` (Scenes 3, 4 and 5) · revision `r1` · source step `combat-design-review` · input `../research/first-clash-r1/pack/Storyboard-Input.json` (verified with `combat.py check --verify` on 2026-12-30) · destination `generate` · prepared by Kiro on 2026-12-30.

**Decision: HOLD for paid work.** The story, the combat design and the three prompts are ready. Earliest failure: the design pack gate (`check_pack.py --ready`: veil plan, crossroads plan and watch scale are neither locked nor waived). Cheapest correction: the director waives or locks those three items, sets colour targets and approves a quote. Nothing has been spent.

## 1. Brief and evidence

| Scene and length | Goal and obstacle | Decision and price | What changes | Viewer sees / does not yet know | Exit into next scene |
|---|---|---|---|---|---|
| 3, 45 s render | REN presses with reach; MARA's single blade cannot hold him | MARA forms a second dagger and binds; REN gives up the inside game and his sleeve | Sleeve slit, four cracks, REN pushed to the kerb | Sees skill only; does not know either power | Close-up of REN's thumb on the dark hourglass |
| 4, 45 s render | REN cannot win inside; MARA cannot match speed | REN reveals acceleration; MARA uses her shadow; REN takes the tag instead of a cut | Coat torn at the hip, the mark on her left shoulder, sides swapped | Sees speed, shadow travel, the mark; does not know what the mark does | REN right, MARA left, mark on, outline fading |
| 5, 45 s render | MARA hunts from range and shadow; REN needs her to commit | REN fakes a stumble with his shadow behind him and slows her through the mark | HP 0%, the dome lifts, all damage and the mark gone | Learns the bait and time alteration together | REN's level-up and MARA's off-screen line |

Sources: `../BIBLE.md`, the research pack (`../research/first-clash-r1/pack/`) and `Fight-Plan-r1.md`.

### Combat Design Review

| Criterion | Planned evidence / beat | Actual shot, frame or gap | PASS / REWORK / HOLD | Smallest repair and retest |
|---|---|---|---|---|
| Action density | 0–135 s: 34 attacks, 32 strikes, 3 hits, 13 guarded, 6 specials; first attack 2.5 s | Not yet drawn or filmed | PASS (proposed) | Recount on timed boards and on the drafts |
| Signature techniques | REN A1 arc; MARA B3 bind | Not yet drawn | PASS (proposed) | Silhouette check of the arc and the X at thumbnail size |
| Combat intelligence | Follow-through clue → bind; afterimages → shadow; her rise behind him → bait | Not yet drawn | PASS (proposed) | Board each defender's first perceptible cue |
| Power escalation | Skill → acceleration → shadow → tag → full shadows → deceleration | Not yet drawn | PASS (proposed) | Hourglass dark until Scene 4 shot 1 |
| Environmental consequences | Cracks, kerb, dome wall, shadows, restoration | Not yet drawn | PASS (proposed) | Plan drawing with crack positions and REN's shadow direction |
| Character potential | Restraint, declined alternatives, best answers tried | Not yet drawn | PASS (proposed) | Decision beats at 4.15 and 5.08 read on the drafts |

### Character continuity

| Board or cut / frame | Actor's reason and ability IDs | Required setup and cost | Responder's knowledge and earliest cue | Evidence, verdict and repair |
|---|---|---|---|---|
| 3.06 bind | B-motive, B3 | Second dagger formed at 3.05 | REN: none before the X closes | Plan only; check on the draft |
| 4.11 eye flick | A-knowledge, A4 | Acceleration still active | The hiss of smoke at his back | Plan only; the sound must exist on the draft |
| 4.17 tag | A-motive, A5 | His free left hand, the pass on her left side | MARA: none; she is guarding against a blade | Plan only |
| 5.10–5.12 finish | A6 needs the mark (world-rule) | Mark placed at 4.17; REN's shadow behind him | REN: her rise from his own shadow, the habit he saw at 4.10 | Plan only |

## 2–3. Physical plan, boards and effects

The timed beats, contact, evasion and mechanics cards, battlefield states and effect behaviour are in `Fight-Plan-r1.md` sections 4–11. The directed prompts are in `prompts/` and run within the Anime Studio limits:

| Prompt | Shots | Words (limit 800) | Characters, API / prompt bar (limit 5,000) | Words in SHOTS |
|---|---|---|---|---|
| `scene-3_r1.txt` | 22 | 799 | 4,706 / 4,862 | 70% |
| `scene-4_r1.txt` | 20 | 786 | 4,607 / 4,763 | 66% |
| `scene-5_r1.txt` | 21 | 798 | 4,641 / 4,883 | 62% |

Shot times run from 0 to 45 s with no gaps in each. The references keep the attachment order in `../scenes/README.md` (Scenes 3 and 4: the same six; Scene 5: ten).

What changed from the superseded prompts, and why:
- **Cutting rate.** 22, 20 and 21 shots instead of 12, 18 and 19, following the current Anime Studio direction guide for fights (a cut every 1.5 to 2 s).
- **Screen sides.** The duel no longer keeps REN left and MARA right throughout. Scene 3 holds one line with no crossing; Scene 4 swaps the sides on a pass shown in frame; Scene 5 starts swapped.
- **Contact and evasion.** REN's free left hand answers the bind; MARA's third stab beats his parry rhythm; her shadow-step first escapes his follow-up and then becomes the ambush.
- **Battlefield.** The Scene 3 cracks become the cover for REN's stumble, and he faces the sun so that his own shadow lies behind him.
- **Scene 3 ending.** It ends on the dark hourglass under REN's thumb, which Scene 4 opens on. The old wide ending was too small to read in every take.
- **Aftermath.** Scene 5 shows the mark fading.

## 4. Review in order

| Test | Predicted observation | Actual observation and evidence | Pass / fail / unknown / N/A with reason | Fix, owner, version to retest |
|---|---|---|---|---|
| Story windows, skills, knowledge and exit | Every decisive action traces to the pack | `canon.py check` and `combat.py check --verify` passed | Pass (on paper) | Recheck on drafts |
| Cause, choice, cost and payoff | Silent beat sheet reads as cause and effect | Written plan only | Unknown | Rough panels or the drafts, muted at 1x |
| Continuous body mechanics and power rules | Supports and contacts hold in a neutral view | No neutral blocking pass drawn | Unknown | Overhead plan rehearsal, free |
| Cut, contact, silhouette and screen direction | One line in Scene 3, visible swap in Scene 4 | Prompts only | Unknown | Check on drafts |
| Asset identity, inherited states and both joins | 2B → 3, 3 → 4 and 4 → 5 joins match | Entries and exits written into each prompt | Unknown | Compare end and start frames on drafts |
| Light, effects, crop and small-screen read | Grey dome, purple effects readable | No colour targets set yet | Unknown | Measure targets from the locked 2B cut and crossroads look |
| Unbriefed 1x read and scratch sound | A fresh viewer names who changed tactics | No viewer available | Unknown | Director or a fresh viewer on the drafts |
| Render feasibility, rights and missing inputs | All references locked; route and price verified live | Route `animation_studio_video` (Shounen Action, en, 24 fps, sound on, direction fight) confirmed on 2026-12-30; 1 credit/s at 480p, 2.5 credits/s at 1080p; design pack gate fails on three items | Fail (gate) | Director locks or waives the three items |

Content screen: BASELINE on the selection, study, combat review, fight plan and prompts. No other indexed projects, so comparison coverage is unknown. The optional JSON replays for movement, contact, evasion, condition, psychology, adaptation and battlefield were not used in this revision; the cards in `Fight-Plan-r1.md` stand in for them.

## 5. Next action and handoff

Decisions for the director:
1. **Design pack.** Lock or waive the veil plan and the crossroads plan (one drawing can serve both; I can draw it locally for free), and waive or add the watch scale view.
2. **Colour targets.** Measure the greyed inside of the dome from the locked Scene 2B cut and the full colour from the locked crossroads look, then lock them.
3. **Rehearsal scope.** Either build an overhead-plan rehearsal of the 135 s first (free) or scope it out for this revision and judge the drafts directly.
4. **Open story points** in `Fight-Plan-r1.md` section 12: the weapons when the dome lifts, REN's free-hand reach in the bind, and the Scene 3 ending.
5. **Quote.** Q1: 270 credits for two 480p drafts per scene, or Q2: 540 credits for four per scene (ledger entries Q1 and Q2, balance 2,319.76). Finalizing one selected draft per scene to 1080p is a later 337.5-credit step (Q3) that needs its own approval.

On approval the three scenes go out together in one batch, each with its own references in the recorded order. Spend, job IDs and takes go into `../Ledger.csv` and `../Tracker.csv`. No approval is carried from the Scene 3 trial.

## 6. Director's answers and the rehearsal, 2026-12-30

**Director's answers (in chat, 2026-12-30):** draw the plan; measure the colour targets; build the rehearsal; the weapons vanish when the dome lifts; keep REN's free-hand reach and the Scene 3 ending if they work best (both kept).

**Weapons.** Added to `../BIBLE.md` world rules as agreed on 2026-12-30. Scene 5 shot 18 now has REN's katana dissolve and shot 19 MARA's daggers and mark fade. This is an aftermath detail after HP 0%; it changes no attack, cue, knowledge or cost, so the research pack and combat review were not reissued. The next research revision should carry the rule.

**Plan.** `../design/plan/crossroads-plan_v1.png`, drawn by `rehearsal/build_rehearsal.py`. It shows the four corners and their landmarks, the four road entrances with zebra crossings, the pole and its long shadow, the low sun, the dome outline and the camera positions of the locked looks with look A's axis. North and the 8 m road width are assumptions. Draft in the design pack for both the Veil and the crossroads until the director locks it.

**Rehearsal.** `rehearsal/first-clash-r1_overhead.mp4`: 135 s, 24 fps, 3,240 frames, silent, top-down. It is a neutral continuous view of the whole duel on the plan, with each shot's text from the prompts, the beat events, the effect states, the cracks and the damage and weapon states. `rehearsal/contact-sheet.jpg` has one frame every 4.5 s.

What the rehearsal showed (checked by Kiro on the contact sheet and key frames; the director has not watched it yet):

| Test | Observation | Result |
|---|---|---|
| Scene 3 line of action | Apartment corner to wooden-house corner and back to the apartment kerb; nobody crosses | Pass |
| Cracks | Three arcs crack the asphalt between the white cross and the wooden-house corner, the gash lands by the apartment kerb, and REN's Scene 5 stumble crosses the first cracks | Pass |
| Scene 4 swap | REN dives from the dome, passes on MARA's left and ends on the wooden-house side | Pass |
| **Scene 5 stumble (5.08)** | **First failure.** As planned, REN turns to face the dagger from the pole's shadow "into the low sun". On the plan the pole's shadow points away from the sun, so he cannot face both, and his own shadow would fall in front of him | **Fail, corrected** |
| Scene 5 bait after the fix | He faces the pole's shadow, twists aside and lurches north towards the sun, so his own shadow falls behind him and MARA rises from it | Pass |
| Dome lift | Grey to full colour over 3 s; katana and daggers dissolve, cracks, sleeve and mark restored | Pass |
| Fresh 1x muted read | No unbriefed viewer | Unknown |

**Correction.** Scene 5 shot 9 no longer says "facing the low sun". REN "twists aside and stumbles away, a trainer seeming to catch on a crack", and shot 10 keeps him lurching towards the sun with his shadow behind him. `Fight-Plan-r1.md` beat 5.08 stays as reviewed, because the combat pass binds that file; this record carries the difference. Rechecking the six findings against the rehearsal, the counts (34 attacks, 32 strikes, 3 hits, 13 guarded, 6 specials), the signatures, the cues and the costs are unchanged. All six still pass.

**Colour targets** (`../design/Colour-Design.csv`, colour design revision `c1`, all draft). Each value is the midpoint of the approved shots measured with `check_colour.py measure` on 2026-12-30. Each tolerance is half the measured spread plus a margin of 4 L* for lightness and contrast and 2 for chroma, warmth and tint.

| Lighting | Source shots | Lightness | Contrast | Chroma | Warmth | Tint |
|---|---|---|---|---|---|---|
| `veil-inside` | Scene 2B cut shots 6–9 (frames 119–226) | 56.89 ± 7.61 | 59.27 ± 17.68 | 2.38 ± 2.71 | 1.83 ± 2.50 | 1.22 ± 2.81 |
| `town-full-colour` | Scene 2A cut shots 7, 9 and 10 (frames 214–243, 274–351) | 62.35 ± 14.79 | 60.07 ± 15.27 | 19.09 ± 5.01 | 15.38 ± 5.70 | 8.60 ± 4.79 |
| `veil-lift` | Scene 2B shot 5 (frames 96–118) and the three 2A shots | 62.35 ± 14.79 | 60.07 ± 15.27 | 14.21 ± 9.89 | 11.73 ± 9.34 | 7.67 ± 5.72 |

`../design/Colour-Script.csv` gives all 63 shots their lighting and intent over 3,240 planned frames: `veil-inside` for Scenes 3 and 4 and Scene 5 shots 1–16, `veil-lift` for shot 17, `town-full-colour` for shots 18–21. Frames follow the planned times; the script must be re-cut to the real edit before the colour check. `check_colour.py design` and `script --total-frames 3240` both pass. Measured with the separate environment `novel-studio/.venvs/anime-studio-tools` (OpenCV 5.1.0).

**Decision now: READY TO QUOTE once the director locks the plan and the colour targets and waives or supplies the watch scale view.** The quotes stand: Q1 270 credits or Q2 540 credits for the drafts. The remaining uncertainty is about generation: whether Studio keeps the sides, the grey and the reveals in order.

## 7. Draft results, 2026-12-30

Six 480p drafts, job and placement verified in the project folders with `resolve_project_assets`. Local copies and one-frame-a-second contact sheets are in `../scenes/takes-scene-3/`, `takes-scene-4/` and `takes-scene-5/` (`r1-A_*`, `r1-B_*`). Measured with `review_takes.py`: length, frame rate and the colour tool's chroma for each second. Checked by Kiro on the contact sheets only. Nobody has watched them at 1x or listened yet, and the speech check was not run.

| Take | Length | Follows the plan | First failure and other faults | Chroma inside the dome (target 2.38 ? 2.71) |
|---|---|---|---|---|
| S3 A `f7981f4f` | 44.29 s | Every beat: rush, block and skid, sweep, kick, three cracks, second dagger, bind, release under his arm, handspring, stabs, slit sleeve clearly visible, kerb, step up, gash, apart | Sides swap once in the quarter orbit (6.5 s). Closing close-up (41.5 s on) draws the katana with a round guard and a wrapped grip, off the locked design; the hourglass shows on the blade. REN is near-static from 38.5 s | 2.2?4.7, spikes to 10 on close-ups |
| S3 B `dce31dda` | 44.71 s | Every beat, with the clearest impact frame (15.5 s) | Sides flip at 20.5 s and 26.5 s. Closing close-up draws a wrapped grip, no hourglass. Orange sparks at 27.5 s to check against "nothing burns". MARA and REN near-static 36.5?41.5 s | 1.0?2.8 most seconds: the greyest |
| S4 A `18988218` | 44.46 s | Every beat: glow, outline, burst, late guard, hip tear, sink, shadow under him, rise, eye flick, super jump, dome landing, dive, mark, depth ending | Opening close-up draws a wrapped grip. The junction is warmer than the locked grey | 4?8, outside the target |
| S4 B `62d622e0` | 44.04 s | Every beat; opens on the plain blade with the hourglass glowing purple under his thumb, on model | Junction warmer still | 7?10, outside the target |
| S5 A `09b390af` | 44.88 s | Throws and recalls, sink, rippling shadows, eyes in the pole's shadow, stumble towards the sun with his shadow behind, rise from his shadow, smile, slow-down, strike, dome lifting, colour back, katana gone, mark fading, LEVEL UP screen, grin | HP 0% screen drawn on her boot instead of her wrist (31.5?32.5 s) | 4?8 until the lift; 20?29 after it (town target 19.09 ? 5.01) |
| S5 B `3b5329c2` | 44.83 s | From 12.5 s on, every beat, with the clearest slow-down rings and the HP 0% on her wrist | **First 12 s in full colour**: the dome greying is missing. LEVEL UP screen not lit | 13?16 for 0?12 s, then 1?4 |

**Proposed selection (for the director):**
- **Scene 3: take A.** Sides hold except one orbit, and the damage and kerb read best. End it at about 41.3 s, before the off-model close-up; Scene 4 take B opens on the on-model hourglass close-up, which carries the beat across the join.
- **Scene 4: take B.** It has the on-model opening and clear beats. Grade the junction towards the locked grey in compositing (repair route 4, free) before the colour check.
- **Scene 5: take A,** with take B's 31?33 s wrist close-up (HP 0%) spliced over A's boot shot. Both follow the same timed shots, so the insert sits on the same shot boundary.

These are trims, a splice and a grade: no new credits. Re-cut the colour script to the selected lengths before `check_colour.py check`. Then run the check chain (direction, model, motion, technical) per shot, ideally with the director as the independent reviewer for direction and model. Finalizing selected drafts to 1080p is quote Q3 and needs its own approval.
