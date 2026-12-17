# Generated installation reference

Generated from `src/catalog.yaml`. Commands target the experimental and stable shipping catalog; local previews use paths under `dist/preview/skills`.

```sh
npx skills add josuamittels/agent-stack --skill '*' -a codex
npx skills add josuamittels/agent-stack --skill '*' -a claude-code
```

Use `-g` for a user-wide installation. Project scope is the default.

## animate-svg

Status: eligible experimental candidate.

Animate an existing SVG logo, symbol, icon, or illustration in a requested style. Use for seamless loops, one-shot reveals, and motion refinements to supplied SVG artwork.

`npx skills add josuamittels/agent-stack --skill animate-svg ask-user-question spawn-evals think-harder write -a codex`

Bundled dependencies: ask-user-question, spawn-evals, think-harder, write.

Requirements: SVG renderer for playback review and Python >=3.10 for structural checks; Node.js >=22.20 for JavaScript helpers when present; Python >=3.10 for Python helpers when present.

## answer-interview

Status: eligible stable candidate.

Draft concise, evidence-backed answers to job application and interview questions from career context and a target job description, respecting exact word or character limits.

`npx skills add josuamittels/agent-stack --skill answer-interview ask-user-question compose-career-profile compose-voice-profile draft-cover-letter interrogate mind-wandering research research-literature research-web spawn-evals think-deeper think-harder write -a codex`

Bundled dependencies: ask-user-question, compose-career-profile, compose-voice-profile, draft-cover-letter, interrogate, mind-wandering, research, research-literature, research-web, spawn-evals, think-deeper, think-harder, write.

Requirements: Node.js >=22.20 for JavaScript helpers when present; Python >=3.10 for Python helpers when present; ReportLab, pypdf and pypdfium2 for PDF generation and QA; Python >=3.10; source material access through available host tools; Host subagent tools for isolated librarian and sherlock workers; documented inline fallback when unavailable; Pandoc for file exports; host-bundled LibreOffice for PDF; pypdf for PDF font and geometry verification; EB Garamond fonts available to the PDF converter; web/API access for retrieval; optional OPENALEX_API_KEY; Web search and page-reading tools.

## ask-user-question

Status: eligible stable candidate.

Prepare, deliver, and interpret any task question for the user, including direct permission gates. Use Think Harder first only when context, evidence, or a reasonable default might resolve the gap.

`npx skills add josuamittels/agent-stack --skill ask-user-question think-harder write -a codex`

Bundled dependencies: think-harder, write.

Requirements: Node.js >=22.20 for JavaScript helpers when present; Python >=3.10 for Python helpers when present.

## audit-accessibility

Status: eligible experimental candidate.

Audit a supplied interface, design, infographic, document, or media artifact against applicable accessibility standards. Fill a modular report.md with evidenced criterion outcomes, transparent scores, and prioritized remediation and verification actions.

`npx skills add josuamittels/agent-stack --skill ask-user-question audit-accessibility check-colour-contrast record-evidence spawn-evals think-harder write -a codex`

Bundled dependencies: ask-user-question, check-colour-contrast, record-evidence, spawn-evals, think-harder, write.

Requirements: Node.js >=22.20 for JavaScript helpers when present; Python >=3.10 for Python helpers when present; Artifact inspection tools appropriate to the supplied medium; interactive and assistive-technology evidence when available; Python >=3.10 for standalone checks; Browser, app viewer or supplied screen evidence.

## audit-design

Status: eligible experimental candidate.

Coordinate a design audit through Audit UX and its accessibility sub-audit, then add a deep aesthetic critique of intent, composition, coherence, craft, expression, and restraint. Return linked reports and one prioritized improvement plan for the supplied design.

`npx skills add josuamittels/agent-stack --skill ask-user-question audit-accessibility audit-design audit-ux browse-skills check-colour-contrast create-guidelines create-skill mind-wandering pre-mortem record-evidence research-web spawn-evals think-deeper think-harder write -a codex`

Bundled dependencies: ask-user-question, audit-accessibility, audit-ux, browse-skills, check-colour-contrast, create-guidelines, create-skill, mind-wandering, pre-mortem, record-evidence, research-web, spawn-evals, think-deeper, think-harder, write.

Requirements: Node.js >=22.20 for JavaScript helpers when present; Python >=3.10 for Python helpers when present; Artifact inspection tools appropriate to the supplied medium; interactive and assistive-technology evidence when available; Python >=3.10 for standalone checks; Browser, app viewer or supplied screen evidence; Web search and page-reading tools.

## audit-ux

Status: eligible experimental candidate.

Audit how well a supplied design, interface, or information artifact serves its users' jobs, needs, expectations, and tasks. Clarify unresolved customer context, include an accessibility sub-audit, and fill a modular UX report with evidence, prioritized improvements, and validation actions.

`npx skills add josuamittels/agent-stack --skill ask-user-question audit-accessibility audit-ux check-colour-contrast record-evidence spawn-evals think-harder write -a codex`

Bundled dependencies: ask-user-question, audit-accessibility, check-colour-contrast, record-evidence, spawn-evals, think-harder, write.

Requirements: Node.js >=22.20 for JavaScript helpers when present; Python >=3.10 for Python helpers when present; Artifact inspection tools appropriate to the supplied medium; interactive and assistive-technology evidence when available; Python >=3.10 for standalone checks; Browser, app viewer or supplied screen evidence.

## browse-skills

Status: eligible stable candidate.

Find and inspect related public skills for inspiration through GetEdge and original source repositories. Use when in need of comparable methods, skills, agent orchestration, conventions, or failure-handling approaches.

