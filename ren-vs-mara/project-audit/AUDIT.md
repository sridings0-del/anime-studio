# REN vs MARA: project audit

- **Project:** "REN: age 17, tall and lean, spiky white hair, a black …" in Anime Studio: <https://higgsfield.ai/anime-studio/ded5c67d-4c6a-4ba4-9c4e-5972a2497808>
- **Read on:** 2026-12-22, through the Higgsfield MCP. Read-only: nothing in the project was changed.
- **Times** below are UTC creation times from the project. Video timecodes are seconds from the first frame of each file.

## Verdict

v3 take B is the best take, going by the frames I checked. It is the newest video, made at 21:03:23, file `hf_20261221_210323_a_f2bf82b9-….mp4`. Its last six seconds keep a cheek cut that should have vanished with the Veil.

v3 take A gets those six seconds right. It is the second-newest video, made at 21:03:00, file `hf_20261221_210300_a_e5598927-….mp4`.

Cutting take B from 0.000 to 38.042 s, then take A from 38.167 s to its end, gives a 43.9 s cut that tells the whole story. It needs no new generation. What's left is edit work: the watch and panel text, the music, and one audio join.

## What's in the project

There are 16 items, all in the project's root folder.

- **Script:** none.
- **Saved Assets:** none. The Assets tab is empty.
- **Project brief:** I couldn't read it. The tool returned an access error.

### Videos

All five were requested at 45 s, 16:9.

| Made | Name used here | Length | Settings | Prompt | References, in order |
|---|---|---|---|---|---|
| 17:48 | Test A | 45.0 s | 480p, 12 fps | REN's description only | none |
| 18:17 | Draft B | 44.0 s | 480p, 12 fps | older 9-shot story with Flicker Step | REN v3, katana v2, MARA, daggers v2, crossing |
| 18:46 | Original | 44.3 s | 1080p, 12 fps | your original prompt | REN v3, katana v2, MARA, daggers v2, crossing, watch |
| 21:03:00 | v3 take A | 44.0 s | 1080p, 24 fps | `prompt-v3-short.txt` | watch, REN v3, katana v2, MARA, daggers v2, crossing |
| 21:03:23 | v3 take B | 44.0 s | 1080p, 24 fps | same as take A | same as take A |

The only change you made to `prompt-v3-short.txt` was "white coat" to "white hoddy" on REN's reference line. With references attached, the 1080p files came out 1912×1080, not 1920×1080. That is because they take their aspect ratio from the 2688×1520 reference images.

### Images

All images are 2688×1520 (the 2K setting).

| Made | Image | Model | Used in the v3 takes? |
|---|---|---|---|
| 17:51 | MARA sheet | Anime Cast | yes, Image 4 |
| 17:52 | Crossing | Anime Locations | yes, Image 6 |
| 17:53 | Flicker Step marker pins | Anime Props | no (that power was dropped) |
| 17:56 | Daggers v1: steel blades, red grips, gold guards | Anime Props | no |
| 17:58 | Daggers v2: dark navy "shadow" daggers | Anime Props | yes, Image 5 |
| 18:00 | Katana v1: flaming edge, wooden grip with gold vines | Anime Props | no |
| 18:02 | REN v1: white hair, amber eyes, white coat with orange hem | Anime Cast | no |
| 18:09 | REN v2: white hair, white hoodie and white trousers | Anime Cast | no |
| 18:09 | Katana v2: plain steel with an etched atom symbol | Anime Props | yes, Image 3 |
| 18:12 | REN v3: purple hair and eyes, white hoodie, black trousers | Anime Cast | yes, Image 2 |
| 18:36 | Watch, made from an image you uploaded | Anime Props | yes, Image 1 |

## The six references in the v3 takes

- **Image 1, watch:** an octagonal silver bezel, a black strap, cyan light strips and a glowing atom on the screen. Both v3 takes reproduce it closely in shots 2 and 10. The atom matches the symbol etched on the katana.
- **Image 2, REN v3:**
  - A three-view sheet: front and back full length, plus a large three-quarter face portrait. Clean cel line work on white.
  - REN stays on-model in both v3 takes.
  - Your earlier text descriptions of REN (white hair, long white coat) no longer match this sheet. See lesson 2 below.
- **Image 3, katana v2:** plain steel with the atom symbol etched near the guard. It matches the sword in REN's sheet. The takes add the orange fire from the prompt.
- **Image 4, MARA:**
  - The same sheet layout as REN's, with a large face portrait.
  - Silver hair, violet eyes, black coat and teal turtleneck. She stays on-model in both v3 takes.
  - Her sheet shows **steel** daggers, but Image 5 shows **dark navy** ones. The takes used the dark ones.
