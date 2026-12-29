# Record a consequential fragment

Copy [Debris.json](Debris.json) into the current unit alongside its [continuity record](Continuity.md) and [cue sheet](Timing.md). The agent prepares these when useful. Use only the selected pieces that can be traced to a known endpoint. Keep a planned set separate from observations. The template is deliberately incomplete.

## Fields

| Field | What to enter |
|---|---|
| First seven fields | Copy all seven strings from the matching cue sheet. Use the same unit, picture, revision, basis and frame rate. |
| piece_id, event_id | Unique fragment or coherent group ID and the corresponding destruction event in the continuity record. A single event can release multiple pieces. |
| material, construction, drive | Use concrete, stone, metal, glass, earth, vegetation or other. Name the actual construction, support and launch behaviour. |
| release, rest | Whole local frames, inclusive and zero-based. Name the moment the piece separates and the first stable endpoint. For a catch, sticking or a secondary break, end the parent on that contact. |
| encounters | List only meaningful events in time order. Each needs frame, kind, target, outcome and evidence. Replace or remove the sample rows. Give the picture and frame, landmark or named review proof. |
| actor, read_frame, response_frame, response | Add these fields only for guard, body, miss and screen. Identify the performer, first available warning, start of the specific reaction and what changes. A dodge can precede closest approach. For contact record mechanical response separately from anticipation. |
| zone, excludes, next_move | The resting zone or endpoint, the list of route IDs made unavailable and the resulting change in action. Use an empty list for no exclusion. Carry size, orientation and map references in the evidence. |
| returns | Record the cue ID, witnessed zone, exclusions and evidence for every view of the parent event whose last frame is at or beyond rest, including the settling view. Use chronological order. Register later returns in the parent sheet as well. |

These are the accepted encounter and outcome pairs.

| Kind | Outcomes |
|---|---|
| guard | deflect, stop, shatter, stick, catch |
| body | deflect, stop, shatter, stick, continue |
| miss | clear |
| screen | obscure |
| ground | bounce, roll, slide, stop, stick, shatter |
| prop | deflect, stop, shatter, stick, continue |

End with a ground interaction followed by rest, or an explicit terminal outcome of stop, shatter, stick or catch. A separate chip or fragment gets a new ID. Use one stable endpoint per record. For changes of state, a moving carrier, unresolved timing, a fragment still aloft at the final frame or an obscured return, document the path manually. Never invent a landing. If a plant and the new exclusion occur within one cue at different times, distinguish them in the timed notes and split the cue for the affected interval. The checker treats plants listed on a resting view as loaded after rest.

## Run from the repository root

Use standard Python 3.9 or later and current unit paths. No network or provider call is made.

```sh
python3 -B studio/vfx/check_debris.py unit/Debris.json unit/Continuity.json unit/Cues.csv
python3 -B studio/vfx/check_debris.py unit/Debris.json unit/Continuity.json unit/Cues.csv --exit-state
python3 -B -m unittest discover -s studio/vfx -p 'test_*.py'
```

The command runs the existing continuity and cue checks first. It then checks the identity, event, named contact order, response timing, endpoint, return coverage and excluded plants of the selected pieces. It rejects missing evidence and unknown placeholders. On success, the second command prints a proposed state for the next layout. Have the director compare it to the last view before selecting which facts enter the next handoff. It is neither an approval nor a replacement handoff.

Scope is one picture and its declared destruction events. Unlisted pieces, omitted views, interactions between unrelated tracks and contradictions hidden in prose require manual review. Check the physical path against the picture, especially between sampled frames. Follow [Debris.md](Debris.md) for the full process.
