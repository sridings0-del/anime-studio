# Directing an anime fight with AI

WhatIfWeMadeItLab • 27 December 2026 • Reusable planning and review sheets

Use only for action specified by the [current handoff](Handoff.md). Select the relevant sections, supply only authorised current inputs, and mark the rest unknown or out of scope.

## 1. Copyable director brief

> Work as my episode director, action animator, layout artist and editor in separate passes. Plan on paper. Do not generate or submit media unless separately requested.
>
> Read only explicit decisions and matching references supplied in this handoff. Clearly label facts, proposals and unknowns. Preserve the current cut. If an endpoint is unavailable, give a conditional plan and say what to verify before joining it.
>
> First, tell me what the audience believes at the start, which visible decision changes that belief, and what they should still misunderstand at the end. Give the opponent a plausible way to win.
>
> Write the exchange from a fixed, neutral viewpoint. For each beat identify the active threat, the opponent’s answer, what physically changes and what opportunity that creates. Include where weight is borne, the weapon hand, the contact or miss, the response in the other body, the effect on the environment and the transition into the next movement. Compare two solutions to the hardest reversal.
>
> Before turning the physical plan into shots, complete the [Combat Design Review](Combat-Design-Review.md) on the current research. Release the plan only when every criterion passes. Recheck the six findings against the timed result.
>
> Map fixed landmarks, light direction, entrances, travel, shadows and the camera side. Plan the decisive shot around what must be visible. Show the ordinary rule before the exception. If an ability affects one object or person, identify a simultaneous unaffected reference.
>
> Return a short numbered shot list with local timing, the reason for each cut, the camera’s starting position and path, the visible evidence, the intended sound and the end state. Mark any side change. Give me one shot I can remove without losing the story and explain why, or explain why each remaining shot is essential.
>
> Select the most uncertain action. Give me a compact prompt for that passage, exact reference mapping if available, a simpler alternate view, a split point that preserves contact, and a clear pass/fail test. Separate desired timing from what a video model can actually guarantee. Keep production notes and analysis outside the prompt.
>
> When reviewing footage, report only what can be seen or heard. Watch first at normal speed without sound. Identify the first frame or interval where the intended reading fails. Recommend the smallest correction and specify what must remain untouched. If there is no footage, return a test plan and leave observed results blank.

## 2. Episode and scene brief

| Decision | Complete before writing the shots |
|---|---|
| Story | What is at stake if the fighter hesitates? What changes even if nobody lands a blow? |
| Audience | What should a new viewer know now, suspect incorrectly, and recognise on replay? |
| Acting | What does each fighter notice? Which eye, shoulder, foot or grip change shows the decision? |
| Style | How do they differ in range, shape, rhythm, recovery, risk tolerance and preferred escape? |
| Reversal | Which earlier success becomes a liability? Who recognises it and what does the counter cost? |
| Ending | What physical and emotional state must the next scene inherit? |
| Production | Which shot carries the most risk? Which can be a held drawing, repeat view or simple insert? |
| Sound | What should be audible before the action? Which sound should disappear at the turn? |

### Plan a technique the audience can understand

| Question | Write one visible answer |
|---|---|
| Normal behaviour | What does this surface, weapon or movement do before the power appears? |
| Trigger | What specific action starts the effect? Which earlier condition makes it legal? |
| Scope | What changes, what remains ordinary, and what is outside its reach? |
| Shape | What identifies the effect in silhouette, at phone size and without colour? |
| Timing | What moves first, what follows and what persists when the actor leaves? |
| Interaction | What can block, redirect, absorb or reveal it? Which parts can another fighter exploit? |
| Cost | What is spent or risked? Preserve powers that have no visible physical strain. |
| Sound | Which signature anticipates it, which sound proves it happened and when does that sound stop? |
| Reveal | Who understands the rule now? Who misunderstands it? What one image later proves the truth? |
| Expiry | Which changes persist and what event clears them? |

