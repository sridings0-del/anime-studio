# Dead time: r2 v1 against the v2 to v2.3 exchange plans

Every column comes from `studio/flow.py` with the same counting rules ([Fight-Flow.md](../../../../studio/Fight-Flow.md)).
- **v1** is measured from the approved [v1 shot list](../Shot-List.md) into [Flow-v1-measured.json](Flow-v1-measured.json).
- **v1 like for like** encodes v1 the way v2 is encoded, as the [density review](Density-Review.md) did (A3): four actions run to the ends of their shots, and seven v2-style actions are added.
- **v2** is the plan the director approved ([Flow-v2.json](Flow-v2.json), commit `6d64758`).
- **v2.1** is the revision the [re-review](Density-Review-v2.1.md) read ([Flow-v2.1.json](Flow-v2.1.json), commit `fc4a0f4`).
- **v2.2** answered that re-review ([Flow-v2.2.json](Flow-v2.2.json), commit `1f3c5f8`).
- **v2.3** is the current [beat plan](Beat-Plan.md) in [Flow.json](Flow.json), with the director's new ending and the clip plan.

All are planned timings over the 150.0 s film at 24 fps, not measurements of a rendered picture. Seconds are rounded to 0.01 s.

| Measure | v1 | v1 like for like | v2 | v2.1 | v2.2 | v2.3 | House limit |
|---|---|---|---|---|---|---|---|
| Time with no action for over 1 s, whole film | **89.38 s** | **77.00 s** | **24.38 s** | **24.00 s** | **25.33 s** | **25.25 s** | — |
| …of which undeclared dead time inside the fight | 67.88 s (52.8%) | 55.50 s (43.2%) | 0.00 s (0.0%) | 0.00 s (0.0%) | 0.00 s (0.0%) | 0.00 s (0.0%) | ≤ 5% |
| …of which declared pauses | none | none | 12.79 s in 4 | 12.50 s in 4 | 13.83 s in 4 | 16.25 s in 5 | ≤ 15% |
| …of which opening and aftermath | 9.00 and 12.50 s | 9.00 and 12.50 s | 3.75 and 7.83 s | 3.75 and 7.75 s | 3.75 and 7.75 s | 3.75 and 5.25 s | ≤ 4 and ≤ 8 s |
| Longest undeclared gap inside the fight | 10.46 s | 10.46 s | 0.50 s | 0.88 s | 0.88 s | 0.88 s | ≤ 2 s |
| Longest declared pause | 0.00 s | 0.00 s | 3.79 s | 3.50 s | 3.71 s | 3.71 s | ≤ 4 s |
| Gaps of 8 s or more between attack starts, frames 0–3,600 | 10, 107.42 s | 10, 109.79 s | 1, 9.17 s | 1, 9.04 s | 2, 17.04 s | 1, 8.00 s | — |
| Attacks (attempts) | 22 (0.171 a second) | 23 (0.179 a second) | 125 (0.903 a second) | 127 (0.917 a second) | 130 (0.939 a second) | 136 (0.965 a second) | ≥ 0.4 a second |
| Exchanges where both fighters act; where both attack | 10; 3 of 19 | 13; 7 of 16 | 32; 32 of 32 | 25; 23 of 25 | 28; 26 of 28 | 29; 27 of 29 | one-sided ≤ 40%; contested ≥ 40% |
| One-sided exchanges handing over to the other side | 2 | 0 | 0 | 0 | 0 | 0 | ≤ 2 |
| Charizard's longest wait without an own attack, s | 37.75 (61.25–99.00) | 37.75 (61.25–99.00) | 4.29 (102.25–106.54) | 4.92 (136.04–140.96) | 4.92 (136.04–140.96) | 4.29 (102.54–106.83) | ≤ 10 s |
| Dragonite's longest wait, s | 12.67 (103.50–116.17) | 12.67 (103.50–116.17) | 3.71 (3.75–7.46) | 3.88 (111.46–118.33) | 3.88 (111.46–118.33) | 3.88 (111.46–118.33) | ≤ 10 s |
| Longest single action | 7.96 s | 7.96 s | 3.50 s | 3.50 s | 3.50 s | 3.50 s | ≤ 4 s |
| Strike-to-strike changes inside exchanges that switch fighter | 100% of 3 | 100% of 7 | 87% of 93 | 74% of 102 | 68% of 102 | 68% of 107 | reported |
| Replies that cut in before the strike they answer ends | 2 of 14 | 3 of 14 | 17 of 98 | 20 of 90 | 29 of 84 | 35 of 88 | reported |
| Longest string of strikes by one fighter in one exchange | 1 | 1 | 2 | 4 | 4 | 4 | reported |
| Resets between exchanges, s | 0.33–10.46, median 3.08 | 0.33–10.46, median 3.08 | 0.29–0.50, median 0.38 | 0.29–0.88, median 0.42 | 0.29–0.88, median 0.42 | 0.29–0.88, median 0.42 | reported |
| Flow check | **fails 10 limits** | **fails 8 limits** | passes the whole-fight limits; no clip plan | passes the whole-fight limits; no clip plan | passes the whole-fight limits; no clip plan | **passes** | — |

