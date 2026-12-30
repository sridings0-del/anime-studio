# Dynamic battlefield choreography

[Choreography](01-CHOREOGRAPHY.md) · [FX and compositing](../studio/vfx/README.md) · [Blank record](Battlefield.json)

Use this pass when a fighter deliberately changes the arena or when damage changes the next decision. Skip it for decorative debris. Work from the current [handoff](../studio/Handoff.md) and fighter cards. Keep the work in that unit. The director or agent prepares the notes.

**Write the second use first.** If a floor collapses, decide who will have to shorten a stride, give up a route or spend an ability. Then stage the action that breaks it. Replay the exchange with the floor intact. If every move still works for the same reason, reconsider the change or treat it as background action.

For a [contested turn or throw](Contact.md), locate the searching foot and the possible landing on the updated map. Test the catch step against remaining ground. Carry any displacement, debris or lost support into both fighters’ next choices.

For [defensive footwork](Evasion.md), mark both the escape lane and the place the foot must arrive. Test them against the updated debris, safe ground, sightlines and moving hazards. If a miss still wins the centre, start the next attack from there.

## Place the work in the pipeline

1. **After research, during the timed proposal**, list what each fighter can reach, see and afford before and after the change. Give both a credible way to benefit. Feed the chosen exchange into the existing [Combat Design Review](../studio/Combat-Design-Review.md), particularly intelligence, escalation and environmental consequences.
2. **After the verified pass**, draw the neutral blocking and the changed map. Coordinate the [material response](../studio/vfx/Debris.md) and its [continuity](../studio/vfx/Continuity.md) with the movement. Settle the hardest contact before choosing a camera.
3. **At layout**, time the first available clue, commitment, contact or miss, recovery and the opponent’s reply. Tie decisive results to the [cue sheet](../studio/vfx/Timing.md). Use the optional record below for overlapping actions or reused fragments.
4. **At review**, compare the selected picture to the proposal, replay both joins and recheck all six findings. Return only verified changes, current unresolved questions and the evidence for the next unit in its [decision record](../studio/Decision-Record.md). Route a changed move, power, outcome or reveal back through the affected review.

## Give the fighters different reasons to change

For each decisive beat write one line in ordinary language.

> [Actor] sees [clue] and gives up [option] to change [specific object or lane]. [Opponent] can now [answer] because [new state]. That forces [observable change to range, guard, rhythm or route].

Separate **what the audience sees**, **what each fighter knows** and **what is physically possible**. A floor plan gives the director knowledge that a fighter behind cover may lack. Show a sound, sightline or earlier lesson if that fighter anticipates the change. Test an answer that beats the preferred finish.

| Intention | Evidence in the drawing | Answer and price |
|---|---|---|
| Destroy cover | Establish a stopped attack, show which support gives, then repeat the line from a comparable angle. | The defender steps through the new gap before the attacker recovers. Both lose shelter. |
| Weaponise a loose piece | Establish the piece’s size and landing. Show available hand or foot, wind-up, impulse, path and endpoint. | Step inside the swing, turn it with a guard or let it pass. A pickup costs time and occupies a hand. |
| Force a guard or bait a response | Show the apparent threat first. Move into the lane the guard leaves open while the defender is committed. | The defender can ignore a harmless decoy. Establish why guarding is rational. |
| Deny space or redirect a rush | Map the blocked landing, narrowing corridor or unstable support and the one usable exit. | Switch lead foot, shorten the combination or take a costlier route. Prove there is room. |
| Exploit obscuration | Establish both sightlines before dust, spray or falling leaves intervene. | A fighter can follow known momentum or a sound. A hidden target requires new evidence before precise tracking. |
| Turn a defence into an attack | Track the same object through catch, rest or deflection. Show a new driver if the trajectory changes. | The original attacker recognises the return and must abandon an earlier plan. |

### Fit the tactic to the construction

Choose from the current location. Preserve the specific material, supports and scale in [the debris plan](../studio/vfx/Debris.md). These are staging options. Verify the proposed change against character limits and the local construction.

| Material and condition | Change the decision | Keep in the next view |
|---|---|---|
| Reinforced concrete with exposed bars | Drive off the surface skin to strip cover. A projecting bar spoils a straight exit and forces a turn. | Attached bars, chips, reduced profile and excluded footing. |
| Jointed stone | Lever one already loose block into the advance. The opponent feints the long step and takes the shorter inside line. | Missing seat and the block’s separate resting footprint. |
| Hinged metal | Fold a panel across a sightline. The defender pushes it back against its stop to interrupt pursuit. | Hinge side, permanent bend, swing clearance and remaining travel. |
| Glazing held in a frame | A cracked laminate can obscure vision while still spanning the opening. Test the frame before planning a pass. | Retained sheet or actual hole, edges and any fallen material. |
| Wet earth over firmer ground | A planted turn cuts a rut. The chaser shortens the step and counters from firm ground. | Displaced soil, rut depth, slip direction and dry alternative. |
| Flexible vegetation | Hold a branch aside for entry. Its return briefly screens the trailing fighter, who changes timing. | Root, bend, recovery or snapped end, fallen leaves and restored visibility. |

