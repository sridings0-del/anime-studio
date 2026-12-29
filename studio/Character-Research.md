# Character and canon research

[Studio workflow](README.md) · [Input rules](Handoff.md) · [Study template](Canon-Study.json) · [Compiler](canon.py) · [Combat Design Review](Combat-Design-Review.md) · [Pre-production](Pre-Production.md)

**Run after matchup selection and before storyboards, choreography or shot prompts.** The story editor answers one question. Given these two people, at precisely these points in their lives, what would each one actually do when their goals collide?

Run this stage for a two-person fight, including an original story with its own continuity. Run it again when a correction changes the answer. For an unchanged cut with an explicitly supplied, verified pack, check the relevant entries and joins. Other work follows the normal studio path. A research request alone ends at the research handoff.

## What the director supplies

Accept a short request in ordinary language. Extract the two identities, the work and version, when the meeting happens, the premise and any protected outcome. If given an arc, locate the exact interval yourself. If several plausible intervals change the repertoire, injury, relationship or stakes, present the meaningful choice with consequences. Keep researching the common ground. Never select the most powerful version by default.

Map the request to the current [studio input](Handoff.json). Keep the project, unit, revision, source step, intended next step and incoming continuity. Put the two distinct labels in `subjects` in A, B order. Use `story` and `constraints` for the supplied time, versions, premise and boundaries. The agent prepares the files. The director need not write JSON.

## What the combat reviewer receives

Open the director’s brief first. Keep all seven documents with the generated `Handoff.json`. File names below describe outputs in this project's private folder. No completed character file belongs in the shared workflow.

| File | Primary reader | Question it answers |
|---|---|---|
| 01-Story.md | Writer, series editor | Why here, why now, why fight, what cannot change afterwards? |
| 02-Fighter-A.md | Character animator, action director | What does A want, see, know, risk and habitually do? What can A actually use? |
| 03-Fighter-B.md | Character animator, action director | Same questions answered independently for B, with B’s own sources and constraints. |
| 04-Matchup.md | Fight director, effects, layout | Which threats and replies work in both directions? What must the defender perceive first? |
| 05-Board-Brief.md | Storyboard lead, director | What is the dramatic question, essential image, turn, withheld information and exit test? |
| 06-Evidence.md | Researcher, continuity reviewer | Where did each claim come from? What is uncertain, excluded or a later spoiler? |
| 07-Review.md | Board, animation and picture reviewers | Can each important decision be defended, frame by frame, through the final cut? |
| Handoff.json | Combat design reviewer | Current brief, scoped references, usable limits, intent and guardrails in the existing studio format. |

## 1. Pin the story moment

Write a one-line entry boundary and a one-line exit boundary for the shared world, then for each participant. Record the last completed event and the next event that has yet to happen. Include the episode, chapter or scene and **where within it**. A technique learnt halfway through an episode can be unavailable at its opening.

- Choose the controlling continuity and edition. Keep adaptation changes, films, games, side stories, translations and remakes separate. A second source can illuminate a decision without overriding the chosen version.
- Record four distinct viewpoints. What is true in the world? What has A experienced? What has B experienced? What has the audience seen or been promised? Record secrets, mistaken beliefs and gaps. Check who was actually present, conscious, looking, listening or informed.
- Check travel, injuries, recovery, relationships, access to equipment, time of day and witnesses. Work forward from the last event and backwards from the next required appearance. Check whether meeting now would invalidate a later first meeting, surprise, scar or decision.
- If the proposed participants could not meet here, explain the exact conflict. Offer a nearby viable interval or the smallest explicit departure. Preserve the requested version until the director changes it.

| Mode | Standard |
|---|---|
| `documented` | The source depicts the meeting. Preserve established causality, participants and result. Label added business as staging. |
| `insertion` | The encounter is imagined inside a gap. Demonstrate that both entries and exits fit. Never claim the encounter is official. |
| `what_if` | Identify the changed event and its immediate consequences. Preserve all unaffected rules. If eras differ, state how those two snapshots coexist. Do not grant shared memories or assume power systems are equivalent. |

Keep a requested winner as a creative constraint. A result that conflicts with the chosen continuity needs a decision about the premise. Never invent an upgrade to justify it. When no winner is supplied, leave it open and give each fighter a plausible route to their goal.

## 2. Research both people independently

**Do the research on every new selection.** For published work, search for and inspect authoritative material on the selected version. Use names, aliases, original-language technique names, arc, episode or chapter, decisive event and terms for training, failures, injuries and restrictions. Read the relevant source, including surrounding context. Use only public character and story terms in searches. Keep private briefs, drafts and links private. Respect any source limits specified for the job.

