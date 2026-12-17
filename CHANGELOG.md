# Changelog

Notable changes to Agent Stack are recorded here. Versions follow the coordinated stack revisions in [VERSIONS.md](VERSIONS.md); dates are the dates those versions were recorded.

## [Unreleased]

### Fixed

- Record Evidence tracks screenshots for every screen and flow step at desktop, mobile and tablet sizes. Incomplete captures now leave coverage partial. Standalone checks require the new platforms and flows inventory fields.

### Added

- Pixel Art guides sprite, tile and material design. Generate Minecraft Skin and Generate Minecraft Textures apply it at the target resolution.
- Generate Minecraft Textures checks shared GUI pixels, protected regions and archive changes. Large collections include an offline comparison gallery.

- Build now uses Flutter Best Practices for Flutter projects. The guide covers component libraries, adaptive layout, Liquid Glass, API integration and infinite scrolling.

- Squish audits instructions and plans for redundant wording, unnecessary steps and avoidable context loading. Ask for fixes to apply the recommendations.

- SVG best practices covers source inspection, drawing, accessible embedding and export checks. Animate SVG uses the guide to preserve the original artwork during animation.

- Design Minecraft Mod grounds a game design in Minecraft progression and modpack balance. Build Minecraft Mod passes the resulting plan straight to Build Game.

- Design Game, Build Game and Build Minecraft Mod take a game from a design document to playable software or a tested Java Edition mod.

- Record Evidence maps existing sites and apps in Markdown. Shape Product and the design, UX and accessibility audits share the page inventory.

### Changed

- Report, planning and documentation workflows now use Write with style defaults for each deliverable. You can override the defaults.

- Create Minecraft Textures Spec, Generate Historic Portrait, Generate Minecraft Textures, Index Minecraft Modpack, Release Agent Stack, Update Changelog, Update Router and the Changelog and Academia guides are stable at 1.0.0. Browse Skills is stable at 1.2.0. Existing workflows and file formats are unchanged.

- The [stack map](map.mmd) groups the two Minecraft guides under GAMES in GUIDELINES.

- Removed the line between Minecraft Resource Packs and Minecraft Mod Development from the [stack map](map.mmd).

- The [stack map](map.mmd) shows Java as a reference for Minecraft Mod Development and removes the link from Minecraft Resource Packs to Java.

- The [stack map](map.mmd) groups the four Minecraft skills under GAMES and leaves the arrow from Generate Minecraft Textures to Create Minecraft Textures Spec unlabeled.

- The [stack map](map.mmd) now shows shared arrows from SKILLS to Write, Has Objective Criteria and Missing Information.

- **Breaking:** Minecraft texture specifications now use schema version 2 with explicit composition records for deposits and coatings. Create Minecraft Textures Spec resolves each face’s host and preserves frame metadata; Generate Minecraft Textures migrates older plans, keeps exposed host pixels unchanged, and checks every planned frame and host binding with native-grid previews. Surface checks require Pillow.

- [Generate Minecraft Skin](src/skills/generate-minecraft-skin/SKILL.md.tmpl) now shows a three-angle 3D preview with every export and checks each panel against the final skin PNG.

- [Index Minecraft Modpack](src/skills/index-minecraft-modpack/SKILL.md.tmpl) retains local source under `docs/decompiled/`, checks build and source hashes before reuse and links to the implementation. Resource references point to original archives and effective pack overrides.

- [Index Minecraft Modpack](src/skills/index-minecraft-modpack/SKILL.md.tmpl) names code inspectors `notch` and online researchers `steve`. Multiple workers in a role get Roman numerals starting at I.

- **Breaking change** for [Index Minecraft Modpack](src/skills/index-minecraft-modpack/SKILL.md.tmpl). Each mod ID now has one templated page in `docs/contents/` with its full catalog. Four fixed pack pages cover navigation, archives, configuration and resolution. Update links that point into separate mod or catalog directories.

- **Breaking change** for [Index Minecraft Modpack](src/skills/index-minecraft-modpack/SKILL.md.tmpl). The default index moves from `<instance>-mod-index/README.md` to `<instance>/docs/README.md`. Explicit output directories still work.

- [Generate Historic Portrait](src/skills/generate-historic-portrait/SKILL.md.tmpl) renders the sitter in natural color by default, including from monochrome sources, with a neutral background. Request monochrome explicitly to retain that treatment.

