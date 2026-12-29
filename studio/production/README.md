# Production tracking

[Studio index](../README.md) · [Tracker checker](check_tracker.py) · [Ledger checker](check_ledger.py) · Templates: [Tracker.csv](Tracker.csv), [Ledger.csv](Ledger.csv)

Every project keeps one tracker and one credit ledger in its own folder. The tracker records where each unit and shot stands, who owns it, the version and evidence, the check sign-offs and the open retakes. The ledger records every quote, approval, spend, refund and observed balance. Together they replace progress and credits kept by hand in notes.

MAPPA's production lines each own a project's budget, schedule, work requests and collection of finished work [1]. Cut progress and schedules live in Flow Production Tracking [2], and trackers such as Kitsu move tasks through states like ready, in progress and approved [3]. Our CSVs do that job in the repo. Consider a hosted tracker if the studio grows.

## Tracker

One row per unit or shot and stage. Leave `shot_id` empty for a row about the whole unit. `lock`, `delivery` and `publish` are always whole-unit rows.

| Stage | Studio step |
|---|---|
| `brief` | Define the change |
| `research`, `combat-review` | Two-person fights only: [character research](../Character-Research.md) and [Combat Design Review](../Combat-Design-Review.md) |
| `design` | [Design pack and colour design](../design/README.md) |
| `boards`, `layout` | Timed storyboard and layout check, in [pre-production](../Pre-Production.md) |
| `pilot`, `generate` | Paid runs. Give the job IDs, separated by semicolons, once they run. Keep every job the row has used, oldest first, so each one still matches its ledger spend. |
| `select` | Choose takes and ranges |
| `check-direction`, `check-model`, `check-motion`, `check-technical` | The check chain, below |
| `effects`, `edit`, `sound`, `colour` | Effects and compositing, the cut, sound and the [colour check](../design/README.md#colour-check) |
| `lock` | Picture lock, approved by the director |
| `delivery` | A passed and signed [delivery check](../Delivery.md) |
| `publish` | Publication, which needs separate direction |

| Status | Meaning |
|---|---|
| `waiting`, `ready` | Not started; blocked by an earlier stage, or free to start |
| `in-progress` | Being worked on by the owner |
| `review` | Waiting for a decision on the named version and evidence |
| `retake` | Sent back with a note, a priority and the smallest fix |
| `approved` | Signed off. Names the version, the evidence and who signed. |
| `on-hold`, `omitted` | Paused, or not needed, with the reason in `notes` |

**Gates the checker enforces:**
- Picture lock needs all four checks approved or omitted for every shot, and no open retakes in the unit.
- Delivery needs picture lock, and every sound and colour row approved or omitted.
- Publication needs delivery.

Update a row whenever its status changes, and set `updated_on`. Git keeps the history.

## Check chain

Every selected shot passes four checks, in order. Stop at the first failure and record it as a retake. Each check is signed off in the tracker by the person or agent who made it. A Japanese studio runs a similar chain of director, animation director and in-between checks, with retakes and a rush check before the master [4].

| Check | What it looks at | Guidance |
|---|---|---|
| `check-direction` | Story read, timing, screen direction and axis, where the eye goes, the reason to cut | [Pre-production](../Pre-Production.md), and [Combat Design Review](../Combat-Design-Review.md) for fights |
| `check-model` | Faces, proportions, costume, props, handedness and part colours against the locked design pack | [Design and colour](../design/README.md) |
| `check-motion` | Flicker, morphing, limb, finger and weapon counts, stray flashes, impossible contacts | [Continuity and review](../../fight-production/04-CONTINUITY-AND-REVIEW.md) |
| `check-technical` | Length, frame rate, timebase, joins and sync | The measurement rule in the same guide, and the [delivery check](../Delivery.md) for exports |

## Retakes

- **The note.** A retake row gives the note, the priority (`high`, `normal` or `low`) and the smallest fix that should work.
- **The repair route, cheapest first:**
  1. `trim` the range;
  2. `retime` it;
  3. `splice` from another approved take;
  4. `repair` it locally in [compositing](../vfx/README.md);
  5. `re-render`, which is paid work and needs a new quote and approval.
- **The routine.** Collect notes per cut during one scheduled review of the current edit. The director sets the priorities and decides what the schedule allows. Fix the high-priority retakes first, then review each fixed shot in sequence. One studio moved to this routine: everyone marks issues on the video, the marks collect per cut into one retake sheet, and the review happens on a set retake day while people still choose what to fix [5].
- **The retake sheet.** `check_tracker.py --retakes` prints the open retakes, highest priority first.

## Credit ledger

| Kind | Records | Rules |
|---|---|---|
| `quote` | The estimate for a unit's paid work | Give the unit and the basis in `notes`, for example takes × seconds × the provider's current rate |
| `approval` | The director's approval of a quote | `ref` names the quote. Approvals can't exceed it. Name who approved and where (`by`, `evidence`). |
| `spend` | A paid run | `ref` names the approval. List the job IDs. Net spend (spend less its refunds) can't exceed the approval. |
| `refund` | Credits returned for a run | `ref` names the spend, with the reason. Refunds can't exceed the spend, and they give their credits back to that spend's approval. |
| `top-up` | Credits bought or granted | Name who added them and the evidence |
| `balance` | A balance seen at the provider | The evidence is where it was seen. Each balance must match the previous one plus the entries since. |

- **Order.** Keep entries in date order.
- **Estimate first.** Add an estimate from the script as a quote before boards. Quote again before each paid run, with the current price.
- **Balances.** Record the provider's balance whenever you see it. A mismatch means an entry is missing.
- **Tracked jobs.** With `--tracker`, every spent job must appear in the tracker for the same unit.
- **Approvals.** An approval covers only its own quote. A recorded approval never authorises new work.

## Metrics and reviews

`report.py` prints, for each unit:
- the paid pilot and take jobs;
- net credits and credits per finished second, given the ledger and each locked unit's length;
- retakes raised, counted from the tracker's committed history, and how many per finished minute;
- checks passed first time, meaning approved checks that never went to retake;
- the oldest review still waiting.

After each locked unit, and monthly while a project runs, run the report. Compare it with earlier units, and record what changed, with the evidence, in the [lessons log](../../fight-production/06-LESSONS-AND-SOURCES.md). MAPPA's CGI division files monthly reports and works to analyse and improve its processes [1]. Commit the tracker whenever a status changes, because the retake counts come from its history.

## Commands

You need Python 3.11. The tools use only the standard library, and the report also needs git.

```
python studio/production/check_tracker.py PROJECT/Tracker.csv [--expect PROJECT_ID] [--retakes]
python studio/production/check_ledger.py PROJECT/Ledger.csv [--expect PROJECT_ID] [--tracker PROJECT/Tracker.csv]
python studio/production/report.py PROJECT/Tracker.csv [--ledger PROJECT/Ledger.csv] [--seconds UNIT=SECONDS ...]
```

## Sources

1. MAPPA, [COMPANY](https://www.mappa.co.jp/company/). Production lines and what they own, and the CGI division's monthly reports and process analysis.
2. MAPPA, [RECRUIT](https://www.mappa.co.jp/recruit/), and Autodesk, [Flow Production Tracking](https://area.autodesk.jp/product/flow-production-tracking/about/). Cut progress, schedules, review and approval.
3. CGWire, [Kitsu documentation](https://kitsu.cg-wire.com/). Shots, assets and task statuses.
4. Association of Japanese Animations, [A Manual for TV Anime Series Production Assistants](https://aja.gr.jp/download/%E3%82%A2%E3%83%8B%E3%83%A1%E3%82%B7%E3%83%AA%E3%83%BC%E3%82%BA%E5%88%B6%E4%BD%9C%E3%81%AB%E3%81%8A%E3%81%91%E3%82%8B-%E5%88%B6%E4%BD%9C%E9%80%B2%E8%A1%8C%E3%81%AE%E3%83%9E%E3%83%8B%E3%83%A5%E3%82%A2), through [GIGAZINE's summary](https://gigazine.net/news/20200813-anime-production-assistant-manual/) of its chapters.
5. Naoko Shiraishi (Millepensee), [『リテイク出し』を仕組みにしたら、判断の時間が残った](https://note.com/mille_naoko/n/nb95a542df37a) (note, 2026-11-13).

Content from these sources was rephrased for compliance with licensing restrictions.