- **Image 5, daggers v2:** dark navy curved blades on navy grips. They read as dark steel more than as shadow.
- **Image 6, crossing:**
  - An empty plate, with no people and blank shop signs.
  - It has the bus stop on the left, the lamppost at the right curb, the glass office block on the right, and zebra crossings.
  - The takes re-stage the street. In shots 6 to 8 of both v3 takes, the bus stop ends up behind MARA, not REN.
  - The plate has no long lamppost shadow. The takes drew one when the story needed it.

## The takes

### v3 take B (21:03:23): the best take

Times are where things actually happen in the file. The planned times are in brackets.

| Shot | Time | What happens |
|---|---|---|
| 1 [0–3] | 0.00–1.92 | Wide shot of the crowd crossing, REN left, MARA right. |
| 2A [3–4.5] | 1.92–3.42 | REN taps his watch at 2.71 s. The screen is orange from 2.92 to 3.42 s. |
| 2B [4.5–6] | 3.42–4.92 | MARA's wrist, dagger in hand. Her screen is violet by 4.0 s. |
| 3 [6–10] | 4.92–8.92 | Aerial view of the violet dome, then REN in medium shot against a low sun on the left. "Try to keep up." at 6.4–9.2 s. |
| 4 [10–15] | 8.92–14.67 | Speed-up and three fire slashes. MARA blocks and skids right. |
| 5 [15–20] | 14.67–18.9 | MARA sinks into her shadow and his slash cuts the road. She rises from the lamppost's shadow and flicks her dagger past his face. Impact drawing at 17.46–18.04 s. |
| 6 [20–25] | 18.9–23.38 | Blue-grey dome over MARA. He chains two-handed fire slashes into her crossed daggers. |
| (impact) | 23.38–23.92 | Second impact drawing, with glass shards. |
| 7 [25–30] | 23.92–28.92 | Blue-grey wash in slow motion. REN walks left to right through hanging glass, MARA frozen mid-fall on the right. Colour snaps back at 26.92 s, she lands on one knee and his fire dies. |
| 8 [30–35] | 28.92–34.04 | REN bent over. MARA dives into her shadow (29.25 s) and leaps from the lamppost's shadow (30.0 s) into a blue dome, frozen mid-air. Impact drawing at 30.92–31.75 s. His blade holds at her throat. "Fine, you win." at 32.7–34.0 s. |
| 9 [35–39] | 34.04–38.04 | The Veil breaks into violet shards. Wide shot of the restored street, pedestrians walking on. |
| 10 [39–45] | 38.04–43.96 | Watch close-up. A small, low panel. REN wipes his nose and grins. **His cheek cut is still visible.** It should have vanished with the Veil. |

Problems with take B:

- The cheek cut stays on in shot 10. The recommended cut fixes this by using take A's shot 10.
- The three impact drawings are pencil-sketch holds of about 0.5 s each, not 2-frame flashes. You can trim each to 2 to 4 frames in the edit, or keep them as a style choice.
- There are a few extra cuts inside shots 3, 6 and 8. They work dramatically.
- The take runs 1 s early against the plan from the start. Every cut lands about 1.08 s early, and the impact drawings land 0.3 to 2.3 s early.

### v3 take A (21:03:00)

What take A does well is shot 10, from 38.17 s to the end at 44.04 s:

- The screen lights at 38.88 s, and a large panel opens from 39.5 s and is fully open by 40.0 s.
- The nosebleed is visible, and his cheek is clean.
- He wipes his nose at about 40.4 s and grins.
- The frame holds still from 42.17 s to the end, with no black frames.

Its impact drawings (about 17.0, 23.3 and 31.8 s) are short ink flashes, closer to the plan than take B's.

Problems with take A:

- At 16.5–16.75 s, MARA crosses to REN's side of the frame.
- Shot 7 (24–26 s) is an uncoloured pencil sketch, which can read as unfinished.
- In shot 8 the trap doesn't read. MARA hangs mid-air but no slow field is visible, and the blade isn't clearly at her throat for her line.
- Speech recognition heard only "You win." It may have missed a quiet "Fine".

### Original prompt (18:46)

- It drew legible text: **CHALLENGE SENT**, **ACCEPTED**, and a panel reading **VICTORY / +480 EXP / LEVEL 9 > 10 / NEW SKILL: TIME WARP II**.
- REN wears a long white coat with an orange hem and a hood. Your text described the coat while his sheet showed the hoodie, and the model blended the two.
- The take is at 12 fps, so the motion is more stepped.

