# Kujo Arata: side view and front face close-up

Project `funeral-school` · unit `arata-views` · revision v2 · source: the director's request of 2027-01-02 ("build the side and front face close up view too"), approved against quote `q4` (7.00 credits)

**Status: locked by the director on 2027-01-02.** In [Design-Pack.csv](../../Design-Pack.csv), these are `turnaround` v2 and `face` v2, both locked. The versions they replace (v1, the locked sheet alone) are marked superseded. With them, Arata's pack passes `check_pack.py --ready`.

## The sheets

| File | What it shows | SHA-256 |
|---|---|---|
| [arata-turnaround_v2.png](arata-turnaround_v2.png) | Front / side / back, 2688 × 1520 | `d63fa1a0652426fc0a62e6ea46f62560350ce5fc23522aeea7ec907286b97ab9` |
| [arata-face_v2.png](arata-face_v2.png) | Front close-up / three-quarter portrait, 2491 × 1520 | `c220eb8b357ce1b699a94588d849c77aa66a27e48b74a81a4e2394e5e0998729` |

- The front, back and three-quarter views come from the locked main look ([arata-base_v1.png](../arata-base/arata-base_v1.png)) unchanged. Only the side view and the front close-up are new.
- [build_sheets.py](build_sheets.py) assembles both sheets with no generation and no credits. It places each figure on pure white. It scales the side view by 0.7466, so the figure is 1,483 px tall like the locked front, and stands it on the same ground line. It scales the front close-up to the sheet's 1,520 px height. Run it with `novel-studio/.venvs/anime-studio-tools`.

## The new views

All four were made with GPT Image 2.6 (`gpt_image_2_6`) at 2K, medium quality, with the locked main look (Higgsfield media `ee0736f0-168d-4708-9673-4f7dfbfb54d0`) as the only reference image. Each prompt ran twice. Anime Studio uses this model for reference sheets. Anime Cast can't draw these views because its layout is fixed to front, back and three-quarter.

| File | Job ID | Frame | Used | Why |
|---|---|---|---|---|
| [side-A_01de595c.png](side-A_01de595c.png) | `01de595c-1aa0-4ba5-af4d-2c2e246ecfb4` | 1360 × 2048 | **yes** | On-model, on white |
| [side-B_b1ad420a.png](side-B_b1ad420a.png) | `b1ad420a-68e0-4719-b9d8-d4b5b1a5081d` | 1360 × 2048 | no | Drawn on black with a glow around him, against the brief |
| [face-A_b91ee826.png](face-A_b91ee826.png) | `b91ee826-f722-4744-a41f-371557c0795c` | 1792 × 2240 | **yes** | Its hair outline and the strand on top match the locked portrait most closely |
| [face-B_cd88c18b.png](face-B_cd88c18b.png) | `cd88c18b-7d42-40bb-af78-900b092a93da` | 1792 × 2240 | spare | Also on-model; the hair is fuller on top |

Side view prompt (2:3):

```text
GOAL: Create one image: a new view for the character model sheet of the boy in the first input image: one full-body side view, drawn exactly in the style of that sheet, on a plain pure white background.
VIEW: Strict side profile of the whole figure, from the top of the hair to the soles of the boots, standing upright in the same neutral pose as the sheet's front and back views: feet together and flat on the ground, arms hanging straight at his sides. He faces the right edge of the picture, so his right side is toward the viewer. His right hand, on the near side, holds the dented brass hand-lantern by its short chain, the lantern hanging beside his right thigh with the pale-blue flame inside. His left hand hangs empty on the far side, mostly hidden by his body.
CHARACTER: The same boy as in the first input image, identical in every detail: age 16, fair skin, deep blue eyes, the same face and calm serious expression seen from the side, messy short navy-blue hair with bright blue highlights and the same clumps and strands, the same height, slim build and proportions. Matte-black double-breasted frock coat, fitted at the waist, with long split coattails falling behind his knees; crisp white mandarin-collar shirt buttoned to the throat; single silver bud lapel pin on his left lapel, on the far side; navy trousers; black lace-up boots; stark white cotton gloves, clean, with no marks or lines on them.
STYLE: Current Japanese TV anime in clean digital cel, exactly like the first input image: a thin, even dark outline of one weight on contours and folds; flat, smooth colour with exactly one hard-edged shadow tone per colour and no texture; hair in smooth clumps with a crisp white highlight; a thin rim light along one edge of the figure. Match the sheet's line weight, colours and shading.
REFERENCES: First input image: the character's locked design, with his face, hair, body, clothes, gloves and lantern in front, back and three-quarter views.
CONSTRAINTS: Exactly one figure, centred, with white space above the hair and below the boots; only a soft grey contact shadow under the boots. Avoid: text, labels, captions, logos, borders, any background, a floor line, extra figures or views, effects, embers or smoke.
```

