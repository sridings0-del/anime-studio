# Scene 2A storyboard and edit, 2026-12-24

You picked the moments you liked from the Scene 2A takes as 16 snips. They are cut together here into one edit.

**Locked on 2026-12-24** as the final cut of Scene 2A, after you watched it. It is marked approved in the project (placement `78dcb41e-93ef-4369-a329-9cb19559aad2`).

- **Edit:** `scene2a_edit_v1.mp4`, 39.333 s (472 frames), 848×480, 12 fps, with sound.
- **Where it is:** the "Scene 2A - into town" folder in the Anime Studio project (media `545d202a-028d-4980-adb0-aa98990afa77`, placement `78dcb41e-93ef-4369-a329-9cb19559aad2`), and a local copy in this folder.
- **Sources:** take A `29d0e6dd-7922-49a2-96d5-ca8e7330d275`, take C `82dd18bc-72c1-4995-b0d1-6211ce08b4f5` and take D `e1c62b4e-1f1d-46ce-b663-2da2c6f82c1e`, all 480p drafts. Take B isn't used.
- **Cost:** none. The edit was made with ffmpeg 5.1 in the Higgsfield sandbox.

## Cut list

Times are exact to the frame at 12 fps (1 frame = 0.083 s), shown to 3 decimal places. Every cut sits on a shot change in its source take, found from the difference between frames.

| Shot | Snip | Edit time | Source | Source time (frames) | What it shows |
|---|---|---|---|---|---|
| 1 | 1 | 0.000–2.250 | C | 0.000–2.250 (0–26) | Top-down in the bus: REN works the INVENTORY screen |
| 2 | 2 | 2.250–5.250 | A | 2.667–5.667 (32–67) | REN in the window seat, looking out at the edge of town, with the scarf right |
| 3 | 3, 4 | 5.250–7.750 | A | 5.667–8.167 (68–97) | Through the middle doors: his trainers step down onto the pavement |
| 4 | 5, 6 | 7.750–11.333 | A | 8.167–11.750 (98–140) | From across the road: the bus pulls away with its side without doors to the camera, and REN walks left to right |
| 5 | 7 | 11.333–14.833 | D | 11.833–15.333 (142–183) | Tracking beside REN on the busy pavement; a child runs past and he moves aside |
| 6 | 8 | 14.833–17.833 | C | 14.750–17.750 (177–212) | Through passing shoulders: REN stops at the near corner |
| 7 | 9 | 17.833–20.333 | C | 17.750–20.250 (213–242) | His view: MARA on the far corner, in front of the wooden house |
| 8 | 10 | 20.333–22.833 | C | 20.250–22.750 (243–272) | Close on MARA |
| 9 | 11 | 22.833–26.833 | C | 22.750–26.750 (273–320) | High angle: the two of them on diagonally opposite corners, with the white cross between them |
| 10 | 12 | 26.833–29.333 | A | 27.250–29.750 (327–356) | Low angle on REN: "It's time." |
| 11 | 13 | 29.333–31.333 | A | 29.750–31.750 (357–380) | CHALLENGE SENT on his watch |
| 12 | 14 | 31.333–33.833 | C | 31.250–33.750 (375–404) | MARA glances down at her buzzing watch |
| 13 | 15 | 33.833–35.833 | A | 34.250–36.250 (411–434) | Her finger taps ACCEPT, and the screen changes to ACCEPTED |
| 14 | 16 | 35.833–39.333 | C | 35.750–39.250 (429–470) | Close on REN as he grins: "Let's go." |

Snips 14 and 15 follow the order of your message (her watch, then ACCEPT). The screenshot files run the other way round, because the ACCEPT moment was snipped first.

## How the snips were matched

