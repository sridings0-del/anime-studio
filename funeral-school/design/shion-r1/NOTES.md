# Tachibana Shion: first sheets in the series style, round 1

Project `funeral-school` · unit `shion-r1` · revision r1 · source: the director's request of 2027-01-02 ("using the styling from Arata's reference sheet let's move to creating Shion, after locking Shion we'll then create Rina")

**Status: waiting for the director's pick. Nothing is locked.**

## Where it lives in Higgsfield

- Character **Tachibana Shion** in project Funeral School `0661a125-88e2-4e34-97d1-b93355773ee0`:
  - asset `43413a3e-ca99-4772-ae27-05b09dbb2cf8`;
  - asset folder `383aff0c-f3fd-41fe-bb34-a91d068c6baa`;
  - look `7a0e8d47-da53-444d-a4e8-b31912a08503` (handle `@char_tachibana-shion`).
- The four sheets are in his asset folder (the asset reported `folder_item_count` 4 after the run). None is assigned to the look yet.

## Request

- **Series style, as for Arata:**
  - Anime Cast `animation_studio_image` at 2K;
  - style Modern TV Anime (`higgsfield/modern_tv`);
  - `use_case: characters`;
  - the Character Style Anchor from [04-ai-prompts.md](../../04-ai-prompts.md) at the end of the prompt.

  No image reference was used. Attaching Arata's sheet would have carried over his face and hair, as it did in round 2 for him.
- **Prompt:** the Tachibana Shion prompt from [04-ai-prompts.md](../../04-ai-prompts.md), with three additions:
  - the eye colour, e.g. "cold calculating narrow steel-grey eyes";
  - "with long flaring coattails" on the coat, which is the uniform ([02-worldbuilding.md](../../02-worldbuilding.md));
  - "navy trousers, black lace-up boots", proposed to match Arata's locked uniform.
- **Character settings:** `{"gender": "male", "age": 16, "hair": {"color": "blue-black"}, "face": {"eye_shape": "narrow", "skin_tone": "fair", "eye_color": "<option>"}}`.
  - Proposed, not canon: fair skin, the trousers and the boots.
  - From the bible: narrow eyes and blue-black hair.
- **The only thing that changes between the options is the eye colour.**

Prompt for S1 (the others swap the eye colour):

```text
Anime character sheet, 16-year-old male rival, sleek side-parted dark blue-black hair, cold calculating narrow steel-grey eyes, immaculate crease-free matte-black double-breasted frock coat with long flaring coattails, crisp white mandarin-collar shirt, silver bud lapel pin, navy trousers, black lace-up boots, pristine white cotton gloves. Holding twin detached silver tailor's shears like daggers, razor-thin glowing crimson threads extending from the blades and crisscrossing the air around him. Standing on a dark concrete rooftop at night, stark moonlight from above with sharp crimson specular highlights reflecting off the silver steel. Modern high-budget shonen anime key visual, sharp dark ink linework, high-contrast cel shading, dramatic rim lighting, moody overcast urban atmosphere, clean silhouettes, cinematic 16:9 composition, 2D anime aesthetic, no 3D render.
```

| Option | Eyes (`eye_color`) | Job ID | File |
|---|---|---|---|
| S1 | steel grey | `91e7b500-1519-4121-945e-0839ce636e9f` | [S1_steel-grey_91e7b500.png](S1_steel-grey_91e7b500.png) |
| S2 | crimson red | `a759248f-7a5b-4448-a298-60f206da9dd9` | [S2_crimson_a759248f.png](S2_crimson_a759248f.png) |
| S3 | deep violet | `df266224-8a20-445b-b1f9-a29fe8e405a8` | [S3_violet_df266224.png](S3_violet_df266224.png) |
| S4 | dark brown | `e21decca-b98f-40ec-b8d6-7cdfaef522b3` | [S4_dark-brown_e21decca.png](S4_dark-brown_e21decca.png) |

[contact-shion-r1.jpg](contact-shion-r1.jpg) shows the four beside Arata's locked sheet. Each file is the original 2688 × 1520 PNG, and its size matches the server's.

Cost: 4 × 1.75 = 7.00 credits (Ledger.csv `q5`, `a5`, `s5`). The balance went from 1,750.26 to 1,743.26.

## Review (Kiro, 2027-01-02)

I checked the layout, the style against Arata's locked sheet, the pinned traits, the gloves (cropped at 2× full size), the shears, and lettering. Likeness is a judgement.

- **All four:**
  - The layout matches Arata's: front and back full body plus a three-quarter portrait, on white, with no lettering. The line, shading and colour are the same as his.
  - The hair is sleek and side-parted, near-black with a cold blue sheen. It's darker and smoother than Arata's bright, messy navy, so the two read apart.
  - The uniform matches Arata's: double-breasted frock coat with split tails, white mandarin collar, silver bud pin, navy trousers, black lace-up boots. The gloves are clean, pristine white.
  - Each eye colour came out as asked.
- **The shears:**
  - Every sheet shows one closed pair of tailor's shears, held by a ring in his right hand and pointing down, with a thin crimson thread. His left hand is empty.
  - The prompt asked for them detached into twin daggers, one per hand, and none show that.
  - Closed shears may suit a base look better. The split daggers would then be a separate combat state, like Arata's Rigor veins.
- **Differences:**

| | Eyes | Notes |
|---|---|---|
| S1 | steel grey | The coolest read; the hair falls in a long sweep over one eye |
| S2 | crimson | Matches his crimson threads and contrasts most with Arata's blue; the strongest rival read |
| S3 | deep violet | Fuller hair, with more loose strands across the face |
| S4 | dark brown | The most natural and understated; the face reads a little older |

## Open decisions (director)

1. Which option, or an eye colour not shown.
2. The shears: closed in one hand for his base look, or the twin daggers?
3. Keep fair skin, navy trousers and black lace-up boots to match Arata's uniform?
