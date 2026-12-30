> Use only the [current handoff](../studio/Handoff.md). The [studio framework](../studio/README.md) governs every production step. Apply these action methods only where the current scope calls for them.

# 04 — Continuity and quality control

## Verify each decision against the story

For a researched fight, take a copy of 07-Review.md from the [current research pack](../studio/Character-Research.md). Check each change in tactics against the acting fighter’s motive, condition, equipment, ability variant and personal knowledge at that instant. Mark the first frame a new cue could reach the responder. If an edit removes the discovery, repair the cue or revise the response. Track what the audience knows separately. Check the proposed exit against the next protected event or authorised departure.

Check [body mechanics](Mechanics.md) against a fixed reference. Catch sliding supports, changing limb length, a false intersection in depth, contact effects on an empty lane and an immediate counter from an occupied stance. Verify both recovery clocks across the join. The [optional sample check](check_mechanics.py) can flag timing and world-space conflicts.

For [a sustained contact](Contact.md), stop on the last clear frame before overlap, the most obscured drawing and the first clear frame afterwards. Trace all four hands back to their shoulders. Check each open grip, trapped arm, posting hand, release and new footfall. Use the [contact review](Contact-Review.html) to compare declared states on matching frames. Verify them on the selected images. A cut through a clinch cannot restore a hand or erase a landing delay.

Review [evasive movement](Evasion.md) at 1× muted. Trace the old route, first departure, nearest edge and separation through the cut. Check neighbouring surfaces and loose material. Tally a graze once, separately from clean misses and solid hits. Verify the cost, next support, available hand and next credible threat. Flag repeated returns to neutral or a counter that uses an occupied limb.

Check [movement identity](Movement.md) at the first defence, failed follow-up and final reset. Hide appearance and sound cues in a test copy. Ask which performer moved and why. Compare the real gap between attempts with the plan, then verify the lead, guard and unfinished motion at the join. Record an untested reading as unknown.

For [physical deterioration](Condition.md), compare the last supported effort, next usable frame, breath, restricted side and effect reach across each join. Check the event that bought any recovery. The [optional condition check](check_condition.py) replays a written cut against its tactical and acting evidence.

For [emotional continuity](Psychology.md), compare the last readable eyeline, breath, hand tension, goal and tactical cost with the next entry. Test the decision muted at 1×. The [optional performance check](check_psychology.py) compares timing, state and rival access with the tactical record.

For [adaptive tactics](Adaptation.md), log each fighter’s last supported belief and the moment it changes. Check what survives the trim. Test a refusal or unchanged response from the same pose. Use the [optional checker](check_adaptation.py) to compare clue timing, trap order and exit states.

For [dynamic battlefield choreography](Battlefield.md), trace each decisive change to the next tactical choice. Compare the original and altered routes. Match any reused fragment to its previous endpoint and new impulse. Use the [optional timeline check](check_battlefield.py) when the timing overlaps.

## Maintain a scene state ledger

For an explicit continuation, record the verified same-project source, timecode, cut version and orientation. Otherwise start from the supplied opening. Record the end state after every shot:

- **Character:** exact design, left/right weapon hands, stance, planted foot, gaze, pose, relative positions, injury, torn fabric, visible markings, health/fatigue when part of story.
- **Prop:** location, number, orientation and damage; which hand holds each; mount/fitting, fracture or knocked-out piece; never respawn destroyed props.
- **Environment:** world orientation, reference map and camera axis, terrain topology, persistent marks, doors/gates/water flow, lighting, background people allowed/not allowed.
- **Ability:** charge, target, activation condition, visual state, expiry, revealed vs secret; power limits and later payoff.
- **Edit:** outgoing motion vector, camera angle and shot scale, exact cut time, audio bridge, next incoming pose.

Build one arena from multiple viewpoints, not unrelated backgrounds. Reuse consistent vistas (overhead for map, wider view, two or more reverse angles and close landmark references). Place landmarks on a world map; ensure each fixed landmark appears in the right relation to both characters from every angle. Make damage persistent.