The 16 snips are the screenshots saved in your Windows Screenshots folder between 2026-12-23 23:56 and 2026-12-24 00:16. Each one was matched against every frame of takes A–D within about a second of its timecode on the player (OpenCV template matching on the middle of the picture, clear of the player's buttons). Snips 1 and 2 show no timecode, so they were searched over 0–4 s and 1.5–7.5 s.

| Snip | Take | Frame (time) | Score | Next best |
|---|---|---|---|---|
| 1 | C | 4 (0.333 s) | 0.990 | D 0.784 |
| 2 | A | 42 (3.500 s) | 0.977 | C 0.559 |
| 3 | A | 78 (6.500 s) | 0.980 | D 0.505 |
| 4 | A | 85 (7.083 s) | 0.960 | D 0.463 |
| 5 | A | 110 (9.167 s) | 0.967 | D 0.631 |
| 6 | A | 128 (10.667 s) | 0.955 | D 0.541 |
| 7 | D | 161 (13.417 s) | 0.961 | C 0.356 |
| 8 | C | 188 (15.667 s) | 0.984 | A 0.523 |
| 9 | C | 226 (18.833 s) | 0.988 | D 0.823 |
| 10 | C | 251 (20.917 s) | 0.970 | D 0.790 |
| 11 | C | 288 (24.000 s) | 0.900 | B 0.464 |
| 12 | A | 329 (27.417 s) | 0.988 | D 0.590 |
| 13 | A | 371 (30.917 s) | 0.962 | D 0.757 |
| 14 | C | 398 (33.167 s) | 0.988 | D 0.731 |
| 15 | A | 416 (34.667 s) | 0.986 | B 0.784 |
| 16 | C | 443 (36.917 s) | 0.962 | A 0.403 |

The score is the normalised correlation (1 = identical). Every snip matched one take at 0.90–0.99, and the next-best take scored at least 0.16 lower.

## Sound

- Each shot keeps its own take's sound. At the seven joins between takes (2.250, 11.333, 14.833, 26.833, 31.333, 33.833 and 35.833 s), the sound crossfades over 0.12 s, as in Scene 1.
- The scene opens with a 0.05 s fade-in and ends with a 0.3 s fade-out.
- **"It's time."** is take A's own sound, in shot 10, at about 27.3–27.9 s.
- **"Let's go."** is take C's own sound, in shot 14, at about 38.2–38.6 s.
- The two lines come from different takes, so REN's voice may sound a little different between them.
- **The watch buzz** in shot 12 is take C's own sound: three pulses at about 32.1–32.8 s.
- **Correction to the trial notes:** the first speech check put take C's "Let's go" at about 32 s, during MARA's shot. A check of each shot's sound on its own (faster-whisper `small.en`) puts the line at about 38.1–38.6 s in take C, inside shot 14. The sound at about 32 s is the watch buzz, at a steady 207 Hz, which the first check misheard as speech.
- **The join to listen to:** at 2.250 s (take C to take A, inside the bus) the engine sound drops by about 6 dB, from −24.5 to −30.8 dB. At the other joins the change is about 4 dB or less, except at 31.333 s, where the near-silent end of the CHALLENGE SENT shot (−54.5 dB) cuts to MARA's quiet street (−41.7 dB). Levels are RMS over the 0.44 s either side of each join.
- You watched and listened to the edit before locking it.

## Checks

- **Frames:** every one of the 472 frames matches its intended source frame. The largest mean difference is 0.58 grey levels out of 255, from the encoding, and no frame is closer to a neighbouring source frame.
- **Lines:** a speech-to-text check of the edit (faster-whisper `small.en`) hears "It's time." in shot 10 and "Let's go." in shot 14.
- **Joins:** a contact sheet of the frames either side of the seven joins between takes was checked by eye. MARA stands in front of the wooden house in shots 7, 8 and 12, which all come from take C. REN has the same apartment block behind him in shots 6 and 14, also both from take C.

## Still open: 1080p

As for Scene 1, nothing has been priced yet:

- Finalise takes A, C and D at 1080p and recut with the same frame numbers. At the rate in `../README.md` (2.5 credits per second of draft), that would be about 100 credits each, but it hasn't been quoted. The 1080p renders may not match the drafts frame for frame, so every cut point would need checking again.
- Upscale the finished edit once.

## How it was built

The ffmpeg filter graph, with A, C and D as inputs 0, 1 and 2. Video was encoded with libx264 at CRF 17 and sound as AAC at 160 kb/s, 44.1 kHz.

```
[1:v]split=4[c1][c2][c3][c4];
[0:v]split=3[a1][a2][a3];
[c1]trim=start_frame=0:end_frame=27,setpts=PTS-STARTPTS[v1];
[a1]trim=start_frame=32:end_frame=141,setpts=PTS-STARTPTS[v2];
[2:v]trim=start_frame=142:end_frame=184,setpts=PTS-STARTPTS[v3];
[c2]trim=start_frame=177:end_frame=321,setpts=PTS-STARTPTS[v4];
[a2]trim=start_frame=327:end_frame=381,setpts=PTS-STARTPTS[v5];
[c3]trim=start_frame=375:end_frame=405,setpts=PTS-STARTPTS[v6];
[a3]trim=start_frame=411:end_frame=435,setpts=PTS-STARTPTS[v7];
[c4]trim=start_frame=429:end_frame=471,setpts=PTS-STARTPTS[v8];
[v1][v2][v3][v4][v5][v6][v7][v8]concat=n=8:v=1:a=0[v];
[1:a]asplit=4[ca1][ca2][ca3][ca4];
[0:a]asplit=3[aa1][aa2][aa3];
[ca1]atrim=start=0:end=2.31,asetpts=PTS-STARTPTS,afade=t=in:d=0.05[s1];
[aa1]atrim=start=2.6066667:end=11.81,asetpts=PTS-STARTPTS[s2];
[2:a]atrim=start=11.7733333:end=15.3933333,asetpts=PTS-STARTPTS[s3];
[ca2]atrim=start=14.69:end=26.81,asetpts=PTS-STARTPTS[s4];
[aa2]atrim=start=27.19:end=31.81,asetpts=PTS-STARTPTS[s5];
[ca3]atrim=start=31.19:end=33.81,asetpts=PTS-STARTPTS[s6];
[aa3]atrim=start=34.19:end=36.31,asetpts=PTS-STARTPTS[s7];
[ca4]atrim=start=35.69:end=39.25,asetpts=PTS-STARTPTS,afade=t=out:st=3.26:d=0.3[s8];
[s1][s2]acrossfade=d=0.12:c1=tri:c2=tri[x1];
[x1][s3]acrossfade=d=0.12:c1=tri:c2=tri[x2];
[x2][s4]acrossfade=d=0.12:c1=tri:c2=tri[x3];
[x3][s5]acrossfade=d=0.12:c1=tri:c2=tri[x4];
[x4][s6]acrossfade=d=0.12:c1=tri:c2=tri[x5];
[x5][s7]acrossfade=d=0.12:c1=tri:c2=tri[x6];
[x6][s8]acrossfade=d=0.12:c1=tri:c2=tri[a]
```

Each sound segment runs 0.06 s past its picture at both ends, so the 0.12 s crossfades keep the sound in step with the picture. The sound and the picture both come out at 39.333 s.
