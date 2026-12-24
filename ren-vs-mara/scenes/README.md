# REN vs MARA: scene prompts

Written on 2026-12-23 from `../BIBLE.md`. There are six prompts, one per Anime Studio generation, in playback order. Scenes 1, 2A and 2B have been drafted, cut and locked; the trials and edits are recorded below.

## Files

| Scene | File | Render | Shots | Characters (MCP / prompt bar) | Words |
|---|---|---|---|---|---|
| 1, the bus stop | `scene-1_bus-stop.txt` | 45 s | 13 | 4,378 / 4,582 | 774 |
| 2A, into town | `scene-2a_into-town.txt` | 40 s | 14 | 4,672 / 4,926 | 771 |
| 2B, the Veil | `scene-2b_the-veil.txt` | 20 s | 9 | 3,990 / 4,194 | 683 |
| 3, the flurry | `scene-3_the-flurry.txt` (rewritten 2026-12-24) | 45 s | 12 | 4,742 / 4,898 | 799 |
| 3, pilot | `scene-3_pilot-15s.txt` (version 2) | 15 s | 6 | 3,471 / 3,591 | 585 |
| 4, acceleration | `scene-4_acceleration.txt` | 45 s | 18 | 4,368 / 4,512 | 744 |
| 5, the finish | `scene-5_the-finish.txt` | 45 s | 19 | 4,599 / 4,841 | 790 |

- The prompts follow Higgsfield's Anime Studio guidance (`/anime-studio/references/native` and `direction`), with these blocks in order: SOUND, REFERENCES, title line, CHARACTERS, EDITING, LOOK, SHOTS, TALK.
- Every prompt is under the 5,000-character limit in both forms. The MCP form counts each tag as `@image1`. The prompt-bar form counts each tag as `@[Image 1](image_1)`.
- Shot timings run from 0 to the render length with no gaps. Each prompt is at most 800 words, and its SHOTS block holds at least 60% of the words.
- Every finished clip will be a little shorter than its render, because Studio opens on its own reference sheet and trims it off. Your earlier 45-second takes came back at about 44 s.
- The CHARACTERS lines in the fight scenes run past the guide's 15 words per character. They carry the katana hand and the fighting styles from the bible.

## Settings (the same for every scene)

- **Model:** Anime Studio (`animation_studio_video`).
- **Style:** Shounen Action (`{"source":"higgsfield","id":"shounen"}`), confirmed on 2026-12-23. Use the same style for all six. Leave the palette unset, so the colours of the locked looks stay.
- **Language:** English (`en`). The model defaults to Japanese, so set this every time.
- **Frame rate:** 12 for Scenes 1, 2A and 2B, to match the locked Scene 1 cut. From Scene 3, the fight scenes render at 24 (decided on 2026-12-24, same price). Studio draws every clip at 24 fps and the setting only drops drawings afterwards, so in the edit the fastest exchanges stay at 24 and the held beats and camera-led shots step down to 12, as anime mixes them. The finished film will run at 24 fps, with the 12 fps scenes' frames doubled, which looks the same. **Sound:** on.
- **Music:** none in any take, so takes can be cut together. One score is added to the finished film (decided on 2026-12-24). **Aspect ratio:** 16:9, which the model fixes when reference images are attached.
- **Scene type (`direction`):** leave it unset for Scenes 1 and 2A, and use `fight` for 2B, 3, 4 and 5. Leave the tempo unset: the prompts number their own shots.
- **Resolution:** 480p drafts first. A draft you like is then finalized to 1080p with `draft_job_id`.
- **Run id:** `anime_studio-PijY2JkRwODrBe2a-kLQQpMNIaDov7nAN`, sent in `params` on every generation.

## References, in attachment order

Attach the images as `image_references` in exactly this order: `@image1` is the first picture attached. In the prompt bar, attach them in the same order and type `@` to insert each picture's tag where the prompt says `@imageN`.

**Scene 1**

1. REN, main look `1f8760b6-bbb6-43c6-be54-1c56f167fe4c`
2. Rural bus stop `4309500e-0963-45b3-a11f-c722a9f2979e`
3. Local bus, side without doors `c7ec666d-0059-4636-853f-c89283b590cc` (in place of the door-side view `83aa023f…`)
4. Local bus interior, main look (late afternoon, countryside) `f437a143-e901-470e-b382-93d578d54659`
5. Wrist watch, face-on `0f6025a4-345d-4cf5-b0ca-384dd1f31051`
6. Country road, Side-on from the paddy `576b9d5d-6f7e-4d4b-a268-e982f665a0d6`
7. Country road, main look (the road to town) `e7273abe-2239-4034-afa0-406eddefa7e5`
8. Local bus, rear three-quarter `3bc43238-d578-4564-aea8-b418ec599a5d`

