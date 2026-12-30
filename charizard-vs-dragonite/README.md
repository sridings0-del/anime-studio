# Charizard vs Dragonite

**Project:** `charizard-vs-dragonite` · **Unit:** `battle` · **Revision:** r1 · **Stage:** pre-production (designs locked)

## Director's brief (2026-12-29)

> Test our entire workflow by creating a 1v1 Pokémon battle where Ash's Charizard faces off against Lance's Dragonite. I will review the final product against the Pokémon studio's quality to verify whether we lack something or whether our workflow is at the required professional level.

- **Purpose:** an end-to-end test of the studio workflow, with the director comparing the result to the Pokémon anime.
- **Subjects:** A is Ash's Charizard, B is Lance's Dragonite. One on one, with an open winner.
- **Rights:** this is a fan work using characters The Pokémon Company owns. See [AI and rights](../studio/AI-and-Rights.md).

## Decisions (2026-12-29)

1. **Moment:** Journeys, after Ash becomes Monarch (option B).
2. **Format:** about 60 s, 16:9, 24 fps, for YouTube. Ash and Lance are on screen and call moves in short English lines.
3. **Resolution and budget:** draft at 480p, final at 1080p. The credit ceiling is 3000 Higgsfield credits. Every spend still needs its own quote and approval in the [ledger](Ledger.csv).
4. **Rights and storage:** the film stays unpublished. Text lives in the repo. Generated Pokémon images and video stay out of the public repo.
5. **Design references:** the director supplied the design references. They are Lance's *Let's Go* concept art, Ash's *Journeys* key art, two Charizard images, a Dragonite model sheet and two anime frames of Professor Oak's Laboratory. These are third-party images, used by the director's decision for this unpublished test only. The uploaded files live in the Higgsfield account.
6. **Evidence:** the director accepted option 2, a waiver for this project in `canon.py` (commit `4e48c23`). Two agreeing secondary sources from different sites may stand in for an official or primary source. 28 entries in the research pack rest on it.
7. **Final designs:** the director approved all five designs. They are locked in [Design-Pack.csv](design/Design-Pack.csv), and each Higgsfield Element carries its approved image.
   - **Ash:** the director's own sheet, made in Gemini, with no edit. Ash keeps his backpack.
   - **Lance:** v2, in his *Let's Go* outfit. The director chose it over the *Journeys* outfit from *HeartGold and SoulSilver*, a knowing departure from canon.
   - **Charizard:** the director's own sheet, made in Gemini. Kiro's v1 from the references was dropped.
   - **Dragonite:** the director's own sheet, made in Gemini.
   - **Ranch:** v2 from the director's lab references, with the stream, footbridge, fences and barn. v1 was rejected.

   The director made three of the sheets himself after the platform refused them twice. He removed the rejected files from this PC and from Higgsfield.

## Holds

- **Location plan.** [Plan v3](design/boards/location-plan-v3.png) follows the approved ranch, with the stream and footbridge to the east and the barn north-west outside the far fence. The director has to lock it before any paid shot work (`check_pack.py --ready`).
- **Ash's Pokémon and Pikachu.** Shot 1 shows Ash's Pokémon watching, but none of them has a design, and Pikachu appears nowhere. The director decides whether to add them or keep them off screen.
- **1080p finalise.** Quote L3 (155 credits) needs its own approval after the drafts.

Research: [research/sources.md](research/sources.md) and [research/pack](research/pack). Test findings: [Workflow-Findings.md](Workflow-Findings.md).
