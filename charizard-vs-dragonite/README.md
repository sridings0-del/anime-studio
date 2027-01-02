# Charizard vs Dragonite

**Project:** `charizard-vs-dragonite` · **Unit:** `battle` · **Revision:** r2 · **Stage:** r2 drafts rendered (2026-12-31): the four 480p clips are joined into one 150 s draft in the Higgsfield folder "r2 drafts", waiting for the director's review (Workflow-Findings 43-44). r1 closed on 2026-12-30, before the first draft

## Director's brief (2026-12-29)

> Test our entire workflow by creating a 1v1 Pokémon battle where Ash's Charizard faces off against Lance's Dragonite. I will review the final product against the Pokémon studio's quality to verify whether we lack something or whether our workflow is at the required professional level.

- **Purpose:** an end-to-end test of the studio workflow, with the director comparing the result to the Pokémon anime.
- **Subjects:** A is Ash's Charizard, B is Lance's Dragonite. One on one, with an open winner.
- **Rights:** this is a fan work using characters The Pokémon Company owns. See [AI and rights](../studio/AI-and-Rights.md).

## Decisions (2026-12-29 unless dated)

1. **Moment:** Journeys, after Ash becomes Monarch (option B).
2. **Format:** about 60 s, 16:9, 24 fps, for YouTube. Ash and Lance are on screen and call moves in short English lines.
3. **Resolution and budget:** draft at 480p, final at 1080p. The credit ceiling is 3000 Higgsfield credits. Every spend still needs its own quote and approval in the [ledger](Ledger.csv).
4. **Rights and storage:** the film stays unpublished. Text lives in the repo. Generated Pokémon images and video stay out of the public repo.
5. **Design references:** the director supplied the design references. They are Lance's *Let's Go* concept art, Ash's *Journeys* key art, two Charizard images, a Dragonite model sheet and two anime frames of Professor Oak's Laboratory. These are third-party images, used by the director's decision for this unpublished test only. The uploaded files live in the Higgsfield account.
6. **Evidence:** the director accepted option 2, a waiver for this project in `canon.py` (commit `74318ff`). Two agreeing secondary sources from different sites may stand in for an official or primary source. 28 entries in the research pack rest on it.
7. **Final designs:** the director approved all five designs. They are locked in [Design-Pack.csv](design/Design-Pack.csv), and each Higgsfield Element carries its approved image.
   - **Ash:** the director's own sheet, made in Gemini, with no edit. Ash keeps his backpack.
   - **Lance:** v2, in his *Let's Go* outfit. The director chose it over the *Journeys* outfit from *HeartGold and SoulSilver*, a knowing departure from canon.
   - **Charizard:** the director's own sheet, made in Gemini. Kiro's v1 from the references was dropped.
   - **Dragonite:** the director's own sheet, made in Gemini.
   - **Ranch:** v2 from the director's lab references, with the stream, footbridge, fences and barn. v1 was rejected.

   The director made three of the sheets himself after the platform refused them twice. He removed the rejected files from this PC and from Higgsfield.

8. **Location plan (2026-12-30):** the director locked [plan v3](design/boards/location-plan-v3.png), so the design pack now passes `check_pack.py --ready`.
9. **Ash's Pokémon (2026-12-30):** the director chose Pikachu, Lucario and Greninja and added their images to Higgsfield: his own Gemini sheet for Pikachu, and anime model sheets for Lucario and Greninja (third-party images, as in decision 5). All three are locked in the design pack and assigned to their Elements. Pikachu rides on Ash's shoulder. Lucario and Greninja watch from the field's west edge in shot 1.

10. **Greninja (2026-12-30):** the director keeps it for now, a knowing departure from canon (Workflow-Findings 25).
11. **New fight rules (2026-12-30):** the director chose to apply the four fight modules added on GitHub (movement, body mechanics, condition and psychology) before the drafts. See the [fight cards](design/Fight-Cards.md).

## Revision r2 (2026-12-31)

