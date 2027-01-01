# Density and flow review: r2 design v2

- **Reviewer:** Critic agent, in a separate session. I wrote none of the plan, the flow record or the flow report.
- **Date:** 2027-01-01, on `main` at `6d64758`. Planned timing only. Q1–Q5 are the brief's questions.

**Read:** every input the brief names, plus [Workflow-Findings](../../../Workflow-Findings.md) 41–46 and the v1 clip prompts. **Ran:** `flow.py` on both records, and read-only scripts in `%TEMP%` that compare plan and record and rerun `flow.measure()` on edited copies. No other repo file changed, and no paid service was called.

**Assumptions:** boards and prompts follow the plan's "What happens" text, and clips stay 37.5 s (README decision 22).

## Verdict: REWORK

The plan passes every house limit on an honest record, but it still trades strike for strike with a near-constant 0.29–0.50 s reset and gives its turning points 0.17–0.63 s to read, so it would likely fail the director's "your turn, my turn" verdict and his "easy to follow" standard for v1; both fixes fit inside the current limits.

What it gets right: v1's dead time is gone, and both fighters act in every exchange.

## Headline numbers

[Flow-Report.md](Flow-Report.md) and my rerun agree on every figure (seconds to 0.01 s, 24 fps).

| Measure | v1 | v2 |
|---|---|---|
| No action for over 1 s, whole film | 89.38 | 24.38 |
| Undeclared dead time in the fight | 67.88 (52.8%) | 0.00 |
| Declared pauses | 0.00 | 12.79 (9.2%) |
| Opening; aftermath | 9.00; 12.50 | 3.75; 7.83 |
| Longest stretch with no action | 10.46 | 3.79 (R3) |
| Gaps of 8 s or more between attack starts* | 10, 107.42 | 1, 9.17 |
| Attacks (per second) | 22 (0.171) | 125 (0.903) |
| Exchanges where both act; both attack | 10; 3 of 19 | 32; 32 of 32 |
| Handovers | 2 | 0 |
| Charizard's longest wait | 37.75 | 4.29 |
| Longest action | 7.96 | 3.50 |
| Flow check | fails 10 limits | passes |

*Frame 0 to 3,600, opening and aftermath included. The report doesn't say so, and rounds these to 107.4 and 9.2.

## Blocking

**B1. The turning points get no time to read (Q4, Q5).** Timings confirmed; legibility likely at risk. In time order:
- **Slam on the torn turf (X5.9), the earliest:** it ends at 30.33 s, 0.21 s before X6.1's stamp. v1 shots 10–11 gave it 8.0 s.
- **X13:** the freeze ending, hesitation, slam, fall and raised tail share 5.00 s. v1 gave them 13.5 s.
- **Hesitated grab (X13.3):** 0.63 s from the reach (68.04 s) to the Body Press (68.67 s). v1 shot 21 gave it 4.0 s.
- **Bait (X21.3):** he breaks 1.17 s into the beam, against 1.29 s for X12.3's reaction, so timing no longer separates prediction from reaction. v1 shot 33 broke "before the beam leaves".
- **Freezes before the Dragon Tails:** 0.17 s (X21) and 0.29 s (X28) from the beam's end, against 1.50 s and 1.42 s in v1.

These must also stay legible: the fire failing (X1), both tail catches (X4, X11), the trench cut (X12), the stare (R1), the tail kept dry (R2), the hurt shoulder (R4) and the held beam (X28.1).

*Fix:* hold each point for up to 1.0 s, which the check doesn't count as quiet, and start X21.3 before the beam fires. Fund this by trimming X2b, X9b, X13b and X17b (12.38 s, 17 attacks), the new exchanges that change least, if the director agrees. *Next test:* rerun `flow.py`, then an independent reviewer and an unbriefed viewer (Workflow-Findings 41) watch the timed animatic once, muted, and name these points unprompted.

**B2. Strike-for-strike turn-taking remains (Q2).** Pattern confirmed; likely felt.
- Inside the 34 written exchanges, 81 of 91 strike-to-strike changes (89%) switch fighter. Nobody strings three strikes together.
- Of all 98 replies, 81 wait for the previous strike to end, 51 with no gap (X2.3, X2.5 and X2.7 start at frames 282, 311 and 328). Only 17 cut in.
- 27 of the 31 gaps between exchanges are 7–12 frames (0.29–0.50 s), and the median exchange lasts 3.21 s.
- From X17 to X28, the fighter who opens each exchange alternates 12 times in 13, and X23–X24 trade clean hits one for one.

