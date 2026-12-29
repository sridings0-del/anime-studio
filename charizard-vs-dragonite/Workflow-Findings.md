# Workflow test findings

This project tests the whole studio workflow. Each finding records what the workflow did, what broke or was missing, and what changed. Entries are in the order found. Status is *fixed*, *open* or *working as intended*.

| # | Stage | Finding | Status |
|---|---|---|---|
| 1 | Research | `canon.py` needs an official or primary source for every active finding. For a published anime that means watching the episodes, which no agent here can do. Official pages confirm events, not moves or behaviour. | Fixed: the director approved a per-project waiver in `canon.py` (commit `4e48c23`). 28 of the pack's entries rest on it. |
| 2 | Research | The waiver's two-site rule caught a real weak spot: Lance's restraint rested on two pages from the same wiki. | Working as intended. The claim was rewritten from evidence on both sites. |
| 3 | Combat review | The fight director and reviewer were the same agent. The review guide allows one person to do both, but [roles](../studio/Roles-and-Approvals.md) proposes independent judgement checks. | Open. With one agent, the director is the only independent reviewer. |
| 4 | Boards | The free contact-sheet review caught a staging error before any spend: a Hyper Beam fired east would have hit Lance. | Working as intended. Fixed in boards v2. |
| 5 | Platform | Anime Studio now makes new footage on Kling 4.5 preview, with at most 45 s per clip. REN vs MARA used the native Anime Studio model. Prices are unchanged (480p 1 credit a second, 1080p 2.5). | Open. Check whether `fight-production/03-PROMPTING.md` still describes the old route. |
| 6 | Design pack | The gate "before paid work, the pack must pass `--ready`" blocked the paid design sheets that fill the pack. | Fixed: the gate now covers paid shot work only. |
| 7 | Design pack | The pack needs a `hands` item for every character, but the platform's character sheet has no hands view. Four waivers are needed. | Open. Consider requiring `hands` only for characters who hold props. |
| 8 | Design pack | The director keeps media out of the public repo, so locked files exist only on this PC. A clone (for example ChatGPT-Luna's) can't verify the pack. | Open. Either keep a media manifest with checksums only, or store media privately. |
| 9 | Pre-production | No unbriefed viewer is available for the cold read the workflow asks for. | Open. The director can watch the animatic cold. |
| 10 | Agent | Kiro first reported the Higgsfield tools as unavailable. They were configured but loaded on demand. | Fixed in practice. A note for agents: check on-demand tools before reporting a gap. |
| 11 | Design | Higgsfield's safety system refused three of the five design sheets: Ash, Charizard and Dragonite (job status `nsfw`, "flagged by the safety system", no other reason given). Lance and the ranch passed. All three refusals were refunded automatically. The cause is unclear. Under [AI and rights](../studio/AI-and-Rights.md), a refusal is an answer, so the prompts weren't reworded to get past it. | Open: the director decides. |
| 12 | Ledger | The refund appeared in the provider's transaction list within a minute, and the ledger reconciled against the new balance on the first try. | Working as intended. |
| 13 | Design pack | Lance's sheet shows both hands open in the front view, so the `hands` item can come from the same sheet without a waiver. | Open. Consider wording the rule as "a hands view, or both hands clearly shown in the turnaround". |
