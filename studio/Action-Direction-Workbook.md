# Directing an anime fight with AI

WhatIfWeMadeItLab • 27 December 2026 • Reusable planning and review sheets

Use this alongside the [existing production playbook](https://github.com/sridings0-del/anime-studio/blob/main/fight-production/README.md). These are suggested exercises derived from the accompanying research. They adapt published production examples to AI-assisted footage. The approved film stays unchanged.

For a fast start, give the next AI the director brief below, the relevant story bible, the current locked endpoint and the specific scene goal. Use only the sections that help with the present decision.

## 1. Copyable director brief

> Work as my episode director, action animator, layout artist and editor in separate passes. Plan on paper. Do not generate or submit media unless separately requested.
>
> Read the latest explicit decisions, project bible, character and location references and the last approved action. Clearly label facts, proposals and unknowns. Preserve the current cut. If an endpoint is unavailable, give a conditional plan and say what to verify before joining it.
>
> First, tell me what the audience believes at the start, which visible decision changes that belief, and what they should still misunderstand at the end. Give the opponent a plausible way to win.
>
> Write the exchange from a fixed, neutral viewpoint. For each beat identify the active threat, the opponent’s answer, what physically changes and what opportunity that creates. Include where weight is borne, the weapon hand, the contact or miss, the response in the other body, the effect on the environment and the transition into the next movement. Compare two solutions to the hardest reversal.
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
4. Write down what can be cheated for composition and what cannot. A distant rock might move if continuity permits. A ledge bearing someone’s weight, a weapon hand or a marked shoulder carries story information.
5. Remove the effects mentally. If the movement becomes incomprehensible, correct the physical staging before asking for surface detail.

## 4. Worked example for REN and MARA

The [project bible](https://github.com/sridings0-del/anime-studio/blob/main/ren-vs-mara/BIBLE.md) fixes the hand tag on MARA’s left shoulder. This staging assumes REN’s right hand carries the sword and his left hand is free. Verify against the actual incoming pose. The compass, blocking and timing are exercise choices. No new footage is implied.

**Dramatic goal.** MARA correctly reads a fast approach but misreads its objective. A first-time viewer can see the touch. A returning viewer understands why REN took the harder line.

**Two plausible ways to stage the pass**

| View | Advantage | Failure to look for |
|---|---|---|
| Low beside the road | Passing stripes and foreground speed make the burst feel dangerous. | REN’s torso may cover the touch. Use the angle for approach if that happens. |
| High from the southeast | An open lane separates the free hand, shoulder seam and weapon. | Too much height can flatten the faces. Keep her turning response visible. |

### Proposed eight-second board

The beat sheet and the PDF use the same local clock. The suggested audio is for editorial planning.

| Frames at 24 fps | Length | Picture | Sound and evidence |
|---|---:|---|---|
| 000–029 | 30 f | MARA emerges behind him. He sees her and launches over the counter. | The shadow contracts. Her missed attack motivates the leap. |
| 030–063 | 34 f | Wide profile. REN travels west to the inner wall. She turns west to track him. | The nearest stripe anchors the direction change. |
| 064–085 | 22 f | Foot plants on the interior. Hip and knee compress. The surface ripples at the sole. | One short glassy pressure sound. The foot stays fixed until release. |
| 086–111 | 26 f | REN drives east along MARA’s south side. Her daggers cover the sword line. | The launch sound stays behind him. His body gains on the camera. |
| 112–131 | 20 f | High southeast. His open left hand brushes her left shoulder around frame 124. | Brief cloth tick. She moves normally. There is no scoring blow. |
| 132–155 | 24 f | He clears her. She cuts the trailing image as his real body passes beyond reach. | A miss gets air. No hit or health graphic. |
| 156–191 | 36 f | A faint hourglass follows the seam. REN lands beyond her as she recovers. | Carry his landing into the shoulder view. Withhold the full power sound. |

### Draft prompt for a smaller test

This three-second excerpt uses exercise frames 096–167, so the proposed contact at 124 lands at local frame 28. Use the prompt only if the staging matches the approved assets. Match the attached fighter sheets, weapon sheets, interior setting and last pose by their verified IDs when available.

> Wordless original 2D action animation, real-time motion, one continuous high three-quarter view from the southeast. Inside the sealed Veil, the empty crossroads is muted grey. Both fighters and their weapons retain full colour. A fixed crossing stripe keeps the route clear. MARA faces west with two short black shadow daggers guarding the incoming sword. REN is already moving east past her anatomical left side. His right hand carries his katana clear of her. A dark purple outline and short trailing images follow his acceleration.
>
> Keep the camera steady through the pass. Leave clean grey space behind his open left hand. His palm meets the cloth on her left shoulder, compresses it briefly, then visibly separates. A faint purple hourglass stays on that seam. MARA turns at ordinary speed and cuts through the trailing image. REN’s real body clears her to the east. Let her shoulder remain visible as the fabric settles. The hand touch causes no damage. Reserve the bright flare and slowing rings for the later scene. No dialogue, music, labels or health graphics.

The test keeps a single camera across three planned views to isolate the hand contact. If it fails, check whether contact occurred behind an obstruction or never occurred. Adjusting the camera solves only the first problem.

### Payoff check in Scene 5

Use the same shoulder and katana symbol. After the staged stumble, MARA uses REN’s own shadow. Only then do the mark and sword symbol flare together. Keep a loose particle or other established independent movement in frame at normal speed while her wrist advances less and less. Her bright purple outline and ripple rings distinguish deceleration from the earlier dark trail. The decisive hit, zero HP and lifting Veil follow in order. The city returns to full colour, sound comes back and the mark clears.

## 5. Review without explaining the trick

Show a fresh viewer the passage once at 1×, muted. Ask open questions before mentioning your preferred interpretation.

- Who had the advantage at the beginning and what changed it?
- What did each fighter try to do? What did the other person expect?
- Where did the movement start and end? What made the direction change?
- Which detail would you look at on a second viewing?

Record their first answer verbatim. For the Scene 4 test, noticing the touch is a success. Predicting the precise later slowdown is not required. After Scene 5, ask which earlier moment made the finish possible.

| Review pass | Record | Typical fix |
|---|---|---|
| 1× silent | First misunderstood decision, missed contact or lost landmark | Change the board, cut or blocking. |
| Frame inspection | First bad frame, last good frame, support, silhouette, timing, contact, recoil | Repair only the affected range or choose a compatible take. |
| Audio alone | Can you tell a miss from a block, a body impact and a landing? | Change the material, rhythm or space around the transient. |
| Full mix | Is the most important sound clear at phone volume without swallowing the score? | Move or thin the competing musical phrase. |
| Sequence context | Do damage, energy, props, HP, light and screen direction survive both joins? | Match to the preceding and following cuts. |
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

## 6. Research anchors

- [Association of Japanese Animations production manual](https://aja.gr.jp/download/%E3%82%A2%E3%83%8B%E3%83%A1%E3%82%B7%E3%83%AA%E3%83%BC%E3%82%BA%E5%88%B6%E4%BD%9C%E3%81%AB%E3%81%8A%E3%81%91%E3%82%8B-%E5%88%B6%E4%BD%9C%E9%80%B2%E8%A1%8C%E3%81%AE%E3%83%9E%E3%83%8B%E3%83%A5%E3%82%A2) covers the industry handoffs, especially pp. 35–49.
- [Benjamin Faure’s interview](https://fullfrontal.moe/mappa-benjamin-faure/) explains how an animator adds resistance and timing to a brief board.
- [Attack on Titan layout breakdown](https://cgworld.jp/article/202407-shingeki2.html) documents moving backgrounds, depth guides and the orbit around an active exchange.
- [Jujutsu Kaisen 0 effects study](https://cgworld.jp/article/202203-jujutsukaisen02.html) shows how directed creature motion, density and surface effects interact.
- [Chainsaw Man photography](https://cgworld.jp/article/202303-chainsawman3.html) shows temporary passes and final colour treatment.
- [Existing production evidence](https://github.com/sridings0-del/anime-studio/blob/main/fight-production/06-LESSONS-AND-SOURCES.md) distinguishes earlier observations from proposed tests.

