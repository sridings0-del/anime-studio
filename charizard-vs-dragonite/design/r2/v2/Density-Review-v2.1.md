# Density and flow re-review: r2 design v2.1

- **Reviewer:** Critic agent, in a separate session. I wrote none of the plan, records or report, only the v2 review ([Density-Review.md](Density-Review.md)).
- **Date:** 2027-01-01, on `main` at `fc4a0f4`. HEAD is now `054cabf`, a Funeral School commit that changes no input. Planned timing only.

**Read:** every input the brief names, the v2 plan at `6d64758` and `studio/flow.py`. **Ran:** `flow.py` on all three records, and read-only scripts in `%TEMP%\cvd-density-rereview` that compare plan with record, rerun `flow.measure()` on edited copies and split turn-taking by clip. Nothing else changed, and no paid service was called.

**Assumptions:** boards and prompts follow the "What happens" text; clips stay 37.5 s (README decision 22); viewers judge rhythm locally, so I read turn-taking per clip.

## Verdict: REWORK

B1 is fixed and decision 26 fits every house limit, but the turn-taking fix landed mostly in clip 4 while clip 1 keeps v2's strike-for-strike rhythm, so the first half would likely still read as "your turn, my turn"; the fix is small.

Only B2 blocks, in clips 1–2. What it gets right: no undeclared dead time, a hold on every turning point, five real pressure strings and a toll that builds.

## Headline numbers (Q3)

My rerun matches [Flow-Report.md](Flow-Report.md) on every figure in all four columns (seconds to 0.01 s); Flow-v2.json matches the record approved at `6d64758`, and v2.1 passes `flow.py`.

| v2.1 measure | Flow-Report.md | Rerun |
|---|---|---|
| No action for over 1 s | 24.00 | 24.00 |
| Undeclared dead time; longest gap | 0.00; 0.88 | same |
| Attacks (per second) | 127 (0.917) | same |
| Exchanges; contested | 25; 23 | same |
| Switch share; cut-ins | 74% of 102; 20 of 90 | same |
| Longest string; resets | 4; 0.29–0.88 | same |
| Attacks only: dead time; gap | 11.96 (8.6%); 1.33 | same |

By clip, from my scripts. A *waiting run* is alternating strikes, each starting after the strike it answers ends; pauses break it.

| Clip | Switch share, v2 → v2.1 | Cut-ins | Strings of 3+ | Longest waiting run |
|---|---|---|---|---|
| 1 (0–37.5 s) | 85% → 83% | 4/27 → 4/27 | 0 → 1 | 11 → 11 |
| 2 (37.5–75 s) | 86% → 77% | 4/22 → 4/21 | 0 → 0 | 6 → 5 |
| 3 (75–112.5 s) | 90% → 78% | 3/23 → 5/23 | 0 → 2 | 7 → 7 |
| 4 (112.5–150 s) | 87% → 56% | 6/24 → 7/16 | 0 → 3 | 5 → 3 |

## Earlier findings (Q1, Q4)

**B1, turning points: resolved in the plan; legibility untested.** The slam holds 0.88 s (29.46–30.33 s; was 0.21), the reach runs 1.08 s to the slam (X13.3–X13.4; was 0.63) and the tail stays up 0.79 s after X13.8. The bait break starts 0.50 s into the beam (X21.3), against 1.29 s for X12.3's reaction. Each Dragon Tail follows its beam by 1.29 s (X21.5, X28.4; was 0.17 and 0.29). v1 gave these points 1.4–13.5 s. *Next test:* the muted animatic with an unbriefed viewer (Workflow-Findings 41).

**B2, strike for strike: partly resolved; still blocking in clips 1–2.** Confirmed: five strings of three (X3, X16, X23, X24, X26), each ended by a reply that cuts in 7–8 frames before the last strike ends (X3.7, X16.8, X23.6, X24.7, X26.7). But the gain sits in clip 4. In clip 1 the 11-strike waiting run X1.5–X2b.8 (8.75–17.46 s) is unchanged from v2, and X2 trades four misses one for one. Clip 2 has no string of three.

So 74% isn't enough: it averages 83% in clip 1 with 56% in clip 4. What is enough is unclear without timed reference fights or a director's limit. I propose two or more strings of three ending in a mid-strike cut-in in every clip, and no waiting run over six strikes, which should put each clip near 70% or below. Clip 3's longest run (X14.1–X16.2) is one over.

*Fix:* X3's pattern in X2 or X2b and in two of X9b, X10, X10b and X13b, plus one cut-in in X14–X15. *Next test:* rerun the per-clip split, then ask the animatic viewer where the fighters seemed to take turns. My v2 fix put X22–X27 first, so the shortfall is partly mine.