**Scene 2A**

1. REN `1f8760b6-bbb6-43c6-be54-1c56f167fe4c`
2. MARA `fded5545-48bd-4fa9-b492-7e6ca6883878`
3. Passersby `bb4c23d0-231f-413b-a9ba-d1195ddf1b6a`
4. Local bus interior, main look `f437a143-e901-470e-b382-93d578d54659`
5. Wrist watch, Inventory `6750e7a7-9604-4574-bd2e-698600bd4533`
6. Country road, Edge of town `ef1b61cd-4f43-4401-af43-62e53c8653cf`
7. Crossroads, main look `14c2241e-bf75-4ea2-b53e-3fda53ed7078`
8. Wrist watch, Challenge sent `4972ea14-2968-464d-83db-971c5bd38e3e`
9. Wrist watch, Challenge alert `89ea0319-2b2c-4906-86f0-cc36729718ba`
10. Local bus, side without doors `c7ec666d-0059-4636-853f-c89283b590cc`. It takes the place of the Accepted screen `074e1887…`, to stay within 10 references. Shot 13 now describes the ACCEPTED screen in words.

**Scene 2B**

1. REN `1f8760b6-bbb6-43c6-be54-1c56f167fe4c`
2. MARA `fded5545-48bd-4fa9-b492-7e6ca6883878`
3. REN's katana `fa7cbfc6-8a71-45de-9382-4d557039294e`
4. Shadow dagger `34b5ffb4-5490-4350-94db-0899c83a0052`
5. Crossroads, High angle `622a1b9d-6cf5-408e-8923-19de30f409a8` (the prompt asks for it without its window frame)
6. The Veil, outside (main look) `fbf7bfe7-8683-4286-b58b-c5d2188b632c`
7. The Veil, Inside, eye level `d11eaaeb-fb75-4d29-9f76-2018a9610c11`
8. Passersby `bb4c23d0-231f-413b-a9ba-d1195ddf1b6a`

**Scenes 3 and 4** (the same six)

1. REN `1f8760b6-bbb6-43c6-be54-1c56f167fe4c`
2. MARA `fded5545-48bd-4fa9-b492-7e6ca6883878`
3. REN's katana `fa7cbfc6-8a71-45de-9382-4d557039294e`
4. Shadow dagger `34b5ffb4-5490-4350-94db-0899c83a0052`
5. The Veil, Inside, eye level `d11eaaeb-fb75-4d29-9f76-2018a9610c11`
6. The Veil, Inside, high angle `c336c84d-f8af-40c2-b00f-6bd5693740c7`

**Scene 5**

1. REN `1f8760b6-bbb6-43c6-be54-1c56f167fe4c`
2. MARA `fded5545-48bd-4fa9-b492-7e6ca6883878`
3. REN's katana `fa7cbfc6-8a71-45de-9382-4d557039294e`
4. Shadow dagger `34b5ffb4-5490-4350-94db-0899c83a0052`
5. The Veil, Inside, eye level `d11eaaeb-fb75-4d29-9f76-2018a9610c11`
6. The Veil, Inside, high angle `c336c84d-f8af-40c2-b00f-6bd5693740c7`
7. The Veil, outside `fbf7bfe7-8683-4286-b58b-c5d2188b632c`
8. Crossroads, main look `14c2241e-bf75-4ea2-b53e-3fda53ed7078` (the full colour after the dome lifts)
9. Wrist watch, HP 0% `26dcc59d-0adf-4979-8de4-24c58ac1ef05`
10. Wrist watch, Level up `ee5036a6-fffe-4d27-9426-fe3d264eeab2`

## How the bible is carried into the prompts

- **Hidden message (Scene 1):** the watch only beeps and blinks cyan. Its screen faces REN, never the camera, and the bus hides him before it can be seen.
- **Weapons:** REN has no sword and MARA no daggers until the Veil forms. The katana is always in REN's right hand. MARA holds one dagger in her right hand until she forms the second in Scene 3.
- **The Veil (2B):** a ring of pale light, then panels that rise while the colour drains inside them, then the seal with a shockwave and the hush. In Scene 5 it lifts and the colour and city noise come back.
- **Powers:** acceleration is a dark purple outline with afterimages, and the katana's hourglass glows dark purple. Deceleration is a bright purple outline with ripple rings, and the mark and the hourglass flare bright purple.
- **Fighting styles:** REN fights with big sweeping arcs and leaps, MARA with tight low spins and reverse-grip stabs.
- **Bus doors:** the doors are on the bus's left side, which faces the kerb. Shots from across the road show its side without doors, and REN gets on and off through doors that open onto the kerb.
- **Damage:** REN is 17, so blows land but there is no blood and no wound, and only cloth and asphalt show damage. All of it disappears when the dome lifts.