`npx skills add josuamittels/agent-stack --skill ask-user-question browse-skills mind-wandering research-web think-deeper think-harder write -a codex`

Bundled dependencies: ask-user-question, mind-wandering, research-web, think-deeper, think-harder, write.

Requirements: Node.js >=22.20 for JavaScript helpers when present; Python >=3.10 for Python helpers when present; Web search and page-reading tools.

## build

Status: eligible experimental candidate.

Implement, repair, and refactor software, apps, and interfaces with project-aware structure, comment-free code, risk-based tests, rendered UI inspection, and independent subagent review. Use when working software or code changes are the requested outcome.

`npx skills add josuamittels/agent-stack --skill ask-user-question audit-accessibility audit-design audit-ux browse-skills build check-colour-contrast create-docs create-guidelines create-skill design mind-wandering pre-mortem record-evidence research-web ship skill-issue spawn-evals think-deeper think-harder translate update-changelog write -a codex`

Bundled dependencies: ask-user-question, audit-accessibility, audit-design, audit-ux, browse-skills, check-colour-contrast, create-docs, create-guidelines, create-skill, design, mind-wandering, pre-mortem, record-evidence, release-agent-stack, research-web, ship, skill-issue, spawn-evals, think-deeper, think-harder, translate, update-changelog, update-map, update-router, write.

Requirements: Node.js >=22.20 for JavaScript helpers when present; Python >=3.10 for Python helpers when present; Artifact inspection tools appropriate to the supplied medium; interactive and assistive-technology evidence when available; Python >=3.10 for objective Python source checks; Project language toolchain and declared checks; Browser or platform runtime for interface verification; Subagent support for independent review when permitted; Repository and design artifact inspection tools; Browser or platform viewer for rendered evidence when available; Python >=3.10 for standalone checks; Browser, app viewer or supplied screen evidence; Web search and page-reading tools.

## build-game

Status: eligible experimental candidate.

Build, extend or repair a playable game or mod from a concept, design document, assets or existing project. Use for game implementation, engine selection, gameplay tests and runtime verification.

`npx skills add josuamittels/agent-stack --skill ask-user-question audit-accessibility audit-design audit-ux browse-skills build build-game check-colour-contrast create-docs create-guidelines create-skill design design-game mind-wandering pre-mortem record-evidence research-web ship skill-issue spawn-evals think-deeper think-harder translate update-changelog write -a codex`

Bundled dependencies: ask-user-question, audit-accessibility, audit-design, audit-ux, browse-skills, build, check-colour-contrast, create-docs, create-guidelines, create-skill, design, design-game, mind-wandering, pre-mortem, record-evidence, release-agent-stack, research-web, ship, skill-issue, spawn-evals, think-deeper, think-harder, translate, update-changelog, update-map, update-router, write.

Requirements: Node.js >=22.20 for JavaScript helpers when present; Python >=3.10 for Python helpers when present; Artifact inspection tools appropriate to the supplied medium; interactive and assistive-technology evidence when available; Python >=3.10 for objective Python source checks; Project language toolchain and declared checks; Browser or platform runtime for interface verification; Subagent support for independent review when permitted; Project toolchain and target runtime for gameplay verification; Repository and design artifact inspection tools; Browser or platform viewer for rendered evidence when available; Read access to supplied context and a writable Markdown destination; Python >=3.10 for standalone checks; Browser, app viewer or supplied screen evidence; Web search and page-reading tools.

## build-minecraft-mod

Status: eligible experimental candidate.

Build, extend, port or repair a Minecraft Java Edition mod. Coordinate Build Game and Minecraft texture generation, then verify the packaged JAR on the requested Minecraft version, loader and sides.

`npx skills add josuamittels/agent-stack --skill ask-user-question audit-accessibility audit-design audit-ux browse-skills build build-game build-minecraft-mod check-colour-contrast create-docs create-guidelines create-minecraft-textures-spec create-skill design design-game design-minecraft-mod generate-minecraft-textures mind-wandering pre-mortem record-evidence research-web ship skill-issue spawn-evals think-deeper think-harder translate update-changelog write -a codex`

Bundled dependencies: ask-user-question, audit-accessibility, audit-design, audit-ux, browse-skills, build, build-game, check-colour-contrast, create-docs, create-guidelines, create-minecraft-textures-spec, create-skill, design, design-game, design-minecraft-mod, generate-minecraft-textures, mind-wandering, pre-mortem, record-evidence, release-agent-stack, research-web, ship, skill-issue, spawn-evals, think-deeper, think-harder, translate, update-changelog, update-map, update-router, write.

Requirements: Node.js >=22.20 for JavaScript helpers when present; Python >=3.10 for Python helpers when present; Artifact inspection tools appropriate to the supplied medium; interactive and assistive-technology evidence when available; Python >=3.10 for objective Python source checks; Project language toolchain and declared checks; Browser or platform runtime for interface verification; Subagent support for independent review when permitted; Project toolchain and target runtime for gameplay verification; Compatible JDK and mod toolchain; Minecraft test instances; Python >=3.10 for validation; Archive inspection and image decoding for project assets; Python >=3.10 for objective checks; Repository and design artifact inspection tools; Browser or platform viewer for rendered evidence when available; Read access to supplied context and a writable Markdown destination; Image inspection and raster editing or generation; Pillow >=10.1 for GUI and decorated surface checks and previews; Python >=3.10 for standalone checks; Browser, app viewer or supplied screen evidence; Web search and page-reading tools.

## check-colour-contrast

Status: eligible stable candidate.

