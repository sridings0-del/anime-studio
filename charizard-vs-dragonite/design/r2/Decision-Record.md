# Pre-production decision record: r2

**Project / unit / revision:** `charizard-vs-dragonite` / `battle` / r2 · **Source step:** boards (`r2-boards-v1`, planned) · **Next step:** pilot, the four 480p drafts
**Date / reviewer:** 2026-12-31 / Kiro (preparing agent and reviewer in one pass; no independent reviewer). The director approved the beat plan and watched the animatic.
**Recommendation: READY TO QUOTE.** The story, movement, cut and continuity tests have planned evidence, and every automated check passes. What's left is specific to generation: whether Kling keeps both characters on model, the shot order and the damage states through four clips of 39 s.
**First issue:** none found in the plan. The highest risks are generation ones: the hard cut away from the reference sheet, the stream landing (clip 2, shots 11–12) and the trench pin (clip 4, shots 4–7).
**Credit status:** no authority implied. The quote is ledger L25 (156 credits). It needs the director's approval as its own entry before anything is submitted.

## 1. Brief and evidence

| Clip and length | Goal and obstacle | Decision and price | What changes | Viewer sees / doesn't yet know | Exit into the next clip |
|---|---|---|---|---|---|
| C1, 0.0–37.5 s | Charizard wants to prove he's the stronger. Dragonite takes his fire. | He closes in, and Body Press slams him down | Fire is ruled out, and the turf is torn | Dragonite can take a hit. Nobody knows its weakness yet | Both climbing east over the stream |
| C2, 37.5–75.0 s | The air fight. Passes don't land | Dragonite fires at a straight line, misses and freezes | Charizard sees the freeze, and the trench appears | The recharge rule. Dragonite saw him stare | Charizard soaked in the stream, Dragonite above |
| C3, 75.0–112.5 s | Worn down, flame small | He gets up and baits the beam | The first Dragon Tail lands | Charizard can use the freeze | Dragonite up, holding its right arm |
| C4, 112.5–150.0 s | Dragonite's last push | The pin and a point-blank beam: its route to win | He escapes, and the second Dragon Tail ends it | Who is the stronger | Dragonite flies off towards the lab and Charizard roars fire skywards |

Sources: the [beat plan](Beat-Plan.md), the [shot list](Shot-List.md) and the [r2 research pack](../../research/r2/pack/05-Board-Brief.md).

## Combat Design Review

Release `combat-pass-399b4269…` ([review](../../research/r2/pack/Combat-Review.json), [storyboard input](../../research/r2/pack/Storyboard-Input.json)). All six criteria pass on proposed evidence. The boards keep the plan's 20 attacks, and the first committed threat moves from 9.0 s to about 10.0 s (shot 5). At the drafts, recount on the same 0–150 s window.

## Character continuity

- **Knowledge:** Charizard learns the recharge in shots 18–19, at the same moment as the viewer (A-knowledge). Dragonite holds the beam from shot 21 because it saw him stare (adaptation decision B-withhold).
- **Abilities:** Charizard uses Flamethrower, Wing Attack, Slash and Dragon Tail, and Dragonite uses Hyper Beam, Body Press and Twister. No unresolved or excluded move appears.
- **Exit:** both can still fly, and no title or Pokémon changes hands. Lance is never shown or referred to (README decision 22).

## 2. Physical plan

The checked records replay against the released board:
- [Adaptation.json](Adaptation.json): 22 decisions and 1 bait.
- [Psychology.json](Psychology.json): 8 turns, with 6 read by the rival.
- [Condition.json](Condition.json): 48 events. Each decision has its act, and each injury has its clue.
- [Movement-Beats.json](Movement-Beats.json): 10 beats replay against the movement cards. 12 decisions use non-move actions (climb, dive, grab, evade, launch, hold, wait, charge, yield), which the movement checker can't score (Workflow-Findings 28).
- **Not used:** the contact replay and the evasion measurement are optional. No grip lasts through a cut, and the dodges are airborne with no world positions, so the [fight cards](Fight-Cards.md) cover both.

## 3. Boards, layout and effects

- **Boards:** [46 rough shots](boards/draw_boards.py) over 3,600 frames, with a labelled animatic and an unlabelled one.
- **Location:** plan v3, locked by the director on 2026-12-30, geography only.
- **Effects:** the [cue sheet](VFX-Cues.csv) has 26 cues in 22 events, checked against the 46 cuts. No beam points at the lab, the windmill, the barn or the footbridge.
- **Fire:** it stays as rendered in the test (README decision 18). It fails the house flash rule, so the delivery check will block any upload until that is fixed.

## 4. Review in order

| Test | Predicted | Actual evidence | Result | Next |
|---|---|---|---|---|
| Story windows, legal skills, knowledge and exit | No later or unresolved moves; knowledge gained on screen | Research pack r2 check; adaptation replay | Pass (planned) | Recheck on the drafts |
| Cause, choice, cost and payoff | Each turn traced to a clue | Combat review; acting record | Pass (planned) | Muted watch of the drafts |
| Body mechanics and power rules | Recharge freezes readable; damage cumulative | Condition replay; strike cards | Pass (planned) | Check each freeze holds long enough to read |
| Cut, contact, silhouette, screen direction | Axis kept; shot 16 the one reverse | Shot list; boards | Pass (planned) | Check both clip joins on the drafts |
| Identity, inherited states, joins | Torn turf, trench, soaked flame, hurt arm carried | Cue sheet; prompts name each state | Unknown until generated | Inspect every clip join |
| Light, effects, crop, small screen | Bright morning, readable fire and beams | Boards only | Unknown until generated | Flash and loudness checks on each draft |
| Unbriefed 1× read | — | Only the director has watched, knowing the plan, and he found it easy to follow | Unknown | An unbriefed viewer if one is available (Workflow-Findings 9 and 41) |
| Render feasibility, rights, inputs | Kling accepted the two Pokémon in the test | Test job `21163983`; sheet `a2655d5c` | Pass for the test | Stop at the first refusal |

## 5. Next action and handoff

- **Cheapest informative run:** clip 1 alone (39 credits) would test the four-clip route before committing to all four. The director has asked for the 2:30 film, so the quote covers all four clips at 480p, 156 credits (L25).
- **Stop condition:** if any clip is refused or loses a character's design, stop, record it and don't re-run the same ambiguity.
- **Prompts:** [clip 1](prompts/clip1-kling.txt), [clip 2](prompts/clip2-kling.txt), [clip 3](prompts/clip3-kling.txt) and [clip 4](prompts/clip4-kling.txt), compiled from [Episode.json](Episode.json). Each is 676–711 words, 4,032–4,209 characters, with SHOTS at 60.0–61.6% of the words.