## Continuity between scenes

The scenes can be drafted in parallel: each one is staged from the locked images and states its starting facts in words. Check every join once the drafts are back.

| Join | Compare | Both sides should show |
|---|---|---|
| 1 → 2A | REN's seat | REN in a window seat on the sunny side of the same bus interior |
| 2A → 2B | positions | REN at the near-left corner by the curved-balcony apartment, MARA on the diagonally opposite corner, in front of the old wooden house, two crossings away |
| 2B → 3 | weapons, sides | the katana in REN's right hand and one reverse-grip dagger in MARA's right hand; REN on the left, MARA on the right |
| 3 → 4 | damage, weapons | REN's left sleeve slit, cracks in the asphalt, two daggers; REN on the left, MARA on the right |
| 4 → 5 | mark, damage, sides | the bright purple hourglass on MARA's left shoulder and her coat torn at the hip; the sides are swapped, so REN is on the right and MARA on the left |

**If a join doesn't match:** first change the next scene's words to match what was drawn, which costs nothing, and redraft only that scene. Regenerate the earlier scene only when the mismatch breaks the story, for example a missing tag mark.

## Scene 1 trial, 2026-12-23

At your request, Scene 1 was lengthened from 30 s to 45 s and drafted as one batch of 4 takes, so you can pick the best. The prompt was re-timed to 13 shots over 45 s, with the same beats in the same order. Four shots were added: his trainer tapping on the bus, his view out of the window, a close-up for the pause between the two lines, and a closing wide of the bus heading to town.

- **Settings:** 480p, 45 s, 12 fps (not the 24 planned for the film), Shounen Action, English, sound on, 8 references, in the folder "Scene 1 - the bus stop".
- **Cost:** 180 credits (4 takes × 45 s × 1 credit/s), quoted by `estimate_video_cost`.
- **Jobs:** take A `eac05834-a12c-48cf-904f-848b1e6ea6e9`, take B `3c7d8ae6-f980-4cc4-94d2-f8794c50e043`, take C `629cfb3f-9001-4957-99e1-d9c5393abd43`, take D `14f03e7c-3658-4cdc-a50f-88bd0c25eafd`.
- If 12 fps is kept, every other scene should use 12 fps too, so the film's motion matches.

**Results.** All four takes came back at 848×480 and 12 fps, with an AAC sound track. Local copies are in `takes-scene-1/`. These notes come from contact sheets with one frame every 3 s, plus single frames. The sound was not checked.

| Take | Length | Notes |
|---|---|---|
| A | 43.52 s | All the beats. The clearest shot of him checking his watch from across the road. He grins at the camera through the window glass in shot 10, and looks towards the camera on the last line. |
| B | 42.50 s | Drops the opening close-up and starts on the wide shot. The eye lines out of the window are right. |
| C | 44.42 s | All 13 shots in order, and the best opening: he puffs the hair off his forehead. On the last line he grins straight at the camera. |
| D | 44.92 s | All 13 shots in order. He gazes out of the window on both lines, as written, and it ends on the bus driving away to town. For about a second at 15.5 s he's seen from behind at the doors before he turns and steps in. |

In every take the watch screen stays dark apart from its cyan light bars, so the message is never shown, and no take opens on a leftover reference sheet.

**Your choice and feedback.** You chose take D, with two fixes to make before locking it:

1. The bus doors open on the road side, not at the shelter. The locked bus is correct: facing it front-on, its doors are on the right. The cause was shot 4, which looks from across the road at the side of the bus that has no doors. The model had pictures of the door side only, so it drew doors on the side facing the camera. The fixes: a new look of the bus's side without doors, shot 4 reworded so that side faces the camera, and shot 5 reworded so the shelter is behind him as he steps in. Scene 2A is staged the same way when he gets off.
2. As he steps onto the bus he looks at the camera. Shot 5 now has him glance to the left of frame, down the bus towards the seats.

