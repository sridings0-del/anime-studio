# Dead time: r2 design v1 against the v2 exchange plan

Both columns come from `studio/flow.py` with the same counting rules ([Fight-Flow.md](../../../../studio/Fight-Flow.md)). v1 is measured from the approved [v1 shot list](../Shot-List.md) into [Flow-v1-measured.json](Flow-v1-measured.json); v2 is the proposed [beat plan](Beat-Plan.md) in [Flow.json](Flow.json). Both are planned timings over the 150.0 s film at 24 fps. Neither is a measurement of a rendered picture. Seconds are rounded to 0.01 s.

| Measure | v1 (rendered as the r2 drafts) | v2 proposal | House limit |
|---|---|---|---|
| Time with no action for over 1 s, whole film | **89.38 s** | **24.38 s** | — |
| …of which undeclared dead time inside the fight | 67.88 s (52.8% of the fight) | 0.00 s | ≤ 5% |
| …of which declared pauses | none declared | 12.79 s in 4 pauses (9.2%) | ≤ 15% |
| …of which opening and aftermath | 9.00 s and 12.50 s | 3.75 s and 7.83 s | ≤ 4 s and ≤ 8 s |
| Longest stretch with no action inside the fight | 10.46 s (88.54–99.00 s) | 3.79 s, the declared low point (R3) | ≤ 2 s undeclared, ≤ 4 s held |
| Gaps of 8 s or more between attack starts | 10, totalling 107.4 s | 1, the 9.2 s aftermath | — |
| Attacks (attempts) | 22 (0.171 a second) | 125 (0.903 a second) | ≥ 0.4 a second |
| Exchanges where both fighters act | 10 of 19 | 32 of 32 | one-sided ≤ 40% |
| Exchanges where both fighters attack | 3 of 19 (16%) | 32 of 32 | ≥ 40% |
| "Your turn, my turn" handovers | 2 | 0 | ≤ 2 |
| Longest wait without an own attack | Charizard 37.75 s (61.25–99.00 s) | Charizard 4.29 s | ≤ 10 s |
| Longest single action | 7.96 s (the first Hyper Beam) | 3.50 s (the opening fire) | ≤ 4 s |
| Flow check | **fails 10 limits** | **passes** | — |

**Why v1 differs from the figures first reported.** The draft review used attack contact times for 20 attacks and found 109.7 s in gaps of 8 s or more. This report counts attempts from their first wind-up, which adds Charizard's failed grab and the bait dive. The two methods agree within 2.3 s on that measure.

**What these numbers can't show.** Planned timing says nothing about whether the video model renders every strike. The r2 drafts had 59 of 149 s with almost no motion. The fourth fix (README decision 24) adds a timed animatic before quoting and a motion check on every draft, so a draft that drops the exchanges is caught before 1080p.
