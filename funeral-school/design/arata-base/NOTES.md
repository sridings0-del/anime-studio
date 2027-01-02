# Kujo Arata: base character sheet

Project `funeral-school` · unit `arata-base` · revision v1 · source: the director's request of 2027-01-01 ("E1_navy_7032528f is definitely the winner. In base character sheet remove the veins from the glove.")

**Status: locked by the director on 2027-01-02.** In [Design-Pack.csv](../../Design-Pack.csv) this sheet is the locked `main-look` and `hands` items. The `turnaround` and `face` items stay draft until a side view and a front face close-up are added.

![Base sheet](arata-base_v1.png)

## What it is

- [arata-base_v1.png](arata-base_v1.png): 2688 × 1520 PNG, SHA-256 `2a02b483c782dd53262c9add880bbfba9e6d6135e6d312f76221cc48a5aac1fe`.
- Made from [E1](../arata-hair-r3/E1_navy_7032528f.png) (Higgsfield job `7032528f-4ef0-4665-898e-a9f0c008733a`, SHA-256 `37b6981c8e025a0df228d1df5e65beafeb2225201f8adb53c6736d64e3db4988`). Round 3 has the prompt and settings: [NOTES.md](../arata-hair-r3/NOTES.md).
- The only change is that the Rigor veins are removed from all four gloves, in the front and back views. The portrait shows no hands. Canon has the veins appear only when he channels Pall ([02-worldbuilding.md](../../02-worldbuilding.md)), so clean gloves are his look at rest.
- [gloves-before-after.jpg](gloves-before-after.jpg) shows each hand at 3×, before and after.

## How it was made

No generation and no credits. The veins were painted out locally, so everything else is exactly E1. [remove_glove_veins.py](remove_glove_veins.py) reproduces the file pixel for pixel: `python remove_glove_veins.py --check` with `novel-studio/.venvs/anime-studio-tools`.

- **Zones.** Each hand has a polygon over the back of the hand, from the cuff line to just above the knuckles.
- **What was removed.** Inside each zone, thin dark lines were detected (a black top-hat above 30 and grey below 150) and replaced together with a 2 px halo.
- **What was kept.** The glove outline on each row (the first ink reached from outside the glove, 4 px wide), the cuff line (a hand-placed polyline, 3 px wide), and the hand-edge and finger contours (the zone edges run beside them).
- **Fill.** Telea inpainting, taking only glove pixels inside the zone that are clear of the outline and of any line. The fill therefore takes the glove's own white and lavender shading.

Checks:
- 1,780 pixels changed, all inside the four glove zones (x 147 to 1329, y 690 to 740). Every other pixel is identical to E1.
- Pixels per hand: front right 610, front left 462, back left 177, back right 531.
- I reviewed each hand at 3× and 8× before and after.
- Left over:
  - 1 to 2 px stubs where veins met the cuff line;
  - a slightly heavier outline where a vein ran into it;
  - short contour lines near the knuckles that were part of the drawing of the hand.
  
  None of these reads as a vein at normal size.
- Why not regenerate: attaching E1 as a reference would likely copy the veins (round 2 showed the reference wins over the prompt), and a fresh generation would change his face.

## Higgsfield

- Uploaded as media `ee0736f0-168d-4708-9673-4f7dfbfb54d0`. I downloaded it back, and its SHA-256 matches the local file.
- Assigned as the image of Arata's look (Element `321a7f24-1b91-4e29-8fb6-a4bc73ff3c12`, asset `ce74c425-2e57-4a66-befd-441151e4a36a`) in project Funeral School `0661a125-88e2-4e34-97d1-b93355773ee0`. Read back: `medias[0]` is this upload, and the asset thumbnail is this sheet. Use this media ID as the image reference for Arata in clips.
- The look's description now matches the chosen design: navy hair, deep blue eyes, fair skin, navy trousers, black boots, clean gloves at rest, the lantern in his right hand, and the Modern TV Anime style (`higgsfield/modern_tv`).

## Decisions

- 2027-01-02, director: lock this sheet. Change the bible's hair to navy. Build the side view and the front face close-up.
- Done 2027-01-02: the Arata prompt in [04-ai-prompts.md](../../04-ai-prompts.md) now has round 3's navy hair wording. [03-characters.md](../../03-characters.md) never described his hair, so it needed no change.
- 2027-01-02, director: the base form has clean gloves, and the bible lists his other locked traits. Done:
  - the Arata prompt in [04-ai-prompts.md](../../04-ai-prompts.md) now says fair skin, deep blue eyes, navy trousers, black lace-up boots and clean, unmarked gloves;
  - the old vein wording sits in a note under the prompt, for his Rigor state.
- Also 2027-01-02: the side view and front face close-up were locked ([arata-views](../arata-views/NOTES.md)), which completes Arata's pack.
- Still open: a Rigor look with the veins, as a separate state.