## 3. One record per difficult cut

Copy this block for a shot where a mistake could change the story. Shorten it for routine coverage.

```text
Project / scene / cut / revision     ____
Status and evidence                  proposed | observed | approved
Source of the incoming state         file, revision, frame or conditional assumption
Timebase and local range             fps, first frame, last frame inclusive
Full-film position if known          ____
Reason to cut now                    ____
Audience belief before / after       ____ / ____
World space                          anchors, light, camera side, travel, sightline
Body and object state                stance, support, hand, count, damage, power
Pose A / commitment                  ____
Pose B / contact or closest miss     ____
Pose C / changed path or balance     ____
Pose D / next threat already moving  ____
Layers from near to far              foreground, bodies, interaction, set, distance
Camera                               height, distance, aim, travel, reason to settle
FX if relevant                       cue ID, protected detail, primary change, finish, persistence
Where eyes should land               entry, decision, exit
Sound and silence                    approach, contact, consequence, carry-over
What must remain ordinary            ____
Outgoing state                       positions, velocities, hands, damage, knowledge
Chosen visual references             ID, view, what this image controls
Most important risk                  ____
Pass at normal speed if              ____
Smallest fix and protected material  ____
```

**Timing convention.** With inclusive zero-based frames, duration in seconds equals (last frame − first frame + 1) ÷ fps. Keep the start of a frame distinct from the end of a range. Recalculate cues from the selected edit whenever a take is trimmed.

### Layout review

1. Establish two asymmetric landmarks. Mark the line of travel and both sets of feet. Identify which side of each body faces the camera.
2. Compare a neutral view against one purposeful alternative. Draw the sightline from the camera to the exact meeting point. Check foreground hands, faces and clothing for overlap.
3. Check near, middle and far motion. A close foreground object can advertise speed. One distant landmark should stay recognisable. The moving camera must reveal the new relationship before the next cut.
4. Write down what can be cheated for composition and what cannot. Preserve any point of support, contact or story-critical design detail.
5. Remove the effects mentally. If the movement becomes incomprehensible, correct the physical staging before asking for surface detail.

## 4. Test the critical moment

Write a baseline and an alternative using the same current inputs. Change only one choice. Identify the exact event the audience must register, the last frame before it, the first evidence of it and the consequence. Compare unobstructed movement against the proposed cut. Record which change caused the failure and what remains uncertain.

## 5. Review without explaining the trick

Show a fresh viewer the passage once at 1×, muted. Ask open questions before mentioning your preferred interpretation.

- Who had the advantage at the beginning and what changed it?
- What did each fighter try to do? What did the other person expect?
- Where did the movement start and end? What made the direction change?
- Which detail would you look at on a second viewing?

Record their first answer verbatim. Compare the immediate understanding and the later interpretation against the current brief.

| Review pass | Record | Typical fix |
|---|---|---|
| 1× silent | First misunderstood decision, missed contact or lost landmark | Change the board, cut or blocking. |
| Frame inspection | First bad frame, last good frame, support, silhouette, timing, contact, recoil | Repair only the affected range or choose a compatible take. |
| Audio alone | Can you tell a miss from a block, a body impact and a landing? | Change the material, rhythm or space around the transient. |
| Full mix | Is the most important sound clear at phone volume without swallowing the score? | Move or thin the competing musical phrase. |
| Sequence context | Do damage, energy, props, state, light and screen direction survive both joins? | Match to the preceding and following cuts. |
| Export | Correct duration, actual frame rate, sync, captions, graphics, levels, flash review, credits and final playback | Fix the source, re-export and watch the delivered file. |

**Retake note to copy**

```text
Cut and revision      ____
Observed at            frame or range, local and full-film when known
Evidence               what the viewer actually saw or heard
Story consequence      what they now believe incorrectly
Preserve               specific frames, pose, direction or audio
Correction             one change at the earliest responsible stage
Verification           what must read at normal speed
Result                 open | improved | passed | rejected
```