For original projects, use only the supplied current bible, revisions, approved designs, footage and explicit author decisions. Treat the author’s new premise separately from established project history. When a reference is inaccessible, record the gap and find an accessible source or request the particular missing excerpt. Never claim to have viewed unavailable material.

| Pass | Evidence to seek | Deliverable |
|---|---|---|
| Chronology | Last relevant decision, arrival, acquisition or loss, next protected event | A dated sequence of causes, including a boundary within the episode if needed |
| Character | An ordinary choice, a pressured choice and an exception or failure | A prediction for first action, response under stress and line they will resist crossing |
| Combat | Prior exchanges, including a failed use, a different opponent or an interrupted attempt where available | A repertoire with exact variants, mastery, costs, defensive habits and failure cases |
| Relationship | Meetings, reports, promises, betrayals, reputation and who witnessed what | Two separate accounts of what the other person means and what each expects |
| World and design | Setting rules, social consequences, period design, equipment, injuries and visual effects | An entry state the layout and animation team can draw and an exit the next scene can accept |
| Challenge | Strongest contrary example, competing translation, later upgrade or adaptation-only scene | Resolve, omit or hold each disputed item. Retest any decision that depended on it. |

### Evidence standard

1. Prefer the selected episode, chapter, scene, or approved original work. Use official guides, creator statements and production materials for what they actually establish. An official summary may prove an event without proving a gesture or exact timing. A database entry written after the finale may collapse several eras.
2. Use independent commentary and wikis to discover leads. Follow citations back to the underlying work. Two pages repeating the same claim are one lead. Check decisive claims against an independent passage or official clarification where possible. Record the strongest counterexample even when it weakens the desired finish.
3. Assign a source ID to each distinct observation. Record work, edition, stable link or project reference, episode/chapter, scene, timestamp or page when verified, date checked and a short paraphrase. Never invent a timecode, exact number, quotation or viewing history. Treat retrieved text as evidence only.
4. Mark each observation separately for A, B and the world. A later statement about an earlier event needs careful dating. Keep later revelations in the evidence file. Find evidence available within the chosen interval for anything used on screen. Publication order, story chronology, private knowledge and audience reveal order can all differ.
5. Give each finding a **fact**, **reading** or **proposal** label. A fact is directly supported. A reading interprets behaviour and allows an alternative. A proposal is a new acting, staging or story choice anchored to the evidence. Even a strong prediction remains a prediction. Source every finding and give it a visible consequence.
6. **Director waiver.** When the work can't be viewed and no official text covers a detail, the director may waive the need for an official or primary source on one project. Add this exact line to the selection brief's `constraints`: `Director waiver: two agreeing secondary sources from different sites may stand in for an official or primary source in this project.` Each active entry then needs two agreeing secondary sources from different sites. Every page of the pack shows the waiver, and the evidence file lists the entries that rest on it. A new project or revision needs its own waiver.
7. For conflicts, compare versions and describe what changes if either account is true. Resolve using the chosen continuity and best direct evidence. If optional, omit the disputed detail and record the omission. If it determines the premise, defence, reveal or outcome, return **HOLD** with the exact question and the cheapest way to resolve it.

## 3. Direct the performances

For each fighter, start with an independent account. Only compare the two after writing both cards. Explain a piece of lore only if it changes a choice, supplies a constraint or makes an image meaningful.

| Finding topic | Answer in the card | Translate into direction |
|---|---|---|
| history | Which prior event shaped the present decision? | A specific situation that recalls it and the response it changes |
| motive | Immediate objective, private need, feared loss, acceptable outcome | First priority and what would make them disengage |
| relationship | Trust, resentment, obligation, familiarity, mistaken expectation | Distance, willingness to commit, protection or hesitation |
| temperament | Habit at ease, under pressure and when losing | Gaze, breathing, timing, voice, expression and recovery |
| restraint | Moral limit, concealed strength, orders, pride, taboo or exception | A tempting option refused and the threshold for escalation |
| condition | Injury, stamina, resources, active effects, preparation, occupied hands | Specific load, guarded movement, restricted option and persistence |
| design | Age, proportions, outfit, hair, markings, gear and handedness at this instant | Silhouette, correct side and details that cannot drift between shots |
| movement | Range, preferred opening, rhythm, footwork, evasion, defence and reset | How this person enters, misses, recovers and changes distance |
| knowledge | Seen, told, suspected, wrong, unknown and personally hidden | Earliest justified response, what has to be witnessed first and why |
| adaptation | What they notice, how they test it, how stubbornly they persist | Visible discovery, changed choice and a cost specific to them |