The limits can't see this: with a defender acting in every exchange, the one-sided and handover counts are zero by construction.

*Fix:* in four to six exchanges, starting with X22–X27, let one fighter press three or four strikes that the other only defends. End each string with a counter that starts mid-strike, and vary the resets. *Next test:* report these three measures beside `flow.py`, then the same animatic watch.

## Advisory

**A1. Too much for a 37.5 s prompt (Q4). Likely.** By exchange start, the "What happens" text alone runs to 577, 491, 447 and 414 words per clip, for 37, 29, 30 and 29 attacks. v1's prompts used 425–459 words of shots for 4–6 attacks, leaving at most 526–529 words for shots under the 800-word cap (Workflow-Findings 42). No render has shown 3–6 strikes in 3–4 s. v1's clip joins fall inside X8.1–X8.2, X13b.7–X13b.8 and the first Dragon Tail (X21.5). Clips of about 19 s would need 147–308 words. *Next test:* compile one clip before any quote.

**A2. Encoding (Q3). Confirmed.** Flow.json matches the plan for all 246 actions (fighter, kind, wording and beat), with times within 0.02 s; the plan rounds to 0.05 s without saying so. No stare or freeze is counted, but:
- a roar, rise or landing sits inside X1.1, X6.3, X19.1, X1.7 and X16.1;
- five defences describe taking the hit (X11.8, X13.5, X17.8, X18.7, X24.6);
- eight of the 42 clean hits meet a block (X3.10, X5.9, X6.3, X14.5, X19.1, X24.7, X25.4, X26.4).

Removing all 99 defences changes only the longest gap (0.50 to 0.63 s). Attacks alone, with no pursuits or defences, leave 9.58 s (6.9%) of dead time, over the 5% limit. The opening passes by 0.25 s only because X1.1 starts with "the challenge roar", and R3 by 0.21 s because X19.1 starts with "surges up". *Next test:* at boards, time the first frames of the fire and the charge, and check that every pursuit closes in.

**A3. Fairness of the flow report (Q3).** The dead-time conclusion is robust; the turn-taking rows aren't. Re-encoding v1 the way v2 is encoded (braces in v1.7 and v1.18, v1.18 and v1.19 to the ends of shots 22 and 25, seven v2-style actions in shots 13, 15, 20, 25, 33, 38 and 42) still leaves 55.50 s of dead time (43.2%) and 8 failed limits, so README decision 25's figures stand. But its exchanges become 3 one-sided and 7 contested of 16, passing both limits; shot 20's "turns to face him" (v2's X13.2) alone moves one-sided from 9 to 8. Like for like, quiet time inside the fight is 67.88 s against 12.79 s. The report doesn't reconcile Workflow-Findings 45's nine gaps and 64.2 s wait with its ten and 37.75 s. *Next test:* add a like-for-like row and a sensitivity line.

**A4. Story (Q5). Confirmed.** Charizard wins (X28.4), nobody speaks, and Lance is absent: "Lance's Dragonite" in Flow.json is a check label, allowed by README decision 16. The plan has one Flamethrower, three Hyper Beams (X12.2, X21.2, X28.1) and two Dragon Tails (X21.5, X28.4). One point changes: Dragonite's arm now pins him (X26.1), not v1's trench walls (shot 40), and he kicks free before the held beam. One risk: Charizard's five plain tail swings (X13b.3, X16.2, X23b.1, X23b.4, X24.5) could render as extra Dragon Tails. *Next test:* the director confirms the pin, and boards draw the swings without the Dragon Tail glow.

**A5. Sameness (Q1). Likely.** Repetition replaces stillness as the risk. The plan has 26 Slashes, 17 Wing Attacks and 15 Dragonite tail strikes, and 35 of 41 guards use an arm. In X16–X18 (84.75–97.67 s) Charizard lands nothing against six clean hits, as intended, but X17b adds nothing. Dragonite only takes the fire in X1.1 (3.75–6.46 s), by design. *Next test:* at the animatic, note any exchange that can't be told from its neighbours.

## Handoff

- **Task:** retime v2 for B1 and B2; correct A2 and A3.
- **Inputs:** this review, Beat-Plan.md, Flow.json, Flow-Report.md.
- **Preserve:** the limits, the story and the approved images (X4, X11, X23b).
- **Deliverable:** a revised plan and record that pass `flow.py`, re-reviewed independently.