- Research produces requested PDFs from its configured A4 template and accepts formatting through mechanical export checks. Remove PDF viewing, page rendering and visual-review receipt gates while retaining citation, structure, font, geometry and input/output consistency checks.

- Clarify affirmative framing in Academic Writing: open with the work's purpose, action or supported finding, and attach necessary disclaimers to that account. Preserve genuine negative findings and consequential limitations.

- Research delegates source preparation to fresh-context workers: **the librarian** runs Research Literature, and **sherlock** runs source-specific Interrogate jobs. Use frozen inputs, isolated write destinations, rich on-disk evidence and compact returns. Research writes and revises arguments and the article itself, applying Write locally. Unsupported hosts use an explicitly recorded inline fallback.

- Tighten the Research PDF template to 1.3× line spacing and make tables span the full text width while preserving column proportions.

- **Breaking:** Research 4.0 delivers Markdown by default or PDF on request, removing chat, LaTeX and Word as final formats. Add a generalized A4 academic PDF template with EB Garamond typography, a current-project cover, section pagination, font-substitution detection and template/cover/font provenance. No source document content or personal data is retained.

- Consolidate shared academic-writing conventions in experimental [Academic Writing](src/guidelines/languages/academia.md), integrating the supplied framing/storytelling guide with the former language-guide Academic sections. Keep only language-specific additions in English, German, Dutch and French. Write loads the shared reference directly for academic work in every language.

- Clarify ownership across the research complex: Interrogate remains experimental and owns source preparation; Research coordinates synthesis and argument iterations; Write applies language-owned prose conventions; Research Literature owns discovery, journal policy and reference ranking. Remove Literature's reverse dependency on the report workflow and move journal-specific mechanics out of the generic evaluator.

