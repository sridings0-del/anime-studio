# Studio upgrade research: MAPPA's process, ours, and the gaps

*Written 2026-12-29 for the WhatIfWeMadeItLab studio framework. This is research and planning only, outside the production path; no agent should load it as project data. It draws on 24 external source groups and the repo itself. Confidence is high for what MAPPA, the industry bodies and the standards bodies publish. It is medium for how those practices map onto a studio that generates its footage with AI, which is my analysis.*

**Scope.** This report compares four things:
- what MAPPA officially says about how it is organised and works;
- the standard Japanese production workflow that MAPPA's roles fit into;
- the delivery, safety and AI standards professional studios work to;
- our current framework (`studio/` and `fight-production/`).

Effects animation and compositing (`studio/vfx/`) are out of scope because Astra is upgrading them. Section 7 lists where that work meets the gaps here.

## Summary

MAPPA doesn't publish a step-by-step pipeline. Its official pages describe a studio built around production management. About ten production lines each own a project's budget, schedule, staffing, work requests, collection of finished work and final delivery [1][2]. Cut progress and schedules are tracked in Flow Production Tracking, formerly ShotGrid [3]. The step-by-step flow comes from the industry standard that MAPPA's roles fit into: a chain of department briefings, checks and sign-offs from storyboard to master [5].

Our framework matches professional practice on creative intent, with four strengths:
- research before boards;
- a design review before any storyboarding;
- rehearsal before paid work;
- evidence-based decisions backed by tested tools.

What we lack is mostly the production backbone and the delivery end:

1. **No production tracker or budget ledger.** Nothing records each shot's stage, status, owner, version and credits across agents. This week showed the cost: the lessons log and the REN vs MARA files disagree about Scene 3, and nobody knows the current credit balance.
2. **No objective delivery check.** There is no flash test, loudness target or delivery spec. Our impact-frame bursts, 4–6 alternating black-and-white frames in about a quarter of a second, are at or above the limits in the Japanese broadcast guideline and in WCAG [9][12].
3. **No design or colour authority.** There is no design pack standard, no colour script, no colour models per lighting state and no role that owns the design material. MAPPA has a design production coordinator (settei seisaku) and colour designers for this [3][4]. We measured the drift their absence allows.
4. **No named check chain.** In a professional studio every cut passes director, animation-director and in-between checks, each signed off [5][21]. We review takes, but we have no on-model check, no motion check and no repair route short of re-rendering.
5. **Thin retake, sound and rights management.** We have:
   - no running retake list;
   - no sound-director layer (voice direction, music menu, loudness, stems);
   - no record of rights and AI use of the kind Netflix asks its partners for [14].
6. **No map of roles and ownership for a studio of several agents** (Kiro, ChatGPT-Luna and Astra). Project data and media also sit in a public Git repo that is already about 740 MB, against GitHub's recommended ideal of under 1 GB [20].

## 1. What MAPPA says about how it works

These come from MAPPA's own pages and its leadership.

- **Organisation.** MAPPA has five divisions:
  - Production;
  - CGI;
  - 2D Animators & Directors;
  - Rights & Licensing;
  - Administration.

  It has studios in Tokyo, Sendai (opened 2018) and Osaka (2023), and 562 employees as of April 2026 [1][2].
- **Production Division.** About ten production lines. Each makes a project's budget and schedule, gathers staff, sends work requests to each process, collects the results and delivers the final picture. Every member is expected to know production broadly, so that quality and schedule both hold [1][2].
- **CGI Division.** The largest division, with more than 160 people:
  - **Coverage:** it spans 3DCG, background art, colour, compositing and editing, plus engineers, production managers and directors. So it can make work in-house end to end while sharing the target image with each project's directors.
  - **Induction:** new members train for two months on house rules and specs, and mentors' evaluations decide their assignments.
  - **Feedback:** staff file monthly reports.
  - **Tools and process:** engineers build in-house tools, and the division aims to analyse and improve its creative processes [1][2].
