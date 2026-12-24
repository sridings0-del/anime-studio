# Scene 3, the flurry: fight-scene research and gap analysis

*Written on 2026-12-24 | 13 sources | Confidence: high for the Higgsfield findings, which come from the platform's own guides and tools; medium for the general craft points, which rest on critics and fan sources.*

The question: what do we need to change in the prompt, the Anime Studio settings, the camera, the frame rate and the choreography so Scene 3 opens the fight as well as the best anime fights do? The scene is the audience's first reason to keep watching.

## Summary

The current prompt (`scenes/scene-3_the-flurry.txt`) already does several things the best examples do:
- Each fighter has a style that reads at a glance.
- The fight turns when MARA forms her second dagger.
- Damage stays.
- The sides are fixed.
- The ending hooks into Scene 4.

Measured against ITOKIRI, The Iron String and Anime Studio's own fight guidance, the scene is missing six things:

1. **Contrast in the rhythm.** All 17 shots run at much the same pace. The best fights hold still, then snap. They freeze for a split second on a hit and go silent before the biggest blow.
2. **Impact frames.** Our LOOK block bans flash frames. Every reference fight saves two or three for its decisive hit.
3. **A higher frame rate.** At 12 fps nothing in the clip can be on ones. Studio renders at 24 fps and only then drops frames. The Iron String used a higher frame rate for its fight. 24 fps costs the same.
4. **The fight's logic, written down.** The guidance builds a fight from four steps: a rule, a failed tactic, a counter that someone notices, and the cost of using it. Our turn is there but isn't spelt out. There are also no rules for aimed attacks or for the camera.
5. **Sound and music.** No silence is planned before the big hit. The film has no music anywhere, while both reference films scored their cut.
6. **The shot plan.** Studio's own fight card suggests 8–9 longer shots in 45 s, each chaining several moves. We have 17 short ones.

Everything on the prompt side can be changed for free. Four takes at 24 fps cost the same 180 credits as at 12 fps.

## 1. What the best examples do

### ITOKIRI, Higgsfield's own 4.5-minute film ([1])

- **Rhythm.** One of the five rules used across all 23 scenes is to start in silence, build to the strike, then go quiet. Show the pose before the swing, a smear, and the pose after.
- **Motion.** Key poses are held for half a second to a second while only cloth and hair move. Then they change "in a snap of two to four drawings". The fastest move is never shown clearly, only the poses either side of it. Stillness is a held drawing, never slow motion. The surroundings react before the body does.
- **Fight rules.** Every fight prompt carries these:
  - The geography is fixed and the camera stays on one side of the line between the fighters.
  - Every attack is aimed at the opponent's body.
  - Each exchange is cause, then effect, then a new situation.
  - A shot begins where the last one ended.
  - The fight moves through stages, each at its own speed: she tests, she is surprised, she pays, she reaches a low point, she decides, she finishes.
- **Flash frames.** They appear only on the exact frame where the blade passes through its target, as named in the shot list. When flashes turned up on every hit, the team removed the extras in the edit.
- **Camera.** In action shots it flies close and low like a small drone, never still. The drawn perspective leans and smears as it moves, but it never crosses the line.
- **Cost.** In the first cut the heroine won too easily, so every victory was rewritten to cost her a wound. A "her body in this scene" block carried each wound into the later scenes.
- **Faces.** Her face drifted until two face close-ups were added to every reference sheet and her features were named in every prompt.
- **Takes and music.** They ran three takes per scene. Stray musical tones crept in even with "no music" in the prompt, so one score ran across the whole edit.
- **Prompt length.** The longest prompts reached 32,768 characters on the direct Kling 4.5 route. Our route allows 5,000.

### The Iron String: Higgsfield's Western, as a guide ([2]) and as your YouTube video ([3])

The video you linked is the tutorial for this film, and the guide prints its full prompts.