## Evaluate the actual take

1. Watch the whole clip once at **1×, muted** to judge direction, agency, pace and whether the story reads without audio. Then inspect decisive beats frame by frame. Compare visual identity with locked refs throughout, not only thumbnails.
2. Record distinct offensive attempts, meaningful defences, landed hits, misses buying space, changes of initiative, ability payoffs and intentional pauses. Tally timestamps. A camera cut, movement alone or multiple views of one strike isn't an extra attack.
3. Measure dead-time windows, longest static blade lock/posing, action density across segments, proportion of repeated angle, actual duration, opening/ending pose and dropped or inverted beats. Check if “fast” sections are fast because bodies act, not because camera shake or global retime.
4. Test the replay clue: can a first-time viewer identify the initial cue, see the same cue repeated, tell why the response changed and identify the consequence? If not, reblock the cue or shorten unrelated moves.
5. Inspect continuity: correct character identity, weapon count/hands, feet, limbs, silhouette, costume/colour, damage, world landmarks, unshown side flips, opposing eyelines, pose/trajectory mismatch, unwanted extras, text/artefacts, flash frames. Reject impossible jumps as appropriate. Check no fabricated attack/regenerated terrain overrides the story.
6. Watch with sound. Does the contact sound match the first actual frame of impact? Does the reaction follow it? Can the important cue be heard on phone speakers? Audio should reinforce the fight, not conceal weak animation.

Use the [FX review](../studio/vfx/Review.md) on relevant cuts before picture lock. Match planned cues to actual contacts, compare both joins and preserve the selected source.

### Triage

| Evidence in output | First adjustment |
|---|---|
| Too few readable attacks, multiple seconds of idle poses | Replace reset/travel with an answer on recovery. Use distinct actions rather than “flurry”. Re-cut dead air or split/rerender failed exchange. |
| Unchanged threats in a faster edit | Faster playback is not more choreography. Fix physical sequence and camera. |
| Orbit/camera creates speed but fighters are locked | Move bodies/strike during orbit or shorten it; cut to meaningful contact. |
| All side-on or abrupt side flips | Change angle for information; show pass or reset axis visibly. |
| Feint looks like two genuine attacks | Repeat the visible cue and omit expected limb extension; show defender reacting early. Split at known repeated cue. |
| Impact unreadable | Stable framing of point of contact, supporting foot, recoil and material response; simplify FX. |
| Ability looks like global slow motion | Show affected/unaffected elements moving simultaneously. |
| Face/outfit/weapon/landmark drift | Clarify exact reference and lock details. Replace only failed shot; keep approved footage. |
| Noise/no voice desired | Isolate/remove native audio; mix authorised effects; choose explicit no dialogue/no music. |
| Visual continuity jump between segments | Inspect exact last frames and first frames; trim overlap or create matched continuation. |

## Edit and lock

Preserve the original. Compare at 1×. Use speed changes as diagnostic tests only when motivated by this material.

Measure delivered frame count, duration and actual fps; output can be shorter than requested. Plan continuation from measured duration and account for trims and transitions; do not stretch or pad indiscriminately to hit target. Endpoints must meet on continuing movement. Use compatible frames from takes if a splice improves clarity; keep direction, expression, hand, scene damage and grade matched. Label raw, pilot, retime, comparison, approved, final versions; only replace locked cut with director approval.

Record model and settings, prompt revision, reference order, requested vs delivered duration, price approved/spent/refunded, actual quality findings and chosen edits. A failed moderation job is not a creative result. A rehearsal (simplified 3D/animatic) is not finished anime.

### Optional diegetic graphics (project-specific)

Only introduce graphics when the current brief calls for them. Keep them editable, track their stated trigger and verify the timing, position and state across cuts. Keep faces, actions and contacts readable.