Calculate the WCAG contrast ratio for two opaque hex, RGB, or HSL colors and interpret the result.

`npx skills add josuamittels/agent-stack --skill ask-user-question check-colour-contrast think-harder write -a codex`

Bundled dependencies: ask-user-question, think-harder, write.

Requirements: Node.js >=22.20 for JavaScript helpers when present; Python >=3.10 for Python helpers when present.

## compose-career-profile

Status: eligible stable candidate.

Build a detailed, evidence-grounded career profile from a person's documents and staged interview answers. Use as reusable context for applications and career materials.

`npx skills add josuamittels/agent-stack --skill ask-user-question compose-career-profile think-harder write -a codex`

Bundled dependencies: ask-user-question, think-harder, write.

Requirements: Node.js >=22.20 for JavaScript helpers when present; Python >=3.10 for Python helpers when present.

## compose-voice-profile

Status: eligible stable candidate.

Compose a detailed, evidence-backed brand or author voice profile from user direction, research, guides, writing samples, visual references, and market context. Use when the user wants a reusable voice profile or tone-of-voice guide.

`npx skills add josuamittels/agent-stack --skill ask-user-question compose-voice-profile interrogate mind-wandering research research-literature research-web spawn-evals think-deeper think-harder write -a codex`

Bundled dependencies: ask-user-question, interrogate, mind-wandering, research, research-literature, research-web, spawn-evals, think-deeper, think-harder, write.

Requirements: Node.js >=22.20 for JavaScript helpers when present; Python >=3.10 for Python helpers when present; Python >=3.10; source material access through available host tools; Host subagent tools for isolated librarian and sherlock workers; documented inline fallback when unavailable; Pandoc for file exports; host-bundled LibreOffice for PDF; pypdf for PDF font and geometry verification; EB Garamond fonts available to the PDF converter; web/API access for retrieval; optional OPENALEX_API_KEY; Web search and page-reading tools.

## convert-colour

Status: eligible stable candidate.

Convert a color value between hex, RGB, HSL, HSV, CMYK, Lab, LCH, and Display P3 with the standalone script.

`npx skills add josuamittels/agent-stack --skill ask-user-question convert-colour think-harder write -a codex`

Bundled dependencies: ask-user-question, think-harder, write.

Requirements: Node.js >=22.20 for JavaScript helpers when present; Python >=3.10 for Python helpers when present.

## create-branding-guide

Status: eligible experimental candidate.

Extract a brand's visual identity, voice and behavior from a website or existing guidelines into a Markdown brand guide and a linked voice profile for Design, Build and design systems.

`npx skills add josuamittels/agent-stack --skill ask-user-question compose-voice-profile create-branding-guide interrogate mind-wandering research research-literature research-web spawn-evals think-deeper think-harder write -a codex`

Bundled dependencies: ask-user-question, compose-voice-profile, interrogate, mind-wandering, research, research-literature, research-web, spawn-evals, think-deeper, think-harder, write.

Requirements: Node.js >=22.20 for JavaScript helpers when present; Python >=3.10 for Python helpers when present; Access to brand materials or a website; Python >=3.10 for objective checks; Python >=3.10; source material access through available host tools; Host subagent tools for isolated librarian and sherlock workers; documented inline fallback when unavailable; Pandoc for file exports; host-bundled LibreOffice for PDF; pypdf for PDF font and geometry verification; EB Garamond fonts available to the PDF converter; web/API access for retrieval; optional OPENALEX_API_KEY; Web search and page-reading tools.

## create-cv

Status: eligible stable candidate.

Create evidence-backed, role-tailored CV content and a PDF in a defined EB Garamond layout from a professional career profile and target.

`npx skills add josuamittels/agent-stack --skill ask-user-question compose-career-profile create-cv spawn-evals think-harder write -a codex`

Bundled dependencies: ask-user-question, compose-career-profile, spawn-evals, think-harder, write.

Requirements: Node.js >=22.20 for JavaScript helpers when present; Python >=3.10 for Python helpers when present; Python >=3.10; python-docx, Pillow, pypdf, and pypdfium2; LibreOffice or soffice for PDF export.

## create-docs

Status: eligible experimental candidate.

Create evidence-grounded documentation in root/docs for people who use a repository's product or resources. Explain its structure, components, and supported use; do not default to contributor or maintainer manuals.

`npx skills add josuamittels/agent-stack --skill ask-user-question browse-skills create-docs create-guidelines create-skill mind-wandering pre-mortem research-web spawn-evals think-deeper think-harder write -a codex`

Bundled dependencies: ask-user-question, browse-skills, create-guidelines, create-skill, mind-wandering, pre-mortem, research-web, spawn-evals, think-deeper, think-harder, write.

Requirements: Node.js >=22.20 for JavaScript helpers when present; Python >=3.10 for Python helpers when present; Web search and page-reading tools.

## create-guidelines

Status: eligible experimental candidate.

Create or revise reusable guideline documents. Use to define domain standards, conventions, tool usage, or best practices, or to repair a guideline defect found while evaluating a skill.

`npx skills add josuamittels/agent-stack --skill ask-user-question browse-skills create-guidelines create-skill mind-wandering pre-mortem research-web spawn-evals think-deeper think-harder write -a codex`

Bundled dependencies: ask-user-question, browse-skills, create-skill, mind-wandering, pre-mortem, research-web, spawn-evals, think-deeper, think-harder, write.

Requirements: Node.js >=22.20 for JavaScript helpers when present; Python >=3.10 for Python helpers when present; Web search and page-reading tools.

## create-minecraft-textures-spec

Status: eligible stable candidate.

