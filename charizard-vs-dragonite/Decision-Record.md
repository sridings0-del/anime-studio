# Pre-production decision record: review 1

**Project / unit / revision:** `charizard-vs-dragonite` / `battle` / r1 · **Source step:** combat-design-review · **Next step:** pilot (the first paid draft pass)
**Date / reviewer:** 2026-12-29 / Kiro (preparing agent and reviewer in one pass; no independent reviewer)
**Recommendation: READY TO QUOTE.** The draft pass, with the quote below.
**First issue:** found and fixed at boards v1. A Hyper Beam fired east would have flown at Lance, who stands east. Boards v2 fire north. Nothing else failed in review.
**Credit status:** no authority implied. The quote and the director's approval are separate entries in the [ledger](Ledger.csv).

## 1. Brief and evidence

- **Input:** the director's brief and the four decisions of 2026-12-29 in the [README](README.md).
- **Research:** [research pack r1](research/pack/05-Board-Brief.md), built and checked by `canon.py` under the director's evidence waiver. 28 entries rest on the waiver.
- **Combat Design Review:** [beat plan v1](design/Beat-Plan.md). All six findings PASS. `combat.py --verify` passes on [Storyboard-Input.json](research/pack/Storyboard-Input.json).
- **Content check:** baseline only. This PC holds no other indexed projects, so comparison coverage is unknown.
- **Format:** YouTube 16:9, 24 fps, 60.0 s (1,440 frames). Drafts at 480p, final at 1080p.
- **Rights:** fan work, unpublished. Generated images and video stay out of the public repo (see [.gitignore](.gitignore)).
- **Story:**
  - Before: Lance is the only Masters Eight member Ash has never battled.
  - Prediction: Ash waits for the Hyper Beam recharge.
  - Contradiction: Lance knows it and holds the beam back.
  - New belief: Charizard has to offer a target the beam can't resist.
  - Last image: a handshake, and a flame fired at the sky.
- **Main uncertainty:** what the video model will do. Can it keep both Pokémon on model, run 7–8 timed shots in a 31 s clip and show the recharge freeze clearly? And will the service accept these characters at all?

| Scene and length | Goal and obstacle | Decision and price | What changes | Viewer sees / doesn't yet know | Exit into next scene |
|---|---|---|---|---|---|
| Clip 1, 0–30 s | Charizard wants to prove his training; Dragonite takes fire unhurt | Close in, and pay with Body Press | Charizard learns close range costs him | Lance holds the beam back / why | Charizard circling high |
| Clip 2, 30–60 s | Make Lance fire; Lance herds Charizard into the trench | The bait dive; a beam grazes him | Two recharges, two Dragon Tails | Who wins, until shot 14 | Handshake, flame at the sky |

## Combat Design Review

Version beat-plan-v1 · input r1 · research PASS · release `combat-pass-d2ffd933…` · reviewer Kiro · comparison BW116 (summaries only).

| Criterion | Planned evidence / beat | Actual shot, frame or gap | Decision | Smallest repair and retest |
|---|---|---|---|---|
| Action density | 0–60 s window, first threat at 5.0 s, 11 attacks, 6 strikes, 5 hits, 1 guarded, 11 specials | Boards v2: 11 attacks, first at 6.0 s (shot 3), 1 s of board drift | PASS | Recount on the drafts |
| Signature techniques | Dragon Tail in a forced recharge; Hyper Beam held back | Shots 9–10 and 13–14 | PASS | Check that the glow and the recharge freeze read with sound off |
| Combat intelligence | The bait (A-bait), the herding (B-herd) | [Adaptation.json](design/Adaptation.json) checks clean: 15 decisions, 1 trap | PASS | Lance's smile (shot 8) and the trench (shot 11) must be visible on screen |
| Power escalation | Fire, then close range, then the bait, then a close-range held beam | Shots 3 → 6 → 9 → 13 | PASS | Each step is caused by the last failure |
| Environmental consequences | Torn turf; the trench made in shot 9 is reused in shots 11–13 | [VFX-Cues.csv](design/VFX-Cues.csv) checks clean: 14 cues | PASS | The trench stays in the same place in every later shot |
| Character potential | Seismic Toss and Ice moves omitted; Dynamax excluded | Not used in any board | PASS | The drafts show no excluded or unresolved moves |

