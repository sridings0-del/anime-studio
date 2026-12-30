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
