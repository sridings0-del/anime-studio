# Cue sheet instructions

Start from [VFX-Cues.csv](VFX-Cues.csv). Each file describes one current picture or timed plan. Copy it into the project and keep separate files for planned and observed timings. Retain event IDs across revisions when the event is the same. Keep approved material intact.

## Fill one row per meaningful effect in one shot

| Field | Meaning |
|---|---|
| project_id, unit_id, revision, source_step | Current identity and step that produced this cue record |
| picture_id, basis, fps | Unique board or edit ID, planned or observed, measured or planned playback rate such as 24 or 24000/1001. One timebase per file. |
| event_id, cue_id, shot_id | Shared physical event, unique row and unique cut on the current timeline |
| role | impact, ability, environment, motion, secondary, destruction, atmosphere or compositing |
| method | base for embedded action, post for a separate finish, mixed for both. If mixed, state the division in action. |
| start, peak, end | First visible frame, most informative frame, last frame of this cue within the shot. All three are inclusive, zero-based and local to the unit. Peak can be the most useful proof of a state. |
| source, action | Exact origin or host and visible behaviour, with direction and result |
| protect, exit_state | What must stay visible or intentionally hidden, and the state the next moment inherits |
| carry_to | Optional cue_id if this effect continues directly in the next shot of this unit. Same event and role, first frame exactly one after this row ends. Use exit_state for a later return or another unit. |
| sound_id | Optional cross-reference to sound. Repeated IDs refer to the same sound event. Leave blank for a silent layer. |
| evidence | Planned panel or test reference for a plan. For an observation give the selected source and a frame or comparison record. Keep unresolved evidence in the decision record as HOLD. |

An onset or contact can occur before peak. Use first confirmed contact for a synchronous hit sound. If a held accent starts later, give the underlying contact its own row. A sustained rumble can span several shots.

## Timing and revisions

A range from frame 12 through 15 lasts four frames. At 24 fps its start is 0.500 s, and the exclusive end is 16 / 24 s. For a normal-speed edit with matching frame rates, add the unit’s first film frame to the local frame to obtain the film frame. For a simple head trim at the same rate, subtract the removed frames from the raw index first. Never subtract the trim again from a finished clip. Re-mark the actual picture after retiming, cadence conversion, blends or a new edit.

## Optional read-only structural check

Run from the repository root using standard Python 3.9 or later. Replace the example paths, frame count and identity with the current project values.

```sh
python3 studio/vfx/check_cues.py path/to/cues.csv --total-frames 192 --cuts A=0 B=48 C=120
python3 studio/vfx/check_cues.py path/to/cues.csv --expect PROJECT UNIT REV SOURCE PICTURE planned 24 --film-offset 480
```

The checker accepts overlapping roles in a shot and gaps without effects. It assumes a single timeline of hard cuts. For a dissolve use a separate transition shot. It tests identity consistency, fields, ranges, shot overlaps and explicitly linked continuations. Give --cuts with every shot and its start frame to verify exact boundaries. Without the cut list, the checker can only detect overlaps in the occupied ranges. It cannot infer a missing effect, verify evidence, check media, certify safety or grant a pass. The empty template intentionally has no valid records. Use the normal studio review and content check as well.