Take D also showed the door side to the camera in shot 7, as the bus pulls away past the paddy, so shot 7 now names the bus's side without doors too.

## Scene 1 trial 2, 2026-12-23

After your feedback on take D, Scene 1 was drafted again as a batch of 4 takes, with the same settings as trial 1: 480p, 45 s, 12 fps, Shounen Action, English and sound on.

- **Prompt changes:** the bus shows its side without doors to the camera in shots 4 and 7. In shot 5 the doors open onto the shelter's concrete, and REN glances to the left of frame, down the bus, as he steps in.
- **References:** the same 8, except that `@image3` is now the bus's side without doors (`c7ec666d…`) in place of the door-side view.
- **Cost:** 180 credits (4 takes × 45 s × 1 credit/s), quoted by `estimate_video_cost`.
- **Jobs:** take E `da47abc7-7689-4fc4-a393-92c63aac3465`, take F `155f3eef-85d0-482d-9eb1-eaa9a4a17e18`, take G `ceda2cea-0b9c-4b88-b67e-3a981be16f6a`, take H `d71df365-12c4-4125-bb1b-190ee60f8429`.
**Results.** All four came back at 848×480 and 12 fps, with an AAC sound track. Local copies are in `takes-scene-1/`. These notes come from contact sheets, single frames and a speech-to-text check of the sound (faster-whisper `base.en` with voice-activity filtering). Nobody has listened to the sound yet.

| Take | Length | Notes |
|---|---|---|
| E | 43.50 s | Unusable. From about 9 s, a smeared grid of bars and light streaks covers almost every frame, and the watch screen faces the camera at about 9 s. |
| F | 42.52 s | The only take where he turns and looks left down the bus as he steps on. He looks into the camera as he walks up the aisle (about 16.5–18.5 s) and through the window on the first line. The speech check clearly picks up only the second line. |
| G | 44.27 s | As he steps on he faces the camera, with his eyes glancing left. He gazes out of the window on both lines, and the speech check picks up both. |
| H | 43.92 s | As he steps on he looks at the camera, then to the right. He looks into the camera through the window on the first line. The speech check picks up both lines. |

In F, G and H the bus pulls in with its side without doors to the camera, and he steps on with the shelter behind him. All three still show one narrow door near the back of the bus in shot 7, which the locked side without doors doesn't have.

## Scene 1 edit, 2026-12-23

**Locked on 2026-12-23** as the final cut of Scene 1, and marked approved in the project.

The moments you picked from the takes were cut together into one 39.42 s edit at 480p and 12 fps. It uses take D for the opening two shots, take G from the watch close-up to the bus pulling away, and take H from the foot tap to the end. The cut list, sound notes and open points are in `edit-scene-1/STORYBOARD.md`. The edit is `scene1_edit_v1.mp4` in the "Scene 1 - the bus stop" folder (media `8bf68ee7-6d50-4255-8862-ff8e30cc3213`), with a local copy in `edit-scene-1/`. It cost no credits: it was cut with ffmpeg in the Higgsfield sandbox.

## Scene 2A trial, 2026-12-23

After the preview stills, Scene 2A was drafted as a batch of 4 takes.

- **Settings:** 480p, 40 s, 12 fps, Shounen Action, English, sound on, the 10 references listed above, in the folder "Scene 2A - into town".
- **Changes since the prompt was first written:**
  - REN and MARA stand on diagonally opposite corners, two crossings apart, with MARA in front of the wooden house.
  - Passersby keep to the pavements and walk straight across the zebra crossings from kerb to kerb.
  - In shot 12, MARA is on her corner's pavement.
  - In shots 6 and 14, REN's eyes are on MARA across the junction, not on the camera.
  - The bus's side without doors faces the camera in shot 4.
- **Cost:** 160 credits (4 takes × 40 s × 1 credit/s), quoted by `estimate_video_cost`.
- **Jobs:** take A `29d0e6dd-7922-49a2-96d5-ca8e7330d275`, take B `5e5894bf-1af6-4e0f-a42d-cf41b8e85fba`, take C `82dd18bc-72c1-4995-b0d1-6211ce08b4f5`, take D `e1c62b4e-1f1d-46ce-b663-2da2c6f82c1e`.
**Results.** All four came back at 848×480 and 12 fps, with an AAC sound track. Local copies are in `takes-scene-2a/`. These notes come from contact sheets, single frames and a speech-to-text check of the sound (faster-whisper `base.en`). Nobody has listened to the sound yet.

