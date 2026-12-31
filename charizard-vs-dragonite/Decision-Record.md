# Pre-production decision record: review 3

**Status: r1 closed (2026-12-30).** Every render of these characters was refused and refunded, so r1 stopped before the first draft. Revision r2, with only the two Pokémon, reopened the project on 2026-12-31. It needs its own review before its drafts. See the [README](README.md).

**Project / unit / revision:** `charizard-vs-dragonite` / `battle` / r1 · **Source step:** combat-design-review · **Next step:** pilot (the first paid draft pass)
**Date / reviewer:** 2026-12-29 / Kiro (preparing agent and reviewer in one pass; no independent reviewer)
**Recommendation: READY FOR THE DRAFT PASS.** The design pack passes `check_pack.py --ready` since the director locked plan v3 on 2026-12-30. The draft-pass quote (L2) is already approved (L4), and 65.50 credits of it remain. The director keeps Greninja for now (finding 25).
**Review 2 (2026-12-29):** the approved ranch board has a stream, a footbridge and a barn, and no pond. The beat plan (v2), boards (v3), location plan (v3), cues and adaptation record now follow it, and a fresh Combat Design Review passed. Attacks and timings are unchanged. Review 1's record and release are kept in [research/pack/superseded](research/pack/superseded).
**Review 3 (2026-12-30):** the four fight modules added on GitHub that day (movement, body mechanics, condition and psychology) now apply. The [fight cards](design/Fight-Cards.md) and their records were written and checked, and a fresh Combat Design Review passed with them bound. Attacks and timings are unchanged. Review 2 moved to the superseded folder too.
**First issue:** found and fixed at boards v1. A Hyper Beam fired east would have flown at Lance, who stands east. Boards v2 fire north. Nothing else failed in review.
**Credit status:** no authority implied. The quote and the director's approval are separate entries in the [ledger](Ledger.csv).

## 1. Brief and evidence

- **Input:** the director's brief and the seven decisions of 2026-12-29 in the [README](README.md).
- **Research:** [research pack r1](research/pack/05-Board-Brief.md), built and checked by `canon.py` under the director's evidence waiver. 28 entries rest on the waiver.
- **Combat Design Review:** [beat plan v2](design/Beat-Plan.md) with the [fight cards](design/Fight-Cards.md) and [movement cards](design/Movement.json) bound. All six findings PASS. `combat.py --verify` passes on [Storyboard-Input-v3.json](research/pack/Storyboard-Input-v3.json).
- **Fight records:** `check_movement.py` passes 2 movement cards and replays 8 movement beats, leaving 7 decisions unscored (finding 28). `check_condition.py` replays 23 condition events and `check_psychology.py` 7 acting turns with 4 linked responses. Body mechanics are text cards only, because no 3D samples exist.
- **Designs:** all eight characters and places, and the location plan, are locked with the director's approval in [Design-Pack.csv](design/Design-Pack.csv). Pikachu, Lucario and Greninja were added on 2026-12-30 from the director's images.
- **Content check:** baseline only. This PC holds no other indexed projects, so comparison coverage is unknown.
- **Format:** YouTube 16:9, 24 fps, 60.0 s (1,440 frames). Drafts at 480p, final at 1080p.
- **Rights:** fan work, unpublished. Generated images and video stay out of the public repo (see [.gitignore](.gitignore)).
- **Story:**
  - Before: Lance is the only Masters Eight member Ash has never battled.
  - Prediction: Ash waits for the Hyper Beam recharge.
  - Contradiction: Lance knows it and holds the beam back.
  - New belief: Charizard has to offer a target the beam can't resist.
  - Last image: a handshake, and a flame fired at the sky.
- **Main uncertainty:** what the video model will do. Can it keep both Pokémon on model, run 7–8 timed shots in a 31 s clip and show the recharge freeze clearly? The platform refused the Ash, Charizard and Dragonite design sheets twice, so the drafts may be refused too.

