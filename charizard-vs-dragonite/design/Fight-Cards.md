# Fight cards: boards v3

Project `charizard-vs-dragonite`, unit `battle`, revision r1, picture `boards-v3`, planned, 24 fps. Prepared by Kiro on 2026-12-30 under the four fight modules added on GitHub that day: [movement](../../fight-production/Movement.md), [body mechanics](../../fight-production/Mechanics.md), [condition](../../fight-production/Condition.md) and [psychology](../../fight-production/Psychology.md). Every frame here is a proposal for the drafts. Observed copies come after the drafts.

**Checked records.**
- [Movement.json](Movement.json): the movement cards, checked by `check_movement.py` and bound to the combat review.
- [Condition.json](Condition.json): reserve, resets and injuries for both fighters, replayed by `check_condition.py` against every decision in [Adaptation.json](Adaptation.json).
- [Psychology.json](Psychology.json): seven acting turns, checked by `check_psychology.py`.
- [Movement-Beats.json](Movement-Beats.json): ties the movement options to the decisions, replayed by `check_movement.py --beats`.
- **Mechanics:** text cards only. No rig or tracked 3D samples exist, and the module forbids passing guessed depth off as 3D evidence.

The reserve, output and reset numbers are staging choices for this fight, not game stats. They stay out of the render prompts.

## Movement cards

### Ash's Charizard

- **Fighter and evidence:** Journeys, the Charicific Valley veteran. Research finding A-movement: fights in the air and at close range with Wing Attack passes, Slash and Dragon Tail, and uses Flamethrower at range. The timings are proposals.
- **Objective and footwork:** he wants to prove his training. He fights from the air: a short run and one heavy wingbeat lift him, and he lands on both feet in a skid with the tail as a counterweight. He arcs round an opponent rather than meeting it straight on.
- **First defence:** he turns away in the air instead of guarding. On the ground he takes a hit on the chest and shoulders and rolls with it. After a miss he climbs.
- **Ordinary opening:** a Wing Attack pass, a tight turn round the opponent and a spinning Dragon Tail, 24–72 frames between the two commitments. He returns to guard by climbing and circling with the wings spread.
- **Preferred moves:** `home` is A2 then A4. The cue is an opening behind the opponent's guard. If it's denied he climbs and circles. The price is that the turn brings him inside Body Press range for half a second.
- **Habit the rival can see:** his head draws back and his chest swells before fire, and the tail flame flares before a dive. A flare can be a feint. The strongest counter is Body Press at the turn, or Twister to keep him out.
- **Pressure:** being slammed in B4. His jaw clenches and his tail lashes, and on Ash's call he refuses to charge back in (B5).
- **Exhaustion:** at 3 points of reserve or fewer he drops the second pass, keeps the spin and gives up the climb before the finish.
- **Injury:** after the Body Press in the trench (shot 12) his tail flame burns low. His output is capped, the climb is shorter, and the flame never goes out.
- **Same threat, different answer:** both fighters face a close attacker. Dragonite plants and slams; Charizard turns away in the air and comes back from another angle, because he values the open sky.
- **Muted test:** shots 5 and 10 with the sound off. The turn and spin should read by its arc. Unknown until the drafts.
- **Exit:** lands heavily beside Dragonite after the final Dragon Tail, wings spread. Nothing is owed; the film ends.

### Lance's Dragonite

