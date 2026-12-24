# Wrist watch, 2026-12-23

The "Wrist watch" prop lives in the Anime Studio project under Assets → Props (Element `9a4c2e37…`, asset `67dd334e…`).

**Locked on 2026-12-23.** All four looks are marked approved.

| Look | Handle | Job | Local file |
|---|---|---|---|
| Main look: face-on | `prop_wrist-watch` | `0f6025a4-345d-4cf5-b0ca-384dd1f31051` | `face-on_0f6025a4.png` |
| Close-up | `prop_wrist-watch_close-up` | `564ff622-4526-4d92-aabc-b5fbbfca9437` | `close-up_564ff622.png` |
| Side profile | `prop_wrist-watch_side-profile` | `a8dbded3-d7c1-4276-bfc1-eb57b9e7b6d7` | `side-profile_a8dbded3.png` |
| Upright three-quarter | `prop_wrist-watch_upright-three-quarter` | `bc40e9d8-26cc-448f-9e0e-6c30faf39504` | `upright-three-quarter_bc40e9d8.png` |

The face-on view was chosen as the main look because it shows the whole design straight on. The brief did not name one.

**The upright three-quarter look is a different case shape.** Its case stands upright, taller than wide, and the atom is turned on its side. In the other three looks the case is wide. Use it on its own as an alternative, not mixed with the others in one scene.

## The design to keep

- a wide brushed-steel case shaped like a long octagon with clipped corners
- angular lugs on the long top and bottom edges
- a large black screen with a glowing cyan-white atom symbol
- a short cyan light bar centred on the top edge of the bezel, and another on the bottom edge
- a large angular button block on the left end
- small buttons on the right side and at the top-right corner
- a black rubber strap with a steel tang buckle

The watch is drawn on a plain off-white background in even, neutral light; only the screen and light bars glow. There is no lettering.

## How they were made

The server's default route picked Nano Banana 3 for a product image with references. Three images were attached:

- REN's locked sheet `1f8760b6…`, for style only
- the country road plate `e7273abe…`, for style only
- the original watch `f80d68fe…`, for the design

The side-profile and close-up retries used the face-on view in place of the original watch.

**Not locked:** the three-quarter view `eb9efbd3…` and the gold-steel close-up `a3f07074…`. Both are still in the asset folder, and the three-quarter view also has a local copy, `three-quarter_eb9efbd3.png`.

## Spend

4.5 credits: 6 images × 0.75.

## On-screen functions (in `screens/`), 2026-12-23

These are five screens drawn on the locked close-up view. All five are in the Wrist watch asset folder.

**World rule (decided 2026-12-23):** the challenge system is global, so every watch, REN's and MARA's alike, shows challenges in the same orange-red. There is no violet version. The rule is also written into the watch's description in the project and into shot 2 of the scene prompts.

**Locked on 2026-12-23:** all five screens are saved as extra looks of the Wrist watch and marked approved. The face-on view stays the main look. Their handles are:

- `prop_wrist-watch_challenge-alert`
- `prop_wrist-watch_level-and-exp`
- `prop_wrist-watch_hp-and-mp`
- `prop_wrist-watch_rank`
- `prop_wrist-watch_messages`

| Screen | Job | What it shows |
|---|---|---|
| Level and EXP | `11ffcde8-f85f-42bc-9b1b-6c67cbd44f60` | REN, LV 9, a gold EXP bar about four-fifths full, NEXT 480 |
| HP and MP | `762512e8-d9fb-49d1-8c12-8e48b8335819` | heart icon, HP bar full in green; lightning icon, MP bar full in blue; 100% each |
| Rank | `36ab7a34-c8a6-44b4-8350-f30d50b2df1e` | map pin, LOCAL #12; globe, GLOBAL #48,210; an up arrow beside each |
| Messages | `9d54f8f0-fb07-4bf5-819e-c7787bb5634e` | envelope with a badge showing 3, NEW MESSAGES |
| Challenge alert | `89ea0319-2b2c-4906-86f0-cc36729718ba` | orange-red: CHALLENGE!, crossed swords, ACCEPT and DECLINE buttons, warning chevrons; the bezel light bars also turn orange-red |

The values were chosen because the brief gave none. LV 9 and NEXT 480 come from the original ending (+480 EXP, LEVEL 9 > 10); the ranks and message count are placeholders.

**How they were made:** Nano Banana 3, with REN's locked sheet (style only) and the close-up look `564ff622…` (the watch) attached. Every screen uses the same glowing line style as the atom, on a plain off-white background in neutral light. All the text was checked at full size and is spelled as written.

**Spend:** 3.75 credits for 5 images.

## Five more screens for the five-scene story, 2026-12-23

These five screens are the ones `BIBLE.md` calls for. They are drawn on the same close-up view, in the same style, as the first five.

**Locked on 2026-12-23:** all five are saved as extra looks of the Wrist watch and marked approved, so the watch now has 14 looks. The face-on view stays the main look. Their handles are:

- `prop_wrist-watch_inventory`
- `prop_wrist-watch_challenge-sent`
- `prop_wrist-watch_accepted`
- `prop_wrist-watch_hp-0`
- `prop_wrist-watch_level-up`

| Screen | Job | Local file | What it shows |
|---|---|---|---|
| Inventory | `6750e7a7-9604-4574-bd2e-698600bd4533` | `screen_inventory_6750e7a7.png` | cyan: INVENTORY over a grid of eight slots; six hold icons (potion, key, scroll, crystal, shield, gloves) and two are empty; the crystal's slot is highlighted |
| Challenge sent | `4972ea14-2968-464d-83db-971c5bd38e3e` | `screen_challenge-sent_4972ea14.png` | orange-red: crossed swords with a small arrow flying to the top right, CHALLENGE SENT, warning chevrons along the top and bottom edges; the bezel light bars turn orange-red |
| Accepted | `074e1887-0223-44d6-804b-6bceeaf98ff6` | `screen_accepted_074e1887.png` | orange-red: crossed swords in a ring with a tick, ACCEPTED; the bezel light bars turn orange-red |
| HP 0% | `26dcc59d-0adf-4979-8de4-24c58ac1ef05` | `screen_hp-0_26dcc59d.png` | heart icon, empty HP bar and 0%, all in red; lightning icon, MP bar less than half full in blue, 40% |
| Level up | `ee5036a6-fffe-4d27-9426-fe3d264eeab2` | `screen_level-up_ee5036a6.png` | cyan: LEVEL UP!, a large LV 10, +480 EXP, and a gold LEAGUE UNLOCKED banner with small sparkles |

- CHALLENGE SENT and ACCEPTED use the same orange-red as the challenge alert, as the world rule requires.
- HP glows red at 0%, as the prompt asked. On the HP and MP screen it is green at 100%.
- The level-up follows the Level and EXP screen: LV 9 with NEXT 480 becomes LV 10 after +480 EXP.

**How they were made:** the same set-up as the first five: Nano Banana 3, with REN's sheet (style only) and the watch close-up attached. All the text was checked and is spelled as written. A first HP 0% attempt (`2deb9f81…`) failed and was not charged.

**Spend:** 3.75 credits: 5 images × 0.75.
