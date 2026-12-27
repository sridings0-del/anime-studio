# Reusable AI action-production templates

Copy these into your planning agent or new project. Fill placeholders before handing off. Templates are not authority to generate, spend credits or publish.

## A. Action director planning prompt

```text
Act as my anime action director. Design the physical fight before choosing
camera angles. Use the supplied project rules; preserve locked prior footage,
existing injuries, power limits, planned reveals and exact final state. Plan only.

BRIEF:
Duration and desired ending:
Fighter A wants / style / limits / habit:
Fighter B wants / style / limits / habit:
Abilities revealed, withheld, costs and prerequisites:
Starting pose/positions and world landmarks:
Existing costume/weapon/damage/environment state:
Audience prediction, emotional turn and decisive payoff:

1. Design distinct win conditions. Work backwards from the decisive counter:
rule, failed tactic, observation, adaptation, cost, payoff.
2. Pitch four alternatives for the hardest exchange (repeat/feint,
landmark, baited power, sacrifice small win). Same blocking for comparison.
Pick the clearest surprising one. Explain why it works.
3. Time attacks as distinct visible actions: target, defence, contact/miss,
displacement, next opportunity. Both initiate and answer during recovery.
Show a repeated cue; change its answer. Misses must buy something.
4. Demonstrate the power's actual effect using familiar movement or object.
Keep future reveals intact. Count attacks, landed hits, defences and initiative
changes separately. Remove dead resets and clarify any crowded beat.
5. Map world-space locations, design a neutral blocking pass, then cinematic
camera/angle choices to reveal information. Maintain screen direction until
intentional crossing shown; re-establish geography. Show contact and consequence.
6. Deliver a complete timed scene plan plus 6–15s pilot for hardest exchange:
local times, observable actions/framing/sound, exact start/end, one must-survive
detail and a split plan if model skips it. Do not submit a render yet.
```

## B. Render prompt builder

```text
LOOK: [hand-drawn 2D medium, preset, lighting, palette, film texture]
DURATION: [local seconds]. Full-speed action; clear physical decisions.
CAST: @[Image 1](image_1) [asset name / silhouette / face / outfit];
@[Image 2](image_2) [other cast]. [Remaining references in exact order.]
STATE: [world start; hands, stance, damage, prior ability, terrain].
RULES: [world map; existing props/weapon counts; power constraints].
No unexplained mirroring. Movement or camera crosses the axis visibly.

SHOTS:
1 (0.0–X.X): [camera position, scale, height, direction]. [A targets B,
B counters, contact or miss, bodies/weapon change, what happens next].
Cut on [specific matching action].
2 (X.X–Y.Y): [new camera reveals cue/response/consequence]. [Actions].
[Add intervals covering exact requested duration, no gaps/overlaps.]

END: [last frame, body positions/direction, camera, weapon/damage/power].
AUDIO: [wordless/no dialogue, contact material, environment, no music if
post scoring; or approved actual dialogue/music constraints].
AVOID: [unwanted extras, costume/prop drift, identity swap, idle resets,
unmotivated slow motion, obscured contact, unwanted text/artefacts].
```

Notes: use actual provider attachment syntax instead of assuming it accepts this format; check limits, keep most text in shot instructions. A "no" instruction does not validate the real output. Avoid contradictions and project-inapplicable rules. A starter prompt is not a guarantee.

## C. Beat sheet

| Scene / local in/out | World position / axis & camera | Initiator, action & target | Response | Contact/miss & consequence | Next opportunity | Continuity out | Sound |
|---|---|---|---|---|---|---|---|
| 01 / 00–02 | North marker, low 3/4 | A commits high | B parries / moves outside | A overshoots, B gains flank | B counter on recovery | hands, feet, positions | whoosh + compact crack |

Repeat for every significant beat. Tag setups, repeats, reveals, payoffs, ability prerequisites and environmental state. Maintain separate runtime map from scene-local time to full edit.

## D. Render manifest and approval

```yaml
project:
scene:
revision:
purpose: pilot | variant | continuation | final
model_route:
preset_direction:
style:
resolution:
aspect_ratio:
fps_requested:
tempo:
duration_requested_s:
dialogue_sound_music:
references_in_order: []
start_state:
end_state:
must_survive:
split_if_missed:
comparison_constant:
comparison_variable:
n_generations:
cost_quote:
credit_limit_approved:
user_approval_for_this_batch:
actual_duration_s:
actual_fps:
actual_cost_spent:
refund:
job_status:
```

Never infer authorisation from the template. If a tool changes/denies action, record that accurately.

## E. Review sheet (actual playback)

- Source/clip version: ______ ; actual runtime/fps/frame count: ______.
- First pass at 1× muted: Who has initiative? Why? What is the reversal? Is the intended consequence clear?
- Time-stamped distinct attacks: ______ ; landed hits: ______ ; blocks/parries/dodges: ______ ; changes of initiative: ______.
- Idle seconds/longest lock: ______ ; repeated angles: ______ ; deliberate pauses: ______.
- Cue repeated and changed response visible? ______ ; power rule/payoff legible? ______.
- Side changes shown, no silent axis flip? ______; costume/face/weapon/prop damage/landmark stable? ______.
- Endpoint matches next scene? ______; audible contact and consequence? ______.
- Meaningful success / largest failure / repair plan: ______.
- Keep / re-cut / split and re-render (quote new credits first) / reject / user-approved lock: ______.

## F. Continuity ledger

| Shot ending | A pose / location / hand | B pose / location / hand | Camera & motion direction | Damage / props / arena | Powers / HP (if applicable) | Audio tail |
|---|---|---|---|---|---|---|
| exact source time | | | | | | |

## G. Sound spotting sheet

| Source locked version | Film time / frame | Scene time | Visual contact and material | Approach | Impact | Consequence | Priority / music space | Status |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | Add / Keep / Re-cut / Shape / Space / Try |

Export at the actual locked picture timebase. Use original/authorised sounds and music. Record edits and compare equally loud on speakers/headphones.

## H. Experiment log

Hypothesis → single changed factor → cost approved → resulting measurable output → observed differences → director's actual decision → next test. Keep negative findings; don't label proposed or selected settings "proven" until an observed result warrants it.