- **Frame rate per scene.** It uses a lower rate for quiet scenes and a higher one for fast action. For the street fight the presenter tries a higher frame rate because the camera moves with the archer ([3] 12:45).
- **Geography.** The camera pulls back to one overhead shot just before the attack, so the fight stays readable through the extreme close-ups that follow ([3] 13:29).
- **Anticipation and impact frames.** She tucks her knees before the kick. At contact, two frames replace the whole street with a sketchy outline ([3] 14:13).
- **Cutting on action,** from the release of the arrow to the camera riding it ([3] 15:39).
- **Character in the motion.** The gunslinger barely moves his head to dodge, which shows his confidence. Lines of action give each of her dodges its energy ([3] 18:34).
- **Timing and spacing.** At 24 fps the acting is on twos and the fastest moves are on ones. The bowstring is drawn back in tiny steps, held, then snaps forward in one huge jump ([3] 19:21).
- **What went wrong in their takes:**
  - camera moves so smooth they felt like 3D;
  - music that drained the tension;
  - extra people appearing;
  - a revolver changing shape;
  - an arrow count that was ignored.

  These are at [3] 12:02, 14:56, 17:04 and 20:56.
- **Finishing.** They colour-matched a stretch of takes that had drifted. They also made a separate music cue in Anime Studio by asking for a black screen ([3] 21:40, 22:31).

### Anime Studio's own guidance ([4])

- **The fight card (`weight`):**
  - Aim for about 8–9 shots in 45 s, 4–7 s each, and put the speed inside each shot: commitment, contact, displacement and response in one view.
  - Change the angle when the audience needs new information.
  - Build the duel backward from the choice that wins it: a rule, a failed tactic, someone noticing the counter and using it, and the cost carried into the ending.
  - Give one or two accelerations a body camera.
  - Save two or three contrasting ink frames for the hardest hit, and keep effects away from the point of contact.
  - Keep the camera steady through the decisive pose.
- **Prompt writing (`direction`):**
  - Each action lasts 0.3–0.8 s, with a short wind-up and a snap, and an action shot holds 2–3 of them.
  - Place the key blow half a second earlier than wanted, because actions come late.
  - The key moment gets the boldest angle or the closest shot.
  - Fights carry 5–7 short lines thrown out while moving.
- **Settings (`settings`):**
  - Kling renders every clip at 24 fps and ignores frame-rate words in the prompt.
  - The `fps` setting drops drawings after the render. 12 fps is on twos, 16 fps gives smoother action that still reads as animation, and 24 fps is fully fluid.
- **Our route (`native`).** The prompt can be at most 5,000 characters. Studio rewrites our scene into its own Kling prompt and can change the staging.

### Community fight guides on Higgsfield

- **Contrast** ([5]). What separates good from bad AI animation is contrast: a slower beat before the fight, angles that move around the place, and a split-second freeze on each hit. Expect three to five prompt passes. Cut the best parts of two or three runs together rather than chasing one perfect take.
- **Camera and silence** ([6]). A "camera life" line stops the clip feeling like a slideshow: a handheld operator inside the fight, a jolt on every hit, whip pans and crash zooms. Silence before the biggest hit is "the best trick in the whole prompt".
- **Block template** ([7]). A 13-block template for direct Kling 4.5 prompts, with a fights-only camera-life block and a lighting line that starts with "Lock:".

### Animation craft

- **Frame-rate modulation** ([8]). Anime mixes ones, twos and threes within a scene: ones for a flurry or the pay-off after a big anticipation, twos for normal action. This gives Jujutsu Kaisen's fights their stop-start look.
- **Impact frames** ([9]). They are monochrome or otherwise stylised drawings, hidden in a sequence for a fraction of a second.
- **Ones, twos and anticipation** ([10]). Fights usually run on twos and switch to ones for bursts of speed or the moment of contact. A held wind-up makes the hit land harder.
- **Clarity** ([11], [12]). Viewers judge a fight on whether they can follow who is where and what each blow does.

## 2. Gap analysis

