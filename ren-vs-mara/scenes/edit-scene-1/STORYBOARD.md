# Scene 1 storyboard and edit, 2026-12-23

You picked the moments you liked from the Scene 1 takes as 13 snips. They are cut together here into one edit.

**Locked on 2026-12-23** as the final cut of Scene 1, after you watched it. It is marked approved in the project (placement `7f354f73-fae4-46ee-895f-93c696b02d3d`).

- **Edit:** `scene1_edit_v1.mp4`, 39.417 s (473 frames), 848×480, 12 fps, with sound.
- **Where it is:** the "Scene 1 - the bus stop" folder in the Anime Studio project (media `8bf68ee7-6d50-4255-8862-ff8e30cc3213`), and a local copy in this folder.
- **Sources:** take D `14f03e7c-3658-4cdc-a50f-88bd0c25eafd`, take G `ceda2cea-0b9c-4b88-b67e-3a981be16f6a` and take H `d71df365-12c4-4125-bb1b-190ee60f8429`, all 480p drafts.
- **Cost:** none. The edit was made with ffmpeg 5.1 in the Higgsfield sandbox.

## Cut list

Times are exact to the frame at 12 fps (1 frame = 0.083 s), shown to 3 decimal places. Every cut sits on a shot change in its source take, found with ffmpeg scene detection.

| Shot | Snip | Edit time | Source | Source time (frames) | What it shows |
|---|---|---|---|---|---|
| 1 | 1 | 0.000–3.833 | D | 0.000–3.833 (0–45) | Low angle: REN looks up at the sky, with the shelter's roof behind him |
| 2 | 2 | 3.833–8.833 | D | 3.833–8.833 (46–105) | The wide shot down the road: REN waits in front of the shelter |
| 3 | 3, 4 | 8.833–11.333 | G | 8.250–10.750 (99–128) | Close on the watch as its light bars blink, then he raises his wrist |
| 4 | 5 | 11.333–15.333 | G | 10.750–14.750 (129–176) | He taps the watch at the shelter; the bus slides in and its side without doors fills the frame |
| 5 | 6 | 15.333–18.833 | G | 14.750–18.250 (177–218) | From inside the middle doors: he steps on, with the shelter behind him, and glances left |
| 6 | 7 | 18.833–22.833 | G | 18.250–22.250 (219–266) | He walks down the aisle and drops into a window seat |
| 7 | 8 | 22.833–26.833 | G | 22.250–26.250 (267–314) | Side-on from the paddy: the bus pulls away left to right |
| 8 | 9 | 26.833–29.750 | H | 25.917–28.833 (311–345) | Low angle on his trainer tapping |
| 9 | 10 | 29.750–32.833 | H | 28.833–31.917 (346–382) | His view out of the window: the paddies and farmhouse, with the heron flying |
| 10 | 11, 12 | 32.833–36.417 | H | 37.333–40.917 (448–490) | Close on REN as the camera turns, the light shifting across his face |
| 11 | 13 | 36.417–39.417 | H | 40.917–43.917 (491–526) | Behind the bus as it drives on towards town between the flooded paddies |

Snip 2 matched take D's wide shot, not take G's or H's: the shelter, the pole and the centre line sit in the same places in the frame.

## Sound

- Each shot keeps its own take's sound. At the two joins between takes, at 8.833 s (D to G) and 26.833 s (G to H), the sound crossfades over 0.12 s. The same 0.12 s crossfade is used where H jumps from 31.917 s to 37.333 s.
- The scene opens with a 0.05 s fade-in and ends with a 0.3 s fade-out.
- **Line 1, "One more win.":** you didn't pick a shot for it. In take H it's said in the shot through the bus window, where he looks into the camera, which your cut leaves out. So the line was taken from that shot's sound (H 33.72–34.72 s) and laid over the end of the heron shot. In the edit he says it off-screen at about 31.3–32.1 s, as if to himself. The heron shot's own sound is turned down to 60% under the line.
- **Line 2, "One more win, and I'm finally in the league.":** on screen in shot 10, at about 33.3–35.8 s. That leaves a pause of about 1.2 s between the two lines.
- A speech-to-text check of the edit (faster-whisper `base.en`) hears both lines. Nobody has listened to the edit yet.

## Settled at the lock

- **Line 1** stays off-screen over the heron shot.
- **The door in shot 7** stays. Take G's shot 7 shows a narrow door near the back of the bus on the side facing the camera.
- **Frame rate:** the cut is 12 fps, so the other scenes will use 12 fps too, to keep the motion the same across the film.

## Still open: 1080p

There are two ways, and neither has been priced yet:

- Finalise takes D, G and H at 1080p, at 112.5 credits each (337.5 in all), and recut with the same frame numbers. The 1080p renders may not match the drafts frame for frame, so every cut point would need checking again.
- Upscale the finished edit once.

## How it was built

The ffmpeg filter graph, with D, G and H as inputs 0, 1 and 2. Video was encoded with libx264 at CRF 17 and sound as AAC at 160 kb/s.

```
[0:v]trim=start_frame=0:end_frame=106,setpts=PTS-STARTPTS[v1];
[1:v]trim=start_frame=99:end_frame=315,setpts=PTS-STARTPTS[v2];
[2:v]split=2[h1][h2];
[h1]trim=start_frame=311:end_frame=383,setpts=PTS-STARTPTS[v3];
[h2]trim=start_frame=448,setpts=PTS-STARTPTS[v4];
[v1][v2][v3][v4]concat=n=4:v=1:a=0[v];
[0:a]atrim=start=0:end=8.8933,asetpts=PTS-STARTPTS,afade=t=in:d=0.05[a1];
[1:a]atrim=start=8.19:end=26.31,asetpts=PTS-STARTPTS[a2];
[2:a]asplit=3[hA][hB][hC];
[hA]atrim=start=25.857:end=31.977,asetpts=PTS-STARTPTS,volume=volume=0.6:enable='between(t,4.35,5.45)'[a3base];
[hB]atrim=start=33.72:end=34.72,asetpts=PTS-STARTPTS,afade=t=in:d=0.06,afade=t=out:st=0.92:d=0.08,adelay=delays=4406:all=1[line1];
[a3base][line1]amix=inputs=2:normalize=0:duration=first[a3];
[hC]atrim=start=37.273:end=43.917,asetpts=PTS-STARTPTS,afade=t=out:st=6.344:d=0.3[a4];
[a1][a2]acrossfade=d=0.12:c1=tri:c2=tri[x1];
[x1][a3]acrossfade=d=0.12:c1=tri:c2=tri[x2];
[x2][a4]acrossfade=d=0.12:c1=tri:c2=tri[a]
```

Each sound segment runs 0.06 s past its picture at both ends, so the 0.12 s crossfades keep the sound in step with the picture. The sound comes out 8 ms shorter than the picture.