**A1, prompt length: open, worse.** "What happens" runs to 645, 529, 492 and 479 words by clip (v2: 577, 491, 447, 414), plus 107 toll words; shots have at most 526–529 (Workflow-Findings 42). Clip joins fall inside X8.1–X8.2, X13b.5 and X21.4, the freeze before the first Dragon Tail. *Next test:* compile one clip before any quote.

**A2, encoding: resolved.** All 249 actions match plan and record (fighter, kind, wording, beat; times within the stated 0.05 s rounding). No roar, rise or landing sits inside an action, and all five clean hits that meet a guard say it failed.

**A3, flow report: resolved.** The like-for-like column reproduces my re-encoding, and the Workflow-Findings 45 reconciliation is accurate.

**A4, story: resolved, one gap.** The trench walls pin him again (X25.3–X26). Charizard wins (X28.4), nobody speaks, and Lance appears only as the record's label (decision 16). The plan keeps one Flamethrower (X1.1), three Hyper Beams (X12.2, X21.2, X28.1) and two Dragon Tails (X21.5, X28.4), and decisions 21, 22 and 26 hold. No new research conflict: decision 26 covers the 38 defences, and the fire walk and close-ins come from the approved v2. Gap: "no glow" is only in the answers (Beat-Plan line 11), not in the tail swings (X13b.3, X16.8, X23b.1, X23b.4, X24.7).

**A5, sameness: open.** Five of the nine absorbs answer with a Body Press or headbutt (X5.9, X16.9, X17.6, X23.6, X25.3).

## New findings (Q2, Q3), all advisory

**N1. Decision 26 is applied, with gaps. Confirmed.** Dragonite evades 35 times and guards 3 (v1's images X5.3, X8.6, X22.4), against 17 and 23 in v2. The 9 marked absorbs match the toll numbers and the record, each is a choice, and the toll builds from "barely marked" (X1) to "the right arm is spent" (X25). But:
- Beyond the toll column the cost shows only as slower evades (X17b.6, X23.4; "too slow" in X23b.6, X24.8, X26.8) and R3's heaving chest. No soot, scorch, stagger or gasp reaches "What happens" or the record, so prompts would likely drop them.
- Line 5 says every absorbed blow "lands in full", but X5.8 grazes. Toll 6 has the flank scorched by a Wing Attack (X17.5), which carries no fire. X1's marker sits on X1.3, after the fire ends; the absorb is X1.2.
- X3.9 ("it doesn't budge", then the grab X3.10) reads as an unmarked absorb.
- Counters X4.2, X5.9, X11.7 and X17.6 start 0–2 frames before the blow ends (hit, then strike); only X16.9, X19.2, X23.6 and X25.3 overlap it, by 5–10 frames.

*Next test:* write each toll sign into the next action, settle X3.9, and start each absorbing counter at the blow's contact frame on the boards.

**N2. The toll now decides the ending. Director to confirm.** Line 5 and X28 say the second Dragon Tail ends it "because Dragonite has nothing left to absorb it with". v1 ended on the freeze (B20), and decisions 21 and 26 don't say this. The win and the held-beam route (X28.1) survive, so it is likely within intent, but a frozen Dragonite couldn't absorb anyway.

**N3. More of the flow rests on small defences. Confirmed.** With attacks only, dead time rises from 6.9% to 8.6%, and at least 24 of Dragonite's 35 evades are in place ("sways back", X2.6). *Next test:* boards show each evade's displacement; `motion.py` on the first draft.

**N4. A fuller opening. Likely.** The roar moved into the same 3.75 s (line 21), so content v1 gave 7.0 s (shots 1–3) sits 0.25 s under the limit. *Next test:* time the first fire frame on the boards.

**N5. Early crowding. Unclear.** Resets of 0.08–0.21 s merge X8–X10 into one 14.58 s exchange of 31 actions, carrying the tail-flame setup (X10.2). *Next test:* the animatic viewer names it.

## Handoff

- **Task:** fix B2 (clips 1–2, and clip 3's run) and N1's text; the director rules on N2.
- **Inputs:** this review, Beat-Plan.md, Flow.json, my `%TEMP%` scripts.
- **Assumptions:** limits unchanged; nothing rendered.
- **Preserve:** B1's holds, the absorbs and toll, X16–X28 and the approved images (X4, X11, X23b).
- **Deliverable:** a plan and record that pass `flow.py` and the per-clip test, re-reviewed independently.
