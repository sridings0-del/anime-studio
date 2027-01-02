# Fight flow check

`flow.py` measures dead time and turn-taking in one fight's timed action list and fails it over the house limits. From `combat-design/v2`, a combat review can't release storyboards unless exactly one passing `fight-flow/v2` record, with its clip plan, is attached with `--text` (README decisions 24 and 27 in `charizard-vs-dragonite`). Older `combat-design/v1` reviews can still be verified but not released again.

It exists because the Charizard vs Dragonite r2 drafts passed every check and the director still found "a tremendous amount of dead time" and a "your turn, my turn" rhythm (Workflow-Findings 45). The old review recorded attack counts but had no limit that could fail.

## Run it

```
python -B studio/flow.py PATH/Flow.json              # report, then PASS or the failures
python -B studio/flow.py PATH/Flow.json --json       # the same measurements as JSON
python -B studio/flow.py PATH/OLD.json --clip 37.5   # a fight-flow/v1 record, reported in 37.5 s clips
```

Run it on the timed plan before the combat review, on the boards' timing before quoting, and on an observed record of each draft (`basis: observed`, timed from the picture) before any 1080p decision.

## The record

Header: `schema` (`fight-flow/v2`), `project_id`, `unit_id`, `revision`, `picture_id`, `basis` (`planned` or `observed`), `fps` as text, `total_frames`, `fighters` (the brief's subjects, in order), `window` (`start` and `end` frames of the fight itself; the picture before it is the opening and after it the aftermath) and `clips`: each clip's first frame, starting at 0, such as `[0, 900, 1800, 2700]` for four 37.5 s clips at 24 fps. When the clip plan changes, change the record and rerun the check.

A `fight-flow/v1` record has no `clips`. It is still measured, and `--clip` reports it in equal clips, but the per-clip rule isn't checked and a combat review refuses it.

**A sustained struggle**, such as a beam clash or a test of strength, is recorded in phases. Each fighter's release is an `attack` from wind-up to release. Then each fighter gets one `clash` for each change in who is winning, and the struggle ends in the winner's `attack` that lands. Every phase is one action inside the 4 s limit. In the combat review's pace counts, the whole struggle is one attempt per fighter. The boards and the draft's observed record must show each change of balance. If they show one frozen lock instead, record one action per fighter, and the check fails. This rule came from the density re-review of CvD r2 v2.3 (its finding N6).

Each **action** has `id`, `fighter`, `kind`, `start` and `end` (frames, end exclusive), `beat` and `what`. An action runs from its first visible wind-up to its follow-through. Kinds:
- **Offence:** `attack`, `counter`, `clash`, `feint`, `grapple`.
- **Defence:** `block`, `parry`, `evade`.
- **Movement:** `pursue`, closing in to attack.

Taking a hit, getting up, roaring, staring, landing, turning without a target and a recharge freeze are not actions. A **breather** is a declared pause, with `id`, `start`, `end`, `beat`, `purpose` and `tension` (what keeps the threat alive while nobody moves).

Labels must match what happens, or the record is refused:
- A block, parry or evade overlaps an opponent's attack or pursuit.
- A counter starts during an opponent's attack or within 0.5 s of its end.
- A clash overlaps an opponent's attack, counter or clash.
- A feint draws an opponent action within 0.5 s of its end.
- A pursuit leads to the pursuer's own attack within 1 s of its end.
- A breather never overlaps an action.

## Provisional house limits

| Limit | Value | Why this value |
|---|---|---|
| Opening before the fight window | ≤ 4.0 s | One average TV cut (see the research below): establish the place, then fight. |
| Aftermath after the fight window | ≤ 8.0 s | Two average cuts for the result and the exit. |
| Longest undeclared gap with no action | ≤ 2.0 s | Half a held moment. A reset longer than this reads as nothing happening. |
| Undeclared dead time (no-action stretches over 1 s) | ≤ 5% of the window | Dead time should be a mistake, not a rhythm. |
| Longest held moment (a no-action stretch containing a breather) | ≤ 4.0 s | One average cut. Touching pauses count as one. |
| Declared breathers | ≤ 15% of the window | Room for four or five story pauses in 2:30. |
| Attacks per second over the window | ≥ 0.4 | 1.6 times the faster of the two fights the director rejected as slow: Ren vs Mara at 0.25 and CvD r2 at 0.13. |
| One-sided exchanges | ≤ 40% | The director's "your turn, my turn" verdict. An exchange is a run of actions less than 0.25 s apart. |
| Contested exchanges (both fighters attack) | ≥ 40% | The same verdict, from the other side. |
| One-sided exchanges that hand over to the other side | ≤ 2 | The exact "your turn, my turn" pattern. |
| A fighter's longest wait without an own attack, breathers removed | ≤ 10.0 s | CvD r2 had Charizard wait 37.8 s on this measure. |
| Longest single action; longest pursuit | ≤ 4.0 s; ≤ 3.0 s | One long action can't cover a gap. |
| In every clip that overlaps the fight window: strings of three or more attacks by one fighter that end in the other's mid-strike cut-in | at least 2 | Proposed by the density re-review of CvD r2 v2.1 and made a house rule by the director (README decision 27). A whole-fight average hid a strike-for-strike first half. |
| In every such clip: the longest run of attacks that wait their turn | ≤ 6 | The same decision. The v2.1 first clip had a run of 11. |

These are **provisional**. They rest on the director's verdicts and on episode-wide cut rates, not on measured fights from the three shows he named, because no such measurements could be found (below). On 2026-12-31 the director let them stand (README decision 25 in `charizard-vs-dragonite`). Change a value only with a recorded director decision, then rerun every open fight.

## Turn-taking

When a defender acts in every exchange, the one-sided and handover counts are zero by construction, so they can't see a fight that still trades strike for strike. The independent density review of CvD r2 v2 found exactly that (its finding B2). `flow.py` therefore also measures turn-taking, under `turns` in `--json`:
- **Switch share:** of the changes from one attack to the next inside an exchange, the share that switch fighter. Strict alternation is 100%. Reported only.
- **Cut-ins:** of the replies (consecutive attacks by different fighters), how many start before the attack they answer ends. Reported only.
- **Longest string:** the most attacks one fighter makes in a row inside one exchange. Reported only.
- **Strings ending in a cut-in:** strings of three or more attacks where the other fighter's next attack, in the same exchange, starts before the string's last attack ends. Limited per clip.
- **Waiting run:** the longest stretch of attacks that alternate fighters, each starting after the one it answers has ended. Only a declared pause breaks it; resets between exchanges don't. Limited per clip.
- **Resets:** the shortest, median and longest gap between exchanges, leaving out gaps that contain a declared pause. Reported only.
- **Opener changes:** how often the fighter who attacks first in an exchange changes from one exchange to the next. Reported only.

Exchanges here are runs of actions less than 0.25 s apart, so the figures differ slightly from counts by written exchange. For v2 this gives 87% of 93 changes switching fighter, where the review counted 81 of 91 (89%) by written exchange. The density reviewer reads the reported measures beside the limits.

**Clip by clip.** A whole-fight average can hide a strike-for-strike half. The re-review of CvD r2 v2.1 found 74% switching overall, but 83% in clip 1 against 56% in clip 4. It proposed a test, and on 2027-01-01 the director made it a house rule for every fight (README decision 27 in `charizard-vs-dragonite`): in every clip that overlaps the fight window, at least two strings ending in a cut-in and no waiting run over six attacks. Each clip counts the attacks that start in it. A clip that is mostly opening or aftermath can fail this on little fight time; if that happens, move the clip join or ask the director, rather than padding the clip with strikes.

## Motion check on drafts

```
python -B studio/motion.py DRAFT.mp4 PATH/Flow.json [--json]
```

`motion.py` measures each whole second of a rendered draft as the mean absolute grey change between frames on a 212×120 copy (0–255). Frames that change by more than 25, or more than six times the median change, are cuts or flashes and are left out. A second under 2.5 is **still**. The flow record supplies the fight window and the declared pauses, so the opening, the aftermath and the pauses may be still. It must match the picture's frame rate and frame count; use an observed record once the cut's timing is known.

| Provisional motion limit | Value | Why this value |
|---|---|---|
| Longest still stretch inside the fight, outside declared pauses | ≤ 2 s | The flow check's longest undeclared gap. |
| Still seconds inside the fight, outside declared pauses | ≤ 10% | Twice the flow check's dead-time share, because a rendered exchange has camera holds and slow frames a plan doesn't. |

On the r2 v1 draft (SHA-256 `711ed41b…`) it finds 59 of 149 seconds still, 43 of them inside the fight (33.6%), and a longest stretch of 8 s (122–130 s), so the draft fails. These limits are calibrated only on that draft and the flow limits. Recheck them against the first v2 drafts, and a person still watches every draft.

## What the research found (2026-12-31)

The director asked for the standard in *Jujutsu Kaisen*, *Solo Leveling* and *Naruto Shippuden*. Web searches in English and Japanese found no published timing of attacks, gaps or cuts for any fight in those shows. The studio's own rule says summaries can't establish a rate ([Combat Design Review](Combat-Design-Review.md)), so none is claimed here.

What the sources do support:
- **Episode cut budgets.** A TV episode is drawn as roughly 300 cuts ([Kurashi Data](https://kurashidata.com/1170)), 250–350 ([AnimaTime glossary](https://animatime.com/docs/getting-started/glossary)) or 200–400 ([Entalent](https://entalent.jp/articles/animation-genga-douga-difference/)). Over about 22 minutes that is about 4–5 s a cut across the whole episode, dialogue included. One vendor uses 4 s a cut ([ScreenWeaver](https://www.screenweaver.ai/anime-script-writing)), and a blog notes *Your Name*'s 3.9 s average as faster than usual ([Ameblo](https://ameblo.jp/mangetsuhakase/entry-12224845026.html)). These sources are weak and only set the scale.
- **Action cuts faster and moves more.** Across 160 English-language films from 1935 to 2010, shots got shorter and motion increased, and in recent films shorter shots carry proportionally more motion ([Cutting et al., 2011](https://journals.sagepub.com/doi/10.1068/i0441aap)). Pace can be measured as shot duration, motion and luminance ([Cutting, 2016](https://pmc.ncbi.nlm.nih.gov/articles/PMC5256470/)). Shot lengths in action films drop sharply in the climaxes ([Cutting et al., act structure](https://www.academia.edu/610782/How_Act_Structure_Sculpts_Shot_Lengths_and_Shot_Transitions_in_Hollywood_Film)). For scale, Hollywood features of 1930–1960 averaged 8–11 s a shot (David Bordwell, in a [University of Chicago copy](https://ochre.lib.uchicago.edu/ochre/v2/ochre.php?load&uuid=948d2612-c745-4a15-8e35-3b72878dc4a7); see also his [intensified continuity post](https://www.davidbordwell.net/blog/2007/05/27/intensified-continuity-revisited/)).
- ***Jujutsu Kaisen* #41 (Sukuna vs Mahoraga).** Reviewers faulted the broadcast version for weak flow between cuts, few pauses and a fight whose turning points were hard to follow. The Blu-ray replaced about 11 s with about 80 s of mostly new animation that adds a feint, a forced block and short stops where both fighters look for an opening ([Game Rant](https://gamerant.com/jujutsu-kaisen-sukuna-vs-mahoraga-blu-ray-analysis/); [We Got This Covered](https://wegotthiscovered.com/anime/jujutsu-kaisen-sukuna-vs-mahoragas-blu-ray-extended-scene-explained/); [AniTrendz](https://anitrendz.net/news/2024/03/04/episodes-41-to-44-of-jujutsu-kaisen-to-be-screened-in-japanese-theaters-with-corrections-extra-footage/)). The lesson cuts both ways: no dead time, but pauses that carry tension and a readable arc. Hence capped, declared breathers rather than none.
- ***Solo Leveling* #11–12 (Jinwoo vs Igris).** One review calls episode 11 essentially one extended fight ([Anime News Network](https://www.animenewsnetwork.com/review/solo-leveling/episode-11/.209230)), and another praises its pace for alternating fast scenes with explanatory ones ([Anime Corner](https://animecorner.me/solo-leveling-episode-11-a-legendary-battle/)). The producers used Sony's mocopi motion capture for the mob fight in both episodes ([CBR](https://www.cbr.com/solo-leveling-anime-most-complex-fight-scene-trick-reveal/)). No timing is published.
- ***Naruto Shippuden* #167 (Naruto vs Pain).** Atsushi Wakabayashi storyboarded and directed it ([MyAnimeList](https://myanimelist.net/people/10805/)). Critics describe it as ambitious and unrestrained, and divisive for that ([Sakuga Powah](https://sakugapowah.wordpress.com/2012/07/19/naruto-shippuden/)). No timing is published.
- **Cinemetrics** holds user-submitted shot timings, including some Japanese films ([Cinemetrics](https://cinemetrics.uchicago.edu/)), but nothing was found for these three shows.

Content was rephrased for compliance with licensing restrictions.

## Making the limits measured

To replace the provisional values with measured ones, time the reference fights themselves (work, edition, scene in and out, counts and counting method, as the combat review requires). The studio never downloads or rips episodes. The director can supply clips he is entitled to use, or time a fight while it plays on his own service, and the studio fills a `basis: observed` record from those timings.
