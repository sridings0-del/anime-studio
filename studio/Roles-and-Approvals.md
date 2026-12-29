# Roles and approvals

[Studio index](README.md) · [Tracker and ledger](production/README.md)

Every stage has someone who prepares it, someone who checks it and someone who approves it. Each module of this repo has one owner. Only the director makes the decisions listed below. A studio works the same way. MAPPA's production lines own the budget, schedule, requests and collection of finished work [1]. Each department's work is checked by a different role before it moves on: the director checks the layouts and the animation director checks the key animation [2][3].

## Decisions only the director makes

- **Locks:** design items, colour targets and picture lock ("lock it in").
- **Spending:** every quote, before paid work. A past approval never covers new work.
- **Publishing,** and anything that grants rights or permissions.
- **House rules:** delivery thresholds, required design items and colour tolerances.
- **Deviations:** accepting a warning or a difference instead of fixing it.
- **Priorities:** which retakes to fix, and in what order.
- **Assignments:** module owners, and which agent covers which role.

The director's name goes in `signed_by` in the tracker, `approved_by` in the design pack and colour design, `by` on ledger approvals, and the delivery sign-off.

## Stage matrix

| Stage | Prepares | Checks | Approves |
|---|---|---|---|
| `brief` | The director, or an agent mapping the director's words | The receiving agent restates it | Director |
| `research`, `combat-review` | Research agent | Fight director, in combat review | Director, where the story changes |
| `design` | Design librarian and colour designer | Pack and colour checks | Director locks |
| `boards`, `layout` | Preparing agent | Direction check | Director |
| `pilot`, `generate` | Preparing agent, after a quote | Check chain on the results | Director approves the quote first |
| `select` | Preparing agent | Check chain | Director |
| `check-*` | — | A checker, independent where possible (below) | The checker signs; the director sets retake priorities |
| `effects` | Compositing | Check chain | Director |
| `edit` | Editor | Technical and colour checks | Director |
| `sound` | Sound | Loudness in the delivery check | Director |
| `colour` | Colour designer or compositing | Colour check | Director |
| `lock` | Editor | All checks signed, no open retakes | Director |
| `delivery` | Checker | Delivery check and a named reviewer | Director accepts any warnings |
| `publish` | Director | — | Director |

**Independent checks (proposed).** The direction, on-model and motion checks need judgement, so someone other than the preparer signs them: another agent or the director. A preparer may sign the technical check and the measured colour and delivery results, because the tools produce the evidence.

## Module owners

Change a module only through its owner or the director. Leave a note for the owner instead.

| Module | Owner | Status |
|---|---|---|
| `studio/vfx/` (effects and compositing) | Astra | Stated by the director |
| `studio/Delivery.md` and `delivery.py`, `studio/design/`, `studio/production/`, `studio/sound/`, and the roles, briefings and AI and rights pages | Kiro | Built by Kiro on 2026-12-29. Owner proposed. |
| Studio core: handoff, research, combat review, carryover, pre-production, rehearsal | Not assigned | Director to assign |
| `fight-production/` | Not assigned | Director to assign |
| `ren-vs-mara/` | Not assigned | Director to assign |

## Agent assignments (proposed)

| Agent | Roles |
|---|---|
| Kiro | Preparing agent, editor, design librarian, colour designer, and checker for the technical, colour and delivery checks |
| Astra | Compositing and effects |
| ChatGPT-Luna | Not assigned |

The director confirms or changes these. Until then, they describe current work only.

## Sources

1. MAPPA, [COMPANY](https://www.mappa.co.jp/company/). Divisions and production lines.
2. Association of Japanese Animations, [A Manual for TV Anime Series Production Assistants](https://aja.gr.jp/download/%E3%82%A2%E3%83%8B%E3%83%A1%E3%82%B7%E3%83%AA%E3%83%BC%E3%82%BA%E5%88%B6%E4%BD%9C%E3%81%AB%E3%81%8A%E3%81%91%E3%82%8B-%E5%88%B6%E4%BD%9C%E9%80%B2%E8%A1%8C%E3%81%AE%E3%83%9E%E3%83%8B%E3%83%A5%E3%82%A2), through [GIGAZINE's summary](https://gigazine.net/news/20200813-anime-production-assistant-manual/). Collecting and checking layouts and keys.
3. AM Gakuin, [作画監督とは](https://www.amgakuin.co.jp/contents/animation/column/tips/animation-director/). The animation director checks and corrects key animation.

Content from these sources was rephrased for compliance with licensing restrictions.