### Draft B (18:17) and Test A (17:48)

- **Draft B:** the older Flicker Step story. Its watch text is legible. REN has the same coat clash as the Original.
- **Test A:** no references and only REN's description, so the model invented a duel at a rain-soaked shrine against a monk, with six unscripted lines. It's a character test only.

## Recommended cut

| Cut time | Source | Source in–out |
|---|---|---|
| 0.000–38.042 s | v3 take B | 0.000–38.042 s |
| 38.042–43.917 s | v3 take A | 38.167–44.042 s |

To map take A's times onto the cut, subtract 0.125 s.

I checked both sides of the join. Take B ends on its wide shot and take A starts on its watch close-up, and each side is already a hard cut in its own take. The light and designs match. The background sound drops from about −36 dB RMS to about −50 dB RMS at the join, so crossfade the ambience over 6 to 12 frames there.

## Edit list for this cut

| Cut time | Add |
|---|---|
| 2.92–3.42 s | CHALLENGE SENT on REN's screen while it is orange. You can start it at the tap, 2.71 s. |
| 4.0–4.92 s | ACCEPTED on MARA's screen while it is violet |
| 8.92 s | Battle score in, on the first frame of shot 4 |
| 23.4 s or 26.9 s | Battle score out: on the second impact drawing (your original plan), or at the end of the slow-motion shot |
| 38.04 s | Join: crossfade the ambience |
| 39.4 s | Victory sting, as the panel starts opening |
| 39.9–43.92 s | VICTORY / +480 EXP / LEVEL 9 > 10 / NEW SKILL: TIME WARP II on the panel |
| 42.04–43.92 s | Final hold, already in the footage |
| Export | Scale or pad 1912×1080 to 1920×1080 |

## Lessons for any new take

1. **Length.** For a 45 s request, Anime Studio returned 44.0–44.3 s in four of your five generations. Both v3 takes took the missing second out of shot 1. If you want exact timings, plan for 44 s.
2. **Text beats the reference.** In the Original and Draft B, REN wore the coat the text described rather than the hoodie in his sheet. Keep the words and the sheets in agreement. Your "white hoddy" edit fixed this for the v3 takes.
3. **On-screen text works.** Anime Studio spelled short screen text correctly in both takes that asked for it. My earlier warning about garbled text was too cautious for text this short.
4. **Impact drawings.** The phrase "impact drawing" gave a 0.5 s pencil hold in take B and a short ink flash in take A. For the flash, write "a 2-frame black-and-white ink flash".
5. **Shot 7's look.** "Looser painterly drawing" gave an uncoloured pencil sketch in take A. For colour, write "loose painterly colour drawing in the same palette".
6. **The Veil reset.** Take B kept the cheek cut. Put it in shot 10 itself: "his cheek is clean; only the nosebleed remains."
7. **Dagger colour.** MARA's sheet and Image 5 disagree. If you keep the dark daggers, regenerate her sheet holding them before any new take.
8. **Bus stop side.** Both v3 takes put it behind MARA. It works, because her fall bursts the glass, so I'd keep it rather than fight it.

## Housekeeping (optional)

- Rename the project. Its title is the first test prompt.
- Save the six used designs as Assets so they can be tagged with @ and reused in later episodes.
- Like or approve the two takes you use, so you can find them later.
- Fill in the Project brief if you want a page like ITOKIRI's.

## What I couldn't check

- **Sound.** I can't hear. Speech recognition (faster-whisper small.en) found only the two scripted lines in all four story takes. It can't tell whether there is music (v3 asked for none), how the voices sound, or whether the lips match.
- **The Project brief.** The tool returned an access error.
- **Brief flashes.** My frame checks sample 1 to 24 frames per second, so a flash between samples could be missed.

## Method

- **Project data:** read through the Higgsfield MCP: assets, prompts, generation settings and inputs, and file links.
- **Video checks:** run in the Higgsfield sandbox:
  - `ffprobe` for length, frame rate and size
  - `ffmpeg` scene detection at a threshold of 0.28
  - contact sheets at 1 frame per second, plus strips at 4 to 24 frames per second around key beats
  - `freezedetect` and `blackdetect` on the last 3 s
  - `astats` RMS levels on each side of the join
- **Speech:** transcribed with faster-whisper small.en.
- **Prompts:** every prompt from the project is saved in `prompts/`.