| # | Area | What the best do | Our Scene 3 now | Fix |
|---|---|---|---|---|
| 1 | Rhythm | Holds, then snaps; each stage at its own speed [1][5] | 17 shots of 2–4 s at much the same pace | Plan the speed of each stage: the onslaught fast, the moment she notices still, the second dagger slow, the clash frozen, the counter-flurry fastest, the reset breathing |
| 2 | Freeze on impact | A split-second freeze on each big hit [5][10] | None | Freeze for about 0.3 s on the first clash and on the crossed-dagger block, with only the scarf, ponytail and smoke moving |
| 3 | Impact frames | Two or three, on the decisive hit only [1][2][4] | Banned ("No flash frames") | Lift the ban and name one moment: the crossed daggers stopping his blade dead. Remove any stray flashes in the edit |
| 4 | Frame rate | Higher for fights; ones for the fastest moves [2][3][8] | 12 fps, so nothing can be on ones | Render at 24 fps for the same price. In our edit, keep the fastest exchanges at 24 and step the held beats and camera-led shots down to 12, as anime does. Fully fluid camera moves can look like 3D [3], which is why those step down |
| 5 | Fight logic | A rule, a failed tactic, a counter someone notices, the cost [4] | The turn is there but not stated | **Rule:** his reach and big arcs beat one short blade. **Failed tactic:** she blocks head-on and is driven back. **Notice:** her eyes follow his wide follow-through. **Counter:** two daggers trap the blade and get her inside his guard. **Cost:** his slit sleeve, and the kerb at his heels |
| 6 | Fight rules | Aimed attacks, fixed sides, crossings shown on screen, each shot picking up the last [1][4] | Screen direction only | Add one fight-rules line |
| 7 | Camera | One camera rule; a live operator in the exchanges; steady on the decisive pose; never a smooth 3D glide [1][3][4][6] | A good mix of angles, but no camera rule | Add a camera line: low and close, a jolt on each hit, whip pans with the swings, steady on the block, never a smooth glide |
| 8 | Shot plan | 8–9 longer shots that chain the action [4] | 17 short shots | About 12: long chained exchanges, plus short accents for the moment she notices, the second dagger and the impact |
| 9 | Anticipation and distortion | The hips load and a heel plants before a swing; smears; limbs stretched towards the lens; the background bends with the rush [1][3][4] | Smears and lens stretch on thrusts only | Name the wind-up on REN's big arcs and the background warp on the body-camera rush |
| 10 | Sound | Silence before the biggest hit; the sound follows the picture [1][6] | A list of effects | Steel rings, then dead silence through the freeze before the crossed-dagger impact. Wordless shouts on the big swings |
| 11 | Music | One score across the edit [1][3] | No music anywhere in the film | Keep the takes free of music so they can be cut together, then score the finished edit (decision 2) |
| 12 | Lines | 5–7 short lines in a fight [4], or a deliberate silence [1] | Nobody speaks | Decision 3 |
| 13 | Faces and counts | Face features named; counts and props stated [1][3] | Partly | Name the eyes: purple for REN, green for MARA. State one katana; one dagger until the second forms, then two; and the slit sleeve stays |
| 14 | Surprise | One thing the viewer doesn't expect ([4], `direction`) | The second dagger | Optional: the clash's shockwave ripples across the dome wall. That sets up REN landing on the dome in Scene 4 |
| 15 | Pilot | A short pilot before the full batch [1] | None | Optional: a 15 s pilot of the opening clash and the turn, for 15 credits |

## 3. What to keep

- **Stay on the Anime Studio route.** The direct Kling 4.5 route takes much longer prompts and follows them more exactly, at the same price: 45 credits for one 45 s draft [13]. But Scenes 1 to 2B were made on the Studio route. The guide says to keep one route for the whole film, so the look doesn't shift [4].
- **Keep the settings:** the Shounen Action style, English, 45 s, 480p drafts, four takes, the six references and `direction: fight`.
- **Keep the strengths listed in the Summary.** The opening shot behind REN's shoulder also picks up where Scene 2B ends, over REN's shoulder.

## 4. Decisions for you

1. **Frame rate for the fight scenes.** Choose one:
   - 24 fps, with mixed timing in the edit (recommended);
   - 16 fps, as a single compromise;
   - 12 fps, to match Scenes 1 to 2B.

   This reopens the earlier choice of 12 fps for every scene.
2. **Music.** Choose one:
   - score the finished film in the edit (recommended);
   - allow drums in Scene 3's takes, which would clash when takes are cut together;
   - keep the film without music.
3. **Lines.** Keep the fight wordless apart from shouts and breathing, or add two or three short lines.
4. **Pilot.** Run a 15 s pilot first for 15 credits, or go straight to four takes for 180.

## Budget

