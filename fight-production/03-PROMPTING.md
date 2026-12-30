> Use only the [current handoff](../studio/Handoff.md). The [studio framework](../studio/README.md) governs every production step. Apply these action methods only where the current scope calls for them.

# 03 — Prompting and generation

## Plan outside the renderer

A director brief, beat sheet and continuity map are source of truth. The render prompt is a compressed executable description of the scene, not an essay on fight theory. It should name things that can be drawn, staged, heard or checked. Never ask the video model to invent the missing choreography.

For [a physical strike](Mechanics.md), write a short sequence of visible changes. Identify the planted marker, how the torso turns, the active limb’s path, which surface takes the effort or clears it, what continues moving and where the actor catches their weight. Describe a separate reaction for the receiver. Pick one outcome per prompt.

For [close-quarters shots](Contact.md), state whose anatomical hand touches which visible patch, the opponent’s response, the support that changes and what remains connected at the end. Choose one branch. If the model loses an arm during a turn, isolate that hand change in an overlapping shot and match the other three hands across the join.

For [a near miss](Evasion.md), name the visible tell, the path through the former position, the escaping surface and the floor mark the defender keeps or gives up. Choose one clear gap or one specific brush. Describe what the attacking limb does after passing and who threatens next. Keep timing experiments out of the generation prompt.

For [combat identity](Movement.md), assign each named performer their own step, guard and release rhythm. Replace a style adjective with the movement the viewer should see. Describe which expected action is lost and how that fighter exits. Carry the current supporting side into the next prompt.

For [fatigue or injury](Condition.md), put the incoming breath, anatomical side and unavailable movement in the continuity brief. Translate them into a visible compensation, reduced result and exact outgoing pose. Keep reserve numbers outside the render text unless the current story calls for a display.

For [a change of nerve](Psychology.md), write one trigger, an eyeline shift, the change in tempo or weight and the resulting action. Give the rejected branch and the private motive to the director. End the clip with the remaining physical sign of strain.

For [adaptive tactics](Adaptation.md), write the repeated movement, the rival’s visible commitment and the one change that exploits it. Preserve the new response in continuations. Keep predictions and alternate endings in the brief.

For [terrain-driven action](Battlefield.md), include the visible cause, the opponent’s clue, the counter and the changed exit. A later use of debris begins at its verified resting place. Supply the current damaged layout for a continuation.

### Render prompt order

1. **Look and timing:** medium/style, lighting, palette, exact runtime, real-time action, dialogue/music policy. Avoid contradictory speed language.
2. **Cast and assets:** exact asset IDs/labels in attachment order, distinctive facial features and costume silhouettes, weapon count and hands, starting pose, damage, existing prop/environment state.
3. **Geography and rules:** fixed world map and landmarks, who moves where, powers revealed/withheld, counts and continuity. Visible pass/camera-axis changes only; avoid arbitrary screen-side bans.
4. **Timed SHOTS:** put the majority of text here. For each local interval specify movement chain, targets, defensive reactions, contact and consequences, expressive camera action, end pose and cut direction. Give the most important blow time to read. Do not make timing precise beyond the model's observed reliability.
5. **Sound and restrictions:** wordless if specified; contact effects and surface reactions, no music if scoring later, no accidental speech; no unnecessary background extras, logos, extra limbs, costume or weapon drift. Add project-specific restrictions only.
6. **Endpoint:** final image/pose, relative location, damage and power state; the next scene continues directly from it. Name one indispensable beat and where to split if missed.

For [Higgsfield effects](../studio/vfx/Higgsfield.md) write the visible source, direction, response and changed state in the affected shot. Keep editorial frame targets, review evidence and separate compositing work outside the prompt.

Use [TEMPLATES.md](TEMPLATES.md) for copy-ready worksheets.

### Adapt to tool capabilities (verify live)

Use the model, format, language, sound, timing and look specified for this project. If unspecified, propose settings with reasons and leave them unconfirmed. Verify the current route and allowed combinations of references, duration, cost and output settings. Compare with the approved input. Do not silently omit an essential reference.

### Short pilots and batching

First run the [free pre-production checks](../studio/Pre-Production.md). If a model-specific uncertainty remains, propose the smallest viable test. Verify current price, batch and settings and obtain approval. Keep approved assets fixed in comparisons. Log the single variable, actual result and delivered duration.

For approved full production, generate variants only when they answer a question. Keep the choreography and constraints comparable; judge independently. Match approved snips to source frames, splice on compatible motion, preserve established action. If repeating the same failure, split on the last successful beat instead of resubmitting the same crowded shot.

## Provider rights and errors

Use genuinely original or rights-cleared designs, scripts, characters, sound and references. A fan label or moderation success does not grant legal clearance. If a service reports protected content, document status, model, approximate time and prompt; request review through official support if you have a basis, and verify refunds. No disguising names or likenesses, model hopping, or iterative attempts to circumvent a filter. Preserve the original planning work; an independent creative project using distinct visual identities and mechanics is an option. A blocked render is not a technical verdict that the choreography failed.