Inspect Minecraft projects, mods and resource packs to produce an ordered JSON texture specification for generation, including exact paths, dimensions, consumers and dependencies.

`npx skills add josuamittels/agent-stack --skill ask-user-question create-minecraft-textures-spec spawn-evals think-harder write -a codex`

Bundled dependencies: ask-user-question, spawn-evals, think-harder, write.

Requirements: Node.js >=22.20 for JavaScript helpers when present; Python >=3.10 for Python helpers when present; Archive inspection and image decoding for project assets; Python >=3.10 for objective checks.

## create-skill

Status: eligible experimental candidate.

Create new skills and disciplines, or propose and implement approved improvements to existing ones in the agent stack. Prepare objective checks only when a skill has meaningful script-verifiable criteria.

`npx skills add josuamittels/agent-stack --skill ask-user-question browse-skills create-guidelines create-skill mind-wandering pre-mortem research-web spawn-evals think-deeper think-harder write -a codex`

Bundled dependencies: ask-user-question, browse-skills, create-guidelines, mind-wandering, pre-mortem, research-web, spawn-evals, think-deeper, think-harder, write.

Requirements: Node.js >=22.20 for JavaScript helpers when present; Python >=3.10 for Python helpers when present; Web search and page-reading tools.

## design

Status: eligible experimental candidate.

Plan visual UI/UX for a new feature, product, or redesign in its repository and design system. Resolve structure, aesthetics, interactions, content, and states into an implementable handoff before Build changes the interface.

`npx skills add josuamittels/agent-stack --skill ask-user-question audit-accessibility audit-design audit-ux browse-skills check-colour-contrast create-guidelines create-skill design mind-wandering pre-mortem record-evidence research-web spawn-evals think-deeper think-harder translate write -a codex`

Bundled dependencies: ask-user-question, audit-accessibility, audit-design, audit-ux, browse-skills, check-colour-contrast, create-guidelines, create-skill, mind-wandering, pre-mortem, record-evidence, research-web, spawn-evals, think-deeper, think-harder, translate, write.

Requirements: Node.js >=22.20 for JavaScript helpers when present; Python >=3.10 for Python helpers when present; Artifact inspection tools appropriate to the supplied medium; interactive and assistive-technology evidence when available; Repository and design artifact inspection tools; Browser or platform viewer for rendered evidence when available; Python >=3.10 for standalone checks; Browser, app viewer or supplied screen evidence; Web search and page-reading tools.

## design-game

Status: eligible experimental candidate.

Plan the player experience, story, mechanics, progression, content and balance for a new game, an existing game or a mod. Use for a Markdown game design document before implementation.

`npx skills add josuamittels/agent-stack --skill ask-user-question design-game mind-wandering pre-mortem think-deeper think-harder write -a codex`

Bundled dependencies: ask-user-question, mind-wandering, pre-mortem, think-deeper, think-harder, write.

Requirements: Node.js >=22.20 for JavaScript helpers when present; Python >=3.10 for Python helpers when present; Read access to supplied context and a writable Markdown destination.

## design-minecraft-mod

Status: eligible experimental candidate.

Design a Minecraft Java Edition mod or feature for vanilla play or an existing modpack. Give Design Game the target game, progression, integration and balance context and return its Markdown game design document.

`npx skills add josuamittels/agent-stack --skill ask-user-question design-game design-minecraft-mod mind-wandering pre-mortem think-deeper think-harder write -a codex`

Bundled dependencies: ask-user-question, design-game, mind-wandering, pre-mortem, think-deeper, think-harder, write.

Requirements: Node.js >=22.20 for JavaScript helpers when present; Python >=3.10 for Python helpers when present; Read access to supplied context and a writable Markdown destination.

## discover-branding

Status: eligible experimental candidate.

Co-create a new brand from scratch through founder dialogue, market research and contrasting visual and verbal directions. Choose a direction together and turn it into BRAND.md.

`npx skills add josuamittels/agent-stack --skill ask-user-question compose-voice-profile create-branding-guide discover-branding interrogate mind-wandering pre-mortem research research-literature research-market research-web spawn-evals think-deeper think-harder write -a codex`

Bundled dependencies: ask-user-question, compose-voice-profile, create-branding-guide, interrogate, mind-wandering, pre-mortem, research, research-literature, research-market, research-web, spawn-evals, think-deeper, think-harder, write.

Requirements: Node.js >=22.20 for JavaScript helpers when present; Python >=3.10 for Python helpers when present; Access to brand materials or a website; Python >=3.10 for objective checks; User input or delegated decisions; Web access for new market research; Python >=3.10; source material access through available host tools; Host subagent tools for isolated librarian and sherlock workers; documented inline fallback when unavailable; Pandoc for file exports; host-bundled LibreOffice for PDF; pypdf for PDF font and geometry verification; EB Garamond fonts available to the PDF converter; web/API access for retrieval; optional OPENALEX_API_KEY; Web search and access to original sources; Python >=3.10 for coverage checks; Web search and page-reading tools.

## draft-cover-letter

Status: eligible stable candidate.

Draft or revise a role-specific cover letter from a career profile and job details, in chat or as a designed PDF.

`npx skills add josuamittels/agent-stack --skill ask-user-question compose-career-profile compose-voice-profile draft-cover-letter interrogate mind-wandering research research-literature research-web spawn-evals think-deeper think-harder write -a codex`

Bundled dependencies: ask-user-question, compose-career-profile, compose-voice-profile, interrogate, mind-wandering, research, research-literature, research-web, spawn-evals, think-deeper, think-harder, write.