- **Fighter and evidence:** Journeys, Lance's ace after the Masters Eight. Research finding B-movement: holds the middle distance with Hyper Beam and Twister and closes in only to slam with Body Press. The timings are proposals.
- **Objective and footwork:** it shows that a Champion's ace can take anything and win with one certain beam. Both feet stay planted in the middle of the field. It hovers only to reposition and closes in only to slam.
- **First defence:** it takes a hit square on the chest, or blocks with a forearm, without giving ground. After a miss it settles back onto both feet and watches.
- **Ordinary opening:** it takes the first hit, pins with Twister, then fires a held Hyper Beam, 48–300 frames after the Twister. It returns to a still, watching stance.
- **Preferred moves:** `home` is B3 then B1. The cue is a target committed to a straight line. If it's denied, Dragonite keeps holding the beam. The price is a freeze in every recharge.
- **Habit the rival can see:** it lowers its head and its antennae twitch before Hyper Beam, then light gathers at the mouth. A lowered head can be a feint to draw the dive. The strongest counter is to break away late and strike in the recharge.
- **Pressure:** the missed beam and the hurt arm (B7). Its wingbeats get harder, and Lance chooses to herd Charizard instead of chasing him.
- **Exhaustion:** at 2 points of reserve or fewer it fires from the ground instead of rising first. It keeps its patience and gives up repositioning.
- **Injury:** the first Dragon Tail stiffens its right arm (shot 10). It keeps the arm tucked, leads with the left side, and every reset takes 8 frames longer.
- **Same threat, different answer:** against a fast attacker, Charizard leaves and Dragonite stays to absorb the hit, because it values holding ground.
- **Muted test:** shots 3 and 6. The planted take-the-hit should read without sound. Unknown until the drafts.
- **Exit:** on its back after the final Dragon Tail, with Lance kneeling beside it. Nothing is owed; the film ends.

## Strike cards

### Body Press, decision B-press (shot 6b)

- **Strike:** Lance's Dragonite onto Ash's Charizard. The signature to keep is patient, planted weight spent in one effort.
- **Support:** both feet on Dragonite's mark, south of the later trench line. Weight shifts forward over the toes, the forearm guard from the Slash stays up, and the grass is dry.
- **Launch:** commitment at frame 420. The hips rise and the body tips forward with the shoulders leading: a short forward fall, not a jump, accelerating through the last 10 frames.
- **Contact:** chest and belly onto Charizard's chest at frame 455, travelling down and forward. Charizard is driven into the turf.
- **Receiver:** Charizard is still recovering from the guarded Slash. His first reaction is a wing flare at 455. He's driven onto his back and skids about a body length south.
- **Follow-through:** Dragonite lands on its forearms and knees beside him, then pushes back to its feet. Charizard's tail sweeps the turf.
- **First usable action:** Dragonite at frame 470. Charizard rises at the start of shot 7 (480). Lance can see the slow rise.
- **Effects and cut:** a contact accent at the chest, torn turf and soil spray (cue TURF1). The last part to move is Charizard's tail. The torn turf persists into shot 7.

### Dragon Tail, decision A-strike (shot 10)

- **Strike:** Ash's Charizard onto Lance's Dragonite, frozen in the recharge. The signature to keep is the turn-and-spin.
- **Support:** he lands on both feet just west of Dragonite's mark, puts his weight on the left foot as the spin starts and tucks his wings.
- **Launch:** commitment at frame 816. The hips lead the turn, the shoulders lag, then the tail whips through. The tail tip is fastest through the last quarter of the turn, on a level arc at Dragonite's shoulder height.
- **Contact:** the glowing tail meets Dragonite's right upper arm at 860, travelling right to left across frame. There's no guard, because Dragonite is frozen.
- **Receiver:** no preparation. At 860 the right arm jolts and Dragonite rocks onto its left foot and slides half a step east.
- **Follow-through:** the spin carries a quarter turn past contact. He catches it on the right foot, both wings flare to stop him, and the tail glow fades.
- **First usable action:** Charizard at frame 876, Dragonite at 885 when the recharge ends. Lance sees Dragonite clutch its right arm (clue C8).
- **Effects and cut:** the tail glows only during the swing, with a contact accent at the arm and dust from Charizard's feet. The last part to move is the tail tip. At the cut Dragonite is clutching its right arm, and the stiffness persists.

**The final Dragon Tail (A-finish, shot 14)** reuses these mechanics with four differences. It comes down from above. The low tail flame caps its output. There's no climb afterwards. Dragonite falls onto its back and Charizard lands heavily.

## Condition cards

### Ash's Charizard

