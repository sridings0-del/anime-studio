# REN vs MARA: closing the gap to ITOKIRI

Files in this folder:

- `BIBLE.md`: **the current plan.** The five-scene story, world rules, powers, fighting styles and colour key that the scene prompts are written from.
- `scenes/`: the six scene prompts (Scenes 1, 2A, 2B, 3, 4 and 5), with `README.md` listing each scene's reference images in attachment order, the settings, the joins to check and the cost.
- `prompt-v3-short.txt`: the prompt for the original 45-second duel, superseded by `BIBLE.md`. It fits Anime Studio's 5,000-character limit, uses your image numbering (Image 1 is the watch) and leaves music and on-screen text out for the edit.
- `sheets/ren-soul2-2026-12-22/`: REN's new character sheet, the film's style reference, with the options and `NOTES.md` on how it was made.
- `sheets/mara-soul2-2026-12-22/`: MARA's new character sheet, with the options and `NOTES.md` on how it was made.
- `sheets/passersby-2026-12-22/`: the locked passerby lineup for crowd shots.
- `sheets/crossroads-2026-12-22/`: the locked small-town crossroads plate, its extra camera angles in `angles/`, and `NOTES.md` listing the landmarks to keep.
- `sheets/country-road-2026-12-22/`: the locked country road leading to the town, its extra camera angles in `angles/`, and `NOTES.md` listing the landmarks to keep.
- `sheets/local-bus-2026-12-22/`: the local bus. `plain-background/` holds the locked side, front and back views, the side without doors and the white-window interior; the earlier bus-stop scene versions sit alongside, with `NOTES.md`.
- `sheets/wrist-watch-2026-12-23/`: the locked wrist watch views on a plain background and its ten locked screens in `screens/`, with `NOTES.md`.
- `sheets/new-assets-2026-12-23/`: the locked rural bus stop, the Veil (outside, inside at eye level and inside from a high angle), REN's katana and the shadow dagger, with `NOTES.md`.
- `project-audit/AUDIT.md`: a review of everything in your Anime Studio project as of 2026-12-22, with the recommended cut and the edit timecodes. The project's prompts are saved in `project-audit/prompts/`.
- `prompt-v2.txt`: the full-length version (about 11,400 characters). It is too long for the prompt bar; keep it as the complete rulebook to draw from when fixing takes. It still describes REN's old design (white coat with an orange hem). Your current sheet is the purple-haired REN in a white hoodie.
- `prompt-v2-no-edit.txt`: the full-length version with the music and watch text swap lines applied. It is also too long to paste, and it has the same outdated REN description.
- `music-cues.txt`: two music-only prompts for the edit (battle score and victory sting), timed to the recommended cut.
- `README.md`: this file. It covers what the example is, the gaps, the fixes, the plan and the budget.

## What the example is

- ITOKIRI is a hand-drawn samurai horror film of about 4.5 minutes, made by Higgsfield's own team. Its project page lists 268 generations, 4,282 credits spent, 6.3 GB, and a model stack of "Kling 4.5 Preview" at 100%. ([project page](https://higgsfield.ai/@higgsfield.studio/projects/itokiri))
- It was made with Kling 4.5 in Cinema Studio, not in Anime Studio. Your example link opens `/generate`, which is the Cinema Studio 4.0 page.
- Claude, connected through the Higgsfield MCP, wrote and ran every prompt and assembled the edit. A person directed. The film took two days: one for generation, one for regeneration, fixes and post-production. (ITOKIRI brief)
- The story was split into 23 scenes. The first pass was 3 takes per scene: 69 generations, of which 63 came back. Later passes used long takes of 23 to 41 seconds, then review notes and fixes by timecode. (ITOKIRI brief)
- Your example link opens the project's published brief, a making-of document. That document is most of what makes the example page look different from your Generations tab.

## What I could and could not check

Your Anime Studio project needs your login, so I could not see your generations or your six reference images. I compared your prompt against three sources:

- the ITOKIRI brief;
- [The Iron String](https://higgsfield.ai/@higgsfield.studio/blogs/anime-studio-full-anime-scene-breakdown), a duel made in Anime Studio;
- [MOVING DAY](https://higgsfield.ai/@brunobenetti/blogs/moving-day-anime-studio-45-second-anime-every-prompt), a 45-second Anime Studio short made in one generation. Your prompt already follows its layout (SOUND, REFERENCES, CHARACTERS, EDITING, SHOTS, TALK).

## Assumptions

- You have run this prompt as one 45-second generation, a few times at most.
- You want a finished 45-second piece, not a longer film.
- You are willing to do a light edit in a free editor such as CapCut or DaVinci Resolve.
- Where your prompt contradicts itself, `prompt-v2.txt` uses my proposed fix. Each one is listed below so you can flip it.

## The gaps

1. **Process.** ITOKIRI went from concept to rules to assets, then a pilot, many takes, review notes, an edit, and sound and titles in post. Your project asks one prompt to come out finished.
   Fix: the production plan below.
2. **Takes.** ITOKIRI ran 3 takes per scene and cut the best pieces together. MOVING DAY's author recommends 2 or 3 runs of the same prompt, keeping the best part of each.
   Fix: 4 drafts at 480p, then 3 finals at 1080p, then cut.
3. **Reusable rules.** ITOKIRI pasted the same blocks into every prompt: line and colour, fight rules, rhythm and character acting. A note that applied to more than one scene became a rule for all of them.
   Fix: v2 adds STYLE, CAMERA RULE, BIG IDEA, RHYTHM and acting lines.
4. **Acting.** ITOKIRI gave its heroine a written acting block covering how her eyes, breath and hands show feeling. They also wrote a face rule after the model drew her with large round eyes. In your prompt, REN gets one line ("cocky, hand often pocketed") and MARA gets nothing.
   Fix: v2 writes acting for both. MARA's shock is written as small specifics (pupils shrink, lips part) rather than "shocked".
5. **Continuity in words.** ITOKIRI carried every wound forward in a "her body in this scene" block. Your cheek cut, nosebleed and blade fire are not tracked once they appear.
   Fix: v2 adds REN'S BODY and HIS BLADE timelines.
6. **First frame.** ITOKIRI and The Iron String write down what the first frame means, its exact composition and its brightest spot. Yours says "WIDE, slow push-in".
   Fix: v2 adds a FIRST FRAME block.
7. **Cause and effect.** In ITOKIRI every strike causes a new situation, and the win comes from cunning. A few of your beats have no cause or break your own rules.
   Fix: see "Contradictions" below.
8. **Voices.** ITOKIRI wrote a voice card for each speaker and a feeling for every line. Their English voices came out flat because the prompt itself asked for calm. Your prompt gives the lines only.
   Fix: v2 adds a VOICES block.
9. **Music.** ITOKIRI kept music out of the takes, because it would jump at every cut, and laid one score over the whole edit. Yours puts the score inside the generation.
   Fix: v2 has no music in the take. `music-cues.txt` has the score.
10. **On-screen text.** ITOKIRI added text last, because text generated inside video cannot be corrected. Yours asks the model to render CHALLENGE SENT, ACCEPTED and a five-line VICTORY panel.
    Fix: v2 asks for blank glowing screens. The text goes on in the edit.
11. **References.** ITOKIRI's sheets include face close-ups, and The Iron String drew every asset from one style reference and built each location around the action.
    Fix: the checklist below. These are image changes, not prompt changes.
12. **Frame rate.** "12fps on twos" means 6 drawings per second.
    Fix: v2 uses 24 fps, with acting on twos (12 drawings per second) and the fastest action on ones, as The Iron String does.

## Contradictions in your current prompt

`prompt-v2.txt` resolves each of these. Confirm them or flip them.

1. **Shot count.** Shot 2 cuts from his wrist to hers, which makes 11 shots, but EDITING says exactly 10 shots and no extra cuts. v2 keeps 10 numbered shots and says shot 2 contains one hard cut (2A to 2B).
2. **Shot 5 position.** MARA rises "behind him", but MARA stays on screen right in every shot. v2 has her rise from the lamppost's shadow inside his guard, still on screen right. To keep the "behind him" beat, use the swap line below.
3. **Shot 8 logic.** She "exits late, nearly frozen", but WORLD says time effects never slow the shadow-step. Shot 6 also says the ring over the lamppost's shadow "fades", which leaves nothing to catch her. In v2:
   - the step stays instant;
   - the ring in shot 6 hides in the lamppost's shadow;
   - in shot 8 she dives into her own shadow and leaps out of the lamppost's shadow, straight into his hidden slow field.

   This makes shots 5 and 8 a mirrored pair: the same move with the opposite result. She beat him by reading his rhythm, and he beats her by reading her habit.
4. **Impact drawing timing.** LOOK puts an impact drawing at the end of shot 5, but shot 5's own order puts it before his smirk fades. v2 gives exact times for all three impact drawings: 17.8 s, 24.8 s and 33.2 s.
5. **Lighting.** "No cinematic lighting" also removes the dusk light you want. v2 replaces it with a positive LIGHT block: flat cel lighting, one shadow tone, no flares and no bloom.
6. **Bus-stop glass.** In shot 7 the glass is shattered with no cause, and the bus stop is on REN's side. In v2, the shockwave of the last clash in shot 6 bursts it. REN then widens the slow-down over the whole crossing, and that bigger use is what makes his nose bleed.
7. **The Veil reset.** WORLD says the Veil restores everything, yet REN wipes his nose in shot 10. v2 makes this a rule: the Veil undoes damage but not the cost of his power. The cheek cut vanishes and the nosebleed stays.

## Decisions for you

- **MARA and the voices.** MARA's personality ("cool and watchful") and both voice cards are my proposals. Your prompt does not say how she behaves or how either of them sounds.
- **The sun.** Done in v3 as "low dusk sun on the left" (Image 6, the crossing). The lamppost's shadow has to fall on screen right for shots 5, 6 and 8.
- **Music.** Choose between music inside the take and music added in the edit (swap line below).
- **Text.** Choose between text inside the take and text added in the edit (swap line below).
- **Aspect ratio.** v2 uses 16:9, the TV anime frame. ITOKIRI used 21:9.

## Reference checklist (before generating)

- [ ] Each character sheet has a large face close-up. If it doesn't, add one. ITOKIRI added two face close-ups after the model drew the heroine with the wrong eyes, and each Iron String sheet has a large three-quarter portrait.
- [ ] The katana, daggers and watch are drawn in the same 2D style as the character sheets. A photo or a 3D render pulls a 3D look into the video. Anime Studio's Anime Props model can generate props in a chosen Style.
- [ ] Image 6 (the crossing) is an empty plate (no people) that already matches the LOCATION MAP: bus stop on the left, lamppost at the right curb with its shadow on the road, office block behind, and clear road between the two fighters.
- [ ] Desaturate the REN and MARA sheets side by side. They should still read as different silhouettes.

## Production plan

1. **Settings.** In the Anime Builder, set Genre to Fight, Tempo to Fast, Frame rate to 24, Language to English, Color to Auto (the prompt sets the palette), and Style to the same style your sheets were made in. Use 45 s and 16:9.
2. **Draft.** Paste `prompt-v3-short.txt` and generate. You are using your 2 free gens at 1080p for this.
3. **Notes.** Watch each draft and write notes by timecode, for example "17.8 s: cut on the wrong cheek". Any note that applies everywhere becomes a rule in the prompt, not a one-off fix.
4. **Final.** Run the corrected prompt at 1080p, 3 takes.
5. **Fix only what is marked.** Regenerate a broken stretch as a shorter clip. Set the frame before it As Start Frame, and the frame after it As End Frame, so the clip cuts back in.
6. **Music.** Generate the two cues in `music-cues.txt`.
7. **Edit.** Cut the best pieces from the takes, and check every join by comparing the last frame before the cut with the first frame after it. Trim stray flashes and black frames. Lay in the music cues, add the text overlays, and export at 1080p, 24 fps.
8. **Optional: the project page.** Fill in the Project brief (Context, Narrative, Visuals, Production, Status) and write a short making-of. That is the document your example link opens.

## Budget

| Step | Maths | Credits |
|---|---|---|
| Drafts | 45 s × 1 credit/s (480p) × 4 | 180 |
| Finals | 45 s × 2.5 credits/s (1080p) × 3 | 337.5 |
| Fixes (assumes two 15 s stretches) | 2 × 15 s × 2.5 credits/s | 75 |
| Music cues (480p, 2 versions each) | (20 s + 6 s) × 1 credit/s × 2 | 52 |
| **Total** | | **644.5** |

- On the Plus plan ($59 for 1,200 credits), that is about $31.69: 644.5 × 59 / 1,200 = 31.687, rounded to cents. Prices come from [Higgsfield's how-to](https://higgsfield.ai/blog/how-to-make-anime-videos), which Higgsfield checked on 2026-12-20.
- Unlimited mode, if your plan includes it, can make on-site generations free. Generations through MCP still use credits.
- The music cues are planned at 480p because the picture is thrown away. I have not checked whether audio quality changes with resolution.
- Since this plan was written, the music cues were shortened to 15 s and 4 s to fit the real cut. Two versions of each now cost 38 credits ((15 s + 4 s) × 1 credit/s × 2), not 52.
- For scale: ITOKIRI spent about 15.9 credits per finished second (4,282 credits / about 270 s). "Four and a half minutes" is approximate, and Kling's pricing differs from Anime Studio's. This plan spends 14.3 credits per finished second (644.5 / 45). One 1080p take spends 2.5. Most of that difference is takes that end up in the bin.

## Edit list

The takes don't land on the planned times. Use the edit list in `project-audit/AUDIT.md`, which uses the real timecodes of the recommended cut.

## Swap lines (to go back to your original choices)

- **Music inside the take.** In SOUND, replace the last sentence with: `Energetic shounen battle score from 10.0 s to 25.0 s and one orchestral sting at 39.0 s; no music anywhere else.` Then skip `music-cues.txt`. The trade-off is that you can't remove or re-time the music later, and it will jump wherever you cut between takes.
- **Text inside the take.** In POSITIVE CONSTRAINTS, replace the watch sentence with: `Text appears only on the watch: CHALLENGE SENT in shot 2A, ACCEPTED in shot 2B, and in shot 10 the panel reads VICTORY, +480 EXP, LEVEL 9 > 10, NEW SKILL: TIME WARP II.` Expect garbled letters on some takes.
- **MARA behind him in shot 5.** Replace `inside his guard, still on screen right` with `behind him on screen left, the only time she crosses to his side`. Then add to CAMERA RULE: `The one exception is 16.6-17.8 s in shot 5.`

## Prompt length

Anime Studio's prompt bar accepts at most 5,000 characters (confirmed by the error you hit). `prompt-v3-short.txt` is 4,830 characters when each image tag is counted as its full `@[Image N](image_N)` text.

To fit, v3 drops these parts of v2: the first-frame meaning and composition, the RHYTHM, PHYSICS and LIGHT blocks, most of the colour code, the blade timeline, the text descriptions of the reference images, and some sub-second timings. It keeps every shot, the left/right camera rule, the powers, the continuity line, both voice lines and the three impact-drawing times.

If a take shows a problem that one of the dropped blocks covered, swap that rule back in from `prompt-v2.txt` and cut something less important to make room.

## Sources

- ITOKIRI project page: <https://higgsfield.ai/@higgsfield.studio/projects/itokiri>
- ITOKIRI brief (opens from your example link): <https://higgsfield.ai/generate?projectId=63c68c87-5cd3-4488-9cdf-f24047b3e595&brief=1>
- Anime Studio: Full Anime Scene Breakdown (The Iron String): <https://higgsfield.ai/@higgsfield.studio/blogs/anime-studio-full-anime-scene-breakdown>
- MOVING DAY, a 45-second Anime Studio short in one generation: <https://higgsfield.ai/@brunobenetti/blogs/moving-day-anime-studio-45-second-anime-every-prompt>
- How to Make AI Anime Videos (settings, prices, limits): <https://higgsfield.ai/blog/how-to-make-anime-videos>

Content from these sources is paraphrased.