- **2D Animators & Directors Division.** Animators work on paper, digitally or both. The Episode Directors department makes the storyboards, which MAPPA calls the blueprint of the work, and leads the creative work on the floor. The career path runs from episode director to director [1][2].
- **Digital pipeline.** Sendai does in-betweening and painting digitally, so the same team carries a cut from in-between through paint [1].
- **Roles and tools,** from the recruitment page [3]:

  | Role | Work and tools |
  |---|---|
  | CGI animators | Body and facial animation, camera work, CG layouts, lighting, rendering, retouching and After Effects delivery files |
  | Background artists | Background art, background layouts, art boards (美術ボード) and art settings |
  | Colour designers | Colour design (色彩設計), colour designation (色指定), painting and colour scripts |
  | Compositors | Digital compositing, which the industry calls photography (撮影), in After Effects; on-screen graphics; editing in Premiere |
  | FX designers | Fire, smoke, water and destruction, with the look and workflow developed together with the compositors |
  | Engineers | Tool development and libraries, and the design and running of Flow Production Tracking |
  | Production assistants | Coordinating CG production and tracking cut progress and schedules in Flow Production Tracking |

  Hiring includes practical tests.
- **Leadership statements** [4]:
  - **Schedule:** CEO Manabu Otsuka says a TV series now takes at least three years from planning, and big titles five or more.
  - **Expert supervision:** the studio deliberately seeks supervision from experts on accuracy. Director Kaori Makita gives examples: architects on how buildings collapse, and specialists on police equipment.
  - **Design production coordinator:** Makita describes the settei seisaku role as following every stage of a work at the director's side.
  - **AI:** Otsuka calls AI, like other digital and 3D tools, "nothing more than tools". He says work that moves people has to come from people.
- **Already in our research notes.** `Research-Notes.md` collects MAPPA staff accounts of choosing between drawn and 3D layout, moving-camera previews, background coverage, editing pauses and CG lighting briefs. This report doesn't repeat them.

## 2. The professional workflow MAPPA's roles fit into

- **Three phases:** pre-production, production and post-production [7].
- **The production assistant's chain.** This is from the Association of Japanese Animations manual for production assistants [5], in order:
  1. Scheduling.
  2. Briefing meetings with the episode director (演出打ち) and then the animation director (作監打ち).
  3. Recruiting key animators.
  4. The animation briefing (作打ち).
  5. Collecting and checking the layouts and rough keys, then the keys themselves.
  6. The in-between check (動画検査), then ordering the in-betweens.
  7. The background briefing (背景打ち) and the colour briefing (色打ち).
  8. Paint, followed by colour designation and the paint check (色指定・セル検).
  9. The compositing briefing (撮打ち) and handing material to compositing (撮入れ).
  10. The rush check and editing.
  11. Voice recording (アフレコ) and the dub, or final mix (ダビング).
  12. Retakes.
  13. Master assembly (原版組み) and the video edit (V編).
  14. Tasks after completion.

  The manual also stresses confidentiality and regular reporting.
- **Planning from the script.** A government-run training course teaches that production reads the script for its flow, action, drama and climax, and makes the cost of the work visible from that reading. The producer checks the overall budget and schedule [6].
- **Checks.**
  - **Animation director (作画監督):** checks the key animation and redraws where needed, so faces, proportions and motion stay consistent.
  - **Chief animation director (総作画監督):** keeps the whole series consistent across episodes [21].
- **Colour.**
  - **Colour design:** sets the palette and a colour model for each character and prop.
  - **Colour designation:** assigns those models cut by cut.
  - **Paint check:** inspects the painted frames.
  - **Colour script:** gives the uncoloured storyboard a colour blueprint [22].
- **Sound.**
  - **Sound director:** leads voice recording, effects and music [23].
  - **Music:** ordered from a music menu (音楽メニュー), recorded, then selected and placed at the dub [24].
- **Retakes.** A studio producer describes how her studio changed its retake process [8]:
  - **Before:** department heads checked rushes together.
  - **Marking:** now everyone marks issues on the video, and the marks collect automatically per cut into one retake sheet.
  - **Time box:** the review happens on one scheduled retake day.
  - **Human priorities:** people still decide which fixes matter and how much the schedule allows. She says that judgement should stay human.
- **Tracking tools.**
  - **Flow Production Tracking** covers progress, assets, and review and approval [18].
  - **Kitsu,** which is open source, tracks shots and assets with task states such as ready, in progress, blocked and approved [19].

## 3. Delivery, safety and AI standards

- **Flashing and patterns: Japanese broadcast guideline** [9].
  - **Basic limit:** avoid flashes more than three times a second, and take special care with vivid red.
  - **When the test applies:** a flash counts when it covers more than a quarter of the screen and changes brightness by 10% or more.
  - **If that's exceeded:** cap it at five flashes a second, with no more than a 20% change and for no longer than two seconds in a row.
  - **Inversions and cuts:** high-contrast inversions, and sudden scene changes of more than 20% brightness, should happen no more than three times a second.
  - **Patterns:** avoid regular patterns (stripes, spirals, concentric rings) that fill most of the screen.
  - **Checking:** broadcast deliveries are checked with Harding analysis, nicknamed the "pakapaka" check (パカパカチェック) [11].