Requirements: Node.js >=22.20 for JavaScript helpers when present; Python >=3.10 for Python helpers when present; ReportLab, pypdf and pypdfium2 for PDF generation and QA; Python >=3.10; source material access through available host tools; Host subagent tools for isolated librarian and sherlock workers; documented inline fallback when unavailable; Pandoc for file exports; host-bundled LibreOffice for PDF; pypdf for PDF font and geometry verification; EB Garamond fonts available to the PDF converter; web/API access for retrieval; optional OPENALEX_API_KEY; Web search and page-reading tools.

## generate-historic-portrait

Status: eligible stable candidate.

Turn a supplied painting, statue, bust, or historical photograph into a photorealistic headshot of the depicted person. Use for source-grounded historical portrait reconstruction and reconstruction prompts.

`npx skills add josuamittels/agent-stack --skill ask-user-question generate-historic-portrait spawn-evals think-harder write -a codex`

Bundled dependencies: ask-user-question, spawn-evals, think-harder, write.

Requirements: Node.js >=22.20 for JavaScript helpers when present; Python >=3.10 for Python helpers when present; Image inspection and reference-capable image generation for a rendered portrait; Python >=3.10 for the aspect-ratio check.

## generate-minecraft-skin

Status: eligible experimental candidate.

Turn an idea, character description, picture or existing skin into an importable Minecraft player skin PNG for a specific edition, model and layer choice.

`npx skills add josuamittels/agent-stack --skill ask-user-question generate-minecraft-skin spawn-evals think-harder write -a codex`

Bundled dependencies: ask-user-question, spawn-evals, think-harder, write.

Requirements: Node.js >=22.20 for JavaScript helpers when present; Python >=3.10 for Python helpers when present; Pixel editing and image inspection; Python >=3.10 with Pillow >=10.1 and FreeType for 3D previews and objective checks.

## generate-minecraft-textures

Status: eligible stable candidate.

Create a Minecraft resource pack from an art brief, extend or modify an existing pack in its own style, or generate a single game-ready texture for a user or calling skill.

`npx skills add josuamittels/agent-stack --skill ask-user-question audit-accessibility audit-design audit-ux browse-skills check-colour-contrast create-guidelines create-minecraft-textures-spec create-skill design generate-minecraft-textures mind-wandering pre-mortem record-evidence research-web spawn-evals think-deeper think-harder translate write -a codex`

Bundled dependencies: ask-user-question, audit-accessibility, audit-design, audit-ux, browse-skills, check-colour-contrast, create-guidelines, create-minecraft-textures-spec, create-skill, design, mind-wandering, pre-mortem, record-evidence, research-web, spawn-evals, think-deeper, think-harder, translate, write.

Requirements: Node.js >=22.20 for JavaScript helpers when present; Python >=3.10 for Python helpers when present; Artifact inspection tools appropriate to the supplied medium; interactive and assistive-technology evidence when available; Archive inspection and image decoding for project assets; Python >=3.10 for objective checks; Repository and design artifact inspection tools; Browser or platform viewer for rendered evidence when available; Image inspection and raster editing or generation; Pillow >=10.1 for GUI and decorated surface checks and previews; Python >=3.10 for standalone checks; Browser, app viewer or supplied screen evidence; Web search and page-reading tools.

## index-minecraft-modpack

Status: eligible stable candidate.

Inspect an installed Minecraft instance and its mods, verify online references against local builds, and write a Markdown developer reference for extending or integrating with the pack.

`npx skills add josuamittels/agent-stack --skill ask-user-question index-minecraft-modpack spawn-evals think-harder write -a codex`

Bundled dependencies: ask-user-question, spawn-evals, think-harder, write.

Requirements: Node.js >=22.20 for JavaScript helpers when present; Python >=3.10 for Python helpers when present; Read access to the instance, archive inspection and web research; Matching source or a trusted decompiler, bytecode tools and private local storage; Python >=3.10 for objective checks.

## interrogate

Status: eligible experimental candidate.

Turn a supplied source and research questions into a substantial, critically appraised Markdown evidence dossier with stable item citations, original locators, access limits and question coverage. Use before research synthesis or to revisit a source for new questions.

`npx skills add josuamittels/agent-stack --skill ask-user-question interrogate spawn-evals think-harder write -a codex`

Bundled dependencies: ask-user-question, spawn-evals, think-harder, write.

Requirements: Node.js >=22.20 for JavaScript helpers when present; Python >=3.10 for Python helpers when present; Python >=3.10; source material access through available host tools.

## mind-wandering

Status: eligible experimental candidate.

Open creative possibilities through playful association, reframing, changes of representation, and deliberate return. Use to explore unfamiliar directions, escape fixation, or develop an unusual idea while preserving the task's intent.

`npx skills add josuamittels/agent-stack --skill ask-user-question mind-wandering think-deeper think-harder write -a codex`

Bundled dependencies: ask-user-question, think-deeper, think-harder, write.

Requirements: Node.js >=22.20 for JavaScript helpers when present; Python >=3.10 for Python helpers when present.

## pre-mortem

Status: eligible experimental candidate.

Find concrete failure paths in an adjustable, consequential plan before commitment by imagining it has failed and working backward.

`npx skills add josuamittels/agent-stack --skill ask-user-question pre-mortem think-harder write -a codex`

Bundled dependencies: ask-user-question, think-harder, write.

Requirements: Node.js >=22.20 for JavaScript helpers when present; Python >=3.10 for Python helpers when present.

## productise

Status: eligible experimental candidate.

