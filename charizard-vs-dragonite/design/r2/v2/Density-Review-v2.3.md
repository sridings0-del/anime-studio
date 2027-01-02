# Density and flow re-review: r2 design v2.3

- **Reviewer:** Critic agent, in a separate session. I wrote none of the plan, records or report, only the earlier reviews ([Density-Review.md](Density-Review.md), [Density-Review-v2.1.md](Density-Review-v2.1.md)).
- **Date:** 2027-01-02, on `main` at `cf2f406`. HEAD is now `67f2692`, two Funeral School commits that change no input. Planned timing; seconds to 0.01 s.

**Read:** every input the brief names, and the Kling test prompt behind README decision 18. **Ran:** `flow.py` on all five records, and read-only scripts in `%TEMP%\cvd-density-v23` that match plan to record, recount each clip without `flow.py` and remeasure edited copies in memory. I changed no other file and called no paid service.

**Assumptions:** boards and prompts follow the "What happens" text, and clips stay 37.5 s. v2.2 was never reviewed, so I read its changes from v2.1.

## Verdict: PASS

Every clip meets the per-clip house rule by my own count, the toll is in the actions, nothing inside the fight is dead, and Dragonite keeps a route to win into X28, so the rest is advisory, though the 4 s action limit passes only because the beam struggle is recorded in phases (N6).

What it gets right: the B2 fix reached clips 1–3, and the ending leaves X1–X26 exactly as in v2.2.

## Headline numbers

My reruns match [Flow-Report.md](Flow-Report.md) on every figure in every column. The archived records match their commits, and the plan's count table matches the record. The last column records each X28 move as one action (N6).

| v2.3 | Flow-Report.md | Rerun | X28 as two actions |
|---|---|---|---|
| No action for over 1 s; undeclared dead time | 25.04; 0.00 | same | same |
| Declared pauses; opening; aftermath | 16.04 in 5; 3.75; 5.25 | same | same |
| Attacks (per second) | 136 (0.965) | same | 130 (0.922) |
| Gaps of 8 s or more between attack starts | 1, 8.00 | same (59.46–67.46) | 2, 18.83 (adds 139.17–150.00) |
| Longest action | 3.50 | same | 5.58: fails the 4.0 s limit |
| Switch share; cut-ins | 68% of 107; 32 of 88 | same | 68% of 101; 29 of 84 |
| By clip: strings ending in a cut-in; longest waiting run | 2, 2, 3, 3; 5, 5, 5, 4 | same | same |
| Attacks only: dead time; longest gap | 10.58 (7.5%); 1.33 | same | not rerun |

## Earlier findings

**B2, turn-taking: resolved. Confirmed.** Ten strings of three or four strikes end in the other fighter's cut-in, 4–10 frames before the last strike ends:
- clip 1: X2 and X3;
- clip 2: X9b and X10b;
- clip 3: X16, X16–X17 and X18;
- clip 4: X22–X23, X24 and X25–X26.

X2's string and X2b.8 break clip 1's run of eleven, and X15.5's cut-in breaks clip 3's run of seven. Two local stretches still trade (N8).

**N1, the toll: resolved.** Every sign is in an action: soot (X1.3), scuff (X4.4), claw mark (X5.9), slower turn (X11.7), scorch and breathing (X16.9, X17.1), heavier step (X17b.2), stagger (X19.4), gasp (X23.8) and useless arm (X26.1). X5.8 now lands, toll 6 is a bruise, and X3 ends on the kick. All nine absorbing counters start 5–10 frames before the blow ends (four were 0–2). Only R5's "right arm hanging" is still in the toll column alone.

**B1, turning points: resolved, unchanged:** 0.88 s on the slam, 1.08 s from reach to slam, the bait break 0.50 s into the beam and the Dragon Tail 1.29 s after it.

**N5, crowding: resolved.** Resets of 0.33, 0.29 and 0.50 s before X9, X9b and X10 split X8–X10 into four exchanges.

**N2** is closed by decision 27. **A4:** every plain tail swing now says "no glow". **A2**, encoding, is resolved up to X27 (X28 is N6), and **A3** holds apart from N10.

**A5, sameness: partly resolved.** The absorbs now answer with six different moves, but Slash (25) and Wing Attack (19) are still 44 of Charizard's 64 strikes.

**A1, prompt length: open, worse.** "What happens" runs to 666, 579, 538 and 608 words by clip (v2.1: 645, 529, 492, 479), each over the 526–529 words left for shots (Workflow-Findings 42). The joins fall inside X8.5, X13b.5 and X21.4, the last 0.25 s before the first Dragon Tail. *Next test:* compile clip 1 before any quote.