- **Flashing on the web.**
  - **WCAG 2.3.1:** nothing may flash more than three times in any one second unless it is below the general and red flash thresholds [12].
  - **PEAT:** the free analysis tool is meant for web content, not commercial video [13].
- **Loudness.**
  - **Japanese TV:** under ARIB TR-B32 the target is −24 LKFS within ±1 dB, with true peak no higher than −1 dBTP [10].
  - **Netflix:** a secondary summary gives a dialogue-gated mix at −27 LKFS, delivered with stems and a music-and-effects mix [15].
  - **YouTube:** I found no published target.
- **Delivery specs.** Streamers publish a spec for each format, covering container, colour space and frame rate [15].
- **AI.**
  - **Netflix** [14]:
    - partners must tell Netflix how they intend to use generative AI;
    - written approval is needed when the output includes final deliverables, a performer's likeness, personal data or third-party IP;
    - generated main characters, key visuals or settings central to the story need approval;
    - its principles include not reproducing copyrighted material, using tools that don't train on your inputs, and meaningful human input in the final version.
  - **YouTube** requires disclosure for realistic altered or synthetic content, but not for clearly unrealistic animation [16].
  - **Japan's Agency for Cultural Affairs** published guidance in March 2024. It isn't legally binding. It frames whether an AI output infringes around two tests: how similar it is to an existing work, and whether it depended on that work [17].

## 4. What our framework already covers

- **Handoffs:** a handoff contract carrying project, unit and revision, with each job starting from an empty state, plus a content check for text carried over from other projects.
- **Research and review before boards:** character and canon research before boarding, and a Combat Design Review before any storyboarding. Professionally, the research is the counterpart of design settings and source supervision.
- **Rehearsal before spending:** boards, layout, animatic and constant-view comparisons. These match the storyboard and layout checks that MAPPA staff describe in `Research-Notes.md` (items 03–10).
- **Decisions:** a decision record with four outcomes (REWORK, HOLD, READY TO QUOTE, REUSE / EDIT), and explicit approval for every spend.
- **Fight modules:** choreography, camera, prompting, a continuity ledger, a review sheet, sound spotting, and a render manifest with cost fields.
- **Tested tools:** `canon.py`, `combat.py`, `carryover.py` and the VFX checkers. All 48 tests pass on this PC. They are our counterpart to MAPPA's in-house tool development.
- **Learning:** the lessons log and research notes are the start of the process analysis MAPPA's CGI Division describes.

## 5. Gap analysis