Coordinate an idea through Shape Product and Tech Spec, present an executive decision summary and final implementation plan, obtain explicit user approval, then use Build to implement and verify the approved scope.

`npx skills add josuamittels/agent-stack --skill ask-user-question audit-accessibility audit-design audit-ux browse-skills build check-colour-contrast create-docs create-guidelines create-skill design mind-wandering pre-mortem productise record-evidence research-web shape-product ship skill-issue spawn-evals tech-spec think-deeper think-harder translate update-changelog write -a codex`

Bundled dependencies: ask-user-question, audit-accessibility, audit-design, audit-ux, browse-skills, build, check-colour-contrast, create-docs, create-guidelines, create-skill, design, mind-wandering, pre-mortem, record-evidence, release-agent-stack, research-web, shape-product, ship, skill-issue, spawn-evals, tech-spec, think-deeper, think-harder, translate, update-changelog, update-map, update-router, write.

Requirements: Node.js >=22.20 for JavaScript helpers when present; Python >=3.10 for Python helpers when present; Artifact inspection tools appropriate to the supplied medium; interactive and assistive-technology evidence when available; Python >=3.10 for objective Python source checks; Project language toolchain and declared checks; Browser or platform runtime for interface verification; Subagent support for independent review when permitted; Repository and design artifact inspection tools; Browser or platform viewer for rendered evidence when available; Explicit user approval of the concrete final plan before Build; Python >=3.10 for declared coordination checks; Python >=3.10 for standalone checks; Browser, app viewer or supplied screen evidence; Web search and page-reading tools; Read-only access to relevant product evidence when available; Python >=3.10 for structural plan checks; Read-only access to the relevant project and technical sources when available.

## quit-the-yap

Status: eligible experimental candidate.

Write concise, direct in-chat answers in English Absolute style while preserving the details needed for meaning and action.

`npx skills add josuamittels/agent-stack --skill ask-user-question quit-the-yap think-harder write -a codex`

Bundled dependencies: ask-user-question, think-harder, write.

Requirements: Node.js >=22.20 for JavaScript helpers when present; Python >=3.10 for Python helpers when present.

## record-evidence

Status: eligible experimental candidate.

Map an existing website, web app or native app in Markdown. Use for page inventories, screen connections, visual structure, interactions and product purpose.

`npx skills add josuamittels/agent-stack --skill ask-user-question record-evidence spawn-evals think-harder write -a codex`

Bundled dependencies: ask-user-question, spawn-evals, think-harder, write.

Requirements: Node.js >=22.20 for JavaScript helpers when present; Python >=3.10 for Python helpers when present; Python >=3.10 for standalone checks; Browser, app viewer or supplied screen evidence.

## refactor

Status: eligible experimental candidate.

Audit and refactor codebases and interacting component libraries. Plan code ownership, structure, duplication, legacy removal, and consistent implementation; migrate consumers in themed commits on refactor branches when requested.

`npx skills add josuamittels/agent-stack --skill ask-user-question audit-accessibility audit-design audit-ux browse-skills build check-colour-contrast create-docs create-guidelines create-skill design mind-wandering pre-mortem record-evidence refactor research-web ship show-me-your-work skill-issue spawn-evals think-deeper think-harder translate update-changelog write -a codex`

Bundled dependencies: ask-user-question, audit-accessibility, audit-design, audit-ux, browse-skills, build, check-colour-contrast, create-docs, create-guidelines, create-skill, design, mind-wandering, pre-mortem, record-evidence, release-agent-stack, research-web, ship, show-me-your-work, skill-issue, spawn-evals, think-deeper, think-harder, translate, update-changelog, update-map, update-router, write.

Requirements: Node.js >=22.20 for JavaScript helpers when present; Python >=3.10 for Python helpers when present; Artifact inspection tools appropriate to the supplied medium; interactive and assistive-technology evidence when available; Python >=3.10 for objective Python source checks; Project language toolchain and declared checks; Browser or platform runtime for interface verification; Subagent support for independent review when permitted; Repository and design artifact inspection tools; Browser or platform viewer for rendered evidence when available; Python >=3.10 for standalone checks; Browser, app viewer or supplied screen evidence; Python >=3.10 for objective migration dependency checks; Web search and page-reading tools.

## research

Status: eligible stable candidate.

Produce source-grounded research reports and literature reviews through repeatable stages, journal-filtered discovery, academic writing, deterministic citations, and Markdown or PDF output.

`npx skills add josuamittels/agent-stack --skill ask-user-question interrogate mind-wandering research research-literature research-web spawn-evals think-deeper think-harder write -a codex`

Bundled dependencies: ask-user-question, interrogate, mind-wandering, research-literature, research-web, spawn-evals, think-deeper, think-harder, write.

Requirements: Node.js >=22.20 for JavaScript helpers when present; Python >=3.10 for Python helpers when present; Python >=3.10; source material access through available host tools; Host subagent tools for isolated librarian and sherlock workers; documented inline fallback when unavailable; Pandoc for file exports; host-bundled LibreOffice for PDF; pypdf for PDF font and geometry verification; EB Garamond fonts available to the PDF converter; web/API access for retrieval; optional OPENALEX_API_KEY; Web search and page-reading tools.

## research-literature

Status: eligible stable candidate.

Search journal-filtered scholarly databases, cross-reference work identities and citation links, and return source-linked records, abstracts, and a caller-ready search receipt.

`npx skills add josuamittels/agent-stack --skill ask-user-question research-literature think-harder write -a codex`

Bundled dependencies: ask-user-question, think-harder, write.

Requirements: Node.js >=22.20 for JavaScript helpers when present; Python >=3.10 for Python helpers when present; Python >=3.10; web/API access for retrieval; optional OPENALEX_API_KEY.