12. **Cast:** still Ash's Charizard and Lance's Dragonite, with the trainers off screen and not in the video. Ash's supporting cast is out too.
13. **Place:** the ranch behind Professor Oak's lab, as locked.
14. **Format:** about 2 min 30 s, 480p drafts until the director is happy, then 1080p for the final.
15. **Sheet check:** approved at 1.75 credits (L19, L20). GPT Image 2.6 drew an opening sheet with only Charizard, Dragonite and the ranch ([the sheet](design/sheets/two_pokemon_sheet_446a5445.png), on this PC only). It had refused both sheets with the human cast. Kiro painted out the props row the sheet template adds (upload `a2655d5c`, in the Higgsfield folder Takes).
16. **Voices and names (2026-12-31):** the trainers aren't heard either, so nobody speaks. Prompts call the two "Charizard" and "Dragonite" to save characters. The research and checks still name them "Ash's Charizard" and "Lance's Dragonite".
17. **Kling test (2026-12-31):** approved at 5 credits (L22, L23). Kling 4.5 rendered a 5-second, two-shot test from the painted sheet (job `21163983`, L24, [the prompt](design/prompts/r2-kling-test.txt)), so the video route works for the two Pokémon. The finished clip, 4.46 s, is in the Higgsfield folder "r2 tests". It failed the flash check in the fire blast (Workflow-Findings 36 and 37).
18. **Fire (2026-12-31):** the director loved the test's fire and keeps it as rendered, so the r2 prompts keep the test's fire description. It fails the house flash rule, a seizure-safety limit (Workflow-Findings 37). The film stays unpublished, and the delivery check still blocks any upload until the flashing is fixed.
19. **Why they fight (2026-12-31):** to prove once and for all which of them is the strongest. They fight on their own and choose their own moves, as Kiro proposed.
20. **Evidence waiver for r2 (2026-12-31):** the director renewed it with the same wording, because the research rules need a new waiver for each revision. 31 entries in the [r2 research pack](research/r2/pack) rest on it.
21. **Winner (2026-12-31):** the director accepted Kiro's proposal. The research leaves the outcome open, so each side keeps a route to win, and the fight plan has Charizard win, with Dragonite one direct hit from winning until the end.
22. **Fight plan (2026-12-31):** the director approved the [r2 beat plan](design/r2/Beat-Plan.md): 21 beats in four clips of 37.5 s, including Charizard's fall into the stream and Dragonite flying off towards the lab at the end. Lance is never shown or referred to in the film: no figure, voice, outfit, name or caption.
23. **Draft review (2026-12-31):** the director rated the characters' animation and consistency excellent, and the effects good. He accepts the flashing in every effect, not only the fire. The main problem is fight density and flow: long dead stretches where nothing happens, and a "your turn, my turn" rhythm that kills tension. He says all his fights suffer from this, and the workflow should have caught it. No 1080p final for now.
24. **Fixing the flow (2026-12-31):** the director approved the four workflow fixes in Workflow-Findings 45: a flow check that can fail, exchange-based templates, an independent reviewer for density and flow, and a timed animatic with a motion check on drafts. He asked for the thresholds to come from research into fights in *Jujutsu Kaisen*, *Solo Leveling* and *Naruto Shippuden*. That research found no published timing for those fights, so the limits in `studio/Fight-Flow.md` are provisional until he confirms them or reference fights are timed (Workflow-Findings 46). This fight is then reworked under the new rules, and the director sees the new dead time against the old before any credits are spent.
25. **The v2 exchange plan (2026-12-31):** shown the dead time of v1 against the v2 plan (89.4 s against 24.4 s with no action for over 1 s, and 67.9 s against none undeclared, from `design/r2/v2/Flow-Report.md`), the director decided:
    1. **Limits:** the provisional house limits stand.
    2. **Plan:** [design v2](design/r2/v2/Beat-Plan.md) is approved, including Dragonite catching Charizard's tail below the flame and the tail-on-tail clash.
    3. **Review:** a separate reviewer session checks density and flow before the combat review. No credits are spent before the quote.