| Scene and length | Goal and obstacle | Decision and price | What changes | Viewer sees / doesn't yet know | Exit into next scene |
|---|---|---|---|---|---|
| Clip 1, 0–30 s | Charizard wants to prove his training; Dragonite takes fire unhurt | Close in, and pay with Body Press | Charizard learns close range costs him | Lance holds the beam back / why | Charizard circling high |
| Clip 2, 30–60 s | Make Lance fire; Lance herds Charizard into the trench | The bait dive; a beam grazes him | Two recharges, two Dragon Tails | Who wins, until shot 14 | Handshake, flame at the sky |

## Combat Design Review

Version beat-plan-v2 with fight cards v1 · input r1 · research PASS · release `combat-pass-3684b170…` · reviewer Kiro · comparison BW116 (summaries only). Reviews 1 and 2 (releases `combat-pass-d2ffd933…` and `combat-pass-882e2a3a…`) are superseded.

| Criterion | Planned evidence / beat | Actual shot, frame or gap | Decision | Smallest repair and retest |
|---|---|---|---|---|
| Action density | 0–60 s window, first threat at 5.0 s, 11 attacks, 6 strikes, 5 hits, 1 guarded, 11 specials | Boards v3: 11 attacks, first at 6.0 s (shot 3), 1 s of board drift. Recovery is about 60 frames after each Dragon Tail and 125 after each Hyper Beam (condition record) | PASS | Recount on the drafts |
| Signature techniques | Dragon Tail in a forced recharge; Hyper Beam held back; each fighter's movement card | Shots 9–10 and 13–14; Dragonite's herd is led by the left side after the arm injury | PASS | Check that the glow and the recharge freeze read with sound off |
| Combat intelligence | The bait (A-bait), the herding (B-herd) | [Adaptation.json](design/Adaptation.json) checks clean: 15 decisions, 1 trap | PASS | Lance's smile (shot 8) and the trench (shot 11) must be visible on screen |
| Power escalation | Fire, then close range, then the bait, then a close-range held beam | Shots 3 → 6 → 9 → 13 | PASS | Each step is caused by the last failure |
| Environmental consequences | Torn turf on the open grass; the trench made in shot 9 is reused in shots 11–13 and ends short of the far fence | [VFX-Cues.csv](design/VFX-Cues.csv) checks clean: 14 cues | PASS | The trench stays in the same place in every later shot; the lab, barn and footbridge stay out of the beam lane |
| Character potential | Seismic Toss and Ice moves omitted; Dynamax excluded | Not used in any board | PASS | The drafts show no excluded or unresolved moves |

## Character continuity

| Board / frame | Actor's reason and ability IDs | Required setup and cost | Responder's knowledge and earliest cue | Evidence, verdict and repair |
|---|---|---|---|---|
| Shot 3 / 170–230 | Lance shows off Dragonite's strength (B-temperament) | Charizard gets the first hit | Lance sees the chest swell (C0) | PASS |
| Shot 9 / 720–815 | Ash's bait (A-knowledge, B1) | A straight dive risks a direct hit | Lance sees the dive (C6) | PASS: the beam fires north, away from people and buildings |
| Shot 14 / 1272–1343 | Finishing strike in the recharge (A4) | Charizard's last strength | Dragonite can't move (C12) | PASS |

The exit holds: both Pokémon can still fly, Ash still leaves for Vermilion City that day, and no title changes hands.

## 2. Physical plan

- **Map:** [location plan v3](design/boards/location-plan-v3.png), drawn from the approved ranch board. It has a north arrow, a rough 10 m scale and the landmarks: the lab and windmill to the west, the stream and footbridge to the east, and the barn north-west outside the far fence. The empty far field lies to the north, the beam lane points north only, and two camera positions are marked.
- **Research and design differ.** The research describes the ranch with a pond and the lab on a hill (S10, S2, S11). The director's references and the approved board show the field by the lab, with a stream, a footbridge and the lab at field level. The film follows the approved design.
- **Scale:** Charizard is 1.7 m and Dragonite 2.2 m (official Pokédex, S14 and S15), so Charizard is a head shorter in every two-shot.
- **State that persists:** Pikachu on Ash's left shoulder throughout; Lucario and Greninja at the west edge; the torn turf after shot 6; the trench from shot 9 onwards; Dragonite's stiff right arm after shot 10; Charizard's low tail flame from shot 12.

