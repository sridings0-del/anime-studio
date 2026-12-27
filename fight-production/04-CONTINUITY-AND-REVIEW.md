# 04 — Continuity and quality control

## Maintain a scene state ledger

Before writing or generating any sequence, record the prior locked frame/timecode, source cut version and orientation. Record the end state after every shot:

- **Character:** exact design, left/right weapon hands, stance, planted foot, gaze, pose, relative positions, injury, torn fabric, visible markings, health/fatigue when part of story.
- **Prop:** location, number, orientation and damage; which hand holds each; mount/fitting, fracture or knocked-out piece; never respawn destroyed props.
- **Environment:** world orientation, reference map and camera axis, terrain topology, persistent marks, doors/gates/water flow, lighting, background people allowed/not allowed.
- **Ability:** charge, target, activation condition, visual state, expiry, revealed vs secret; power limits and later payoff.
- **Edit:** outgoing motion vector, camera angle and shot scale, exact cut time, audio bridge, next incoming pose.

Build one arena from multiple viewpoints, not unrelated backgrounds. Reuse consistent vistas (overhead for map, wider view, two or more reverse angles and close landmark references). Place landmarks on a world map; ensure the dry cap/kerb/gate/pipe etc. appears in the right relation to both characters from every angle. Make damage persistent.

## Evaluate the actual take

1. Watch the whole clip once at **1×, muted** to judge direction, agency, pace and whether the story reads without audio. Then inspect decisive beats frame by frame. Compare visual identity with locked refs throughout, not only thumbnails.
2. Record distinct offensive attempts, meaningful defences, landed hits, misses buying space, changes of initiative, ability payoffs and intentional pauses. Tally timestamps. A camera cut, movement alone or multiple views of one strike isn't an extra attack.
3. Measure dead-time windows, longest static blade lock/posing, action density across segments, proportion of repeated angle, actual duration, opening/ending pose and dropped or inverted beats. Check if “fast” sections are fast because bodies act, not because camera shake or global retime.
4. Test the replay clue: can a first-time viewer identify the initial cue, see the same cue repeated, tell why the response changed and identify the consequence? If not, reblock the cue or shorten unrelated moves.
5. Inspect continuity: correct character identity, weapon count/hands, feet, limbs, silhouette, costume/colour, damage, world landmarks, unshown side flips, opposing eyelines, pose/trajectory mismatch, unwanted extras, text/artefacts, flash frames. Reject impossible jumps as appropriate. Check no fabricated attack/regenerated terrain overrides the story.
6. Watch with sound. Does the contact sound match the first actual frame of impact? Does the reaction follow it? Can the important cue be heard on phone speakers? Audio should reinforce the fight, not conceal weak animation.

### Triage

| Evidence in output | First adjustment |
|---|---|
| Too few readable attacks, multiple seconds of idle poses | Replace reset/travel with an answer on recovery. Use distinct actions rather than “flurry”. Re-cut dead air or split/rerender failed exchange. |
| Same seven threats in a faster edit | Faster playback is not more choreography. Fix physical sequence and camera. |
| Orbit/camera creates speed but fighters are locked | Move bodies/strike during orbit or shorten it; cut to meaningful contact. |
| All side-on or abrupt side flips | Change angle for information; show pass or reset axis visibly. |
| Feint looks like two genuine attacks | Repeat the visible cue and omit expected limb extension; show defender reacting early. Split at known repeated cue. |
| Impact unreadable | Stable framing of point of contact, supporting foot, recoil and material response; simplify FX. |
| Ability looks like global slow motion | Show affected/unaffected elements moving simultaneously. |
| Face/outfit/weapon/landmark drift | Clarify exact reference and lock details. Replace only failed shot; keep approved footage. |
| Noise/no voice desired | Isolate/remove native audio; mix authorised effects; choose explicit no dialogue/no music. |
| Visual continuity jump between segments | Inspect exact last frames and first frames; trim overlap or create matched continuation. |

## Edit and lock

Keep original untouched. Compare approved shots at 1×; alternate 1.5× and 1.75× tests can diagnose motion spacing with no new generation, but don't default a whole production to an accelerated playback. For a 25 s segment these produce about 16.7 s and 14.3 s respectively. The Third Ripple selected 1.5× for a pacing test, but its assembled film later locked at original speed. Treat those choices as specific to that stage.

Measure delivered frame count, duration and actual fps; output can be shorter than requested. Plan continuation from measured duration and account for trims and transitions; do not stretch or pad indiscriminately to hit target. Endpoints must meet on continuing movement. Use compatible frames from takes if a splice improves clarity; keep direction, expression, hand, scene damage and grade matched. Label raw, pilot, retime, comparison, approved, final versions; only replace locked cut with director approval.

Record model and settings, prompt revision, reference order, requested vs delivered duration, price approved/spent/refunded, actual quality findings and chosen edits. A failed moderation job is not a creative result. A rehearsal (simplified 3D/animatic) is not finished anime.

### Optional diegetic graphics (project-specific)

Only if story design calls for it, render a clean plate then add an editable HP indicator or other UI in post; do not rely on generated text or pretend it applies to all anime. Track damage in a ledger; trigger a correctly tracked pop-up near the struck character on an actual landed hit. Blocks/dodges do not subtract, rapid combos can accumulate into one update, critical hits get a stronger accent. Keep it off faces, weapons and contact. Preserve frame rate and audio; verify all states including low health and defeat. REN/MARA's Veil watch/HP system is a project rule, not a generic requirement.
