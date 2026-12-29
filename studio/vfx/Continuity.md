# Destruction physics and environmental continuity

Use this pass when a surface fails, an object shifts, the environment reacts or a route changes. Start after the applicable [design review](../Combat-Design-Review.md). Reuse the current [design card](Design.md), [cue sheet](Timing.md) and [decision record](../Decision-Record.md). The director sets the rule, layout places it, destruction animates the failure, environmental FX carries the response and compositing checks the join. One person can do all five.

## First decide what the audience must see

Finish this sentence in the current unit. **When ___ pushes ___ at ___, ___ gives way, ___ stays attached and the next move has to change because ___.** If the material stays intact, say what moves and how it recovers. Decide whether a power changes ordinary gravity, time, strength or recovery. Get that exception from the current brief.

Make one before-and-after plan and a side elevation for a difficult fall. Label fixed landmarks in world space, the material axis, support points, contact patch, height to the next surface and camera sides. Mark protected poses, usable landing areas and unavailable ground. Distinguish observed scale, estimates and unknowns. Use a second landmark or the vanishing lines to check orientation. A single point tracks translation only.

| Moment to draw | Evidence to keep | Reason to revise |
|---|---|---|
| Last intact pose | Load, force direction, points still supported, relevant wet or weakened areas | A hidden gap or moving anchor has already appeared |
| First change | Source meets the material or the ability reaches it under its own rules | Debris anticipates its cause or a flash substitutes for contact |
| Loss of support | Exact failure path, retained edge, free end, occupied volume and clear route | The wrong section moves or a body relies on lost support |
| Secondary contact | First crossing of another surface, response origin and delay | Spray or dust begins before the collision that should drive it |
| End pose and return | Fragments, stains, displaced material, support map and next choice | A cut restores the surface, moves debris or repeats the response |

## Animate the main mass first

Use a continuous neutral view before cutting it into angles. Test an untextured silhouette at normal speed with embellishments muted. View the main displacement from the side if foreshortening hides it. Choose the smallest number of moving pieces that makes the consequence clear.

| Material or action | Select a plausible failure for this construction | Follow-through to carry |
|---|---|---|
| Timber or laminated surface | Mark grain, joint and fixings. Specify a split along fibres, a break across them or a joint pull-out. Show which segment moved. | Place torn fibres on the matching faces. Keep a surviving hinge fixed. A severed piece travels freely. |
| Tile, masonry or concrete | Mark seams and load-bearing areas. Draw the first local chip and the next unsupported mass separately. | Fit the major fragments back into the original silhouette in the plan. Keep large pieces where they land and use dust to reveal their path. |
| Flexible metal, cable or fabric | Choose bend, tear, buckle, slack or release from a fastener. Check both endpoints under load. | Keep permanent bends, tension changes and rebound distinct. A released end inherits its motion. |
| Soil, water or vegetation | Decide whether the source strikes, drags, pushes through or exposes a continuing supply. Mark depth and direction. | Leave ruts and displaced banks. Track wakes, wet marks and bent stems. Move the free tips after the loaded section. |

1. **Track the centre of mass and endpoints.** For a retained part, draw an arc about the fixed joint. The free end covers more distance. For a release, continue the previous velocity, spin and gravity from that pose. A second failure needs its own cause.
2. **Time the collision.** Use the current timebase. For a rough unpowered drop with negligible drag, downwards positive, plot displacement as `v0 × t + 0.5 × g × t²`. For a straight piece turning down from horizontal, plot tip depth as `length × sin(angle)`. Choose one model for each interval. Record the first surface crossing, any concealed travel and the first visible response separately. Use measured units or mark the estimate. Artistic timing must still preserve cause and order.
3. **Resolve contact.** Set what stops, slides, rebounds or submerges. Show the speed change at resistance. Follow important fragments through the next collision, occlusion or rest. Give each a landing area and retain it on return. Use small chips and fine dust last. Keep the source and the performer readable.
4. **Carry one clock through every angle.** A brief impulse has one rise, crest and decay. Dissipate by breaking broad sheets into smaller drops, or a dense puff into drifting wisps. A newly exposed flow may continue until its supply changes. A fresh burst needs a fresh cause. Overlapping waves, gusts or oscillations need their own trajectories. Never restart them merely because the camera cuts.
5. **Integrate the image.** Hold the correct foreground mattes over debris, match texture, depth, shadows, reflections and exposure to the plate, then restore local rain or haze. Test for an old fragment, a duplicate tip or a frozen edge behind a moving object. Keep any light tied to its emitter.

