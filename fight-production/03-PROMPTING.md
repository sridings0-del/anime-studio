# 03 — Prompting and generation

## Plan outside the renderer

A director brief, beat sheet and continuity map are source of truth. The render prompt is a compressed executable description of the scene, not an essay on fight theory. It should name things that can be drawn, staged, heard or checked. Never ask the video model to invent the missing choreography.

### Render prompt order

1. **Look and timing:** medium/style, lighting, palette, exact runtime, real-time action, dialogue/music policy. Avoid contradictory speed language.
2. **Cast and assets:** exact asset IDs/labels in attachment order, distinctive facial features and costume silhouettes, weapon count and hands, starting pose, damage, existing prop/environment state.
3. **Geography and rules:** fixed world map and landmarks, who moves where, powers revealed/withheld, counts and continuity. Visible pass/camera-axis changes only; avoid arbitrary screen-side bans.
4. **Timed SHOTS:** put the majority of text here. For each local interval specify movement chain, targets, defensive reactions, contact and consequences, expressive camera action, end pose and cut direction. Give the most important blow time to read. Do not make timing precise beyond the model's observed reliability.
5. **Sound and restrictions:** wordless if specified; contact effects and surface reactions, no music if scoring later, no accidental speech; no unnecessary background extras, logos, extra limbs, costume or weapon drift. Add project-specific restrictions only.
6. **Endpoint:** final image/pose, relative location, damage and power state; the next scene continues directly from it. Name one indispensable beat and where to split if missed.

Use [TEMPLATES.md](TEMPLATES.md) for copy-ready worksheets.

### Adapt to tool capabilities (verify live)

December 2026 Higgsfield experience: Anime Studio's native route uses `animation_studio_video`, with Shounen Action as a useful look preset. The platform's published guide describes 3–45 s clips and 480p/1080p; the prior native route imposed a 5,000-character / 800-word limit, with most words in the timed shots. These are historical route constraints, not guarantees; inspect the current preset/model schema before submission. The tool may rewrite or interpret the prompt, so a perfectly formatted list is not proof of render adherence.

- Draft: **480p, 24 fps, 16:9** where landscape film is intended. In earlier testing 24 fps preserved the potential for fast two- or one-drawing action; post can step selected held/acting shots to 12 fps. Do not assume the generator can draw on ones/twos on command. Export final at the agreed frame rate.
- Select fight direction; use Rapid tempo only as an experiment. Tempo affects cutting rhythm, not necessarily fighter movement speed. 24 fps does not automatically produce fast combat.
- Language/sound: match project. Silent or effects-only drafts are helpful for wordless battles and post mixing. Native audio can be compared on the same locked picture; verify no unexpected speech/music.
- Lock character/arena/prop references with consistent labels and exact order. Same assets across scenes. Prefer full silhouette/front/back and facial close-ups where available; include a continuity reference for the particular moment. Check route restrictions: start/end frames and multi-image references may be mutually exclusive. Never silently discard whichever is essential.
- Keep all approved asset designs and art settings constant in an A/B test. Vary a defined parameter (choreography, camera beat, tempo or sound) and log it. Use the same model family/route for continuity unless a legitimate creative comparison is needed; different routes may share an underlying model. Do not change routes to evade safeguards.
- Before submitting: inspect live available model, settings, references, cost and batch; quote actual budget and wait for explicit approval. No old quote is standing authorisation.

### Short pilots and batching

Spend first on the high-risk 6–15 s exchange, normally one draft: a visible feint, interception, side change, precise contact, landmark collision or unique ability. A shorter test is not a guaranteed pass, and it may be too dense; split if necessary. The 15 s REN/MARA test delivered only 14.21 s in the approved take; always measure actual output, especially when planning exact cut lengths.

Historical benchmark from the Dec 2026 official guide and tool quotes: Anime Studio 480p was 1 credit per requested second, 1080p 2.5 credits per second. Thus a 15-second draft was 15 credits, 4 × 25-second drafts 100 credits. Requote; prices, availability, model, audio and route can change. Avoid bulk rerenders before the pilot is approved.

For approved full production, generate variants only when they answer a question (camera take A–D, e.g. orientation / low tracking / immersive close / alternating diagonal). Keep the choreography and constraints comparable; judge independently. Match approved snips to source frames, splice on compatible motion, preserve established action. If repeating the same failure, split on the last successful beat instead of resubmitting the same crowded shot.

## Provider rights and errors

Use genuinely original or rights-cleared designs, scripts, characters, sound and references. A fan label or moderation success does not grant legal clearance. If Higgsfield reports protected content, document status, model, approximate time and prompt; request review through official support if you have a basis, and verify refunds. No disguising names or likenesses, model hopping, or iterative attempts to circumvent a filter. Preserve the original planning work; an independent creative project using distinct visual identities and mechanics is an option. A blocked render is not a technical verdict that the choreography failed.

Sources: [Anime Studio guide](https://higgsfield.ai/blog/how-to-make-anime-videos), [Animated-video guide](https://higgsfield.ai/blog/how-to-make-animated-video-with-ai), [IP blocking guidance](https://higgsfield.ai/creator-hub/help-center/troubleshooting/my-generation-blocked-for-copyright-or-ip), [Terms](https://higgsfield.ai/terms-of-use-agreement).