| Take | Length | Notes |
|---|---|---|
| A | 39.75 s | REN looks across the junction, away from the camera, in shots 6 and 14, as asked. The stand-off (shot 9) is filmed from low down, with MARA close to the camera on the corner next to REN's, one crossing away. |
| B | 38.95 s | Shot 1 adds a floating INVENTORY hologram. In shot 4 the bus shows its doors to the camera. Shot 5 happens at the edge of a crossing instead of on a pavement. REN looks into the camera in shots 6 and 14. In the stand-off they stand on diagonal corners, but with a crossing drawn straight between them. |
| C | 39.28 s | The stand-off matches the plan: high up, REN at the lower left and MARA on the diagonally opposite corner, with the white cross between them, and the birds take off. The ACCEPTED screen is the clearest. REN looks towards the camera in shot 6. The speech check placed "Let's go" at about 32 s, during MARA's shot. *Corrected on 2026-12-24:* the line is at about 38.1–38.6 s, in shot 14; the sound at about 32 s is her watch buzzing. |
| D | 39.83 s | The stand-off is high, on diagonal corners, but with an extra crossing drawn straight between them, and the birds sit along the wires. The CHALLENGE SENT screen shows crossed swords, like the locked screen. REN looks into the camera in shots 6 and 14. |

- In shot 4, A, C and D pull away with the side without doors to the camera. What looks like the same narrow door near the back as in Scene 1 may still be there.
- In shot 7, every take has MARA on a pavement at her corner, not in the road.
- The speech check hears "It's time." and "Let's go." in every take.
- The trial cost 160 credits, which left a balance of 371.72.

## Scene 2A edit, 2026-12-24

**Locked on 2026-12-24** as the final cut of Scene 2A, and marked approved in the project.

The moments you picked from the takes, as 16 snips, were cut together into one 39.33 s edit at 480p and 12 fps. It uses take C for the opening shot, take A from the window glance to the bus pulling away, take D for the walk past the child, take C from the corner to the high angle, take A for "It's time." and CHALLENGE SENT, take C for MARA's glance at her watch, take A for ACCEPT, and take C for the closing grin and "Let's go." The cut list, how each snip was matched, the sound notes and the open points are in `edit-scene-2a/STORYBOARD.md`. The edit is `scene2a_edit_v1.mp4` in the "Scene 2A - into town" folder (media `545d202a-028d-4980-adb0-aa98990afa77`), with a local copy in `edit-scene-2a/`. It cost no credits: it was cut with ffmpeg in the Higgsfield sandbox.

## Scene 2B trial, 2026-12-24

At your request, Scene 2B went straight to a batch of 4 takes, with no preview stills.

- **Settings:** 480p, 20 s, 12 fps, Shounen Action, English, sound on, scene type `fight`, the 8 references listed above, in the folder "Scene 2B - the Veil".
- **Changes to the prompt before the run,** from what Scenes 1 and 2A taught:
  - Shot 2 names the corners from Scene 2A: REN by the cream apartment with curved balconies, MARA in front of the wooden house, with the white cross between them.
  - Every shot that shows REN's or MARA's face says where they look: at each other, not at the camera.
  - Both are empty-handed until the katana forms in shot 7.
  - Passersby keep to the pavements and zebra crossings.
  - Shot 9 puts REN in the near left foreground and MARA far right, to match the start of Scene 3.
- **Cost:** 80 credits (4 takes × 20 s × 1 credit/s), quoted by `estimate_video_cost`. That leaves a balance of 291.72.
- **Jobs:** take A `4326858e-d792-40ae-9978-7c6fd912db1d`, take B `6cad8fae-a16b-49b3-9ab0-302a5ca85155`, take C `2b17c116-7154-4936-9f7b-619e9051c376`, take D `85711b55-35c4-4ed7-a8b7-a4e447f7de03`.

**Results.** All four came back at 848×480 and 12 fps, with an AAC sound track. Local copies are in `takes-scene-2b/`. These notes come from contact sheets with one frame a second, closer frames of the high angle, MARA's dagger shot and the katana, a speech-to-text check (faster-whisper `small.en`) and the loudness of each second. Nobody has listened to the sound yet.