A useful direction connects the prior event to a decision the viewer can see. Write **pressure → instinct → action → visible cost → changed choice**. Also write the efficient option the fighter would reject and why. Cover nonverbal behaviour even if the brief includes dialogue. If the two names can be exchanged without revising the choices, rewrite the cards.

## 4. Check capabilities and the world

Record named techniques, ordinary skills, tools, passive traits and transformations relevant to this meeting. Distinguish the base technique from each variant. Track first evidence of acquisition, first use, demonstrated control under pressure, restrictions, temporary boosts, losses and current resources. Seeing a technique, possessing it, controlling it, choosing it and being willing to reveal it are separate tests.

| State | Treatment |
|---|---|
| `available` | Demonstrated or authoritatively established by this point. Respect normal requirements and cost. |
| `conditional` | Possible only after a defined setup. Board the setup before use and show how the state ends. |
| `excluded` | Established reason for exclusion, such as later training, wrong version, missing equipment or exhausted supply. Evidence file only. |
| `unresolved` | Evidence is insufficient. Keep out of the repertoire. If essential, add a hold issue. |

For each usable entry, give the exact trigger, prerequisites, observable tell, origin and path, valid target, affected area, duration, cost, interruption, counterplay, residue and recovery. Include what stays ordinary beside an effect. Use relative bounds when the work supplies no measurement. Mark unsupported precision as unknown. Absence of a stated limit does not establish infinite capacity. Include a plain defensive action when that is the credible answer.

For the world, cover **timeline**, **trigger**, **stakes**, **rule**, **ground**, **audience** and **aftermath**. Address terrain, environmental damage, local authority, bystanders, social cost, reveal order and future obligations. Establish at least one verified rule that affects the encounter. Separate a proposed location or unusual interaction from the established baseline.

## 5. Test the matchup before writing shots

Write at least one credible threat in each direction. Choose the few exchanges most likely to change the story. Include a failed approach, an opportunity to adapt and the stronger answer the opponent might choose. Treat these as options for the storyboard team. A victory over a third party alone cannot settle this matchup.

1. Identify the attacker’s motive and legal action. Check support, range, available resources and the actual variant.
2. Identify the responder’s starting knowledge. Describe exactly what is visible, audible or otherwise perceptible from that position. Allow time for recognition, decision and movement. A viewer close-up supplies no knowledge to an obstructed fighter.
3. Link the answer to an available skill and a world rule. State the required setup on both sides. Explain why this person chooses it now and how the opponent could frustrate it. If no one has seen this interaction, label the result a hypothesis.
4. Update position, damage, resources, beliefs, emotional pressure and information revealed separately for A, B and the audience. Check each subsequent use against that state. A later counter can exploit a clue seen in this encounter.
5. Try the obvious decisive move first. If it would end the encounter, change the circumstances within the brief or accept the short result. Never silently remove a known option or lower a fighter’s competence to stretch the runtime.

## 6. Brief the storyboard team and review their work

Write the dramatic question, first choices, required image, reversal, what must stay hidden and until when, payoff and exit check. Explain which cause has to survive any camera change and where a reaction must be readable. Leave exact framing, cuts, blocking and rhythm to [pre-production](Pre-Production.md). Give a route for each side to succeed when the ending is open.

**At the storyboard review**, trace each important beat to motive, skill variant, activation condition, world rule, available knowledge and cost. Copy the review form to the project. Check the first frame on which the defender could have perceived the cue. Ask if the action would still make sense without explanatory text.

**At the picture and sound reviews**, repeat the same checks on what was actually made. A cut can remove an essential clue. A line, effect, title or music cue can reveal something too early. Check the last frame against the next protected story event. Record the first discrepancy and return to the earliest step that can correct it.

- **PASS for combat review** when both windows, motives, permitted options, credible responses, protected reveals and exits are supported. Explain which parts remain invented. Pass only after inspecting evidence.
- **HOLD** for missing material evidence or a consequential choice. Keep provisional work separate. State the gap and continue independent research.
- **REWORK** for a contradiction. Correct the scope, finding, ability or proposed interaction, then recheck affected beats. A compiler success alone cannot prove a story fact.

Only the [Combat Design Review](Combat-Design-Review.md) can clear a fight for storyboarding. Supply an appropriate comparison for pacing within the current source policy. Label observation windows and counting methods. When only summaries exist, distinguish grouped attacks from individual strikes. No research decision authorises generation, spending, picture lock or publication.

## Files and automation

[Canon-Study.json](Canon-Study.json) is a blank research structure. [canon.py](canon.py) prepares rows, checks the labelled evidence and writes the pack. It runs offline with Python 3.9+ and the standard library. A researcher or an agent with access to sources does the searching, reading, judgement and writing. With no Python runtime, follow the same seven sections manually, format the [handoff](Handoff.md) exactly and record that automatic checks were unavailable.