| # | Area | Professional practice | Ours now | Gap | Evidence from our own work |
|---|---|---|---|---|---|
| 1 | Production tracking | Production lines own requests, collection and delivery [1]. Cut progress and schedules live in Flow Production Tracking [3]. Trackers use task states [18][19] | Handoffs and decision records per unit, and a manifest per render. No tracker across the project | High | The lessons log and the project files disagree about Scene 3, and the balance is unknown |
| 2 | Budget and schedule | A budget and schedule per project, with the cost read from the script [1][6] | Each quote is approved on its own. Pre-production asks for spending limits, but there's no ledger and no estimate per scene | High | Credits were tracked by hand in notes |
| 3 | Roles, approvals and ownership | Defined divisions, roles and sign-offs [1][5] | Role names in the workflow, and the director approves locks and spending. No responsibility matrix, agent assignments or ownership of modules | Medium–high | Three agents edit one repo, and Astra is working now |
| 4 | Design authority | A design production coordinator; settings for characters, props and backgrounds; art boards [3][4][5] | Pre-production lists what to gather, but there's no design pack standard, lock or librarian | Medium–high | REN's eye colour had to be written into prompts. ITOKIRI's faces drifted until close-ups were added |
| 5 | Colour design | Colour design, colour models, colour designation, a paint check and a colour script [3][22] | A palette in the look block and value keys per shot. No colour script, colour models or colour check | Medium–high | Inside-dome saturation varied: 5–18 across the Scene 3 takes against 9 in Scene 2B. Take B's grey was warmer than C's at the 2B join |
| 6 | Check chain | Episode director, animation director, chief animation director, in-between check and paint check [5][21] | A review sheet and a fix table, where a failed shot is replaced. No named sign-offs, on-model check, motion check or frame-level repair | Medium | Take D had a stray dark flash. Side flips were caught only by measurement |
| 7 | Retakes and screenings | Rush checks, retake sheets, a scheduled retake period and human priorities [5][8] | A retake note per cut, but no running list or set rhythm of reviews | Medium | Notes are spread across READMEs |
| 8 | Editing and master | Offline edits, master assembly and the video edit [5] | Version labels and a lock rule. No master step or deliverable package | Low–medium | None |
| 9 | Sound direction | A sound director, voice recording, a music menu and the dub [23][24], with a loudness target [10] | Sound spotting, contact sounds and a music policy. No voice casting or line direction, music menu, loudness target or stems | Medium | ITOKIRI's flat English voices were fixed by giving each line its emotion. The Lucario's Resolve mix needed several passes |
| 10 | Delivery check | Harding or flash checks, loudness and specs [9][10][11][15] | A final checklist that notes flashes can't be certified by eye. No tool, thresholds or spec | High | Impact bursts are 4–6 alternating frames in about a quarter of a second |
| 11 | Rights, supervision and provenance | A Rights & Licensing division, expert supervision [1][4] and Netflix-style approvals [14] | Rights reminders and a rule against evading filters. No rights register or expert review step | Medium | A fan film was published; the Sasuke vs Neji renders were blocked |
| 12 | AI policy and use log | Human-led creative work [4]; declarations, approvals and data handling [14]; disclosure rules [16]; the similarity and dependence tests [17] | The render manifest logs model, settings and cost per run. No studio AI policy, no AI-use record per deliverable, and no check for visual resemblance to existing works | Medium | None |
| 13 | Confidentiality and storage | The manual stresses confidentiality [5]. Netflix says not to put unreleased material into unapproved tools [14]. GitHub has size limits [20] | The framework keeps project data out of the shared repo unless the director asks. REN vs MARA and its media are in a public repo of about 740 MB | Medium | None |
| 14 | Training, metrics and reviews | Two months' training, mentor evaluation, monthly reports and process improvement [1] | `AGENTS.md`, the lessons log and tests. No production metrics | Low–medium | None |
| 15 | Department briefings | Briefings for the director, animation director, backgrounds, colour and compositing (打ち合わせ) [5] | One general handoff | Low–medium | None |

**How the flash finding was measured.** I took mean frame brightness from downscaled copies of our 24 fps renders:
- **Pilot 1:** 4 alternating frames at 11.21–11.33 s.
- **Pilot 2:** 6 frames at 11.25–11.46 s.
- **Takes A–D:** 5–6 frames each at about 16 s.

Each burst flips between near-black and near-white over the whole screen. The guideline caps inversions at three a second [9], and WCAG caps flashes at three a second, where one flash is a pair of opposite changes [12]. The bursts reach or pass both limits. This is an estimate, not a certified analysis: a proper check uses relative luminance, the area that flashes, and red flashes.

## 6. Recommended upgrades, in priority order

### Priority 1: protect what we publish, and stop losing track

1. **Delivery check module.**
   - A delivery spec for each destination we use.
   - A flash and pattern check script built on the guideline and WCAG thresholds, with ffmpeg and Python like our other checkers, plus a human sign-off.
   - Loudness measurement against a chosen target, using ffmpeg's `ebur128` filter.
   - Run it on every export, and once on Lucario's Resolve.
2. **Production tracker and credit ledger.** One CSV per project with a checker, like the VFX cue sheet. Each row records:
   - shot and stage;
   - status and owner;
   - version and evidence;
   - job ID;
   - credits quoted, approved, spent and refunded.

   Add a cost estimate read from the script before boards. Consider Kitsu if the studio grows.
3. **Roles and approvals matrix.**
   - Who prepares, checks and approves each stage.
   - Which agent covers which roles.
   - Who owns which modules, for example Astra owns `studio/vfx/`.
   - The decisions only the director can make: locks, spending and publishing.

### Priority 2: raise consistency and finish

4. **Design pack standard and a design librarian role,** modelled on settei seisaku. The pack includes:
   - model sheets with turnaround, face close-ups, expressions and handedness;
   - prop sheets;
   - location boards and maps.

   Each item is versioned and locked, and changes go through change control.
5. **Colour design.**
   - A colour script per scene.
   - Colour models for each lighting state, such as normal and inside the dome, with measurable targets (for example, median saturation inside the dome).
   - A colour check on selected takes.
   - The grade itself handed to compositing.