| Take | Length | Notes |
|---|---|---|
| A | 19.17 s | The deepest hush: the sound falls to about −55 dB in the second after the dome seals. The panels rise in a wide shot from the pavement, with passersby watching. The katana matches the locked design, with the hourglass etched where the blade meets the grip. MARA's dagger shot crops her face off at the neck. It ends on a close of MARA crouching, after the over-the-shoulder shot. |
| B | 19.00 s | The best seal: looking straight up as the ring closes against the evening sky. In the dagger shot MARA is seen side-on, looking left towards REN. A strong last shot: REN low in the near left, MARA crouched far right. In shot 6 they stand side by side at the same distance. The katana close-up shows the blade but not the hourglass. |
| C | 19.33 s | Shot 2 is drawn at eye level, not from above, with REN and MARA side by side in the road. The katana close-up is so tight that the blade reads as a broad cleaver. MARA's dagger shot crops her face off. A good low angle as the panels rise and grey, with REN near left and MARA far right. |
| D | 19.50 s | The closest to the plan. The high angle shows the ring closing around the white cross, with REN and MARA diagonally opposite. In the low angle the panels rise and grey behind REN near left and MARA far right. The katana matches the locked design, hourglass included. MARA's face is in the dagger shot, eyes to the left. A strong last shot in the same staging as B. |

- **No speech** in any take, as written. Every take has the boom of the seal at about 7–9 s, then a hush.
- **Inside the dome** the ground and buildings are greyed while REN and MARA keep their colour, in every take.
- **Corners:** in the high angle, the two of them stand on zebra crossings inside the ring rather than on the corner pavements where Scene 2A left them. In A, REN is on his corner's pavement and MARA is on a crossing. In B and D, both are on crossings. In C, both stand in the road.
- Passersby stay outside the ring, on the pavements and crossings, as far as the frames show.

## Scene 2B edit, 2026-12-24

**Locked on 2026-12-24** as the final cut of Scene 2B, and marked approved in the project.

At your request, the edit uses take B up to its shot change at 11.917 s (0:11 on the player), then take C from its shot of REN's open hand to the end. It runs 18.92 s at 480p and 12 fps. The cut list, sound notes and open points are in `edit-scene-2b/STORYBOARD.md`. The edit is `scene2b_edit_v1.mp4` in the "Scene 2B - the Veil" folder (media `b65b0fbd-8395-4acd-ae62-98c87a965485`), with a local copy in `edit-scene-2b/`. It cost no credits: it was cut with ffmpeg in the Higgsfield sandbox.

## Scene 3 rewrite and pilot, 2026-12-24

The Scene 3 prompt was rewritten from the gap analysis in `../research/scene-3-fight-gap-analysis.md`, after your four decisions: 24 fps with mixed timing in the edit, no music in the takes and one score for the finished film, a fight that is wordless apart from shouts and breathing, and a pilot before the batch.

- **What changed in the prompt:**
  - 12 shots instead of 17, chaining several moves in the longer shots.
  - New FIGHT and CAMERA lines: every strike aimed at the body; sides change only on screen; a low, close, handheld camera that jolts on hits and holds steady on the decisive block, never gliding like 3D.
  - LOOK now asks for held poses that snap in two to four drawings, smears on the fastest strikes, and impact frames in one named shot only. The ban on flash frames is gone.
  - A freeze on the first clash; dead silence, then two impact frames, as her crossed daggers stop his blade; a ripple across the dome wall that sets up Scene 4.
  - The fight's logic is spelt out: her single-dagger block fails, she notices his wide follow-through, the second dagger forms, and the trap gets her inside his guard.
  - Shouts and breathing only; REN's purple eyes named.
- **The pilot:** `scene-3_pilot-15s.txt`, the opening clash and the turn compressed into 15 s and 6 shots, with the same rule blocks as the full prompt. Its SHOTS block is 45% of the words, below the guide's 60%, because a 15 s clip carries the full scene's rules.
- **Settings:** 480p, 15 s, 24 fps, Shounen Action, English, sound on, scene type `fight`, the six Scene 3 references, in the folder "Scene 3 - the flurry".
- **Cost:** 15 credits, quoted by `estimate_video_cost`. That leaves a balance of 276.72.
- **Job:** `8d9a48b1-4dd1-44a5-8319-e980b5a63b3a`.

**Pilot results.** It came back at 14.33 s, 848×480 and 24 fps (344 frames), with sound. The local copy is `takes-scene-3/pilot_8d9a48b1.mp4`. These notes come from a contact sheet, frame-by-frame difference measurements, the loudness of every quarter second and a speech-to-text check (faster-whisper `small.en`). Nobody has listened to it yet.