- **Balance:** 291.72 credits.
- **Scene 3:** four takes cost 180 credits, quoted on 2026-12-24, the same at 12 and 24 fps [13]. That leaves 111.72.
- **Scenes 4 and 5:** both still need drafting, at 45 s each. One take of each costs 90 credits, and two of each costs 180.

## Sources

1. Higgsfield, [How to make an anime episode with Higgsfield MCP in Claude](https://higgsfield.ai/guides/itokiri-anime) (ITOKIRI, updated 2026-12-19). The production guide, with full fight prompts and the five rules.
2. Higgsfield Studio, [Anime Studio: Full Anime Scene Breakdown](https://higgsfield.ai/@higgsfield.studio/blogs/anime-studio-full-anime-scene-breakdown) (The Iron String). Frame rate per scene, the fight and duel prompts, and finishing.
3. Higgsfield Animation, [How To Make Epic Anime Using AI (Full Tutorial)](https://www.youtube.com/watch?v=LFxKd0FbuQ4), YouTube. The same film as a video, read from its English captions. Timestamps are cited in the text.
4. Anime Studio skill references `weight`, `direction`, `settings`, `native` and `video`, loaded through Higgsfield MCP (`get_preset_instructions`) on 2026-12-24. They are not public pages.
5. kaye_creatives, [Anime Studio: How to Make Your Own Anime Fight Scene With One Prompt](https://higgsfield.ai/@kaye_creatives/blogs/anime-studio-how-to-make-your-own-anime-with-one-prompt) (2026-12-19). A community post.
6. tudormorari, [Kling 4.5 is insane with animations](https://higgsfield.ai/@tudormorari/blogs/kling-4-5-is-insane-with-animations) (2026-12-15). A community post.
7. dash_directed, [Kling 4.5 Preview prompt guide](https://higgsfield.ai/@dash_directed/blogs/kling-4-5-preview-prompt-guide) (2026-12-15). A community post.
8. Animation Obsessive, [Frame-Rate Modulation Is a Subtle Art with Visceral Power](https://animationobsessive.substack.com/p/a-subtle-art-with-visceral-power). An animation history newsletter.
9. Sakugabooru Blog, [Impact Frames](https://blog.sakugabooru.com/glossary/impact-frames/). A glossary entry.
10. DocumentaryTube, [Why Anime Fight Scenes Look So Good They Don't Feel Real](https://www.documentarytube.com/blog/what-makes-anime-fight-scenes-look-so-good-they-dont-feel-real/). A blog, used only to corroborate other sources.
11. DocumentaryTube, [Best anime fights 2015–2025: how to judge them](https://www.documentarytube.com/blog/best-anime-fights-2015-2025-how-to-judge-them-and-where-to-start/). A blog, used only to corroborate other sources.
12. AnimeTiger, [Best Anime Fight Choreography](https://animetiger.com/best-anime-fight-choreography/). A blog, used only to corroborate other sources.
13. Higgsfield `estimate_video_cost` quotes on 2026-12-24: Anime Studio, four takes of 45 s at 480p and 24 fps, 180 credits; Kling 4.5, one 45 s draft at 480p, 45 credits.

Wording from the sources is paraphrased, apart from the short marked quotes.

## Method

- Read both sources you gave in full. The guide was read as a web page. The video's page couldn't be read directly, so its English captions were fetched with yt-dlp in the Higgsfield sandbox.
- Read the Anime Studio skill's fight, prompt, settings and route references.
- Found the Iron String guide and three community fight guides by searching Higgsfield's site.
- Checked the craft points against five animation sources.
- Quoted the prices with `estimate_video_cost`.
- Compared every finding with the current Scene 3 prompt, line by line.

Two things weren't found:
- Any measurement of how closely Studio keeps a prompt's shot count in fights.
- Any statement of whether Kling draws holds when the prompt asks for them.

## Decisions taken on 2026-12-24

1. 24 fps for the fight scenes, with mixed timing in the edit.
2. No music in the takes; one score for the finished film.
3. Wordless apart from shouts and breathing.
4. A 15 s pilot before the four-take batch.

The rewritten prompt is `scenes/scene-3_the-flurry.txt` and the pilot is `scenes/scene-3_pilot-15s.txt`.