## research-market

Status: eligible experimental candidate.

Build or refresh a comprehensive Markdown market study for strategy, covering demand, size, competitors, entry economics, scenarios and underserved segments.

`npx skills add josuamittels/agent-stack --skill ask-user-question interrogate mind-wandering pre-mortem research-market research-web spawn-evals think-deeper think-harder write -a codex`

Bundled dependencies: ask-user-question, interrogate, mind-wandering, pre-mortem, research-web, spawn-evals, think-deeper, think-harder, write.

Requirements: Node.js >=22.20 for JavaScript helpers when present; Python >=3.10 for Python helpers when present; Python >=3.10; source material access through available host tools; Web search and access to original sources; Python >=3.10 for coverage checks; Web search and page-reading tools.

## research-web

Status: eligible experimental candidate.

Investigate public web questions by opening results, tracing links to original evidence and searching again when gaps matter. Use for fact checks, comparisons and non-academic discovery.

`npx skills add josuamittels/agent-stack --skill ask-user-question mind-wandering research-web think-deeper think-harder write -a codex`

Bundled dependencies: ask-user-question, mind-wandering, think-deeper, think-harder, write.

Requirements: Node.js >=22.20 for JavaScript helpers when present; Python >=3.10 for Python helpers when present; Web search and page-reading tools.

## setup-agent-stack

Status: eligible stable candidate.

Configure global Codex or Claude Code instructions to route tasks through installed Agent Stack skills. Use after installation to enable automatic routing or refresh its existing setup.

`npx skills add josuamittels/agent-stack --skill ask-user-question setup-agent-stack skill-issue spawn-evals think-harder write -a codex`

Bundled dependencies: ask-user-question, skill-issue, spawn-evals, think-harder, write.

Requirements: Node.js >=22.20 for JavaScript helpers when present; Python >=3.10 for Python helpers when present; Node.js >=22.20; Python >=3.10 for objective checks; Installed public skill-issue entry for the selected host; Write access to the selected host's global instruction file.

## setup-career-stack

Status: eligible stable candidate.

Initialize a project workspace for managing job applications, career context, reusable CVs, and application materials. Use when setting up a fresh career application system or organizing a new job-search project.

`npx skills add josuamittels/agent-stack --skill answer-interview ask-user-question compose-career-profile compose-voice-profile create-cv draft-cover-letter interrogate mind-wandering research research-literature research-web setup-career-stack spawn-evals think-deeper think-harder write -a codex`

Bundled dependencies: answer-interview, ask-user-question, compose-career-profile, compose-voice-profile, create-cv, draft-cover-letter, interrogate, mind-wandering, research, research-literature, research-web, spawn-evals, think-deeper, think-harder, write.

Requirements: Node.js >=22.20 for JavaScript helpers when present; Python >=3.10 for Python helpers when present; Python >=3.10; python-docx, Pillow, pypdf, and pypdfium2; LibreOffice or soffice for PDF export; ReportLab, pypdf and pypdfium2 for PDF generation and QA; source material access through available host tools; Host subagent tools for isolated librarian and sherlock workers; documented inline fallback when unavailable; Pandoc for file exports; host-bundled LibreOffice for PDF; pypdf for PDF font and geometry verification; EB Garamond fonts available to the PDF converter; web/API access for retrieval; optional OPENALEX_API_KEY; Web search and page-reading tools; Python >=3.10 for CV generation and PDF export; CV-generation tools and dependencies documented by Create CV.

## shape-product

Status: eligible experimental candidate.

Turn an idea, feature request, business case, or unclear problem into an evidence-backed product direction and one actionable product brief. Challenge the framing, compare alternatives, and recommend investment, discovery, reframing, deferral, or no build.

`npx skills add josuamittels/agent-stack --skill ask-user-question audit-accessibility audit-ux check-colour-contrast mind-wandering pre-mortem record-evidence shape-product spawn-evals think-deeper think-harder write -a codex`

Bundled dependencies: ask-user-question, audit-accessibility, audit-ux, check-colour-contrast, mind-wandering, pre-mortem, record-evidence, spawn-evals, think-deeper, think-harder, write.

Requirements: Node.js >=22.20 for JavaScript helpers when present; Python >=3.10 for Python helpers when present; Artifact inspection tools appropriate to the supplied medium; interactive and assistive-technology evidence when available; Python >=3.10 for standalone checks; Browser, app viewer or supplied screen evidence; Read-only access to relevant product evidence when available.

## ship

Status: eligible experimental candidate.

Ship a reviewed change by following the target repository's release, changelog, test, and Git workflow. Use when asked to ship, release, push, or create or update a pull request.

`npx skills add josuamittels/agent-stack --skill ask-user-question browse-skills create-docs create-guidelines create-skill mind-wandering pre-mortem research-web ship skill-issue spawn-evals think-deeper think-harder update-changelog write -a codex`

Bundled dependencies: ask-user-question, browse-skills, create-docs, create-guidelines, create-skill, mind-wandering, pre-mortem, release-agent-stack, research-web, skill-issue, spawn-evals, think-deeper, think-harder, update-changelog, update-map, update-router, write.

Requirements: Node.js >=22.20 for JavaScript helpers when present; Python >=3.10 for Python helpers when present; Web search and page-reading tools.

## show-me-your-work

Status: eligible experimental candidate.

Keep an evidence-linked decision log for long-running, multi-phase, or unattended work, then audit it before handoff.

`npx skills add josuamittels/agent-stack --skill ask-user-question show-me-your-work think-harder write -a codex`

