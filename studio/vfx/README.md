# Effects animation and compositing

Read the [studio workflow](../README.md), [handoff](../Handoff.md) and current brief. This is a method for the relevant shots of a production. The eight [roles](Roles.md) describe creative responsibilities. One person or model can cover several. Activate only what the shot needs. No additional generation, credit allocation or automatic approval follows from these notes.

## What to do first

Write what a viewer should be able to say after one silent viewing. Identify the one change they must see, the frame or pose that proves it and the detail effects must leave visible. If a clean performance already answers the question, keep it clean. Use a cue row for an important change, not every particle.

## Where the work fits

| Existing stage | Decision and owner | Record to carry |
|---|---|---|
| Research and combat design | Director checks ability rules, cost, reveal order and environmental consequences. Use the existing fight review where applicable. | Current facts, limits and review result |
| After design review, before boards | FX lead selects roles, establishes visual behaviour and distinguishes a physical power from illustrative marks. | [Design card](Design.md) for each recurring effect |
| Timed boards and layout | Action and layout show clear poses, contact, camera, changing surfaces and rough effect volumes. | Cut IDs, planned [cues](Timing.md), before and after map |
| Before a pilot | Director divides the work between the generated action and separate finishing. Record one uncertainty if testing is needed. | [Higgsfield brief](Higgsfield.md), protected detail and comparison |
| Selected take | Reviewer marks the first actual evidence and outgoing state on the trimmed picture. Check the adjacent angles. | Observed cues, discrepancy and corrective action |
| Before picture lock | Compositor integrates available layers or makes a local repair to the selected take. Review the result in sequence. | [Review](Review.md), composite version and revised state |
| Locked picture, sound and export | Editor transfers observed cue IDs to sound. Verify the encoded result at the intended size. | Picture version, checked joins, timing and director decision |

For a fight, keep the six existing criteria and verification sequence. A changed ability, outcome or route goes back through the affected research and design review. A local cosmetic adjustment needs the affected visual and timing checks. For a non-fight, omit combat fields and review only the relevant world, performance and image changes.

## When damage or an environmental reaction matters

Use [destruction physics and environmental continuity](Continuity.md) at layout and again on the selected edit. Fix the material, supports and available routes on a map. Show the first failure and the next collision. Carry the same damage and response into each returning angle. Check the next loaded foot or hand against what is still supported. The optional [state check](check_continuity.py) reads the current cues and [continuity record](Continuity.json).

For a moving fragment or altered route, use [debris and material response](Debris.md). Choose the construction before designing the break. Follow the important piece through contact or clearance to its final position. Give the next layout both the lost support and any new obstruction. The optional [fragment record](Debris-Record.md) checks these against the current cues.

## Choose where to make the effect

1. If removing it changes support, motion, reach, collision, a character’s knowledge or the next shot, include that behaviour in the boards and generated action.
2. If it only adds legibility, test it after selecting the take. Exact, brief accents can be timed more reliably on measured frames in an editor that supports them.
3. If it does both, generate the primary change and reserve the adjustable edges or light for finishing. Assign each task once. Avoid adding a second burst over an existing one.
4. If the model already delivered a readable result, keep it. Recheck at 1× before doing more work.

## Files and scope

Copy the [blank CSV](VFX-Cues.csv) into the current unit as needed. Use [the optional checker](check_cues.py) for structural mistakes. Record decisions in [Decision-Record.md](../Decision-Record.md) and transfer selected facts through the existing handoff. Keep examples, research cases and prior jobs out of the creative input. The [source study](Research.md) is reference reading, outside the production path.

The optional files do not change the handoff JSON, rehearsal player, canon tooling, review criteria or provider settings. The [content screen](../Content-Check.md) still applies to production handoffs and authored text. Each project supplies its own current assets, evidence and authorisations.
