# Delivery check

[Studio index](README.md) · [Checker](delivery.py) · [Tests](test_delivery.py)

Run this on the actual export file after picture and sound lock and before anyone uploads it. Run it again on every re-export. The tool measures the file. A named reviewer then signs off what needs eyes and ears. A pass covers that exact file only. It never authorises publishing, uploading or spending.

## Run it

You need Python 3.11 with numpy, opencv-python and scipy. To measure loudness from the export the tool needs ffmpeg: on `PATH`, named by `ANIME_STUDIO_FFMPEG`, or from the optional imageio-ffmpeg package. After a winget install, open a new terminal so `PATH` includes it. Without ffmpeg, pass the final mix as a WAV with `--mix`.

```
python studio/delivery.py check EXPORT.mp4 RECORD.json --project P --unit U --revision R --source-step STEP --fps 24 [--frames N] [--size 1920x1080] [--aspect 16:9] [--mix final-mix.wav]
python studio/delivery.py verify EXPORT.mp4 RECORD.json [--mix final-mix.wav]
```

1. Take the identity, frame rate, length, size and aspect from the current handoff. Leave out what the handoff doesn't state. Never fill a value from another project or an old record.
2. `check` measures the file and writes a new record in the project's own folder. It refuses to overwrite an existing record.
3. The reviewer completes the `signoff` block in the record.
4. `verify` measures the same file again, confirms that the record still matches, and checks the sign-off. Any change to the file, the mix, the measurements or the tool version stops the release.

## Results

| Result | Meaning | Next step |
|---|---|---|
| **PASS** | Every required check passed. Warnings are listed. | Sign off, then `verify`. |
| **HOLD** | A required measurement is missing, for example loudness without ffmpeg, or the sign-off is incomplete. | Supply the missing evidence. |
| **REWORK** | A required check failed. | Fix the source, re-export and make a new record. |

A required check fails the export. A recommended check only warns. The reviewer fixes or accepts every warning under the `warnings` sign-off item.

## YouTube profile

YouTube's upload page lists recommendations, not hard limits [1]. The profile treats as required only what would break playback, sync or viewer safety, or what contradicts the handoff.

| Check | Rule | Level | Source |
|---|---|---|---|
| `container.mp4` | MP4 brand, not fragmented | Required | [1] |
| `container.faststart` | Index (`moov`) before the media data | Recommended | [1] |
| `container.edit_lists` | No edit lists | Recommended | [1] |
| `video.track` | Exactly one video track | Required | House |
| `video.codec`, `video.profile`, `video.chroma`, `video.cabac` | H.264 High profile, 4:2:0 8-bit, CABAC | Recommended | [1] |
| `video.progressive` | Progressive coding | Required | [1] |
| `video.frame_rate` | Constant, and equal to the locked picture rate | Required | [1], house |
| `video.keyframes` | A keyframe at least every half second, for example 12 frames at 24 fps | Recommended | [1] |
| `video.decode` | Every stored frame decodes | Recommended | House |
| `video.frames`, `video.size`, `video.aspect` | Match the handoff when it gives them | Required | House |
| `video.aspect` without a handoff value | 16:9 | Recommended | [1] |
| `video.square_pixels` | Square pixels | Recommended | House |
| `video.colour` | BT.709 or untagged, limited range | Recommended | [1] |
| `video.bitrate` | At least 95% of YouTube's reference rate for the size and frame rate, for example 2.5 Mbit/s at 480p and 8 Mbit/s at 1080p for 24–30 fps. Encoders average slightly under their target. | Recommended | [1] |
| `audio.track` | Exactly one audio track | Required | House |
| `audio.codec`, `audio.rate`, `audio.channels`, `audio.bitrate` | AAC-LC or Opus, 48 kHz, stereo, at least 95% of 384 kbit/s | Recommended | [1] |
| `audio.length` | Within 0.1 s of the picture | Required | House |
| `audio.loudness` | −14 LUFS integrated, ±1 LU | Required | [2]–[5] |
| `audio.true_peak` | At most −1 dBTP | Required | [2], [5] |
| `flash.general` | At most 6 luminance transitions (3 flashes) in any second | Required | [6], [7] |
| `flash.red` | At most 6 saturated-red transitions in any second | Required | [6], [7] |
| `flash.extended` | Not 2–3 flashes a second for more than 4 s of any 5 s | Required | [7] |
| `flash.warning` | More than 4 transitions (2 flashes) in a second | Recommended | [7] |
| `flash.jba_flashes` | JBA rule 1: over a quarter of the screen, more than 3 flashes a second only up to 5, at most a 20% change, for at most 2 s | Recommended | [8] |
| `flash.jba_cuts` | JBA rule 2: at most 3 inversions or abrupt changes over 20% a second | Recommended | [8] |

