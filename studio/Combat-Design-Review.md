# Combat Design Review

[Studio workflow](README.md) · [Character research](Character-Research.md) · [Review tool](combat.py) · [Decision record](Decision-Record.md)

Run this review for **every fight** after checking the current characters and story, before drawing panels or choosing camera angles. A request for research alone ends with the research pack. Non-fight work skips this review. Keep the completed review private to this project, unit and revision.

The fight director writes a short, timed description of the proposed exchanges. The reviewer tests what each fighter can accomplish under pressure. One person may do both passes. Record who reviewed it and whether the evidence is proposed, observed in a board or measured in footage. The agent prepares the paperwork.

## Start with the current story

Read the preceding handoff, verified story windows, character cards, matchup tests, evidence and protected exit. Name the design version and the stretch of action under review. Is this a whole duel, an opening, an interruption or a single exchange? State what a viewer should understand at the end. A short encounter may have a local payoff even when the larger conflict stays open.

Write the physical chain in plain language. Give each beat an ID and a time or duration. Show who acts, why now, the target, the first cue the opponent can perceive, the answer, the resulting cost and the next choice. Identify the strongest credible alternative each fighter declines and why. Use this plan for evidence in the six findings. Keep shot design for the next stage.

## Apply all six tests

| Criterion | What the reviewer must establish | Evidence to record |
|---|---|---|
| Action density | Does the frequency of attacks suit this source and this part of the fight? | Compare equal windows where possible. Record the first committed threat, time spent preparing, bursts, pauses, hits, misses and purpose of any quiet stretch. Identify where momentum changes. |
| Signature techniques | Can the viewer recognise each fighter through a choice that affects the exchange? | Give a current ability ID per fighter, setup, execution or deliberate restraint, visible result and the opponent’s response. A distinctive ordinary skill or defence can qualify. A pose alone needs a tactical consequence. |
| Combat intelligence | Do the fighters observe, learn, adapt and counter? | For each fighter trace a visible clue to a changed decision. Test the opponent’s best available answer. Explain what prevents it or let it work. Reject reactions based on private or future knowledge. |
| Power escalation | Does increasing pressure force a greater commitment? | Trace the earlier tactic, why it stops working, the increased risk, effort or resource use and what that costs afterwards. Greater exposure or a sacrificed advantage may carry the escalation. |
| Environmental consequences | Do actions or abilities meaningfully change how the space can be used? | Identify a landmark or surface, its state before and after, the effect’s path, the next decision it changes and what persists. A lost sightline, unsafe footing or blocked exit can matter as much as damage. |
| Character potential | Does each fighter approach the most they would credibly attempt at this story point? | Name the best available option, the pressure that tests that limit and the evidence for any restraint. Check injury, motive, rules, collateral risk, time and information. Trace the cost or missed opportunity. |

A recurring technique must change the problem or reveal something new. Never prescribe a victory, minimum hit count, destructive effect or maximum form for every project. Bring unsupported abilities or comparisons back to research. Keep later feats and material from other projects out of the plan.

## Measure action consistently

Use one continuous window on both sides of the comparison. Count a committed opponent-directed attempt even if it misses, is stopped, or targets support to dislodge the opponent. Count each physical strike once. A grapple is an attack but is separate from strikes. Mark clean hits and guarded strikes. The remaining strikes missed. Count offensive special uses separately, including a stopped release. A powered punch can be both a strike and a special within one attack. Never add those columns together.

Keep transformations, movement, positioning throws, voluntary feints, abandoned charges and cutaways separate. An angle change or follow-through cannot create another contact. Record setup time from the start of the window to the first committed attack. Use null for that time when there are no attacks.

For a timed comparison, cite the work, edition, scene, in/out, counts, sample size and counting method. Report attacks per second as attempts divided by the full window in seconds. Label any active-only rate separately. If only summaries exist, compare the variety and consequences of documented attack groups. Flurries in summaries cannot establish a rate. For original work, test the approved pacing brief and current dramatic objective. Explain any substitute evidence. A missing essential basis means HOLD.