If a piece can hit, screen or redirect a performer, follow the [material and debris pass](Debris.md). Track the piece independently of the surface that released it. Check the new exclusion zone as well as the original damage.

## Hand off the exact state

Record the last visible frame, first returning frame and first frame that proves the consequence. For an uninterrupted cut inspect both sides and a few frames either way. For elapsed time, occlusion or a skipped view, advance the motion over the gap and check the first reappearance. Use the world map to reproject the same damage, including its negative space. A reverse angle can swap screen sides.

| Carry between views | Outgoing proof | Incoming proof | Next action |
|---|---|---|---|
| Anchor and object ID, orientation, missing outline, remaining supports | Frame and pose | Frame and matching feature | Which step, grip or route is still legal |
| Major debris, source and phase, flow or wind, wetness and shadows | Frame and travel direction | Frame and continued motion | New cause if any, remaining visibility |
| Performer and equipment in front or behind | Contacts and occlusion | Same grip, safe landing, clearance | First decision forced by the change |

For a later unit, put those facts and the verified incoming reference into its [handoff](../Handoff.md). Keep a clean source, before-and-after stills and an annotated comparison in the current project. Supply only the necessary camera, cause, response and inherited state to [Anime Studio](Higgsfield.md).

## Optional check of declared states

Use [Continuity.json](Continuity.json) alongside a **separate** copy of [VFX-Cues.csv](VFX-Cues.csv) for each planned or observed picture. The agent prepares both. A small extract can contain only the events under review. Keep both sides of every included join. The blank template deliberately fails until filled.

- Copy the seven identity strings exactly, including fps. Use an integer frame count and an ordered list of all cuts such as `["A=0","B=32"]`. Use inclusive local frames starting at zero.
- Keep one track per physical event. Delete unused template entries. Give different phenomena separate event IDs and use `after` for a dependency on an earlier track. Leave it empty for a root. Name the cause, supply its frame and document hidden or estimated contacts in the cue evidence. The first visible change of a parent must precede or coincide with the dependent cause in this model.
- Set the required world anchor once. For damage, set the required fracture path, residual attachment and blocked zones from the current design. Use consistent, case-sensitive IDs. Give a free piece an explicit released state. For a second failure start a new event with its own support constraint. Never rewrite the requirement just to match the result.
- Add one state per included destruction or environment cue in time order. Use the actual anchor and, for damage, the witnessed failure path, remaining attachment, unavailable zones and support zones used after failure. An empty plants list means no loaded contact in view. Flag missing proof as unknown and hold it for review. For continuing events use the [carry rule](Timing.md) at adjacent cuts. Record later returns as new rows without an adjacent link.
- Mark phases at the cue’s start, most informative frame and end. The field `peak` denotes the phase at the CSV peak frame. Repeated and skipped phases are allowed in forward order. After a settle the damage remains. A new impulse gets a separate cause, event and evidence.

| Kind | Cue role | Permitted progression |
|---|---|---|
| damage | destruction | yielding → failed → settling → settled |
| impulse | environment | rising → crest → falling → settled |
| flow | environment | starting → flowing → ebbing → stopped |

From the repository root, use standard Python 3.9 or later. Substitute the current paths.

```sh
python3 studio/vfx/check_continuity.py unit/Continuity.json unit/Cues.csv
python3 -B -m unittest discover -s studio/vfx -p 'test_continuity.py'
```

The checker first runs the cue checks. It compares the declared samples, dependencies, coverage and zone IDs. It cannot watch frames, verify the map, infer omitted events, validate the chosen physics or judge a new cause. Check each actual shot, including motion between samples, by eye. Use manual review for overlapping time, repeated oscillation and other behaviours outside this model. Always compare the current brief to both the plan and observation.

**Decision.** HOLD missing evidence. REWORK a demonstrated contradiction from its first bad frame. Retain good acting, timing and sound where possible. Route a change of power, move or outcome back to the affected design review. Recheck the encoded join, sound synchronisation, content screen and next action before any lock. No automated result authorises generation, spend, picture lock or publication.
