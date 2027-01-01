# Kujo Arata: style options, round 1

Project `funeral-school` · unit `arata-style-r1` · revision r1 · source: the director's request of 2027-01-01 ("use the prompt to start generating some character sheet options to see if we can lock in a style")

**Status: the director favoured A (Dark Sakuga) on 2027-01-01. Nothing is locked.** These are style tests, not design-pack items. The work continues in [round 2](../arata-style-r2/NOTES.md).

## Where it lives in Higgsfield

- Anime Studio project **Funeral School**: `0661a125-88e2-4e34-97d1-b93355773ee0`, https://higgsfield.ai/anime-studio/0661a125-88e2-4e34-97d1-b93355773ee0 (private workspace `ac126adc-6dce-4906-bd4a-47b0b675e9d3`).
- Character asset **Kujo Arata**: asset `ce74c425-2e57-4a66-befd-441151e4a36a`, asset folder `477161c3-4efb-452e-90c0-eb2e82e0b89e`, look `321a7f24-1b91-4e29-8fb6-a4bc73ff3c12` (handle `@char_kujo-arata`).
- The four sheets sit in the asset folder (the asset reported `folder_item_count` 4 after the run). None is assigned to the look yet. The look slot is empty, so it can't be used as a reference until one is assigned.

## Request (the same for all four)

- Model: Anime Cast `animation_studio_image`, 2K. The model fixes the 16:9 frame and the sheet layout. `use_case: characters`.
- Character settings: `{"gender": "male", "age": 16, "hair": {"color": "jet black"}}`. Nothing else is set in the bible, so the model chose the rest.
- Prompt: the Kujo Arata prompt from [04-ai-prompts.md](../../04-ai-prompts.md) followed by its Character Style Anchor, word for word:

```text
Anime character sheet, 16-year-old male protagonist, messy jet-black hair, sharp determined eyes, wearing a tailored matte-black double-breasted frock coat with long flaring coattails, crisp white mandarin-collar shirt buttoned to the throat, single silver bud lapel pin. Stark white cotton funeral gloves with ink-black veins creeping halfway up the fingers. Carrying a dented brass hand-lantern on a short chain burning with intense freezing pale-blue fire, blue embers drifting off his coat. Standing in a dark rain-slicked alley, dramatic cold pale-blue rim lighting casting harsh shadows across his face. Modern high-budget shonen anime key visual, sharp dark ink linework, high-contrast cel shading, dramatic rim lighting, moody overcast urban atmosphere, clean silhouettes, cinematic 16:9 composition, 2D anime aesthetic, no 3D render.
```

- Only the style changes between options. The four were chosen by matching each built-in style's published description (the Anime Studio style lookup) to the Style Anchor. Close runners-up that weren't run: Graphic 2D Action (`graphic-2d-action`) and Modern TV Anime (`modern_tv`).

## Options

| Option | Style (`source/id`) | Job ID | File |
|---|---|---|---|
| A | Dark Sakuga (`higgsfield/darksak`) | `e7e78ca3-5b47-4b00-918d-38da660f0ef1` | [A_dark-sakuga_e7e78ca3.png](A_dark-sakuga_e7e78ca3.png) |
| B | Glowing Elemental (`higgsfield/glow`) | `88ea2d4b-1414-4845-ae88-8b35a709940c` | [B_glowing-elemental_88ea2d4b.png](B_glowing-elemental_88ea2d4b.png) |
| C | Gothic Horror (`higgsfield/gothic-horror`) | `609dafa3-4d9c-42ef-bd19-85edc590582f` | [C_gothic-horror_609dafa3.png](C_gothic-horror_609dafa3.png) |
| D | Shounen Action (`higgsfield/shounen`) | `9e99d0b8-cff9-4d0d-8908-c0c9b1e3e534` | [D_shounen-action_9e99d0b8.png](D_shounen-action_9e99d0b8.png) |

Each file is the original 2688 × 1520 PNG, and its size matches the server's. Cost: 1.75 credits per sheet, 7.00 in total (Ledger.csv `q1` to `s1`). The balance was 1,794.01 before and 1,787.01 after.

## Review (Kiro, 2027-01-01)

Checked: the layout, the costume against [02-worldbuilding.md](../../02-worldbuilding.md) and [03-characters.md](../../03-characters.md), which hand holds the lantern, front against back, portrait against front, lettering, and the glove veins (cropped at full size). Likeness and age are judgements.

**All four**
- Front and back full-body views plus a three-quarter portrait, on a white background. No lettering.
- The model drew a plain reference sheet. The alley, rain, rim lighting and overcast mood in the prompt don't appear. So these sheets compare line, faces, hair and shading, and not lighting or mood.
- The costume matches the bible: a double-breasted frock coat with long split coattails, a white mandarin-collar shirt, a silver bud pin, white gloves, and a brass lantern on a short chain with a pale-blue flame. He holds it in his right hand in both views.
- Glove veins are drawn on the backs of the hands, not "halfway up the fingers" as the prompt asks. In C they are faint grey lines. This needs fixing in the `hands` item.
- The bible doesn't set these, so they vary: eye colour, skin tone, hair shape, trousers and footwear.

| | Reads as | Eyes | Skin | Trousers / footwear | Notes |
|---|---|---|---|---|---|
| A | about 16 | blue | light | navy / black lace-up boots | Clean thin line, glossy hair. Close to B on a still sheet: the preset's rough line and smears are described for fast motion. Lantern top is dark iron, not brass. Blue sparks on the coat hem. |
| B | about 16 | brown | light | charcoal / maroon lace-up boots | Clean thin line, sheen band on the hair, faint blue rim light, blue embers on the coattails. |
| C | older than 16 | brown | light | purple-grey / brown lace-up boots | Rough dry-brush ink with hatching. Coattail hems drawn ragged, against a "tailored" coat. Most battered lantern. |
| D | older than 16, broad | grey | dark brown | charcoal / black shoes | Bold outline, large solid black shadow shapes, spiky hair clumps with white shine. |

## Open decisions (director)

1. Which style, or which two to test further.
2. The identity traits to set before the design sheet: eye colour, skin tone, hair length and shape, trousers and footwear.
3. The glove-vein stage for the base look (the prompt says halfway up the fingers).