## Solve the exchange before close-ups

- Mark two fixed landmarks, the line of action, each depth lane and a scale. Draw entry and exit on the same map. Mark lost support separately from deposited debris. A hole and the missing slab occupy different places.
- Check each load-bearing step and the swept volume of limbs, weapons, fragments and moving cover. Compare nearby frames and a second view. A high crossing needs headroom and a landing. A bypass needs lateral room as well as apparent screen separation.
- Give consequential pieces stable IDs and a visible identifier. For a new impulse on a settled piece, start at its exact endpoint and use a fresh event. Show the old exclusion clearing and the new one appearing. Retire a shattered parent. Track new children separately.
- Protect first cause, first evidence, reaction and new opportunity from shake, flashes, crops and sound spoilers. Hold one view through a contested crossing or establish the new geography before using a reverse. A tighter insert must add information.
- Play the neutral and edited versions at normal speed, muted. Compare the hard beat against intact terrain or a plausible opposing choice. Ask a fresh viewer which option disappeared, who used the change next and why the last move worked. Keep self-review and independent answers separate.

## Send a short instruction to Anime Studio

Use the current [prompt workflow](03-PROMPTING.md) and [FX guidance](../studio/vfx/Higgsfield.md). This pattern describes visible action. Keep IDs, measured tolerances and review data outside the prompt unless they help identify an attached reference.

> Start with [fighters, gear, world marks, present damage]. Show [failed option] against [specific cover]. [Actor] deliberately [cause]. Follow [one recognisable piece] to [response and landing]. [Opponent] sees [clue] and [counter from that position]. Hold [view] through [cost and crossing]. Finish on [changed stance, route, gear and persistent damage].

For a continuation, replace the opening with the **verified last pose and damaged location**. Start from the deposited piece, show the new impulse and omit the original break. If a take duplicates a fragment, simplify secondary debris and isolate the failed interaction. Split at a verified stable pose where possible. Keep a fast crossing together. Recheck the live input options, rights, quote and authorisation before any paid work.

## Optional local check

Copy [Battlefield.json](Battlefield.json) into the unit. Use Python 3.9 or later from the repository root. This is a consistency check for declared decisions, with no provider calls. It does not determine whether a fighter saw a clue or whether the animation is physically convincing.

| Field | Meaning |
|---|---|
| First seven strings, total_frames, cuts | Match the current cue file and [continuity header](../studio/vfx/Continuity.json). Include every shot as SHOT=FIRST_FRAME. Keep planned and observed files separate. |
| fighters, initial, expected_exit | List fighter IDs. Write complete maps of stable fact ID to short state string. Include the same keys at both ends. Specify the intended exit independently before checking. |
| id, actor, goal, tell, cost, reply | Give each consequential result a unique ID. Name the responsible fighter, visible evidence, option spent and a credible answer. A later physical consequence may refer back to its initiator. Record a separately chosen reply as its own beat. |
| after, seen, commit, result, cue_id | Use zero-based inclusive frames. Name an earlier listed beat whose result supplies the clue, or an empty string for independent evidence. A clue can be read on that result frame. An action depending on it commits later. For anticipation link to the earlier tell, never the eventual hit. The result must lie inside the specified cue. |
| requires, changes | Give nonempty state maps. The first lists conditions at commitment, including the old value of every changed key. The second lists only actual changes at the result. Concurrent decisions read the start of their frame. Split a long move if control of a changed fact passes elsewhere mid-action. |
| moves | Leave empty for tactics without linked fragments. For each traced interval add an object with keys piece_id, event_id, launch and land. The last two name beats. List each piece’s intervals in order. |

For a linked fragment, use its ID as a state key. The launch beat changes its known source to `moving` at release. A later landing beat changes `moving` to the exact zone on the rest frame. Both result cues belong to that destruction event. Use a separate [debris record](../studio/vfx/Debris-Record.md) for each successive use of the same ID, with one shared continuity file. End the earlier piece views before its new impulse. Track persistent damage independently when it needs later views. The next use must inherit the prior zone, material and construction. Keep unresolved paths, instantaneous redirects and mid-flight catches without a stable endpoint in the manual notes.

```sh
python3 -B fight-production/check_battlefield.py unit/Battlefield.json unit/Cues.csv
python3 -B fight-production/check_battlefield.py unit/Battlefield.json unit/Cues.csv \
  --continuity unit/Continuity.json --debris unit/First.json --debris unit/Return.json --exit-state
python3 -B -m unittest discover -s fight-production -p 'test_*.py'
```

Use the first command for cues alone and the second for linked fragments. The exit is a proposed summary for review. A successful run cannot detect omitted actions, false observations, implausible reach, lost screen geography or a misleading edit. The director verifies those against the actual picture and decides what to carry forward.