Front close-up prompt (4:5):

```text
GOAL: Create one image: a new view for the character model sheet of the boy in the first input image: one head-and-shoulders close-up seen from straight in front, drawn exactly in the style of that sheet, on a plain pure white background.
VIEW: Front view: the face centred and level, looking straight into the viewer's eyes, both eyes and both ears visible, with the same calm, serious expression and closed mouth as the sheet's three-quarter portrait. Framed from just above the top of the hair down to mid-chest, showing the white mandarin collar, the coat's lapels and the silver bud lapel pin on his left lapel, on the viewer's right.
CHARACTER: The same boy as in the first input image, identical in every detail: age 16, fair skin, deep blue eyes with small sharp white highlights, the same face shape, nose, mouth and ears, messy short navy-blue hair with bright blue highlights, the same fringe falling over his forehead and between his eyes, the same clumps and stray strands and the single cowlick strand on top. Matte-black double-breasted frock coat, crisp white mandarin-collar shirt buttoned to the throat.
STYLE: Current Japanese TV anime in clean digital cel, exactly like the first input image: a thin, even dark outline of one weight on contours and folds; flat, smooth colour with exactly one hard-edged shadow tone per colour and no texture; hair in smooth clumps with a crisp white highlight; a thin rim light along one edge of the figure. Match the sheet's line weight, colours and shading.
REFERENCES: First input image: the character's locked design. The three-quarter portrait on its right shows his face and hair at the largest size.
CONSTRAINTS: One person only, no hands in frame. Avoid: text, labels, captions, logos, borders, any background, extra faces or views, effects.
```

Cost: 4 × 1.75 = 7.00 credits (Ledger.csv `q4`, `a4`, `s4`). The balance went from 1,757.26 to 1,750.26. All four files match the server's sizes. They are in Arata's asset folder, which reported `folder_item_count` 25 after the run.

## Review (Kiro, 2027-01-02)

I checked both sheets and full-size crops of the side view (head, chest, hand and lantern, boots). Likeness is a judgement.

- **Side view.** It matches the locked front and back in style, line weight and colour: navy hair with the strand on top, deep blue eye, the coat with split tails at knee height, navy trousers with turned-up hems, black lace-up boots and a clean white glove. He faces right, and the lantern hangs from his right hand on the near side, with the brass cage, domed top and blue flame of the locked design.
  - One point for you: the silver pin shows at the front edge of his chest. It sits on his left lapel, the far side, so it reads as the pin seen edge-on. Say if you'd rather it were hidden.
- **Front close-up.** It matches the three-quarter portrait: hair, eyes with white highlights, the faint blush marks, the serious closed mouth, the mandarin collar, and the pin on his left lapel (the viewer's right). There's no text on either sheet.

## Higgsfield

- The four new views are generations in Arata's asset folder.
- Both assembled sheets were uploaded on 2027-01-02 and downloaded back; each matches the local file byte for byte.
  - Turnaround: media `27e52e97-1d3e-4486-a68e-b0d77f99aaef`.
  - Face sheet: media `72eb704e-6dac-45ce-b00b-b0425c90eeea`.
- Arata's look (Element `321a7f24-1b91-4e29-8fb6-a4bc73ff3c12`) now holds three images, in this order: the main sheet (`ee0736f0-168d-4708-9673-4f7dfbfb54d0`), the turnaround, then the face sheet. The look's thumbnail is still the main sheet. Pass these media IDs as image references for Arata in clips.
