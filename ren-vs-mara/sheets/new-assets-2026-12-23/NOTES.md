# New assets for the five-scene story, 2026-12-23

These are the images `BIBLE.md` listed as still to make: an empty rural bus stop, the Veil (the duel dome), REN's katana and one shadow dagger. The five watch screens made in the same batch are in `../wrist-watch-2026-12-23/screens/`, and their notes are in that folder's `NOTES.md`.

## Locked on 2026-12-23

Each image is its element's main look and is marked approved.

| Element | Handle | Main look (job) | Local file |
|---|---|---|---|
| Rural bus stop, environment (`a131cd29…`) | `loc_rural-bus-stop` | `4309500e-0963-45b3-a11f-c722a9f2979e` | `rural-bus-stop_4309500e.png` |
| The Veil, environment (`1519e992…`) | `loc_the-veil` | `fbf7bfe7-8683-4286-b58b-c5d2188b632c` (outside view A) | `veil-exterior-a_fbf7bfe7.png` |
| REN's katana, prop (`3e8fb5d8…`) | `prop_ren-s-katana` | `fa7cbfc6-8a71-45de-9382-4d557039294e` | `katana_fa7cbfc6.png` |
| Shadow dagger, prop (`5331375a…`) | `prop_shadow-dagger` | `34b5ffb4-5490-4350-94db-0899c83a0052` | `shadow-dagger_34b5ffb4.png` |

## What to keep

**Rural bus stop.** Late afternoon on the country road, at eye level, looking along the road towards the town.

- a small wooden shelter with a dark tiled roof, an open front and a bench, on a concrete pad on the left verge
- a pole beside it with a blank round sign and a blank timetable panel
- flooded paddies behind the shelter, wooden utility poles along the right side of the road, and the town and hills at the far end
- open concrete in front of the shelter where REN can stand, and an empty lane beside it where the bus can pull in

**The Veil, outside.** The crossroads High angle look with a clear dome over the junction.

- Everything inside the dome, and the sky seen through it, is greyed. The town around it stays in full, warm late-afternoon colour.
- A thin pale line outlines the dome against the sky and where it meets the ground, and a faint sheen catches the low sun.
- The window frame on the left of the High angle look has been removed. The red-brown ledge in the bottom-right corner is part of that look, so it was left in.

**REN's katana.** The katana from REN's sheet on its own: one piece of plain polished steel, a long, gently curved blade running straight into a plain steel grip, with no guard and no wrapping. The hourglass is etched where the blade meets the grip. It lies flat, edge down, tip to the right.

**Shadow dagger.** One of MARA's daggers on its own, tip to the right. It has a wrapped black grip and a small dark guard, as on her sheet, and a jet-black curved blade that is solid at the core and breaks into black smoke along the edge and tip. The blade is fuller than the thin wisps on her sheet, so it should read as a dagger in fast shots.

## The Veil from inside, locked on 2026-12-23

Both are extra looks of the Veil, marked approved. The outside view stays the main look.

| Look | Handle | Job | Saturation | Local file |
|---|---|---|---|---|
| Inside, eye level | `loc_the-veil_inside-eye-level` | `d11eaaeb-fb75-4d29-9f76-2018a9610c11` | about 11% | `veil-inside-eye-level-b_d11eaaeb.png` |
| Inside, high angle | `loc_the-veil_inside-high-angle` | `c336c84d-f8af-40c2-b00f-6bd5693740c7` | about 13% | `veil-inside-from-above_c336c84d.png` |

- **Inside, eye level** is the crossroads main look seen from inside the dome. A smooth, faint sheen arcs across the greyed sky, as the bible describes, and the middle of the junction is open for the fight.
- **Inside, high angle** is the High angle look from inside the dome. It keeps the same red-brown ledge in the bottom-right corner as the outside view.
- Once the panels seal, the bible says they leave no seams, which matches both looks.

## Not used

- Outside view B, `e7f8bab2-49db-4396-900e-38d318823b01` (`veil-exterior-b_e7f8bab2.png`). The inside of its dome measures about 22%, a gentler grey that makes the dome easy to miss.
- Inside, eye level A, `6c77be98-3cf6-4924-88dd-e3a2813147fd` (`veil-inside-eye-level-a_6c77be98.png`), about 12%. It has panel lines across the dome, which the sealed Veil doesn't have.
- `2802e82c-144a-49ba-92ca-509f24719b5f`, an inside attempt that hardly greyed anything. It has no local copy.

## Saturation check

The figures are average HSL saturation, measured with ImageMagick in the Higgsfield sandbox and rounded down to a whole percent. The base command is:

`convert <file> -colorspace HSL -channel G -separate -format '%[fx:int(100*mean)]' info:`

For outside view A, the inside of the dome measures about 11% and the town outside it about 28%.

## How they were made

Every image in this batch, including the five watch screens, was made with Nano Banana 3.

- **Bus stop:** the locked country road plate (`e7273abe…`) attached, with a prompt for a new eye-level view of the same road with the shelter added.
- **Veil outside, A and B:** built on the crossroads High angle look (`622a1b9d…`), with its window frame removed and the dome added.
- **Veil inside, eye level A and B:** two images from one prompt, with the crossroads main look (`14c2241e…`) attached.
- **Veil inside, high angle:** the prompt asked for an eye-level inside view, with the crossroads main look and an outside view of the dome attached. Nano Banana 3 copied the outside view's high framing instead, as it has done with references before.
- **Katana:** REN's sheet (`1f8760b6…`) attached, for the design.
- **Dagger:** MARA's sheet (`fded5545…`) attached, for the design.

## Spend

6.75 credits: 9 images × 0.75 credits, the Nano Banana 3 rate on earlier jobs. The five watch screens cost another 3.75 credits, recorded in the watch notes.