26. **Dragonite's defence and the v2.1 plan (2027-01-01):** writing the fight cards showed that v2 had Dragonite guard 23 times and dodge 17, against the research reading that it fights with heavy offence, almost no defence, and lets attacks land when it can take them (B-temperament). The director decided on a less extreme change than the one proposed: Dragonite stays active and tries to avoid attacks, but because it is hardy it knows it can absorb a blow and strike even while being hit. It takes the hit each time, and doing so several times takes its toll. Kiro read "still active" as keeping its chases and close-ins. [Design v2.1](design/r2/v2/Beat-Plan.md) applies this (9 absorbed blows, numbered in a toll column, 3 guards kept from v1's approved images) and answers the independent density review of v2, which returned REWORK ([Density-Review.md](design/r2/v2/Density-Review.md)). The director asked for v2.1 to go back to the same reviewer for the density decision. The motion limits in `studio/Fight-Flow.md` stand provisionally, as he raised no objection.
27. **The ending and the per-clip rule (2027-01-01):** shown the re-review of v2.1 and [design v2.2](design/r2/v2/Beat-Plan.md), the director decided:
    1. **The ending:** a worn-down Dragonite and Charizard turn and face each other with space between them. Dragonite charges a Hyper Beam; cut to Charizard charging a Fire Blast. They fire at the same time and the attacks collide in the middle. After a short stalemate, with the balance going slightly back and forth, Charizard's fire slowly forces the Hyper Beam back until it lands. It knocks Dragonite back, and Dragonite falls over backwards and lands on its back. Cut to Charizard roaring in excitement, wings spread, as the winner. Design v2.3 applies it. It replaces v2.2's held beam into the trench, the second Dragon Tail, the look between them and Dragonite's flight towards the lab. Kiro reads the fire winning as the payoff of Dragonite's toll (decision 26): his opening fire barely marked a fresh Dragonite.
    2. **Review:** the revised plan goes back to the same reviewer for the density decision. Kiro sends v2.3, which includes the new ending.
    3. **House rule:** the re-review's per-clip test applies to every fight. In each clip, at least two strings of three or more strikes must end in a mid-strike cut-in, and no more than six strikes in a row may wait their turn. `studio/flow.py` enforces it from a `fight-flow/v2` record's clip plan, and a combat review can't release storyboards without it.

    **What it drops** (density re-review of v2.3, N9): the research direction's last Dragon Tail and its end on mutual respect, Charizard lowering his flame (A-restraint), Dragonite accepting the result (B-restraint) and the flight towards the lab that showed both can still fly. Charizard now wins at range, where the research reads him as losing at range (A-movement); the plan explains it by Dragonite's toll. These follow from the director's ending.

    **Fire Blast (resolved by decision 28).** Ash's Charizard has never used Fire Blast in the anime, so it isn't in the r2 research repertoire. [Bulbapedia's page on him](https://bulbapedia.bulbagarden.net/wiki/Ash%27s_Charizard) mentions it only as Entei's attack against him, and [PokémonDB's list of his moves](https://pokemondb.net/pokebase/115921/how-many-moves-has-ashs-charizard-got) doesn't include it. The nearest anime precedent is his Flamethrower burning through Articuno's Ice Beam in *The Symbol Life* (Bulbapedia). Kiro asked whether to keep Fire Blast as an invention for this fight or use Flamethrower. Content was rephrased for compliance with licensing restrictions.
28. **Flamethrower for the finish (2027-01-02):** the director chose Flamethrower over Fire Blast for Charizard's side of the beam struggle (X28). It is in the r2 research repertoire (A1), and it mirrors the opening: the same move that barely marked a fresh Dragonite wins once Dragonite is worn down. The independent density re-review of v2.3 returned PASS with advisory findings ([Density-Review-v2.3.md](design/r2/v2/Density-Review-v2.3.md)). Kiro applied its proposed fixes without changing the plan's story: three cut-ins (X8.7, X13b.5 and X27.4), Charizard's charge-up 0.7 s after Dragonite's, R5 0.2 s longer, and a written rule for recording a sustained struggle (`studio/Fight-Flow.md`). Every clip still passes the per-clip rule, and no run of six strikes taking turns is left.

## Status of r1: closed (2026-12-30)

The director closed the project for now. Higgsfield refused every render of these characters: the design sheets, the opening reference sheets and the Kling draft, all refunded. The other tools the director tried refused them too (Workflow-Findings 29-31).

- **Done:** research under the evidence waiver, three combat reviews, boards v3 and location plan v3, eight locked designs, the fight cards for the four new fight modules, and two compiled clip prompts.
- **Not done:** both drafts, footage review, the flash and colour checks on real frames, the 1080p final, music, mix and delivery.
- **Credits:** net spend 8.75 of the 74.25 approved (L4). Quote L3 (155 credits for the 1080p final) was never approved. A restart needs a fresh quote and approval.
- **To resume:** a render route that accepts these characters, then clip 1's sheet ([Sheet-Prompts.md](design/Sheet-Prompts.md)) and the drafts from [the compiled prompts](design/prompts).
Research: [research/sources.md](research/sources.md) and [research/pack](research/pack). Test findings: [Workflow-Findings.md](Workflow-Findings.md).