## Character continuity

| Board / frame | Actor's reason and ability IDs | Required setup and cost | Responder's knowledge and earliest cue | Evidence, verdict and repair |
|---|---|---|---|---|
| Shot 3 / 170–230 | Lance shows off Dragonite's strength (B-temperament) | Charizard gets the first hit | Lance sees the chest swell (C0) | PASS |
| Shot 9 / 720–815 | Ash's bait (A-knowledge, B1) | A straight dive risks a direct hit | Lance sees the dive (C6) | PASS: the beam fires north, away from people |
| Shot 14 / 1272–1343 | Finishing strike in the recharge (A4) | Charizard's last strength | Dragonite can't move (C12) | PASS |

The exit holds: both Pokémon can still fly, Ash still leaves for Vermilion City that day, and no title changes hands.

## 2. Physical plan

- **Map:** [location plan v2](design/boards/location-plan-v2.png). North arrow, rough 10 m scale, two landmarks (the lab and windmill to the west, the pond to the south), the empty far field to the north, the beam lane pointing north only, and two camera positions.
- **Scale:** Charizard is 1.7 m and Dragonite 2.2 m (official Pokédex, S14 and S15), so Charizard is a head shorter in every two-shot.
- **State that persists:** the torn turf after shot 6; the trench from shot 9 onwards; Dragonite's stiff right arm after shot 10; Charizard's low tail flame from shot 12.

## 3. Boards and technical preparation

- [Shot list v2](design/Shot-List.md), with 15 shot IDs and local frame ranges.
- 18 rough panels drawn locally by [draw_boards.py](design/boards/draw_boards.py), with no generation.
- [Animatic v2](design/boards/v2/animatic-v2.mp4): 1,440 frames, silent.
- Two clips of 31 s each, joining at a completed exchange (shot 8 → shot 9). Clip 2 opens independently, on the circling Charizard.

## 4. Review in order

| Test | Predicted | Actual and evidence | Result | Fix, owner, retest |
|---|---|---|---|---|
| Story windows, legal skills, knowledge and exit | All inside the research pack | Boards v2 against the pack | Pass | — |
| Cause, choice, cost and payoff | Every beat changes position, health or knowledge | Adaptation record | Pass | — |
| Body mechanics and power rules | The recharge freeze follows every beam | Shots 9b, 13b | Pass | Check on the drafts |
| Cut, contact, silhouette and direction | The trainers' axis holds; the reverses are motivated | v1 failed (beam towards Lance), v2 passes | Pass | Check on the drafts |
| Identity, inherited states, joins | Join 8 → 9 is independent | Planned only | Unknown | Check on the drafts |
| Light, effects, crop, small screen | "No flash frames" written into every cue | Planned only | Unknown | Delivery check on the drafts |
| Unbriefed 1× read | The bait and the two recharges read without labels | The director watched animatic v2 cold on 2026-12-29: "looks good in concept" | Pass (concept) | Repeat on the drafts |
| Render feasibility, rights, inputs | The service may refuse protected characters | Untested | Unknown | The draft pass answers it |

**Not done:** a moving layout of the bait exchange, and boards of the strongest rejected alternative (Lance firing early). Both are recorded as gaps.

## 5. Next action

- **Pilot question:** can Kling 4.5, given a reference sheet, keep both Pokémon on model through the timed shots and show the recharge clearly?
- **Stop condition:** if either draft is refused by moderation, or loses a Pokémon's identity, stop and report. No disguised names and no re-tries without approval.
- **Draft-pass quote, 74.25 credits:**
  - five look designs at 1.75 credits each: four characters (Ash, Lance, Charizard, Dragonite) and one place (the ranch);
  - two opening sheets at 1.75 each;
  - two drafts of 31 s at 480p, at 1 credit a second.
- **Later, separately quoted: 155 credits** to finalise both drafts at 1080p (2 × 31 s at 2.5 credits a second).
