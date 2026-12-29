# Design and colour

[Studio index](../README.md) · [Design pack checker](check_pack.py) · [Colour checker](check_colour.py) · Templates: [Design-Pack.csv](Design-Pack.csv), [Colour-Design.csv](Colour-Design.csv), [Colour-Script.csv](Colour-Script.csv), [Colour-Samples.csv](Colour-Samples.csv)

Every project keeps one design pack and one colour design. Together they are the reference for prompts, generation assets, reviews and repairs. In a Japanese studio, the design production coordinator (設定制作) follows the work at the director's side and keeps the settings current [1]. The colour designer (色彩設計) sets every colour before painting starts [2][3]. Here the preparing agent keeps the files, and the director locks them. Copy the templates into the project's own folder. Never fill a pack from another project.

## When to check

| Stage | Check |
|---|---|
| Designing the items | Quote and approve the design sheets themselves first. This gate can't apply to them. |
| Before paid shot work (pilots and takes) | `check_pack.py --ready` passes, and every lighting the scene uses has colour targets |
| Writing prompts | Attach locked items only, and quote their `model_ref` IDs |
| Selecting takes, and before picture lock | `check_colour.py check` on the selected take or the edit |
| After a regrade, re-render or new design version | Check again |

## Design pack

One row per design item in `Design-Pack.csv`. Each kind of asset needs the items below. Add any others the project uses, such as expressions or a second outfit [4].

| Kind | Required items | What they show |
|---|---|---|
| `character` | `turnaround`, `face`, `hands` | Front, side and back. A face close-up, front and three-quarter. Which hand holds what, and how. |
| `prop` | `views`, `scale` | At least two views. Size against a character or a measurement. |
| `location` | `board`, `plan` | The look and light. A top-down plan with landmarks, entrances and the camera axis. |

- **Status.** `draft` is work in progress. `locked` is frozen: the file must match its SHA-256, and the row names who approved it and when. `waived` means the item isn't needed, with the reason, the approver and the date. `superseded` marks an older version.
- **Change control.** A change is a new version. Lock the new version, mark the old one superseded, and recheck every shot that used it. Studios issue a revision and withdraw the old copies in the same way [4].
- **Files.** Paths are relative to the CSV. One file can serve several items, for example a main-look sheet that holds the turnaround and the close-up. Use `check_pack.py --digest FILE` to get the SHA-256.
- **`model_ref`** holds the generator's asset or element ID for the item.

## Colour design

`Colour-Design.csv` holds measurable targets for each lighting.

- **Lightings.** Start with the normal colours in daylight. Then add each colour change the story needs, such as evening, night or the inside of an effect. Studios set the normal colours first, then a colour change for each situation, adjusting skin, hair and clothes separately, then colour models for each cut [2].
- **Grade targets.** The tool converts each frame to CIELAB (D65) from sRGB, averages light at 320 pixels wide and measures:

| Target | Measure | Reading |
|---|---|---|
| `lightness` | Median L* | 0 black to 100 white |
| `contrast` | L* at the 95th percentile minus the 5th | Spread of tones |
| `chroma` | Median C*ab | 0 grey; higher is more colourful |
| `warmth` | Median b* | Positive is yellow, negative is blue |
| `tint` | Median a* | Positive is red-magenta, negative is green |

- **Part colours.** A target named `ASSET.part`, such as `REN.hair`, holds a `#RRGGBB` colour. Its tolerance is a CIEDE2000 difference [6].
- **Setting values.** Measure approved frames with `check_colour.py measure`. Cite the file, the frames and the date in `source`. The tolerance is the director's choice: measure several approved shots with different framing and set it to cover them. The director locks each target.

## Colour script

`Colour-Script.csv` has one row per shot, in order from frame 0 without gaps. Each row gives the shot's lighting and its intent: what the colour should make the viewer feel or notice. A colour script sets the colour flow of the whole film before production [3][5].

