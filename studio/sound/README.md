# Sound direction

[Studio index](../README.md) · [Checker](check_sound.py) · Templates: [Voice-Sheet.csv](Voice-Sheet.csv), [Music-Menu.csv](Music-Menu.csv)

Every project with sound keeps a voice sheet and a music menu in its own folder, and delivers stems with the final mix. In a Japanese studio the sound director (音響監督) leads the voice recording and the choice and placing of effects and music [1][2]. Music is ordered from a music menu (音楽メニュー) that describes each cue's use and feeling in words. The cues are recorded, then selected and fitted to the scenes. Dialogue, effects and music are balanced at the final mix, the dub (ダビング), where leaving music out is also a choice [2].

The [sound and finishing guide](../../fight-production/05-SOUND-AND-FINISHING.md) covers spotting, contact sounds, music policy and the mix. This module adds the voice sheet, the music menu and the deliverables.

## Voice sheet

One row per spoken line or vocalisation. In a wordless film, shouts, breaths and efforts are the performance, so they get rows too.

- **Emotion and intensity.** Give each line its emotion and an intensity from 1 to 5. A generated or recorded voice reads flat without them.
- **Context.** Spoken lines need the context: what has just happened, and why the character speaks.
- **Direction.** Add delivery notes, such as "short, no words" or "quiet, through the teeth".
- **Status.** `draft` → `approved` → `recorded` → `selected` (with the take or job ID). `cut` needs the reason.
- **Listening check.** Listen to every shout and vocalisation for real words it could be heard as. Do this in each language the audience speaks.

## Music menu

One row per cue. Describe the feeling in words, not the instruments, as a menu does [2].

| Column | Content |
|---|---|
| `use` | Where it plays, for example "main theme" or "the first clash" |
| `feeling` | What the scene needs from it, for example "restless, never settles" |
| `length`, `sync` | Seconds or a range, and any hit points against the picture |
| `motif` | Another cue on the menu it varies, such as the theme played faster |
| `source`, `rights` | Original, licensed, library, generated or supplied, with who made it and under which licence or terms |
| `status`, `file` | `draft` → `ordered` → `demo` → `approved` → `placed`, or `cut` with the reason. Demo, approved and placed cues need the audio file. |

Use original, licensed or authorised music only. Never reconstruct existing music from references (see guide 05). A film with one score keeps a single menu for the whole film.

## Stems and the final mix

- **Stems.** Export separate stems with the final mix: dialogue and vocalisations, music, and effects with ambience. Add a music-and-effects mix without dialogue when the film has speech. Streamers ask for stems and an M&E mix [3].
- **Format.** Stems start with the picture, run its full length, and are named with the project, unit and revision. House proposal: WAV, 48 kHz, 24-bit.
- **Levels.** Mix to the [delivery check](../Delivery.md) loudness rule: −14 LUFS ±1 LU, true peak at most −1 dBTP. Measure the mix WAV with `delivery.py check --mix` before export.

## Commands

You need Python 3.11. The checker uses only the standard library.

```
python studio/sound/check_sound.py voice PROJECT/Voice-Sheet.csv
python studio/sound/check_sound.py music PROJECT/Music-Menu.csv
```

## Sources

1. Japan Foundation (JFF+), [Masafumi Mima interview](https://www.jff.jpf.go.jp/article/masafumimima/). The sound director's role.
2. TOKYO Music Color, [アニメの劇伴ができるまで](https://music-color.jp/column/sound-lab/anime-score-process.html) (2026-12-20). The music menu, recording, selection and the dub.
3. Cinemath, [Netflix delivery specs](https://www.cinemath.app/guides/workflows/netflix-delivery-specs), a secondary summary. Stems and the M&E mix.

Content from these sources was rephrased for compliance with licensing restrictions.