**Not measured by the tool.** It can't tell whether each group of pictures is closed or count consecutive B-frames, which YouTube also recommends [1]. It doesn't detect regular patterns. The reviewer covers both.

## How the flash measurement works

- **Values.** Each frame is converted to linear relative luminance with the sRGB formula in WCAG [6]. Red uses IRIS's measure, 320 × (R − G − B) wherever red is at least 80% of R + G + B [7].
- **Grid.** The picture is averaged into cells, 48 across. Averaging makes fine balanced patterns cancel out, which WCAG also exempts [6].
- **Transitions.** A transition is a change of at least 0.1 between a peak and a valley, where the darker state is below 0.8 [6]. A red transition is a change of at least 20 on the red measure [7]. A flash is two opposing transitions.
- **Counting.** A flash needs a large area to change at the same time [6]. An area transition happens when more than a quarter of a 10-degree field completes a cell transition in the same direction in the same frame. The field is a third of the width and a third of the height, the same share as WCAG's 341 × 256 block on a 1024 × 768 screen [6]. Area transitions must alternate in direction. The tool counts them over the last second at every field position and reports the highest count. The JBA checks use more than a quarter of the whole screen, as the guideline does [8].
- **Movement.** Requiring the change at the same time keeps moving objects and camera moves from counting as flashes. A bus driving through a shot changes many cells, but only a few at a time.
- **JBA rule 2.** It counts frames where the mean screen luminance changes by more than 0.2, the guideline's 20% of a 200 cd/m² peak, or where more than half the screen changes by more than 0.2, as in an inversion [8].
- **Report.** The record lists each failing span with the times of the flashing frames and the peak count in one second.

**Limits.**
- This is an estimate, not a certified Harding test. IRIS says the same of itself [7]. A broadcast delivery needs a Harding certificate [9].
- A flash smaller than about one cell (2% of the width) can be missed.
- Decoding uses OpenCV's default colour conversion, and luminance uses the sRGB curve rather than a BT.1886 display. Both shift values slightly.

## How the loudness measurement works

- **Integrated loudness** follows ITU-R BS.1770-4: K-weighting, 400 ms blocks with 75% overlap, an absolute gate at −70 LUFS and a relative gate 10 LU below the gated mean [10]. The filter coefficients are derived for any sample rate as libebur128 does [12]. The tests reproduce the 48 kHz coefficients and EBU Tech 3341 cases 1–5 within 0.1 LU [11].
- **True peak** is the highest sample after 4× oversampling below 96 kHz, or 2× up to 192 kHz [10].
- **YouTube's level.** YouTube publishes no loudness target. Independent measurements put its reference at about −14 LUFS integrated. Louder videos are turned down and quieter ones are not turned up [2][3][4][5]. After upload, "Stats for nerds" shows how far YouTube adjusted the video ("content loudness") [5].
- **Cross-check.** On three real exports the meter agreed with ffmpeg's `ebur128` filter to the precision ffmpeg prints, 0.1 LU integrated and 0.1 dB true peak (2026-12-29).
- **Precision.** Loudness and peaks are rounded to 0.01 LU or dB, times to 0.001 s.

