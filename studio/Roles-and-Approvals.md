# Roles and approvals

[Studio index](README.md) · [Tracker and ledger](production/README.md)

Every stage has someone who prepares it, someone who checks it and someone who approves it. These are roles, not people. Any agent can take any role, and every agent works on every part of the studio over time. Only the director makes the decisions listed below. A studio works the same way. MAPPA's production lines own the budget, schedule, requests and collection of finished work [1]. Each department's work is checked by a different role before it moves on: the director checks the layouts and the animation director checks the key animation [2][3].

## Decisions only the director makes

- **Locks:** design items, colour targets and picture lock ("lock it in").
- **Spending:** every quote, before paid work. A past approval never covers new work.
- **Publishing,** and anything that grants rights or permissions.
- **House rules:** delivery thresholds, required design items and colour tolerances.
- **Deviations:** accepting a warning or a difference instead of fixing it.
- **Priorities:** which retakes to fix, and in what order.
- **Assignments:** who works on what for now, so agents don't duplicate each other's work.

The director's name goes in `signed_by` in the tracker, `approved_by` in the design pack and colour design, `by` on ledger approvals, and the delivery sign-off.

## Stage matrix

| Stage | Prepares | Checks | Approves |
|---|---|---|---|
| `brief` | The director, or an agent mapping the director's words | The receiving agent restates it | Director |
| `research`, `combat-review` | Research agent | Fight director, in combat review. Action density by a reviewer who didn't write the plan, with the [flow check](Fight-Flow.md) | Director, where the story changes |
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

**Density and flow (required, README decision 24 in `charizard-vs-dragonite`).** The agent that wrote a fight plan never records its `action_density` decision. A separate reviewer does: another agent session started for that purpose (with the director's go-ahead for any workflow) or the director. They see the flow report and the timed animatic, not the author's reasoning, and they check every draft's motion the same way.

## Current assignments

No agent owns a section of the repo. The director hands out temporary assignments only so that two agents don't work on the same files at once.

- **Before you start,** fetch the latest repo and check the table below.
- **If another agent is on a section,** leave the files alone. Leave a note for that agent or the director instead.
- **When you finish,** the assignment ends once your work is merged. Remove your row.

| Section | Agent | Work | Since |
|---|---|---|---|
| `studio/vfx/` | Astra | Upgrading the effects workflow | 2026-12-29 |

Any section not listed is open to any agent.

## Sources

1. MAPPA, [COMPANY](https://www.mappa.co.jp/company/). Divisions and production lines.
2. Association of Japanese Animations, [A Manual for TV Anime Series Production Assistants](https://aja.gr.jp/download/%E3%82%A2%E3%83%8B%E3%83%A1%E3%82%B7%E3%83%AA%E3%83%BC%E3%82%BA%E5%88%B6%E4%BD%9C%E3%81%AB%E3%81%8A%E3%81%91%E3%82%8B-%E5%88%B6%E4%BD%9C%E9%80%B2%E8%A1%8C%E3%81%AE%E3%83%9E%E3%83%8B%E3%83%A5%E3%82%A2), through [GIGAZINE's summary](https://gigazine.net/news/20200813-anime-production-assistant-manual/). Collecting and checking layouts and keys.
3. AM Gakuin, [作画監督とは](https://www.amgakuin.co.jp/contents/animation/column/tips/animation-director/). The animation director checks and corrects key animation.

Content from these sources was rephrased for compliance with licensing restrictions.
