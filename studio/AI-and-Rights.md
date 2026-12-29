# AI and rights

[Studio index](README.md) · [Roles and approvals](Roles-and-Approvals.md) · [Delivery check](Delivery.md)

These rules cover how the studio uses generative tools and third-party material, and the record that shows what made each deliverable. They describe what the sources say. They aren't legal advice. Take professional advice when a legal question arises. Rules marked *proposed* need the director's confirmation.

## People decide

- **Who decides.** Generative tools produce candidates. People choose, check and approve them. The director decides the story, the design and colour locks, picture lock, spending and publishing ([roles](Roles-and-Approvals.md)).
- **Human input.** MAPPA's CEO calls AI tools "nothing more than tools" [1]. Netflix asks for meaningful human input in the final version [2].

## What goes into a tool

- **Our own material only.** Upload only material the studio made, owns or is licensed to use, and only under the tool's current terms.
- **Check the terms first.** Read the provider's terms on input rights, output rights and training before uploading project material, and record the date checked in the project. Netflix prefers tools that don't train on your inputs [2].
- **People.** Use no personal data, and no real person's likeness or voice, without written consent. Netflix needs approval for both [2].
- **Third-party work.** Use no third-party images, footage, music or characters as references unless they are licensed or the owner allows the use. Research studies stay outside creative inputs.
- **Secrets.** Never put credentials or signed URLs in prompts, files or handoffs.

## What comes out

- **Copies.** Don't prompt for, or keep, output that copies a protected work, a character the studio holds no rights to, or a living artist's distinctive style. Japan's Agency for Cultural Affairs frames infringement around two questions: how similar the output is to an existing work, and whether it depended on that work [3].
- **Comparison before publishing.** Before publishing, compare the key designs and the final cut with any works that inspired them, and record the comparison in the project.
- **Fan works.** A film that uses characters from another rights holder is a fan work. It needs the director's explicit decision on the risk and a check of that rights holder's published fan-work guidelines (*proposed*).
- **Safeguards.** Never work around a model's filters, moderation or platform safeguards. A blocked request is an answer, not a problem to solve.

## Disclosure

- **YouTube.** YouTube requires disclosure for realistic altered or synthetic content, but not for clearly unrealistic animation [4]. The delivery sign-off item `ai_disclosure` records the decision for each export.
- **Other platforms.** Check each platform's current rules at publication.
- **Standard line.** Use the same line in every description, for example "Made with generative AI tools. Directed and edited by WhatIfWeMadeItLab" (*proposed*).

## Provenance record

Each deliverable can be traced through files the studio already keeps:
- the tracker: stages, versions, job IDs and sign-offs;
- the credit ledger: the quote, approval and spend for every job;
- the design pack: locked items and their generator IDs (`model_ref`);
- the music menu: every cue's source and rights;
- the delivery record: the exact file, plus the rights and AI-disclosure sign-off.

For each paid run, also record the model, its settings, the prompt revision and the references used, in the run's render manifest or the tracker notes.

## Rights review before publishing

Before the `publish` stage, the director confirms:
1. Every music cue and sound has a source and rights in the music menu.
2. Every voice is original, generated within the tool's terms, or recorded with consent.
3. Every character and design is the studio's own, licensed, or covered by a fan-work decision.
4. The similarity comparison is recorded.
5. The provider's terms allow the intended use, including monetisation.
6. The platform's disclosure setting is chosen.

The director signs `rights` and `ai_disclosure` in the delivery record. Publishing still needs its own direction.

## Decisions for the director

- Which tools are approved for project material, after their terms are checked.
- The standard disclosure line.
- The fan-work rule.

## Sources

1. Anime Corner, [Interview with MAPPA CEO Manabu Otsuka and director Kaori Makita](https://animecorner.me/interview-mappa-ceo-manabu-otsuka-and-director-kaori-makita-on-the-studios-15th-anniversary-and-growth/) (October 2026).
2. Netflix Partner Help, [Using Generative AI in Content Production](https://web.archive.org/web/20260810173939/https:/partnerhelp.netflixstudios.com/hc/en-us/articles/43393929218323-Using-Generative-AI-in-Content-Production) (Internet Archive copy, 2026-08-10).
3. Agency for Cultural Affairs, [AIと著作権について](https://www.bunka.go.jp/seisaku/chosakuken/aiandcopyright.html). Non-binding guidance on similarity and dependence.
4. YouTube Help, [Disclosing use of altered or synthetic content](https://support.google.com/youtube/answer/14328491).

Content from these sources was rephrased for compliance with licensing restrictions. The only direct quote is Otsuka's four words.