What worked:
- **Shots:** all six shots, in order. Each starts about 0.7 s earlier than written, because Studio trims its own sheet off the front.
- **The freeze:** on the first clash the picture all but stops for about 0.9 s (2.8–3.75 s), with only smoke and hair moving. Then her boots skid back. That is longer than "a split second"; it can be shortened in the edit.
- **Impact frames:** four frames at 11.21–11.33 s alternate black ink on white and the reverse. They fall exactly on the crossed-dagger clash, and there are none anywhere else.
- **The silence:** the sound falls to about −40 dB from 9.5 s, and the clash lands at −13 dB at 11.25 s.
- **The second dagger:** smoke coils into her left hand and hardens into a dagger.
- **Sides:** REN is on the left and MARA on the right throughout.
- **Speech:** the only word is one shout of "Yeah!" at about 2 s.
- **24 fps:** 89% of the frames are new drawings. Kling also drew some stretches on twos by itself, for example 9.8–11.1 s.

What didn't work, and the fixes made to the full prompt:
- **The greyed dome:** the junction, buildings and sky came out in full colour, which doesn't match Scene 2B. Trimming the prompt had removed the words that asked for it. Scene 2B's sentence is now back in LOOK ("Inside the dome all is greyed except REN, MARA and their weapons"), and the title says "in the greyed dome".
- **The wide tracking shot:** it showed the two side by side in profile. Shot 3 now asks for a low diagonal with MARA nearer the camera.
- **The ripple across the dome wall** is not visible. It was later dropped to make room for the camera fixes below.

**Your note on the camera, and the fixes.** You saw that from 0:04 to 0:07 the camera settles into a side pan and slows, so the fight loses its momentum straight after the first swing. The measurements agree:
- From 4.2 to 4.8 s the camera is locked and almost nothing moves, after her boots skid back.
- From 4.8 to 7.8 s the camera pans sideways at a steady 1–2 pixels a frame (on a 424-pixel-wide copy), with both fighters side by side in profile.