At each cut between shots in the same lighting, the grade must match within the lighting's tolerances. A change of lighting is intentional, and the check doesn't compare it.

## Colour check

`check_colour.py check` decodes the actual picture and measures:
- every shot, as the median over its frames, against its lighting's targets;
- every join between shots in the same lighting, using about a quarter of a second each side of the cut;
- every point in `Colour-Samples.csv`, as the median colour of a 5 × 5 patch, against its part colour.

| Result | Meaning |
|---|---|
| **PASS** | Everything is within tolerance, and every target used is locked |
| **HOLD** | Everything is within tolerance, but some targets are still drafts |
| **REWORK** | A shot, join or sample is outside its tolerance |

The record names the picture and every CSV by SHA-256.

**Limits.**
- Grade measures describe the whole frame. A close-up of a red scarf moves them as much as a regrade does, so set tolerances from approved shots with different framing.
- A sample needs a reviewer to place it on the part.
- The tool doesn't judge likeness, proportions or handedness. That stays with the on-model review.
- Generated colour can drift within a shot. The shot value is the median, so check long shots in parts if they drift.

## Roles

| Role | Work |
|---|---|
| Design librarian (設定制作) | Keeps the pack and the colour files current. Gives prompts and reviews locked items only. Withdraws superseded ones. |
| Colour designer (色彩設計) | Sets lightings, grade targets and part colours from approved frames |
| Checker | Runs the checks and files the records with the project |
| Director | Locks items and targets. Accepts or rejects deviations. |
| Compositing | Applies any grade in [effects and compositing](../vfx/README.md). The colour design is its target. |

## Commands

You need Python 3.11. `check_colour.py` also needs numpy and opencv-python.

```
python studio/design/check_pack.py PROJECT/Design-Pack.csv [--expect PROJECT_ID] [--ready]
python studio/design/check_pack.py --digest FILE [FILE ...]
python studio/design/check_colour.py design Colour-Design.csv
python studio/design/check_colour.py script Colour-Script.csv --design Colour-Design.csv [--total-frames N]
python studio/design/check_colour.py measure VIDEO [--frames FIRST-LAST] [--point FRAME:X,Y]
python studio/design/check_colour.py check VIDEO --design Colour-Design.csv --script Colour-Script.csv [--samples Colour-Samples.csv] [--out RECORD.json]
```

## Sources

1. Anime Corner, [Interview with MAPPA CEO Manabu Otsuka and director Kaori Makita](https://animecorner.me/interview-mappa-ceo-manabu-otsuka-and-director-kaori-makita-on-the-studios-15th-anniversary-and-growth/) (October 2026). The settei seisaku role.
2. Lulu (a colour designer), [アニメ色彩ワークフローI：日本の職人技はプリプロに宿る](https://note.com/luluanime/n/n720aec6b2b93) (note, 2026). Normal colours, colour changes and colour models.
3. MAPPA, [RECRUIT](https://www.mappa.co.jp/recruit/). Colour designers' work, including colour design, colour designation and colour scripts.
4. Hinagata Template, [キャラクター設定・美術設定・色彩設計の作成と管理のチェックリスト](https://hinagata.co.jp/character-art-color-design/) (2026-10-18). Turnarounds, expression sheets, prop settings, art boards, colours by time of day, and revision management. A secondary checklist that the publisher generated with an AI tool, so it is used only where the other sources agree.
5. Lulu, [アニメ色彩ワークフローII](https://note.com/luluanime/n/n948f8b14c8f5) (note, 2026-03-17), and LANDOER, [the colour script interview](https://landoer.jp/yue_1/).
6. G. Sharma, W. Wu and E. N. Dalal, [The CIEDE2000 colour-difference formula: implementation notes, supplementary test data and mathematical observations](https://hajim.rochester.edu/ece/sites/gsharma/ciede2000/) (Color Research and Application, 2005). The tests reproduce its published test pairs.

Content from these sources was rephrased for compliance with licensing restrictions.