**Flow gate (from `combat-design/v2`).** Counts alone never pass action density. Write the timed plan as exchanges ([template C2](../fight-production/TEMPLATES.md#c2-exchange-plan)), record the same timings and the clip plan as a `fight-flow/v2` record and attach it with `--text`. The review can't release storyboards unless [`flow.py`](Fight-Flow.md) passes it within the house limits on dead time, held pauses, attack rate, one-sided exchanges, each fighter's longest wait and turn-taking in every clip. Copy its summary line into `pace.comparison`. A `combat-design/v1` review can still be verified but not released again.

**Independent density reviewer.** The `action_density` decision is made by someone who didn't write the plan. Before this review they read the exchange plan, its flow record and the flow report, and note every moment where nothing happens, one fighter only waits, or too much happens to follow. Name them in `reviewer` and the criterion's evidence. The plan's author can answer findings but can't record that decision. At boards the same reviewer, or another independent one, watches the timed animatic once at normal speed without sound before any quote. The director's verdict on the picture overrides both.

## Return a decision

Each test needs its own **evidence** tied to a beat or observed moment and a **next test** that can confirm a pass or verify the smallest repair.

- **PASS** requires a verified research decision and six supported passes. Release only this design for storyboarding. Carry its proof, intended pace, costs and protected exit forward.
- **REWORK** identifies a demonstrated failure. State the earliest failing beat, the smallest change, what to preserve and what to retest. Revise the design before drawing more panels.
- **HOLD** identifies missing proof or an open decision. Say what would resolve it. Keep confirmed failures visible alongside unknowns.

Any failure, unknown, missing row, unresolved content match or stale review blocks release. Never average the six decisions. A design pass grants no quote, generation, purchase, picture lock or publication authority.

## Run the check

For a pair, start from the verified [research pack](Character-Research.md). Keep the original selection and study for validation. Regenerate older compiler outputs in a fresh folder from those same verified inputs if their instructions have changed. Preserve the archived copy.

```sh
python3 studio/combat.py new pack/Handoff.json pack/Combat-Review.json --selection selection.json --study study.json
# Complete the review in the current project.
python3 studio/combat.py check pack/Handoff.json pack/Combat-Review.json --selection selection.json --study study.json --out pack/Storyboard-Input.json
# Recheck the exact files on receipt and before relying on a pass.
python3 studio/combat.py check pack/Handoff.json pack/Combat-Review.json --selection selection.json --study study.json --verify pack/Storyboard-Input.json
```

- Leave the identity, input fingerprint and fighter order intact. Fill in the reviewer, design version, scope, intent and research decision. Enter the counts for the proposed window and the comparison with its limits. Write the fighter entries and all six decisions. The blank defaults to HOLD. Use a fresh review version after changes. Keep the corresponding board handoff with that record.
- For three or more fighters, compile the individual research manually into a current [studio input](Handoff.md) with source step `ensemble-research`, scope `fight`, all participants in order and one current `fighter-card` reference per subject in that order. Omit the selection and study options. Verify the group cards, evidence and signature IDs by hand. Add the current card text using repeated `--text` options.
- Include any separate beat plan and other authored notes using `--text`. Repeat exactly those attachments at verification. A changed or missing file invalidates the release. The [content check](Content-Check.md) screens the inputs and completed record. Only specific, reasoned text exceptions belong in `--review`. That option cannot approve a creative finding. Preserve any existing files and use fresh output paths.
- The tool validates the supplied structure, counts, input binding and declared decisions. It checks a pair’s signature IDs for ownership and availability. Inspect the actual evidence, activation conditions, timing and creative merit yourself. Without the tool, record the same findings and the missing automated check. Do not fabricate a release file.

## Carry the decision through production

The reviewed input preserves the current research references and destination. Its additional reference identifies the exact review. Supply the plan and reviewed input to [pre-production](Pre-Production.md). For an existing board, audit what is actually present first. A prior continuity pass does not clear this review.

At timed boards, compare the proposed and observed counts, signatures, adaptations, escalation, persistent changes and limits in the [decision record](Decision-Record.md). Watch at normal speed without sound. Recheck after edits and at picture and sound review. If the design or upstream facts change, return to the earliest affected step and issue a fresh review. Keep the old version. If any material test fails or lacks evidence, hold paid work. After all findings pass, the separate rehearsal, rights, quote and explicit approval requirements still apply.