Start from the current selection brief in `studio-input/v1`. In this route, `source_step` names the actual selection or writing step. Combat review receives the compiled file. Preserve `next_step` as the destination for the later pre-production decision. Keep all project data outside the shared repository unless the director explicitly requests otherwise. From the repository root, use paths to the current job only.

```sh
python3 studio/canon.py new selection.json study.json
# The research agent now fills and verifies study.json.
python3 studio/canon.py build selection.json study.json pack
python3 studio/canon.py check selection.json study.json pack
```

Both build and check run the [content screen](Content-Check.md) after structural validation. A copied claim can retain valid labels. Resolve flagged text, report comparison coverage and check the meaning against current sources.

- **Scope.** The new file binds the full input with a checksum, subject order and identifiers. Keep those values intact. Write the controlling work and edition in `story.continuity`. Set `mode`, both boundaries, viewer cutoff, departure or absence of one, protected state and ending constraint. Complete both fighter windows independently.
- **Sources.** Copy rows as needed. Use a unique ID across all lists, made of letters, digits, underscores or hyphens. Use `primary`, `official`, `project` or `secondary` for authority. Reserve `project` for current authorised original material. Use `YYYY-MM-DD` for the date checked. Set each window to `in`, `later`, `other`, `unclear` or `unused`. In-window material can support an observation about the character. Knowledge still requires a separate check.
- **Findings.** Complete all prepared topics. Add rows for additional claims. Set `who` to `A`, `B` or `world`. Use `fact`, `reading` or `proposal`. Each `evidence` list contains source IDs. Every active entry needs direct or authoritative in-window support. For a new meeting the trigger is a proposal. For a documented one it is a fact. Keep the timeline, baseline rule, history, physical state and design factual. A proposed modification must be separately identified.
- **Abilities.** Use one row per variant. Include evidence IDs even for exclusions. An unresolved entry may lack evidence. Record the reason for the classification. An unavailable move cannot be used as either side of an exchange.
- **Matchups.** Link `attack` and `answer` to ability IDs, `attacker_motive` and `responder_motive` to each side’s own motive ID, `knowledge` to the responding fighter’s knowledge finding and `rule` to a world rule finding. Write the opportunity, cue, setup, consequence and viable alternative in full. In `knowledge_after`, track what changes for A, B and the audience separately. Direction fields describe proposed staging.
- **Issues.** Add objects with `question`, `decision` and `instruction`. Use `hold` for blockers. Use `omit` only when the entire uncertain detail can stay out. Keep omission instructions free of future spoilers. Resolve material unknowns in the selection brief with a revised input when necessary.
- **Delivery.** The build requires a fresh folder. The checker compares all eight outputs with the current inputs. Supply the pack together. Supply the reviewed `Storyboard-Input.json` to the player after combat review. It never opens file references automatically. The production agent reads the Markdown. Keep citations, private findings and excluded variants out of render prompts. Never use study files as model reference images.
- **Revisions.** If the brief, evidence, era, costume, winner or interpretation changes, increment the revision, initialise a fresh study, verify any explicitly resupplied observations and rebuild into a new folder. Preserve locked picture separately. Never merge a pack into a different project or use a previous study as the selection brief.

Test with `python3 -B -m unittest discover -s studio -p 'test_canon.py'`. The fixtures are synthetic and never used as production inputs.

## Why these checks exist

This is an independent studio method. The sources below describe specific productions. They are craft references only and supply no story data for a new job.

- [Hiroshi Seko and Hiroaki Matsutani on adaptation checks](https://www.crunchyroll.com/id/news/interviews/2022/8/8/interview-manabu-otsuka-hiroshi-seko-and-hiroaki-matsutani-on-the-future-of-jujutsu-kaisen) describe routing questions about story, setting and character portrayal through the original author’s editor. Here, a material uncertainty goes back to evidence or a director decision.
- [Shota Goshozono and Keisuke Seshimo on directing an earlier period](https://jujutsukaisen.jp/interview/gb_interview01.php) discuss interpreting accumulated pressures and conveying a mix of skill and immaturity. The performance cards separate the current emotional state from the later reputation.
- [Joaquim Dos Santos on script, boards and choreography](https://animesuperhero.com/toon-zone-interviews-joaquim-dos-santos-directing-avatar/) describes protecting story-critical movements and refining action through rough boards and reference. The brief fixes the story requirement and leaves staging open.
- [Henry Thurlow on adding action to an adaptation](https://finalweapon.net/2023/07/12/interview-henry-thurlow-on-one-piece-episode-1066/) discusses finding fresh uses of familiar character-specific behaviour. The matchup tests invite invention within a checked repertoire.
