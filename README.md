> **All video work** starts with the [studio production framework](studio/README.md). Apply it to planning, generation, editing and review. Use the [direction workbook](studio/Action-Direction-Workbook.md) for shot-level decisions and the [research guide](studio/MAPPA-Action-Direction.pdf) for examples.

> **Start here for new fight productions:** [Studio-quality AI fight-production playbook](fight-production/README.md) and [AI agent instructions](fight-production/AGENTS.md). The reusable playbook reflects the latest approved choreography approach. The REN/MARA fixed left/right rule below is historical and superseded for new fight direction by the controlled 180-degree axis guideline: show side changes and preserve world-space continuity. Project notes below are an earlier checkpoint.

# REN vs MARA

A shonen anime short about two teenage fighters, REN and MARA, made in Higgsfield Anime Studio through the Higgsfield MCP. This repo holds the story bible, the scene prompts, the locked asset images, the draft takes and the finished edits.

## Where we left off (2026-12-24)

**Locked:**

| Scene | Length | Edit |
|---|---|---|
| 1, the bus stop | 39.4 s | `ren-vs-mara/scenes/edit-scene-1/` |
| 2A, into town | 39.3 s | `ren-vs-mara/scenes/edit-scene-2a/` |
| 2B, the Veil | 18.9 s | `ren-vs-mara/scenes/edit-scene-2b/` |

Each edit folder holds the locked cut and a `STORYBOARD.md` with the cut list, the sound notes and the ffmpeg filter graph.

**Scene 3, the flurry (45 s), is in progress:**
- Four takes, A–D, were drafted at 24 fps. They are in `ren-vs-mara/scenes/takes-scene-3/`, with the two 15 s pilots. The review of every take is under "Scene 3 trial" in `ren-vs-mara/scenes/README.md`.
- **Next step:** the director picks their favourite moments from takes A–D as screenshots ("snips"). Then:
  1. Match each snip to its take and frame.
  2. Cut the Scene 3 edit with ffmpeg in the Higgsfield sandbox.
  3. Upload it to the "Scene 3 - the flurry" folder.
  4. Ask whether to lock it.
- **Open decision:** the ending is weak in all four takes. REN is too small to read his grin, and the last 3 s barely move. Either trim it to about 3 s (free), or generate a 5 s close-up of REN grinning to end on (5 credits).
- **Agreed for the edit:**
  - Keep the fastest exchanges at 24 fps, and step the held beats and camera-led shots down to 12, with each drawing shown twice.
  - Trim the freeze on the first clash to about a quarter second if it runs long.
  - Remove take D's stray dark flash frame at 2.23 s.
  - Listen to take D's shout at 4.2 s before using it, because the speech check hears a swear word.

**After Scene 3:**
- Scenes 4 (acceleration) and 5 (the finish) need the same fight rewrite as Scene 3 before they are drafted, then a pilot and four takes each. The research and the agreed decisions are in `ren-vs-mara/research/scene-3-fight-gap-analysis.md`.
- One music score is planned for the whole film, because no take has music.
- 1080p finals are undecided and not yet priced.

**Credits left: 81.72.** At 480p, one 45 s take costs 45 credits and four cost 180.

## Read these first

1. `ren-vs-mara/BIBLE.md`: the five-scene story, world rules, powers, fighting styles and colours. Every prompt is written from it.
2. `ren-vs-mara/scenes/README.md`: the settings, each scene's reference images in attachment order, and every trial and edit with its results and cost.
3. `ren-vs-mara/research/scene-3-fight-gap-analysis.md`: the fight-scene research behind the Scene 3 rewrite.
4. `ren-vs-mara/scenes/scene-*.txt`: the scene prompts. Scene 3's has been rewritten; Scenes 4 and 5 have not yet.

These files are from before the five-scene plan and are kept for reference only:
- `ren-vs-mara/README.md`;
- `prompt-v2.txt`, `prompt-v2-no-edit.txt` and `prompt-v3-short.txt`;
- `project-audit/`.

## How we work

- **Assets first.** Every character, location and prop is locked before any scene is made. Scenes are then generated from the bible.
- **Takes and edits.**
  1. Draft four takes per scene at 480p.
  2. The director snips their favourite moments.
  3. Cut the edit for free with ffmpeg in the Higgsfield sandbox.
  4. Upload it and attach it to the scene folder.
  5. Mark it approved when the director says "lock it in".
- **Credits.** Quote with `estimate_video_cost` and get approval before spending any.
- **Prompt limits on the Anime Studio route:**
  - at most 5,000 characters, counting each image tag as `@[Image N](image_N)`;
  - at most 800 words;
  - at least 60% of the words in the SHOTS block.
- **Rules:**
  - no fire anywhere, and no blood (REN is 17);
  - every prompt says where each character looks, because REN looks into the camera otherwise;
  - passersby keep to the pavements and zebra crossings;
  - in the fight scenes, REN is on the left and MARA on the right;
  - inside the dome everything is grey except REN, MARA and their weapons;
  - no music in any take;
  - write in British English.

## Generation settings (Anime Studio through the Higgsfield MCP)

- **Model:** `animation_studio_video`.
- **Style:** `{"source":"higgsfield","id":"shounen"}` (Shounen Action).
- **Fixed settings:** `language` `en`, sound on, `resolution` `480p`, `batch_size` 4.
- **Frame rate:** `fps` 12 for Scenes 1–2B, 24 for the fight scenes.
- **Scene type:** `direction` `fight` from Scene 2B on.
- **References:** sent as `image_references`, in the order listed in `ren-vs-mara/scenes/README.md`.
- **Run id:** `anime_studio-PijY2JkRwODrBe2a-kLQQpMNIaDov7nAN`.
- **Workspace:** `ac126adc-6dce-4906-bd4a-47b0b675e9d3`. **Project:** `ded5c67d-4c6a-4ba4-9c4e-5972a2497808`.
- **Scene folders:**
  - Scene 1: `53a7373f-d991-4ca2-8132-eb0c084b27c7`
  - Scene 2A: `90b178a0-df2d-4785-8a30-ad7c2b82276f`
  - Scene 2B: `8b051cc7-8f16-42ac-9eea-d509ff4f5812`
  - Scene 3: `1ed4e68e-6f8b-49d5-ae32-ffa140c80c56`
- **Scene 3 jobs:**
  - A: `93de0a75-5c75-4815-ba89-be13729a97a9`
  - B: `b0f6fd14-3f87-4494-a9aa-37f29407c3e2`
  - C: `6aa2da80-c4e4-4c8d-83b5-213feef09e8b`
  - D: `54495b5f-5613-44ce-9aa6-c2a14435b6f3`

## Folder map

- `ren-vs-mara/sheets/`: the locked asset images, with a `NOTES.md` for each set.
- `ren-vs-mara/scenes/takes-scene-*/`: the 480p draft takes.
- `ren-vs-mara/scenes/edit-scene-*/`: the locked edits and their storyboards.
- `ren-vs-mara/scenes/stills-scene-*/`: notes on the preview stills.
- `ren-vs-mara/research/`: the fight-scene research.