- **Breaking:** Research 3.0 develops a broad question realm, uses Interrogate dossiers as its synthesis inputs, and preserves written argument drafts and critiques through depth-based refinement cycles. Add appropriate non-academic web discovery and publisher/archive identity qualification, fuller academic introduction and paragraph development, larger word budgets, and Methods references to actual Agent Stack and skill versions. Existing projects require [explicit migration](src/skills/research/references/cli.md#explicit-migration).

- **Breaking:** Research 2.0 uses Abstract, Introduction, Methods, Results, Discussion, Conclusion and References for both reports and literature reviews. Add a reader-aware argument plan, investigate consequential gaps through targeted supplementary searches during synthesis and drafting, and review explanatory flow. Older projects need [explicit migration](src/skills/research/references/cli.md#explicit-migration). Academic English guidance now develops context, questions, evidence and contribution in a connected progression, with qualifications introduced where they matter.

- Apply the experimental gamification and game design guide in Design and Build for games and gamified applications. Design hands off the affected play systems; Build verifies their rules, progression, rewards, and connected runtime behavior while keeping player-validation claims separate.

- Keep Refactor focused on code ownership, duplication, resource organization, consistent implementation, and legacy migration without triggering product audits. Place contextual language review and UI family review in Audit UX and Audit Design, direction planning in Design, and interface writing/localization in Write and Translate. Build skips new design planning for structural refactors without new interface decisions.

- Extend experimental Refactor with translation and naming audits, complete reference migrations, inferred design direction, component-family outlier detection, and consistent typography, spacing, containers, and reusable page compositions.

### Added

- [Discover Branding](src/skills/discover-branding/SKILL.md.tmpl) guides a founder workshop, compares creative directions against customer evidence and turns the chosen identity into a brief and brand guide.

- [Research Web](src/skills/research-web/SKILL.md.tmpl) follows links to original evidence and explores new angles for open questions. When given a set of search angles, it stays within them and skips Mind Wandering. Research Market, Research, Create Skill, Create Guidelines and Browse Skills use it for public web searches.

- [Research Market](src/skills/research-market/SKILL.md.tmpl) explores adjacent markets with Mind Wandering and brings competitor profiles, demand estimates and entry scenarios together in one Markdown report. Skill Issue now routes market studies to it.

- [Create Branding Guide](src/skills/create-branding-guide/SKILL.md.tmpl) turns websites and brand materials into `BRAND.md` with voice guidance, visual rules, design tokens and links to bundled assets.

- [Generate Minecraft Skin](src/skills/generate-minecraft-skin/SKILL.md.tmpl) turns a picture or idea into a flat or layered player PNG and preview. Format checks cover the selected edition, model, layers and separate cape artwork.

- [Index Minecraft Modpack](src/skills/index-minecraft-modpack/SKILL.md.tmpl) creates a Markdown developer reference for an installed pack. It traces mod behavior and overrides, then checks online guidance against each installed build.

- [Create Minecraft Textures Spec](src/skills/create-minecraft-textures-spec/SKILL.md.tmpl) inventories project assets and includes a vanilla Java 1.21.1 catalog. [Generate Minecraft Textures](src/skills/generate-minecraft-textures/SKILL.md.tmpl) automatically requests a spec when needed and uses it to create packs, mod overlays or individual textures. Both skills are experimental.

- Add experimental [Generate Historic Portrait](src/skills/generate-historic-portrait/SKILL.md.tmpl) to turn a painting, sculpture, or historic photograph into a source-grounded photographic headshot, with a copy-ready prompt option.

- Add experimental [Interrogate](src/skills/interrogate/SKILL.md.tmpl) to prepare substantial question-led source dossiers with stable evidence items, original locations, access limits, critical appraisal and sealed input provenance.

- Add the experimental [Minecraft Resource Packs guide](src/guidelines/apps/minecraft/resource-packs.md) for asset structure and dependencies, texture families, resolution and style, models, animation, sound, fonts, UI, optional renderer features, and version-aware Java and Bedrock compatibility.

- Add the experimental [Minecraft Mod Development guide](src/guidelines/apps/minecraft/mod-development.md) for version-aware loader selection, game architecture, mod interoperability, testing, migration, and CurseForge publishing, with the experimental [Java coding guide](src/guidelines/coding/java.md) for its implementation conventions.

- Add experimental [Shape Product](src/skills/shape-product/SKILL.md.tmpl) for evidence-backed product direction and one actionable brief, and [Productise](src/skills/productise/SKILL.md.tmpl) to coordinate shaping, technical specification, executive decision and implementation-plan review, explicit user approval, and verified implementation through Build.

- Add experimental [Tech Spec](src/skills/tech-spec/SKILL.md.tmpl) and the [technical-specification guide](src/guidelines/engineering/tech-spec.md) to turn product pitches and shaped ideas into implementation-ready specifications and dependency-ordered plans, with an adaptable template covering design, architecture, data, security, DevOps, verification, and release.

- Add six experimental [Product Management guides](docs/app/guidelines-and-references/guidelines/product/page.mdx) for stakeholder management, user stories and mapping, impact scoring, product vision, pitches and feature briefs, and Jobs to Be Done, with practical decision methods, examples, and linked documentation.

- Add the experimental [Gamification and Game Design guide](src/guidelines/gamification/reference.md), covering motivation, mechanics, dynamics, rewards, economies, progression, narrative, social play, component integration, balancing, and playtesting, with three connected design examples.

- Add experimental [Design](src/skills/design/SKILL.md.tmpl) to turn feature and product ideas into repository-aware interface plans, using aesthetics guidance, creative exploration, exact copy, component/state mappings, and a pre-mortem before implementation.

- Add experimental Refactor for cross-repository audits, component-library consolidation, evidence-backed migration plans, coordinated domain agents, and verified cleanup through themed commits.

- Add the experimental [Data Visualisation guide](src/guidelines/data/visualisation.md) for purpose-led data selection, chart choice, perceptual encoding, advanced visualisations, dashboards, uncertainty, and accessible delivery, with worked examples and links to the aesthetics references.

- Add experimental [Build](src/skills/build/SKILL.md.tmpl) for software and interface implementation with project and language standards, no authored code comments, scoped cleanup, risk-based tests, real runtime inspection, and independent subagent review.

- Add configured documentation publication through Create Docs, with static export, built search and sitemap, verified explicit FTPS uploads, and live-content checks. Keep connection values in an ignored local profile and preserve unrelated remote files.

- Add experimental [Audit Design](src/skills/audit-design/SKILL.md.tmpl), [Audit UX](src/skills/audit-ux/SKILL.md.tmpl), and [Audit Accessibility](src/skills/audit-accessibility/SKILL.md.tmpl). Review supplied artifacts with a layered aesthetic, task, and access assessment; receive linked reports, evidence limits, and one prioritized action plan.

- Add the experimental [Infographics guide](src/guidelines/aesthetics/infographics.md) for charts, diagrams, geographic maps, and metro schematics, with explicit domain boundaries and links from related aesthetic guides.

- Add stable [/setup-agent-stack](src/skills/setup-agent-stack/SKILL.md.tmpl) to configure global Codex or Claude Code routing after installation, preserving manual instructions with backups and repeatable updates.

- Add stable Answer Interview for concise, evidence-grounded application and interview answers that respect word or character limits.
- Add stable Create CV to draft evidence-grounded, role-tailored CV content and generate a validated EB Garamond PDF.
- Add stable Draft Cover Letter, with role-specific chat and PDF output, the shared career-writing voice profile, and self-contained PDF generation and verification.
- Add stable Setup Career Stack to initialize a career workspace, build role-family CV staples, and route future application work through project instructions.
- Add stable Compose Career Profile to build a detailed, reusable career context profile from source documents and staged interview answers.
- Add self-contained skill packages with an explicit dependency catalog, deterministic individual/full archives, native plugin manifests, and generated installation instructions.
- Add CI package checks and a manually triggered release-artifact workflow. Public distribution includes experimental and stable components with non-draft dependency closures; local previews may also include drafts.
- Add optional OpenAlex API key storage for Research Literature, with a tracked blank environment template and a choice to supply a key or research without one.
- Add repeatable Research report and literature-review projects with fixed evidence, outline and review artifacts, offline helpers, APA 7 citations, and Markdown, LaTeX, Word and PDF exports.
- Add multi-database literature discovery, supplied-paper and author accounting, deep backward-citation discovery, and a mandatory verification and journal-eligibility gate with one targeted top-up pass.
- Add experimental `create-docs` to inspect repository structure, components, workflows, and states, then generate interlinked Markdown or a Nextra documentation site under `docs/`, with a required format choice and the shared documentation standard.
- Add an interactive, end-user documentation site for the Agent Stack, covering its structure, capabilities, skills, disciplines, and guidelines.

### Changed

- **Breaking:** Research 2.0 uses Abstract, Introduction, Methods, Results, Discussion, Conclusion and References for both reports and literature reviews. Add a reader-aware argument plan, investigate consequential gaps through targeted supplementary searches during synthesis and drafting, and review explanatory flow. Older projects need [explicit migration](src/skills/research/references/cli.md#explicit-migration). Academic English guidance now develops context, questions, evidence and contribution in a connected progression, with qualifications introduced where they matter.

- Route Build through Design before interface implementation, reuse settled handoffs, and compare the working result against the design. Backend-only changes skip design planning.

- Clarify Audit Accessibility’s required Check Colour Contrast handoff for UI text, controls, and states, using rendered text size and weight alongside measured ratios and visibility checks.

- Refresh the globally installed Agent Stack catalog for Codex after an authorized successful push, including newly shipped experimental and stable skills, with verification against the pushed packages.

- Give the stack map an explicit white background for consistent display.

- Clarify the experimental design, UX, and accessibility audits for hierarchy, consistency, and appropriate language. UX now explicitly compares feature placement and behavior with evidenced user expectations; report prompts require concrete examples, corrections, and verification.

- Link the hosted documentation, installation guide, and capability catalog from the README and GitHub repository website field.

- Include experimental and stable skills and guides in shipping without promoting their lifecycle status. Exclude drafts and consumers with draft dependencies; allow experimental stack release packages at 0.y.z.
- **Breaking:** Generated package manifests now use channel `release` instead of `stable`. Update external channel checks; each component’s lifecycle remains available in `status`.

- Promote [/skill-issue](src/skills/skill-issue/SKILL.md.tmpl) to stable 1.0.0 and expose global setup through the router, map, installation guide, and generated packages.

- Shorten the README into consistent capability descriptions, numbered quick starts, and GitHub installation commands for both Codex and Claude Code.

- Use one shared, user-owned voice profile for interview answers and letters, with channel-specific guidance kept in each workflow.
- Keep CV and letter drafts, validation reports, and rendered QA pages in working storage; deliver only the reviewed PDF to an application folder.
- Bundle career workspace operations and deterministic answer and letter PDF checks so career skills are self-contained.
- Route career application questions through Answer Interview and retain each supplied job description as `job.md` in its application folder.
- Require explicit user authorization before Ship creates a Git branch; Ship now uses the current or an appropriate existing branch by default.
- **Breaking:** Rename the Write discipline identifier from `natural-writing` to `write`. Update direct selections, dependency declarations, and authored references to use `write`. See the [Write migration guidance](docs/app/capabilities/disciplines/write/page.mdx).
- Expand the README with an entrepreneur-focused overview, a catalog of current skill candidates, and local preview installation instructions.
- Promote Spawn Evals and all 15 versioned Research and Research Literature reference dependencies to stable 1.0.0 so Compose Voice Profile, Research, and Research Literature have stable dependency closures.
- Promote Translate, Write, Compose Voice Profile, Think Deeper, Think Harder, Ask User Question, Research, Research Literature, and the Dutch, English, French, and German language guides to stable 1.0.0 contracts.
- Set the coordinated stack lifecycle to experimental at 0.34.0; stable publication remains gated on a stable stack at 1.0.0 or later.
- Have Release Agent Stack generate individual and full-stack preview archives, plugins, catalogs, and checksums during every ship operation; generate stable release packages when lifecycle gates permit. Keep upload and publication separate.
- **Breaking:** Move editable skills, guidelines, and objective packages into `src/`; edit `src/skills/*/SKILL.md.tmpl` and rebuild instead of editing generated root `skills/`. See [the migration and distribution guide](docs/distribution.md).
- Keep credentials and evaluation history outside installed packages so updates preserve user configuration and state.
- Require Ship to rebuild Agent Stack after metadata, discovery, and documentation updates, then check and commit generated output with its matching sources.
- Require Research Literature to attempt core scholarly providers independently, preserve journal restrictions during provider outages, and report unavailable discovery without substituting general web search.
- Extend academic guidance for Dutch, French and German with explicit citation scope, separation of review methods from included-study methods, and preservation of attribution and evidential strength during polishing. Add native-language examples and German indirect-speech guidance.
- **Breaking:** Rename research depths to Quick, Normal (default) and Deep, with source targets of 8–12, 16–24 and 32–64; Quick targets 800–1,600 words and Deep 6,000 or more. Discovery now requires a current qualification receipt before final handoff.
- Clarify academic methods and citation scope in English guidance; align objective checks, user documentation, map and routing with the staged workflow.
- Use a single supplied source directly when revising an existing skill or guideline, skipping Browse Skills and broader source discovery unless requested.
- Run Create Docs during every Agent Stack release so user documentation reflects the released capabilities and changes.
- Improve Create Docs guidance for user-focused prose, useful page navigation, workflows, references, and consistently formatted Nextra cards.
- Refresh the map by removing the duplicate Aesthetics Framework node, adding Visualise Data, Analyse Data, Cleanse Data, and Steal Data, combining Academics and Data, and switching to hand-drawn rendering.
- Route task questions through Ask User Question, using Think Harder first when context or evidence may resolve the issue and skipping it for direct user gates.

## [0.22.0] - 2026-10-28

### Added

- Add `created` dates before `updated` dates in reusable metadata blocks; authoring templates provide a date placeholder.

## [0.21.0] - 2026-10-28

### Added

- Add an experimental reference for planning, structuring, authoring, verifying, and maintaining technical documentation.

## [0.20.0] - 2026-10-28

### Added

- Add a shared aesthetics framework with reading paths, decision priorities, domain ownership, and evidence guidance.

### Changed

- **Breaking:** Research 2.0 uses Abstract, Introduction, Methods, Results, Discussion, Conclusion and References for both reports and literature reviews. Add a reader-aware argument plan, investigate consequential gaps through targeted supplementary searches during synthesis and drafting, and review explanatory flow. Older projects need [explicit migration](src/skills/research/references/cli.md#explicit-migration). Academic English guidance now develops context, questions, evidence and contribution in a connected progression, with qualifications introduced where they matter.

- Refocus the nine aesthetic references on their distinct responsibilities and link their shared decisions through the framework.

## [0.19.0] - 2026-10-28

### Changed

- **Breaking:** Research 2.0 uses Abstract, Introduction, Methods, Results, Discussion, Conclusion and References for both reports and literature reviews. Add a reader-aware argument plan, investigate consequential gaps through targeted supplementary searches during synthesis and drafting, and review explanatory flow. Older projects need [explicit migration](src/skills/research/references/cli.md#explicit-migration). Academic English guidance now develops context, questions, evidence and contribution in a connected progression, with qualifications introduced where they matter.

- Require components included in a push to be at least experimental, promoting explicitly shipped drafts and asking when draft inclusion is unclear.
- Promote all tracked draft skills, disciplines, routers, guides, and references to experimental for trial use.

## [0.18.0] - 2026-10-28

### Added

- Add an interaction design guide for task flows, controls, state, input, feedback, persistence, recovery, and evaluation.

## [0.17.2] - 2026-10-27

### Fixed

- Remove the stale Layout placeholder from the map after its scaffold was deleted.

## [0.17.1] - 2026-10-27

### Changed

- **Breaking:** Research 2.0 uses Abstract, Introduction, Methods, Results, Discussion, Conclusion and References for both reports and literature reviews. Add a reader-aware argument plan, investigate consequential gaps through targeted supplementary searches during synthesis and drafting, and review explanatory flow. Older projects need [explicit migration](src/skills/research/references/cli.md#explicit-migration). Academic English guidance now develops context, questions, evidence and contribution in a connected progression, with qualifications introduced where they matter.

- Move the Wireframes reference to `guidelines/wireframes/reference.md`.

## [0.17.0] - 2026-10-27

### Added

- Add a startup playbook outline from idea through market research, strategy, design system, and voice profile.

## [0.16.1] - 2026-10-27

### Fixed

- Mark the optional Creative Moves reference as a dotted, non-directional map link.

## [0.16.0] - 2026-10-27

### Added

- Add substantive composition, wireframe, haptics, and motion references with supporting composition diagrams.

### Changed

- **Breaking:** Research 2.0 uses Abstract, Introduction, Methods, Results, Discussion, Conclusion and References for both reports and literature reviews. Add a reader-aware argument plan, investigate consequential gaps through targeted supplementary searches during synthesis and drafting, and review explanatory flow. Older projects need [explicit migration](src/skills/research/references/cli.md#explicit-migration). Academic English guidance now develops context, questions, evidence and contribution in a connected progression, with qualifications introduced where they matter.

- Refresh the map to show the completed aesthetic references and remove the empty Interface placeholder.

## [0.15.0] - 2026-10-27

### Changed

- **Breaking:** Research 2.0 uses Abstract, Introduction, Methods, Results, Discussion, Conclusion and References for both reports and literature reviews. Add a reader-aware argument plan, investigate consequential gaps through targeted supplementary searches during synthesis and drafting, and review explanatory flow. Older projects need [explicit migration](src/skills/research/references/cli.md#explicit-migration). Academic English guidance now develops context, questions, evidence and contribution in a connected progression, with qualifications introduced where they matter.

- Require each non-empty Agent Stack commit to include its own sequential stack version increment and component inventory snapshot.

## [0.14.0] - 2026-10-27

### Added

- Add Show Me Your Work, a discipline for evidence-linked decision logs and handoffs.

### Changed

- **Breaking:** Research 2.0 uses Abstract, Introduction, Methods, Results, Discussion, Conclusion and References for both reports and literature reviews. Add a reader-aware argument plan, investigate consequential gaps through targeted supplementary searches during synthesis and drafting, and review explanatory flow. Older projects need [explicit migration](src/skills/research/references/cli.md#explicit-migration). Academic English guidance now develops context, questions, evidence and contribution in a connected progression, with qualifications introduced where they matter.

- **Breaking:** Move disciplines under `skills/<name>/` while preserving `type: discipline`, and move each authoring template beside the skill that uses it. Update references that use the former paths.
- Restructure the stack map and discovery catalog to show the new capability layout, grouped relationships, and planned resources distinctly.
- Ship now separates independently reviewable themes into ordered commits and puts shared release metadata in a final record commit.

## [0.13.0] - 2026-10-27

### Added

- Add a draft sound design guide covering hearing, emotion, musical structure, sound construction, production, and product audio.

## [0.12.0] - 2026-10-27

### Changed

- **Breaking:** Research 2.0 uses Abstract, Introduction, Methods, Results, Discussion, Conclusion and References for both reports and literature reviews. Add a reader-aware argument plan, investigate consequential gaps through targeted supplementary searches during synthesis and drafting, and review explanatory flow. Older projects need [explicit migration](src/skills/research/references/cli.md#explicit-migration). Academic English guidance now develops context, questions, evidence and contribution in a connected progression, with qualifications introduced where they matter.

- Promote `convert-colour` and `check-colour-contrast` to stable `1.0.0` disciplines after conversion and contrast results matched their verification references.

## [0.11.0] - 2026-10-27

### Added

- Add `convert-colour`, a standalone mathematical converter for HEX, RGB, HSL, HSV, CMYK, Lab, LCh, and Display P3 values.
- Add `check-colour-contrast`, a standalone RGB/HEX/HSL contrast calculator with WCAG 2.2 AA and AAA guidance for normal and large text and non-text interface components.

## [0.10.0] - 2026-10-27

### Added

- Add comprehensive colour guidance covering perception, history, language and culture, descriptive vocabulary, colour theory, formats and conversion, composition, palettes, meaning and psychology, accessibility, interface systems, data visualisation, and colour-managed production, with worked examples and troubleshooting.

## [0.9.0] - 2026-10-27

### Added

- Add comprehensive accessibility guidance covering disability and assistive technology, EU legal obligations, visual and interaction design, content and media, documents, native platforms, design systems, testing, procurement, and governance, with worked examples and all 55 WCAG 2.2 Level A and AA criteria.

## [0.8.0] - 2026-10-27

### Added

- Add comprehensive iconography guidance covering metaphors, icon and family construction, optical correction, composition, accessible application, localization, semantic systems, implementation, production, testing, and governance, with a vector construction plate and runnable web examples.

## [0.7.0] - 2026-10-27

### Added

- Add comprehensive typography guidance covering letter construction, optical correction, spacing, font families, composition, semantic systems, accessible implementation, multilingual use, and production.

## [0.6.0] - 2026-10-27

### Added

- Add a local Markdown collection of Apple Human Interface Guidelines articles, organized by topic with links between included pages.

## [0.5.0] - 2026-10-27

### Added

- Establish a root changelog that records notable changes in versioned sections.

### Changed

- **Breaking:** Research 2.0 uses Abstract, Introduction, Methods, Results, Discussion, Conclusion and References for both reports and literature reviews. Add a reader-aware argument plan, investigate consequential gaps through targeted supplementary searches during synthesis and drafting, and review explanatory flow. Older projects need [explicit migration](src/skills/research/references/cli.md#explicit-migration). Academic English guidance now develops context, questions, evidence and contribution in a connected progression, with qualifications introduced where they matter.

- Route every Ship request through Update Changelog to assess verified changes and record only notable user-facing outcomes.

## [0.4.1] - 2026-10-27

### Changed

- **Breaking:** Research 2.0 uses Abstract, Introduction, Methods, Results, Discussion, Conclusion and References for both reports and literature reviews. Add a reader-aware argument plan, investigate consequential gaps through targeted supplementary searches during synthesis and drafting, and review explanatory flow. Older projects need [explicit migration](src/skills/research/references/cli.md#explicit-migration). Academic English guidance now develops context, questions, evidence and contribution in a connected progression, with qualifications introduced where they matter.

- Expand Mind Wandering with research notes on attention, incubation, analogy, prompts, and evaluating creative work, with evidence limits made explicit.

## [0.4.0] - 2026-10-27

### Added

- Add Mind Wandering, a structured creative exploration discipline for loosening familiar approaches, trying new representations, and returning to develop useful possibilities.

## [0.3.0] - 2026-10-27

### Added

- Add Compose Voice Profile, a workflow for building reusable brand or author voice profiles from user direction and supporting evidence.

## [0.2.0] - 2026-10-26

### Added

- Provide reusable workflows for writing, translation, skill authoring, academic research, source inspection, and portable shipping.
- Add shared disciplines for clarification, decision-making, pre-mortems, changelog maintenance, resource-map upkeep, research-literature discovery, and objective skill checks.
- Establish English, Dutch, French, and German writing guidance, coding references, Git practices, Mermaid conventions, changelog standards, and versioning guidance.
- Add the stack map, routing catalog, reusable templates, and lifecycle inventory that help maintainers discover and coordinate the stack's capabilities.