Bundled dependencies: ask-user-question, think-harder, write.

Requirements: Node.js >=22.20 for JavaScript helpers when present; Python >=3.10 for Python helpers when present.

## skill-issue

Status: eligible stable candidate.

Route an agent-stack request to an available skill, or a discipline for a small task or capability gap. Use at the start of a new task, when the requested outcome changes, or when deciding which stack capability fits.

`npx skills add josuamittels/agent-stack --skill ask-user-question skill-issue think-harder write -a codex`

Bundled dependencies: ask-user-question, think-harder, write.

Requirements: Node.js >=22.20 for JavaScript helpers when present; Python >=3.10 for Python helpers when present.

## spawn-evals

Status: eligible stable candidate.

Prepare and run deterministic, objective checks for completed skill outputs without qualitative assessment or agent delegation.

`npx skills add josuamittels/agent-stack --skill ask-user-question spawn-evals think-harder write -a codex`

Bundled dependencies: ask-user-question, think-harder, write.

Requirements: Node.js >=22.20 for JavaScript helpers when present; Python >=3.10 for Python helpers when present.

## squish

Status: eligible experimental candidate.

Simplify skills, guidelines, templates, and plans by removing unnecessary words, process, and context loading. Use for /squish, instruction detox, and de-bureaucratisation while preserving quality and readable English.

`npx skills add josuamittels/agent-stack --skill ask-user-question browse-skills create-guidelines create-skill mind-wandering pre-mortem research-web spawn-evals squish think-deeper think-harder write -a codex`

Bundled dependencies: ask-user-question, browse-skills, create-guidelines, create-skill, mind-wandering, pre-mortem, research-web, spawn-evals, think-deeper, think-harder, write.

Requirements: Node.js >=22.20 for JavaScript helpers when present; Python >=3.10 for Python helpers when present; Web search and page-reading tools; Python >=3.10; optional locally cached tiktoken encoding for text token counts.

## tech-spec

Status: eligible experimental candidate.

Translate a product pitch and shaped idea into a repository-aware technical specification and dependency-ordered implementation plan, covering behavior, design, architecture, data, operations, verification, and release.

`npx skills add josuamittels/agent-stack --skill ask-user-question audit-accessibility audit-design audit-ux browse-skills check-colour-contrast create-guidelines create-skill design mind-wandering pre-mortem record-evidence research-web spawn-evals tech-spec think-deeper think-harder translate write -a codex`

Bundled dependencies: ask-user-question, audit-accessibility, audit-design, audit-ux, browse-skills, check-colour-contrast, create-guidelines, create-skill, design, mind-wandering, pre-mortem, record-evidence, research-web, spawn-evals, think-deeper, think-harder, translate, write.

Requirements: Node.js >=22.20 for JavaScript helpers when present; Python >=3.10 for Python helpers when present; Artifact inspection tools appropriate to the supplied medium; interactive and assistive-technology evidence when available; Repository and design artifact inspection tools; Browser or platform viewer for rendered evidence when available; Python >=3.10 for standalone checks; Browser, app viewer or supplied screen evidence; Web search and page-reading tools; Python >=3.10 for structural plan checks; Read-only access to the relevant project and technical sources when available.

## think-deeper

Status: eligible stable candidate.

Deepen a substantive, well-scoped task with professional methods, primary inputs, suitable tools, and an independent check without enlarging its goal.

`npx skills add josuamittels/agent-stack --skill ask-user-question think-deeper think-harder write -a codex`

Bundled dependencies: ask-user-question, think-harder, write.

Requirements: Node.js >=22.20 for JavaScript helpers when present; Python >=3.10 for Python helpers when present.

## think-harder

Status: eligible stable candidate.

Resolve missing information and ambiguity from task context, relevant caller guidelines, evidence, and reasonable defaults.

`npx skills add josuamittels/agent-stack --skill ask-user-question think-harder write -a codex`

Bundled dependencies: ask-user-question, write.

Requirements: Node.js >=22.20 for JavaScript helpers when present; Python >=3.10 for Python helpers when present.

## translate

Status: eligible stable candidate.

Translate and localize human-facing text into a target language with fluent, culturally appropriate phrasing. Use for prose, product copy, documentation, and messages that should read naturally in their destination language while preserving the source's meaning, intent, and factual claims.

`npx skills add josuamittels/agent-stack --skill ask-user-question think-harder translate write -a codex`

Bundled dependencies: ask-user-question, think-harder, write.

Requirements: Node.js >=22.20 for JavaScript helpers when present; Python >=3.10 for Python helpers when present.

## update-changelog

Status: eligible stable candidate.

Create, update, or prepare a repository changelog from verified changes. Use when the user asks to record changes, maintain CHANGELOG.md, or prepare a changelog release section.

`npx skills add josuamittels/agent-stack --skill ask-user-question think-harder update-changelog write -a codex`

Bundled dependencies: ask-user-question, think-harder, write.

Requirements: Node.js >=22.20 for JavaScript helpers when present; Python >=3.10 for Python helpers when present.

## write

Status: eligible stable candidate.

Write, edit, and translate any prose people will read, including product interfaces, websites, documentation, articles, and messages. Apply when producing human-facing text, including within implementation tasks, to preserve meaning, fit the intended voice and audience, and remove formulaic AI phrasing.

`npx skills add josuamittels/agent-stack --skill ask-user-question think-harder write -a codex`

Bundled dependencies: ask-user-question, think-harder.

Requirements: Node.js >=22.20 for JavaScript helpers when present; Python >=3.10 for Python helpers when present.
