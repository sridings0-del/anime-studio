# Local bus, 2026-12-22

The bus is split across two assets in the Anime Studio project.

## Local bus (Assets → Props)

Element `cec19812…`, asset `375994ba…`. **Locked on 2026-12-22.** All three looks are marked approved. A fourth look, the side without doors, was added and locked on 2026-12-23.

| Look | Handle | Job | Local file |
|---|---|---|---|
| Main look: side view (door side) | `prop_local-bus` | `83aa023f-cf9d-4877-9b01-8416ae6cb9b3` | `plain-background/side_83aa023f.png` |
| Front three-quarter | `prop_local-bus_front-three-quarter` | `7bfbd1e0-c004-4352-8f26-3e5fef175183` | `plain-background/front_7bfbd1e0.png` |
| Rear three-quarter | `prop_local-bus_rear-three-quarter` | `3bc43238-d578-4564-aea8-b418ec599a5d` | `plain-background/back_3bc43238.png` |
| Side without doors | `prop_local-bus_side-without-doors` | `c7ec666d-0059-4636-853f-c89283b590cc` | `plain-background/side-no-doors_c7ec666d.png` |

The views are drawn on a plain off-white background in even, neutral light, with only a soft shadow under the wheels, so the bus can be placed in any scene and time of day.

**The design to keep:**

- a medium-size single-decker with a gently rounded roof and a roof unit
- a cream-white body, a deep blue band along the bottom and a thin orange stripe above it
- dark-framed windows
- glass folding front and middle doors on the left side, which faces the kerb; the right side, the driver's side, has no doors
- blue seats
- mirrors on stalks
- blank displays and blank green number plates

## Side without doors, 2026-12-23

- **Why it was added:** in take D of the Scene 1 trial, the bus showed doors to the camera from across the road, so REN seemed to board from the road. The video model only had pictures of the door side, so it drew doors on whichever side faced the camera.
- **Which side is which:** the doors are on the bus's left side, which faces the kerb. Seen front-on, they're on the right. The side without doors is the bus's right side, the driver's side. In this view the front points right, and the steering wheel shows through the driver's window.
- **How it was made:** GPT Image 2.6 at medium quality, 2k and 16:9, with the side view (`83aa023f…`) and the front three-quarter (`7bfbd1e0…`) attached. It is 2688×1520. It was checked against the side view flipped to face the same way: the colours, roof unit, rear grille and wheel positions match.
- **Where it's used:** Scenes 1 and 2A, in place of the door-side view, for the shots from across the road.

## Local bus interior (Assets → Locations)

Element `330ac2e6…`, asset `4d679c23…`.

| Look | Handle | Job | Status | Local file |
|---|---|---|---|---|
| Main look: late afternoon, countryside outside | `loc_local-bus-interior` | `f437a143-e901-470e-b382-93d578d54659` | approved | `interior_f437a143.png` |
| White windows: plain white outside, neutral light | `loc_local-bus-interior_white-windows` | `a417dc01-4843-49f7-9b5a-fbce2acd8c21` | approved | `plain-background/interior_white-windows_a417dc01.png` |

**Locked on 2026-12-22.** Both interior looks are marked approved, and the late-afternoon version stays the main look.

Both interior looks face the back of the bus. The middle door is on the right of the picture, which is the bus's left side, the kerb side.

## How they were made

1. **Scene versions, Nano Banana 3.** REN's sheet and the country road plate were attached for style only. The side view was made first, then used as the design reference for the front, back and interior.
   - These are `side_3ef32ab8.png`, `front_406abf19.png`, `back_552f1658.png` and `interior_f437a143.png` in this folder.
   - The bus stop and shelter changed sides between the side, front and back shots, which is why the exterior was redrawn.
2. **Plain-background exterior, Nano Banana 3.** Each scene view was redrawn on its own as a vehicle reference, with neutral light.
3. **White-window interior, Seedream 5.5 edit.** Two results were made; the one kept is closer to the original interior.
4. **Side without doors, GPT Image 2.6.** See the section above.

## Unused images

These are still in the asset folders and can be used as bus-stop scene backgrounds:

- the scene versions of the side, front and back views
- the second white-window result, `11fb1335…`

## Spend

10 credits:

- scene versions: 4 × 0.75 = 3 credits
- plain-background exterior: 3 × 0.75 = 2.25 credits
- white-window interior: 2 × 1.5 = 3 credits
- side without doors: 1 × 1.75 = 1.75 credits