## Sign-off

Each item takes a decision (PASS, HOLD or REWORK) and specific evidence. The sign-off date can't be earlier than the measurement.

| Item | What the reviewer confirms |
|---|---|
| `playback` | Watched the actual export at normal speed with sound, on a phone and on a desktop |
| `sync` | Picture and sound in sync at the start, middle and end |
| `patterns` | No regular stripes, spirals or rings fill most of the screen, and no small strobing detail the grid could miss |
| `captions` | Captions or subtitles checked where there is dialogue, or "no dialogue" |
| `rights` | Music, sound, characters and other third-party material are cleared, or the director's accepted risk is recorded |
| `ai_disclosure` | YouTube's altered or synthetic content setting is decided. YouTube requires it for realistic altered or synthetic content, not for clearly unrealistic animation [13] |
| `warnings` | Every warning in the record is fixed or accepted, with the reason |

## Reference export settings

These ffmpeg settings follow the YouTube recommendations [1]. They were tested on 2026-12-29 with ffmpeg 9.1 on a 12 fps edit. The re-encode cleared every container, keyframe, colour and audio-format warning. Picture bitrate, loudness and flashing depend on the source and the mix, so the export can't fix them.

```
ffmpeg -i MASTER -c:v libx264 -profile:v high -pix_fmt yuv420p -preset slow -crf 18 -g 12 -keyint_min 12 -sc_threshold 0 -bf 2 -flags +cgop -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 384k -ar 48000 -ac 2 -movflags +faststart+negative_cts_offsets -use_editlist 0 OUT.mp4
```

- Set `-g` and `-keyint_min` to half the frame rate: 12 at 24 fps, 6 at 12 fps.
- Keep `negative_cts_offsets`. Without edit lists, B-frames otherwise leave the sound track two frames longer than the picture, which fails `audio.length`.
- Mix to the loudness target before export. Don't normalise at export.
- Check the result with `delivery.py check`.

## House rules

The director adopted these on 2026-12-29:
- **Flashing.** WCAG 2.3.1 and IRIS's sustained-flashing rule are required. The JBA guideline is recommended.
- **Loudness.** −14 LUFS integrated ±1 LU, and true peak at most −1 dBTP.

## Sources

1. YouTube Help, [YouTube recommended upload encoding settings](https://support.google.com/youtube/answer/1722171) (read 2026-12-29).
2. Mark Studios, [Check video loudness for YouTube](https://www.markstudios.com/tools/lufs-meter).
3. voicefinder.io, [What is LUFS? Loudness targets for YouTube, Spotify and more](https://voicefinder.io/en/blog/what-is-lufs).
4. Euphona, [LUFS para YouTube](https://euphonaai.com/es/aprende/lufs-para-youtube) (Spanish).
5. quizthespire, [Loudness meter: check LUFS and true peak](https://quizthespire.com/tools/loudness).
6. W3C, [Understanding SC 2.3.1: Three Flashes or Below Threshold](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html) (WCAG 2.2).
7. Electronic Arts, [IRIS](https://github.com/electronicarts/IRIS) README and [default settings](https://github.com/electronicarts/IRIS/blob/main/config/appsettings.json).
8. Japan Commercial Broadcasters Association, [アニメーション等の映像手法に関するガイドライン](https://j-ba.or.jp/housourinri2026/pageindices/index55.html) (放送倫理手帳2026).
9. az-p.net, [Harding check service](https://az-p.net/encode-2-2/).
10. ITU, [Recommendation ITU-R BS.1770](https://www.itu.int/rec/R-REC-BS.1770).
11. EBU, [Tech 3341: Loudness metering](https://tech.ebu.ch/publications/tech3341).
12. [libebur128](https://github.com/jiixyj/libebur128), the open-source loudness library whose filter derivation the tool uses.
13. YouTube Help, [Disclosing use of altered or synthetic content](https://support.google.com/youtube/answer/14328491).

Content from these sources was rephrased for compliance with licensing restrictions.