## 3. Boards and technical preparation

- [Shot list v3](design/Shot-List.md), with 15 shot IDs and local frame ranges.
- 18 rough panels (boards v3) drawn locally by [draw_boards.py](design/boards/draw_boards.py), with no generation.
- [Animatic v3](design/boards/v3/animatic-v3.mp4): 1,440 frames, silent. It's kept on this PC only, like all images.
- Two clips of 31 s each, joining at a completed exchange (shot 8 → shot 9). Clip 2 opens independently, on the circling Charizard.

## 4. Review in order

| Test | Predicted | Actual and evidence | Result | Fix, owner, retest |
|---|---|---|---|---|
| Story windows, legal skills, knowledge and exit | All inside the research pack | Boards v3 against the pack | Pass | — |
| Cause, choice, cost and payoff | Every beat changes position, health or knowledge | Adaptation record | Pass | — |
| Body mechanics and power rules | The recharge freeze follows every beam | Shots 9b, 13b | Pass | Check on the drafts |
| Cut, contact, silhouette and direction | The trainers' axis holds; the reverses are motivated | v1 failed (beam towards Lance); v2 and v3 pass | Pass | Check on the drafts |
| Designs on model | Every character and the place locked before paid shot work | Eight designs and plan v3 locked; `--ready` passes | Pass | Check every character on model in the drafts |
| Movement, condition and acting | Each fighter reads by movement; costs carry forward; reactions sit inside decision windows | The movement, condition and acting records replay clean | Pass (records only) | Muted test on the drafts |
| Identity, inherited states, joins | Join 8 → 9 is independent | Planned only | Unknown | Check on the drafts |
| Light, effects, crop, small screen | "No flash frames" written into every cue | Planned only | Unknown | Delivery check on the drafts |
| Unbriefed 1× read | The bait and the two recharges read without labels | The director watched animatic v2 cold on 2026-12-29: "looks good in concept". v3 changes only the place | Pass (concept) | Repeat on the drafts |
| Render feasibility, rights, inputs | The service may refuse protected characters | It refused three of five design sheets, twice; the director made those sheets himself | Unknown for video | The draft pass answers it |

**Not done:** a moving layout of the bait exchange, and boards of the strongest rejected alternative (Lance firing early). Both are recorded as gaps. Greninja at the ranch departs from canon, because Ash's Greninja lives in Kalos at this point; the director keeps it for now (finding 25).

## 5. Next action

- **Prompts:** follow the new prompting rules. Each shot gets one visible habit and one change, and costs, reasons and card IDs stay out of the render text.
- **Draft pass, 2026-12-30:** [Episode.json](design/Episode.json) compiles both scenes with `episode.py` (11 and 12 shots; 786 and 730 words). Both opening sheets were refused by the safety system and refunded (L13, L14), so no video was submitted. Net spend is still 8.75 credits, and 65.50 of the approval remains. The director then made a sheet in Gemini; with its unrequested props row painted out it opened the clip 2 draft, which Kling rendered and then refused (finding 31). That was refunded too (L16, L17). The next route is the director's choice.
- **Pilot question:** can Kling 4.5, given a reference sheet, keep both Pokémon on model through the timed shots and show the recharge clearly?
- **Stop condition:** if either draft is refused by moderation, or loses a Pokémon's identity, stop and report. No disguised names and no re-tries without approval.
- **Draft-pass quote (L2, approved as L4), 74.25 credits:**
  - five look designs at 1.75 credits each: four characters (Ash, Lance, Charizard, Dragonite) and one place (the ranch);
  - two opening sheets at 1.75 each;
  - two drafts of 31 s at 480p, at 1 credit a second.
- **Spent so far:** 8.75 credits net on two design batches; the refused sheets were refunded. **Remaining:** 65.50 credits, which is exactly two opening sheets (3.50) and two drafts (62.00).
- **Later, separately quoted: 155 credits** to finalise both drafts at 1080p (2 × 31 s at 2.5 credits a second).