- **Entry:** even breath after rest at the lab, both feet on the grass beside Ash, 9 of 9 reserve, no restrictions.
- **Cause:** the Body Press in the trench at frame 1100 (clue C10). The beat plan's sign of his strength is the tail flame (B8).
- **First visible sign:** the tail flame burns low and flickers (cue FL1). His output is capped at 2 of 3, so the final Dragon Tail is shorter and he can't climb after it. The trench walls leave no room for a run-up.
- **Feeling and choice:** fighting spirit. His impulse is to brace and take the beam; the choice he can afford is to launch straight up out of the trench (A-escape, 1205). It costs him the climb before the finish.
- **What the rival sees:** Lance can see the low flame. Dragonite's own limits are the stiff right arm and the recharge, and Lance answers with the held beam at close range (B-held-beam).
- **Rest:** frames 691–714 while circling, worth 1 point. The price is giving Lance the first move.
- **Exit:** ready at frame 1340, a long final exhale, landed heavily beside Dragonite, tail flame low, 1 point of reserve, nothing owed.

### Lance's Dragonite

- **Entry:** calm, both feet planted, 7 of 7 reserve, no restrictions.
- **Cause:** Dragon Tail at frame 860 (clue C8), to the right arm. Each Hyper Beam also leaves it unable to move while it recharges (ability B1's limit).
- **First visible sign:** it holds the right arm stiffly against its side, and every reset takes 8 frames longer. In shot 11 its Twister is led by the left wing; in shot 4 both wings beat evenly.
- **Feeling and choice:** stung into pressing. Its impulse is to fire again at once; the choice it can afford is B-herd at frame 920, Twister then Body Press. It gives up the patient middle distance.
- **What the rival sees:** the clutched arm and the harder wingbeats. Charizard has his own limit after frame 1100, the low tail flame. Ash keeps baiting the beam rather than going for the arm.
- **Rest:** frames 690–737 while watching (2 points; the price is letting Charizard choose the next exchange) and 1138–1185 while light gathers (2 points; the price is giving Charizard time to see it). The stiff arm stays.
- **Exit:** ready at frame 1358, slow steady breaths, on its back with Lance's hand on its shoulder, knocked out with the arm still stiff, nothing owed.

## Emotional turns

### Ash's Charizard, decision A-hang (shots 6b–8)

- **Goal at risk:** proving his training against Dragonite. Normally he closes in fast and roars after a hit.
- **Trigger:** slammed into the turf by Body Press. He sees it at frame 455. Privately he's stung; his impulse is to charge back in. What he shows is obedience to Ash.
- **Face and body:** at frame 470 he glares at Dragonite from the torn turf, jaw clenched. At 600 he takes off and circles instead of charging.
- **Decision:** commitment at frame 600. The ordinary choice is another Slash; the new tactic is to hang back out of the beam's line. It costs him the initiative.
- **What the rival can see:** Lance sees him hanging back (clue C4, frame 610) and could misread it as fear. Lance holds the beam and smiles (B-withhold).
- **Outgoing:** stung but patient, with a tight jaw and a restless tail while circling.

### Lance's Dragonite, decision B-herd (shots 10–11)

- **Goal at risk:** Lance's one battle with the new Monarch. Normally it's calm, takes a hit to show strength and waits for a certain line.
- **Trigger:** the missed beam and Dragon Tail to the right arm at frame 860. It feels stung and wants to fire again at once. What Lance shows is a switch to pressure.
- **Face and body:** at frame 870 it glares at Charizard as it recovers. At 920 the left wing leads a harder Twister.
- **Decision:** commitment at frame 920. The ordinary choice is to fire again; the new tactic is to herd Charizard into the trench so the held beam can't miss. It has to close in twice.
- **What the rival can see:** the Twister driving him low (clue C9). Ash could read it as panic. Charizard is pinned in the trench, then launches through the beam's edge (A-escape).
- **Outgoing:** stung into pressing, with the right arm tucked and harder wingbeats.