The likely causes in the prompt, and what changed:
- **Shot 2 ran out of action.** After the freeze and the skid, nothing else happened. The freeze is now "a quarter second" (the pilot's "split second" became about 0.9 s), the shot is a second shorter, and REN "is already spinning into his next cut. Cut on the spin."
- **"WIDE, fast TRACKING" was read as a side dolly.** Shot 3 is now a low-angle, fast quarter orbit with his spin, with MARA nearer the camera.
- **LOOK asked every pose to "hold a beat",** which invites lingering. LOOK now says moves snap in two to four drawings; holds happen only where a shot asks for a freeze.
- **The CAMERA line didn't forbid slowing.** It now reads: close and low, never still or slowing; it rides in with each attack, whips round with each swing and crash-zooms into hits, the background streaking; only the crossed-dagger block holds steady. This follows the camera block in ITOKIRI's fight prompts.
- **Cut mid-move** is added to EDITING. Three more shots get a camera move with the action: shot 7 drops into her spin and springs back with her, shot 9 is a crash zoom, and shot 10 rushes in behind MARA.
- The timeline moved half a second earlier from shot 2 to shot 6, so the crossed-dagger clash comes at 16 s.

**Pilot 2.** At your request the pilot ran again with these fixes (`scene-3_pilot-15s.txt`, version 2), on the same settings and references. It cost 15 credits, leaving a balance of 261.72. Job: `22a6e5fb-1817-4290-9af6-d26589892c14`. It came back at 14.83 s and 24 fps (356 frames). The local copy is `takes-scene-3/pilot2_22a6e5fb.mp4`. It was checked in the same way as pilot 1.

What improved:
- **Momentum after the first clash.** After the freeze, the camera whips and orbits with REN's spin. From 4.8 to 7 s the picture moves three to four times as much as in pilot 1, measured as the mean change between frames. The background streaks on the rush.
- **The impact frames:** six frames of white ink on black at 11.25–11.46 s, on the crossed-dagger clash only.
- **The silence:** it falls to −50 dB just before the clash, which lands at −14 dB.
- **The grey:** the picture is more muted than pilot 1, but still warmer than Scene 2B. Median saturation is 13–21, against 20–21 in pilot 1 and 9 in 2B's wide shot inside the dome (0–255 scale, on a 424×240 copy).
- **Speech:** the only sound like a word is one shout, heard as "Whoa", at about 1.5 s.

What still needs fixing, and the changes made to the full prompt:
- **Sides flipped.** From the first clash on, MARA is mostly on the left and REN on the right. The first flip happens at the cut into the clash, and the orbit swings it again. EDITING now says REN is always on the left of frame and MARA on the right, and the camera never crosses the line. Shot 2 names REN on the left, and shot 3's orbit "never crosses the line", with MARA nearer the camera on the right.
- **Not grey enough.** LOOK now says the road, buildings and sky are grey as in the dome-inside reference, and only REN, MARA and their weapons keep colour. The light phrase says the afternoon is "greyed by the dome", and shots 4 and 12 name the grey asphalt again.
- **The freeze still runs long.** The clash holds for about 0.8 s (3.38–4.17 s), then drifts slowly until the cut at 4.79 s. Shot 2 is now half a second shorter, and the freeze can be trimmed to about a quarter second in the edit.
- To stay within 800 words, "No bloom or flares" and the outcomes in the FIGHT line ("ending in a block, dodge or hit") were cut.

## Scene 3 trial, 2026-12-24

After pilot 2 you approved the full batch.

- **Prompt:** `scene-3_the-flurry.txt` as it stands after pilot 2: 12 shots, 799 words.
- **Settings:** 480p, 45 s, 24 fps, Shounen Action, English, sound on, scene type `fight`, the six Scene 3 references, in the folder "Scene 3 - the flurry".
- **Cost:** 180 credits (4 takes × 45 s × 1 credit/s), quoted by `estimate_video_cost`. That leaves a balance of 81.72.
- **Jobs:** take A `93de0a75-5c75-4815-ba89-be13729a97a9`, take B `b0f6fd14-3f87-4494-a9aa-37f29407c3e2`, take C `6aa2da80-c4e4-4c8d-83b5-213feef09e8b`, take D `54495b5f-5613-44ce-9aa6-c2a14435b6f3`.

**Results.** All four came back at 848×480 and 24 fps, with sound. Local copies are in `takes-scene-3/`. These notes come from:
- contact sheets with one frame a second;
- shot changes and movement measured frame by frame;
- the median saturation of each second, where 2B's wide shot inside the dome measures 9 on a 0–255 scale;
- which side REN is on, read from where his red scarf sits against her green hair;
- loudness, and a speech-to-text check (faster-whisper `small.en`).

Nobody has listened to them yet.

| Take | Length | Notes |
|---|---|---|
| A | 44.75 s | The greyest: saturation 5–11, as in 2B. The first clash freezes for about 0.5 s (3.96–4.42 s), the closest to what was asked. Big white smears on the spinning sweep (5.5 s) and on the breakout arc (33.5 s). Cracks spread across the asphalt in the overhead (10.5–12.5 s). No words heard. |
| B | 44.83 s | Grey: saturation 10–15. No freeze on the first clash, so the action never stops. The fastest cutting, with whip pans at 8.8–9.5 s and 27–31.5 s. A laugh-like shout at 2.7 s. |
| C | 44.21 s | Grey: saturation 6–14. A 0.6 s freeze on the first clash (2.83–3.46 s). The clearest back-handspring (20.5 s). One "Yeah!" at 0.6 s. |
| D | 43.79 s | The most movement in the first 9 s, and the clearest torn sleeve (24.5 s). It is the least grey (9–18): browns and a green tree show at 26–37 s. No freeze on the first clash. One stray dark flash frame at 2.23 s. A shout at 4.2 s that the speech check hears as "Shit!", so it needs a listen before use. |

What all four takes share:
- **Sides.** REN is on the left in every shot of every take, apart from the last shot, where he is too small to measure.
- **Momentum.** From 3 to 9 s the picture moves two to three times as much as in pilot 1 (mean change between frames 11–20, against about 6).
- **The crossed-dagger clash.** It lands at about 16 s with five or six impact frames. Before it comes near-silence (−41 to −47 dB), and the hit itself is about −15 dB.
- **A weak ending.** From about 37 s the last shot puts MARA's back in the centre with REN small in the distance, too far away to read his grin. The last 3 s barely move.

## Cost

These are quotes from `estimate_video_cost` on 2026-12-23, for one take of each scene.

| Pass | Maths | Credits |
|---|---|---|
| 480p drafts | 30 + 40 + 20 + 45 + 45 + 45 | 225 |
| 1080p finals | 75 + 100 + 50 + 112.5 + 112.5 + 112.5 | 562.5 |
| **Total** | | **787.5** |

- The rates are 1 credit per second at 480p and 2.5 credits per second at 1080p. Finalizing a draft charges the draft's seconds at the 1080p rate.
- The balance on 2026-12-23 was 916.22 credits. After both passes, 128.72 would be left for redrafts: two 45-second redrafts at 480p cost 90.
- No free or unlimited generations were available at the time of the quote.