**N3, N4: open.** 25 of Dragonite's 36 evades are in place, and four opening images share 3.75 s.

## New findings

None blocks. Advisory, most important first.

**N6. The beam struggle is recorded in phases. Likely within the rules' intent, not their letter.** Each move is four actions: Fire Blast X28.2, X28.4, X28.5 and X28.7; Hyper Beam X28.1, X28.3, X28.6 and X28.8. The charge-ups inside the attacks (as in X12.2) and the clash labels are fine. But the [Combat Design Review](../../../../studio/Combat-Design-Review.md) counts each strike once, and [Fight-Flow.md](../../../../studio/Fight-Flow.md) runs an action from wind-up to follow-through. Recorded once, the Fire Blast lasts 5.58 s (139.17–144.75 s); as an attack plus one clash, the clash lasts 4.29 s. Both fail the 4.0 s limit; nothing else does. I accept the phases: each names a change in who is winning, and the limit exists to stop one long action covering a gap. *Fix:* count X28 as two attempts in the plan and the combat review (130, 0.922 a second), and have the rule owner write down how to record a sustained struggle. *Next test:* the boards and the clip 4 draft's observed record show the balance change at 140.46, 141.83 and 143.04 s, as the ban on a frozen lock requires ([fight-production/AGENTS.md](../../../../fight-production/AGENTS.md)). If they don't, record one action per fighter, and the check fails.

**N7. The ending is tight. Likely legible in outline.** X28's 5.79 s is 1.50 s of charging and 4.29 s of struggle. X28.2 ("cut to him") starts 0.21 s after X28.1, so Dragonite's charge likely gets 5 frames before the cut. The first phase fits stalemate, slide and dig-in into 1.38 s, and the "slow" push gets 1.71 s. The 5.25 s aftermath likely holds the fall and the roar at about 2.5 s each; v1 gave the fall 3.0 s (shot 44). Decision 21 holds: the collision point slides towards Charizard (X28.3), and the beam can still win until it flickers (X28.6, 141.83–143.04 s). *Fix:* start X28.2 at about 139.67 s, giving each charge 0.71–0.79 s with no measure changed, and if needed take stalemate time from R5 (2.21 s). *Next test:* the unbriefed animatic viewer (Workflow-Findings 41) describes the back-and-forth unprompted.

**N8. Two six-strike waiting runs cross clip joins. Confirmed; at the limit.** They are X7.3–X9.1 (33.17–39.96 s) and X13.8–X13b.7 (70.83–76.33 s), which the per-clip count splits into 4 and 2, and 5 and 1. X6.1–X9.1 (28.54–39.96 s) is the most turn-based stretch left: 11 strikes, no cut-in, broken only by X7.1–X7.3. In X27, X27.4 and X27.6 each start on the frame the previous strike ends. *Fix:* let X8.7, X13b.5 and X27.4 cut in. Starting X8.7 4 frames early breaks the first run, and every clip still passes. *Next test:* the animatic viewer says where the fighters seemed to take turns.

**N9. What decision 27 drops, by the director's choice:** the research payoff's last Dragon Tail and "End on mutual respect" (study.json `direction`), A-restraint's lowered flame, B-restraint's acceptance, and the lab flight that showed "Both can still fly". Charizard now wins at range, against A-movement, which the plan explains by the toll. v2.2's new Dragonite strings (X9b, X18) follow v2's approved close-range pattern. Charizard wins, nobody speaks, Lance is only the record's label (decision 16), and decisions 21, 22 (as amended) and 26 hold.

**Fire Blast or Flamethrower (the director's decision).** The record is identical either way. Flamethrower is a stream, so the collision point slides naturally; it reuses the approved test fire (decision 18), and repeating X1's move leaves the toll as the only reason it wins. Fire Blast reads as well only if drawn as a sustained stream, and viewers may credit the stronger move. Flamethrower needs the "Strongest alternatives" line and the move counts edited.

**N10. Report text.** Flow-Report.md still calls the per-clip test "not a house limit".

## Handoff

- **Task:** the author answers N6–N8 and N10, keeping X1–X26, the holds, the toll and the approved images; the director chooses the move; the rule owner settles N6.
- **Inputs:** this review, Beat-Plan.md, Flow.json and my scripts in `%TEMP%\cvd-density-v23`.
- **Assumptions:** the limits are unchanged, and nothing has been rendered.
- **Deliverable:** `action_density` PASS in the Combat Design Review, citing this file and N6's counts, then the animatic tests before any quote.
