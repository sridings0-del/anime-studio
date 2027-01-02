# Kujo Arata: all-over blue hair in Modern TV Anime, round 3

Project `funeral-school` · unit `arata-hair-r3` · revision r1 · source: the director's request of 2027-01-01 to use style E (Modern TV Anime) with different blue hair colours, changing the full hair colour rather than black with blue tints. Approved as "run all 6" against quote `q3` (10.50 credits).

**Status: the director chose E1 (navy) on 2027-01-01 as the base.** The base sheet is E1 with the glove veins removed: [arata-base](../arata-base/NOTES.md). Nothing is locked yet. The director had favoured E ([round 2](../arata-style-r2/NOTES.md)).

## What changed from round 2

- **No image reference.** Round 2's A1 to A5 used sheet A as a reference, and its black hair won over the prompt.
- **The prompt describes the whole head of hair in one colour, and "black" never appears near the hair.** The phrase "messy jet-black hair" became "messy {colour} hair, the same {colour} from the roots to the tips, with lighter {colour} highlights and deeper {colour} shadows". The prompt also ends with "His hair is {colour} throughout." The rest of the prompt is round 1's, word for word.
- **Character settings:** `hair.color` and `hair.second_color` (the tips) are both set to the colour, with `length: short`. The settings also fix `eye_color: deep blue`, `skin_tone: fair`, male and 16.
- The style is Modern TV Anime (`higgsfield/modern_tv`), on Anime Cast `animation_studio_image` at 2K.

## Options

| Option | Hair in the prompt / `hair` setting | Job ID | File |
|---|---|---|---|
| E1 | "messy navy-blue hair, the same rich navy blue from the roots to the tips, with bright blue highlights and deeper navy shadows" / `navy blue` | `7032528f-4ef0-4665-898e-a9f0c008733a` | [E1_navy_7032528f.png](E1_navy_7032528f.png) |
| E2 | "messy sapphire-blue hair, the same deep sapphire blue from the roots to the tips, with lighter sapphire highlights and deeper sapphire shadows" / `sapphire blue` | `1a837ee9-5b87-462f-b512-60a17c832da5` | [E2_sapphire_1a837ee9.png](E2_sapphire_1a837ee9.png) |
| E3 | "messy cobalt-blue hair, the same bright cobalt blue from the roots to the tips, with lighter cobalt highlights and deeper cobalt shadows" / `cobalt blue` | `b18d19bf-44ca-48ce-9436-f873c7959585` | [E3_cobalt_b18d19bf.png](E3_cobalt_b18d19bf.png) |
| E4 | "messy steel-blue hair, the same muted steel blue from the roots to the tips, with pale steel-blue highlights and deeper slate-blue shadows" / `steel blue` | `a06446dd-64ba-443a-a3f5-d4992ff41c9f` | [E4_steel-blue_a06446dd.png](E4_steel-blue_a06446dd.png) |
| E5 | "messy azure-blue hair, the same vivid azure blue from the roots to the tips, with pale azure highlights and deeper azure shadows" / `azure blue` | `8f8fedc8-7104-487b-acdf-72c714153e0a` | [E5_azure_8f8fedc8.png](E5_azure_8f8fedc8.png) |
| E6 | "messy pale ice-blue hair, the same pale blue as his lantern flame from the roots to the tips, with white-blue highlights and soft blue shadows" / `pale ice blue` | `b1498b7e-863a-481f-84c8-bf8e628d8d4e` | [E6_ice-blue_b1498b7e.png](E6_ice-blue_b1498b7e.png) |

Side-by-side views: [contact-blue-hair.jpg](contact-blue-hair.jpg) (E and E1 to E6) and [hair-closeups.jpg](hair-closeups.jpg) (the portrait hair at full size).

Each file is the original 2688 × 1520 PNG, and its size matches the server's. The cost was 6 × 1.75 = 10.50 credits (Ledger.csv `q3`, `a3`, `s3`). The balance was 1,767.76 before and 1,757.26 after. Arata's asset folder reported `folder_item_count` 21 after the run. None is assigned to the look.

## Review (Kiro, 2027-01-01)

Checked on the contact sheet and the full-size hair close-ups: the layout, the lantern hand in the front and back views, lettering, the pinned traits and the hair colour, which I also measured. Likeness is a judgement.

**All six.** Each sheet shows the front and back full body and a three-quarter portrait on white, with no lettering. He holds the lantern in his right hand in both views. The blue eyes and fair skin held. The face and costume stay close to E, though the trousers vary because the prompt doesn't set them: navy, black, blue-grey, grey, navy and charcoal. The hair is blue from the roots to the tips on every sheet, with no black base or black roots.

The hair was measured in the portrait (x 1500 to 2688, y 0 to 600 of the sheet). The pixel filter is the same as round 2's: HSV value below 235, and blue at least red minus 5. "Clearly blue" means chroma of 12 or more and a CIELAB hue from 190° to 320°.

| | L* | Chroma | Hue | Clearly blue | What it looks like |
|---|---|---|---|---|---|
| E | 21.6 | 5.4 | 288° | 2% | Jet black (round 2) |
| E1 | 22.4 | 30.5 | 293° | 97% | Dark navy that still reads as blue, with bright blue highlights |
| E2 | 27.8 | 53.7 | 294° | 96% | Deep royal blue |
| E3 | 33.7 | 64.0 | 295° | 98% | Bright royal blue, close to E2 |
| E4 | 49.0 | 23.3 | 280° | 97% | Muted grey-blue |
| E5 | 52.9 | 52.1 | 274° | 98% | Vivid sky blue |
| E6 | 62.4 | 22.2 | 279° | 93% | Very pale silver-blue. From a distance it can read as silver-white. |

E6's palest hair is brighter than the filter's cut-off, so its figures cover only its darker locks: 106,506 pixels, against about 330,000 to 366,000 for the others.

## Open decisions (director)

1. The hair colour: one of E1 to E6, or E's jet black.
2. Then fix his identity on the chosen sheet: trousers, footwear, hair length and the glove veins (halfway up the fingers). Make the design-pack items: turnaround, face and hands.
3. The glow question from round 2, before any motion test.
