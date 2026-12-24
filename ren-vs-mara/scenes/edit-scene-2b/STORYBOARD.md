# Scene 2B storyboard and edit, 2026-12-24

You asked for take B up to the 11th second, then take C from its shot of REN's hand to the end. That is the whole edit.

**Locked on 2026-12-24** as the final cut of Scene 2B, after you watched it. It is marked approved in the project (placement `e38d8c91-b641-458e-9606-8113dddd4ea5`).

- **Edit:** `scene2b_edit_v1.mp4`, 18.917 s (227 frames), 848×480, 12 fps, with sound.
- **Where it is:** the "Scene 2B - the Veil" folder in the Anime Studio project (media `b65b0fbd-8395-4acd-ae62-98c87a965485`, placement `e38d8c91-b641-458e-9606-8113dddd4ea5`), and a local copy in this folder.
- **Sources:** take B `6cad8fae-a16b-49b3-9ab0-302a5ca85155` and take C `2b17c116-7154-4936-9f7b-619e9051c376`, both 480p drafts.
- **Cost:** none. The edit was made with ffmpeg 5.1 in the Higgsfield sandbox.

## Where the cut falls

Take B runs to its own shot change at 11.917 s, which the player shows as 0:11. That is where B's shot of REN's fist starts, so B's wide shot inside the dome plays whole. Take C then starts on its own shot change at 12.333 s, the first frame of the open hand in your snip. The snip matched C's frame 149 (12.417 s) with a correlation of 0.996; no other take scored above 0.63.

## Cut list

Times are exact to the frame at 12 fps (1 frame = 0.083 s), shown to 3 decimal places. Shot changes were found from the difference between frames and checked by eye.

| Shot | Edit time | Source | Source time (frames) | What it shows |
|---|---|---|---|---|
| 1 | 0.000–1.000 | B | 0.000–1.000 (0–11) | Floor camera: the ring of light races across a zebra crossing as a pigeon flaps up past passersby's feet |
| 2 | 1.000–3.417 | B | 1.000–3.417 (12–40) | High angle: the ring closes round the junction, with REN and MARA on crossings inside it |
| 3 | 3.417–6.500 | B | 3.417–6.500 (41–77) | Low angle: the glassy panels rise and the colour drains, with REN on the left and MARA on the right |
| 4 | 6.500–8.000 | B | 6.500–8.000 (78–95) | Straight up: the ring closes against the evening sky and seals, with grit and leaves flying |
| 5 | 8.000–9.917 | B | 8.000–9.917 (96–118) | High angle from outside: the shockwave jolts across the greyed dome in the warm town |
| 6 | 9.917–11.917 | B | 9.917–11.917 (119–142) | Wide inside: the silent grey junction, with REN on the left and MARA on the right |
| 7 | 11.917–13.917 | C | 12.333–14.333 (148–171) | REN's open right hand, then the katana forms in his fist, with the hourglass at the grip |
| 8 | 13.917–15.917 | C | 14.333–16.333 (172–195) | A whip pan to MARA: one smoky dagger in her right hand, reverse grip, her left hand open |
| 9 | 15.917–18.917 | C | 16.333–19.333 (196–231) | Over REN's shoulder: MARA far across the junction, dagger ready |

## Sound

- Each part keeps its own take's sound. At the join (11.917 s) the sound crossfades over 0.12 s, as in Scenes 1 and 2A.
- The scene opens with a 0.05 s fade-in and ends with a 0.3 s fade-out.
- Nobody speaks. A speech-to-text check of both takes (faster-whisper `small.en`) found no speech.
- **The join:** B's hush runs up to the cut (−48.9 dB RMS over the 0.44 s before it). The sound comes back with C's hand shot (−31.7 dB over the 0.44 s after). B does the same at its own fist shot, at about −35 dB.
- You watched and listened to the edit before locking it.

## Checks

- **Frames:** every one of the 227 frames matches its intended source frame. The largest mean difference is 0.53 grey levels out of 255, from the encoding, and no frame is closer to a neighbouring source frame.
- **The join:** the frames either side of it were checked by eye. The grey inside the dome is a little warmer in B than in C.

## Still open: 1080p

As for Scenes 1 and 2A, nothing has been priced yet:

- Finalise takes B and C at 1080p and recut with the same frame numbers. At the rate in `../README.md` (2.5 credits per second of draft), that would be about 50 credits each, but it hasn't been quoted. The 1080p renders may not match the drafts frame for frame, so the cut points would need checking again.
- Upscale the finished edit once.

## How it was built

The ffmpeg filter graph, with B and C as inputs 0 and 1. Video was encoded with libx264 at CRF 17 and sound as AAC at 160 kb/s, 44.1 kHz.

```
[0:v]trim=start_frame=0:end_frame=143,setpts=PTS-STARTPTS[v1];
[1:v]trim=start_frame=148:end_frame=232,setpts=PTS-STARTPTS[v2];
[v1][v2]concat=n=2:v=1:a=0[v];
[0:a]atrim=start=0:end=11.9766667,asetpts=PTS-STARTPTS,afade=t=in:d=0.05[a1];
[1:a]atrim=start=12.2733333:end=19.3333333,asetpts=PTS-STARTPTS,afade=t=out:st=6.76:d=0.3[a2];
[a1][a2]acrossfade=d=0.12:c1=tri:c2=tri[a]
```

Each sound segment runs 0.06 s past its picture at the join, so the 0.12 s crossfade keeps the sound in step with the picture. The sound comes out at 18.916 s, within a millisecond of the picture.