6. **Shot check chain.**
   - The checks, in order: direction (story, timing, axis), on-model, motion (flicker, morphing, limb count, stray flashes), then technical (length, frame rate, sync).
   - Each check gets a sign-off.
   - A repair route in order: retime or trim, splice from another take, local repair, then re-render.
7. **Retake list and review rhythm.** Notes are captured per cut into one sheet during a scheduled review, and the director sets the priorities [8].
8. **Sound direction.**
   - A voice casting and line-emotion sheet.
   - A music menu.
   - Loudness targets.
   - Stems.

### Priority 3: governance and growth

9. **AI and rights policy.**
   - What may be uploaded, and under which service terms.
   - Which decisions must be human.
   - Disclosure rules for each platform.
   - A record of provenance for each deliverable.
   - A rights review before publishing, with professional advice where legal questions arise.
10. **Split the storage.** Keep the framework in the public repo, and project data in a private repo or storage. Put media in Git LFS or external storage, with a manifest.
11. **Metrics and reviews.** Track:
    - credits per finished second;
    - pilots per locked scene;
    - retakes per minute;
    - takes accepted first time.
12. **Briefing checklists per stage** in the handoff: colour, backgrounds, effects and sound.

## 7. Where this meets Astra's VFX work

- **Impact frames.** The flash check limits how impact frames can be designed. Agree the thresholds and a design rule, for example fewer frames, lower contrast or a smaller area.
- **Colour.** Colour design sets the targets, and compositing applies the grade.
- **Repairs.** Local frame repair in the check chain depends on compositing.
- **IDs.** VFX cue IDs should also appear in the production tracker and the retake list.

## 8. Decisions for you

1. Which Priority 1 items to build first.
2. Whether the tracker should be a CSV in the repo or a tool such as Kitsu.
3. Which destinations to spec now: YouTube only, or broadcast and streaming as well.
4. Whether to adopt the guideline and WCAG flash limits as a house rule. That changes the impact-frame style.
5. Whether to move project data and media out of the public repo.

**Decided by the director on 2026-12-29:**
1. Build the delivery check first, then the design and colour check.
2. Track production in a CSV in the repo.
3. Spec YouTube now. Most videos go there.
4. WCAG 2.3.1 and IRIS's sustained-flashing rule are house rules, with the JBA guideline as a warning. Loudness is −14 LUFS ±1 LU with true peak at most −1 dBTP. See [Delivery.md](Delivery.md).
5. Keep project data in the public repo, ordered correctly within it. Recommendation 10 is withdrawn.

## Sources