**Turn-taking by 37.5 s clip.** The re-review of v2.1 read turn-taking clip by clip and proposed a test: in every clip, at least two strings of three or more strikes by one fighter that end in the other's mid-strike cut-in, and no waiting run of more than six strikes. A waiting run alternates fighters, each strike starting after the one it answers has ended; only a declared pause breaks it. The director made it a house rule (README decision 27), so `flow.py` checks it in every clip of a fight-flow/v2 record. The earlier records have no clip plan and are shown in 37.5 s clips.

| Clip | v2 | v2.1 | v2.2 | v2.3 | Re-review's test |
|---|---|---|---|---|---|
| 1 (0.0–37.5 s) | 85% switching; 0 strings ending in a cut-in; waiting run 11; 4 of 27 replies cut in | 83% switching; 1 string ending in a cut-in; waiting run 11; 4 of 27 replies cut in | 72% switching; 2 strings ending in a cut-in; waiting run 5; 7 of 24 replies cut in | 72% switching; 2 strings ending in a cut-in; waiting run 5; 7 of 24 replies cut in | ≥ 2 strings ending in a cut-in; waiting run ≤ 6 |
| 2 (37.5–75.0 s) | 86% switching; 0 strings ending in a cut-in; waiting run 6; 4 of 22 replies cut in | 77% switching; 0 strings ending in a cut-in; waiting run 5; 4 of 21 replies cut in | 67% switching; 2 strings ending in a cut-in; waiting run 5; 7 of 20 replies cut in | 67% switching; 2 strings ending in a cut-in; waiting run 4; 8 of 20 replies cut in | ≥ 2 strings ending in a cut-in; waiting run ≤ 6 |
| 3 (75.0–112.5 s) | 90% switching; 0 strings ending in a cut-in; waiting run 7; 3 of 23 replies cut in | 78% switching; 1 string ending in a cut-in; waiting run 7; 5 of 23 replies cut in | 71% switching; 3 strings ending in a cut-in; waiting run 5; 8 of 21 replies cut in | 71% switching; 3 strings ending in a cut-in; waiting run 5; 8 of 21 replies cut in | ≥ 2 strings ending in a cut-in; waiting run ≤ 6 |
| 4 (112.5–150.0 s) | 87% switching; 0 strings ending in a cut-in; waiting run 5; 6 of 24 replies cut in | 56% switching; 3 strings ending in a cut-in; waiting run 3; 7 of 16 replies cut in | 56% switching; 3 strings ending in a cut-in; waiting run 3; 7 of 16 replies cut in | 60% switching; 3 strings ending in a cut-in; waiting run 3; 11 of 20 replies cut in | ≥ 2 strings ending in a cut-in; waiting run ≤ 6 |

**Sensitivity.** With every pursuit and defence removed, leaving only attacks, v2.3 has 10.58 s (7.5%) of undeclared dead time and a longest gap of 1.33 s, against 9.58 s (6.9%) and 1.29 s for v2. So the pursuits and defences carry part of the flow, and the boards must draw them.

**Like for like.** Encoding v1 the way v2 is encoded still leaves it failing most limits, so the dead-time conclusion stands. Its turn-taking rows improve, though, which shows those counts depend on how generously actions are encoded.

**How these figures relate to Workflow-Findings 45.** Finding 45 timed v1's 20 attacks at their moments of contact, from the effect cues: nine gaps of 8 s or more totalling 109.7 s, and Charizard waiting 64.2 s (42.5–106.7 s). This report times 22 attempts from their first wind-up, adding the grab he hesitates over (shot 21) and the bait dive (shot 32). That gives ten gaps totalling 107.42 s from frame 0 to 3,600, and Charizard's longest wait becomes 37.75 s (61.25–99.00 s), from the end of the grab to the start of the bait dive.

**What these numbers can't show.** Planned timing says nothing about whether the video model renders every strike, or whether a viewer can follow it. The r2 v1 drafts had 59 of 149 s with almost no motion. README decision 24 adds a timed animatic before quoting, watched once muted by an independent reviewer and an unbriefed viewer, and a motion check on every draft, so a draft that drops the exchanges is caught before 1080p.