1. MAPPA, [COMPANY (Japanese)](https://www.mappa.co.jp/company/). Divisions, production lines, CGI Division, studios and staff numbers.
2. MAPPA, [COMPANY (English)](https://www.mappa.co.jp/en/). The English version of the same page.
3. MAPPA, [RECRUIT](https://www.mappa.co.jp/recruit/). Role descriptions, tools, Flow Production Tracking and the hiring process.
4. Anime Corner, [Interview with MAPPA CEO Manabu Otsuka and director Kaori Makita](https://animecorner.me/interview-mappa-ceo-manabu-otsuka-and-director-kaori-makita-on-the-studios-15th-anniversary-and-growth/) (October 2026). Schedules, expert supervision, the settei seisaku role and AI.
5. Association of Japanese Animations, [A Manual for TV Anime Series Production Assistants](https://aja.gr.jp/download/%E3%82%A2%E3%83%8B%E3%83%A1%E3%82%B7%E3%83%AA%E3%83%BC%E3%82%BA%E5%88%B6%E4%BD%9C%E3%81%AB%E3%81%8A%E3%81%91%E3%82%8B-%E5%88%B6%E4%BD%9C%E9%80%B2%E8%A1%8C%E3%81%AE%E3%83%9E%E3%83%8B%E3%83%A5%E3%82%A2) (download page). The chapter and task list comes from [GIGAZINE's summary](https://gigazine.net/news/20200813-anime-production-assistant-manual/) (2020-08-13). The PDF itself wasn't read.
6. Agency for Cultural Affairs, [あにめたね 2025 open course on production management](https://www.bunka.go.jp/animeseminar/downloads/management/open2026_management_latterhalf.pdf). The PDF is encrypted, so only a search-index excerpt was read.
7. JAniCA, [material for the Japan Fair Trade Commission](https://www.jftc.go.jp/file/1_4_janica_siryou2.pdf) (2023). Only a search-index excerpt was read.
8. Naoko Shiraishi (Millepensee), [『リテイク出し』を仕組みにしたら、判断の時間が残った](https://note.com/mille_naoko/n/nb95a542df37a) (note, 2026-11-13). The retake process.
9. Japan Commercial Broadcasters Association, [放送倫理手帳2026: アニメーション等の映像手法に関するガイドライン](https://j-ba.or.jp/housourinri2026/pageindices/index55.html). The flash and pattern guideline.
10. ARIB, [TR-B32 overview](https://www.arib.or.jp/english/std_tr/broadcasting/desc/tr-b32.html), with the figures from NAXA's [TR-B32 glossary entry](https://www.naxa.co.jp/dictionary/arib-tr-b32). Loudness.
11. az-p.net, [Harding check service](https://az-p.net/encode-2-2/). Broadcast flash checks and the analysis methods used.
12. W3C, [Understanding SC 2.3.1: Three Flashes or Below Threshold](https://www.w3.org/WAI/WCAG21/Understanding/three-flashes-or-below-threshold).
13. Trace Center, [PEAT](https://trace.umd.edu/peat/) and the [PEAT user guide](https://trace.umd.edu/photosensitive-epilepsy-analysis-tool-peat-user-guide/).
14. Netflix Partner Help, [Using Generative AI in Content Production](https://web.archive.org/web/20260810173939/https:/partnerhelp.netflixstudios.com/hc/en-us/articles/43393929218323-Using-Generative-AI-in-Content-Production) (Internet Archive copy, 2026-08-10).
15. Netflix Partner Help, [Streaming Apps – SDR](https://partnerhelp.netflixstudios.com/hc/en-us/articles/24958038276499-Streaming-Apps-SDR), and the secondary summary by Cinemath, [Netflix delivery specs](https://www.cinemath.app/guides/workflows/netflix-delivery-specs).
16. YouTube Help, [Disclosing use of altered or synthetic content](https://support.google.com/youtube/answer/14328491?hl=en).
17. Agency for Cultural Affairs, [AIと著作権について](https://www.bunka.go.jp/seisaku/chosakuken/aiandcopyright.html), and the [Cabinet Office AI study group material](https://www.cas.go.jp/jp/seisakukaigi/titeki2/ai_kentoukai/gijisidai/dai4/siryou2.pdf) on similarity and dependence.
18. Autodesk, [Flow Production Tracking: about](https://area.autodesk.jp/product/flow-production-tracking/about/).
19. CGWire, [Kitsu documentation](https://kitsu.cg-wire.com/) and [Why Kitsu](https://dev.kitsu.cloud/start-here/why-kitsu).
20. GitHub Docs, [About large files on GitHub](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github) and [Repository limits](https://docs.github.com/en/repositories/creating-and-managing-repositories/repository-limits).
21. AM Gakuin, [作画監督とは](https://www.amgakuin.co.jp/contents/animation/column/tips/animation-director/), and Tryvoice Academia, [作画監督と総作画監督の違い](https://note.com/tryvoiceacademia/n/nad054e7b1b0d). Educational sources.
22. Lulu (a colour designer), [アニメ色彩ワークフローII](https://note.com/luluanime/n/n948f8b14c8f5) (note, 2026-03-17), and LANDOER, [the colour script interview](https://landoer.jp/yue_1/).
23. Japan Foundation (JFF+), [Masafumi Mima interview](https://www.jff.jpf.go.jp/article/masafumimima/). The sound director's role.
24. TOKYO Music Color, [アニメの劇伴ができるまで](https://music-color.jp/column/sound-lab/anime-score-process.html). The music menu and how the score is made.

**Internal sources:**
- `studio/` and `fight-production/`, read in full except the PDF guide and the effects source study;
- `studio/Research-Notes.md`;
- the REN vs MARA measurements in `ren-vs-mara/scenes/README.md`.

Content from these sources was rephrased for compliance with licensing restrictions. The only direct quote is Otsuka's three words.

## Method and limits

- **Sources read:**
  - MAPPA's official company and recruitment pages, and a 2026 interview with its CEO and a director;
  - the industry manual's structure;
  - the standards and policy pages listed above;
  - three practitioner accounts, used only to illustrate.
- **Our framework:** read in full, and its 48 tests run.
- **Searches:** about 20, in Japanese and English.
- **Not public:** MAPPA's internal pipeline documents, schedules and checklists.
- **Not read in full:** two government PDFs, which were encrypted or wouldn't download; only search-index excerpts were used.
- **Flash measurements:** estimates, not certified analysis.
- **Legal points:** these describe what the sources say and are not legal advice.
