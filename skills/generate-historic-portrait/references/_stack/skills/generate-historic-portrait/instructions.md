---
name: "generate-historic-portrait"
description: "Turn a supplied painting, statue, bust, or historical photograph into a photorealistic headshot of the depicted person. Use for source-grounded historical portrait reconstruction and reconstruction prompts."
version: "1.1.0"
created: "2026-12-13"
updated: "2026-12-15"
author:
  - "Josua Mittelstaedt"
references:
  - "OpenAI"
  - "The Metropolitan Museum of Art"
  - "National Gallery of Art"
type: "skill"
status: "stable"
---

# Generate Historic Portrait

## Scope

Generate one full-color photographic reconstruction of a person from a supplied historical likeness. Use the source's period presentation and correct visible effects of the medium, damage, and documented or well-supported flattery. For a prompt-only request, prepare the same reconstruction instructions for the user's image tool.

### Boundaries

Keep the output anchored to the depicted person. Preserve distinctive features and avoid assigning an identity, ancestry, or biography from appearance alone. Describe the generated portrait as a reconstruction. If the user asks for archival restoration, preserve the original document's content and use a restoration workflow.

## Inputs

Require one inspectable main image of a painting, sculpture, bust, or historic photograph. Accept optional same-person references and notes about likeness, stylization, suspected retouching, costume, or characteristics to preserve. Ask for the main image if it is missing or unreadable. If a group image leaves the sitter ambiguous, ask which person to use.

### Default Procedures

When task input is needed from the user, route the question through [ask-user-question](../ask-user-question/instructions.md) for preparation, delivery, and interpretation. First invoke [think-harder](../think-harder/instructions.md) when ambiguity, missing information, or competing interpretations may be resolved from context, relevant guidance, evidence, or a reasonable default. Skip Think Harder for direct permission or approval gates, explicitly requested interviews, and facts or preferences only the user can supply. Ask only about consequential unresolved items. Continue independent work and preserve approval requirements.

If any discipline is unavailable, perform it directly and report the fallback. Carry unresolved constraints forward and do not invent answers or pretend the dependency ran.

## Workflow

Use [Write](../write/instructions.md) in Absolute style for reference notes and captions.

### 1. Establish the likeness

Use the explicitly designated main image or the first supplied image. It anchors apparent age, facial structure, expression, gaze, pose, hairstyle, facial hair, headwear, dress, accessories, and the period and social context visible in the source. Carry over its mood and lighting direction where they fit a photographic headshot.

Use supporting images of the same person to assess recurring proportions, asymmetry, distinctive features, and reliable coloring. Consider age at depiction, viewpoint, lighting, source purpose, and whether images are independent or copies. Keep the main reference's pose, age, expression, clothing, and presentation unless the user directs a change. Exclude ambiguous supporting likenesses. Integrate the user's notes and retain uncertainty around unverified claims.

### 2. Decide what to translate

Distinguish observed features from effects introduced by the medium and from plausible interpretation. Adapt corrections to the visible source.

- **Painting.** Translate brushwork, canvas, varnish cast, cracks, aged pigments, flat shading and simplified forms into believable anatomy, light, skin, hair and materials. Consider porcelain skin, idealized proportions, reduced wrinkles, rouge and other flattering conventions only when the image, corroboration or user notes give grounds.
- **Sculpture.** Translate carving, casting, folds and planes into living anatomy and period materials. Account for chips, weathering, patina, drill marks and stylized features. Treat blank eyes, broken facial features, and bare stone or metal as incomplete evidence for the sitter's appearance or coloring.
- **Historic photograph.** Preserve photographed facial geometry and meaningful texture. Correct fading, scratches, chemical stains, scanning effects, and apparent retouching where distinguishable. Use monochrome or sepia references for structure and tonal relationships. Reconstruct natural color using the color guidance below.

Change anatomy conservatively. A repeated feature across credible images, a visible artifact, or specific user context can justify a small correction. Keep ordinary variation and age-appropriate texture. When a feature is obscured, use a plain plausible completion where necessary, and avoid inventing a distinctive nose shape, scar, insignia, or accessory. Treat symmetry, cosmetics, and grooming as possible features of the sitter or period.

### 3. Compose and generate

Write one tailored prompt that identifies the main reference and the narrow role of each support. Describe the visible details to preserve and the applicable corrections. Translate visible garments and accessories into plausible textiles, metals and construction for the period. Retain the sitter's period styling and characteristic expression.

Render the sitter in natural color by default, including lifelike skin tone and undertone, subtle complexion variation, natural hair and eye color, and plausible colors for period clothing and accessories. Apply this to paintings, sculpture, and historic photographs, including monochrome and sepia references. Use trustworthy color evidence and the user's notes where available. Where color is unknown, make restrained choices consistent with the tonal evidence and flag material inferences in the caption. Keep the background neutral and unobtrusive so the sitter retains natural color and separation. Use monochrome only when explicitly requested.

Default to a high-quality square 1:1 headshot. Center the head visually, with approximately equal clear space above, left and right. Lower space can hold neck, collar, shoulders and upper torso. Pull back to keep the silhouette, hair, headwear, shoulders and visible accessories within frame. Use soft formal studio light, a quiet neutral background, sharp facial detail, natural skin and hair, and subtle asymmetry. Where framing and exact margin symmetry compete, preserve the full silhouette and closest balanced margins. Follow explicit user overrides for framing, aspect ratio, lighting or background.

Use an available image-generation or editing tool that accepts reference images. Pass the actual main image and any supported, useful secondary images with their roles and the prompt. When the tool accepts one image, pass the main image and integrate evidence from inspected supports into the prompt. Set the resolved aspect ratio and a high quality setting when the tool exposes them. For prompt-only requests, or when no suitable tool can use the main reference, return the tailored prompt and end here.

### 4. Review the portrait

Compare the generated image with the main reference. Inspect apparent age, distinctive anatomy, gaze, expression, period details, crop, and photographic texture. For a color portrait, check that the sitter has natural, distinct skin, hair, eye, and clothing colors where visible, with a neutral background. A single sepia or gray tint does not satisfy the color brief. Look for invented traits, overcorrection, generic beautification and material remnants such as stone skin or painted fabric. If there is a material mismatch, retry once with a focused correction and the original main reference. Compare the results and deliver the best usable portrait. If the tool returns a usable image without a viewable preview, disclose the visual review gap. If generation fails, return the tailored prompt and state the blocker.

For a delivered image, record the resolved aspect ratio in `constraints.aspect_ratio.value` as `[width, height]` using positive integer terms, with source `request` or `skill_default`. Set `evidence.image_dimensions` to an object with positive integer `width` and `height` measured from the final image by an image inspector or supplied by the generation tool for that actual output. Requested generation settings do not measure the result. Leave unavailable dimensions absent. Save the full caption as the temporary UTF-8 output file for the invocation record. Keep source images out of the invocation record.

### 5. Validate implementation

When invoked as a helper, return to the owning workflow without separate evaluation. For a skill with meaningful, deterministic, task-specific checks, invoke [Spawn Evals](../spawn-evals/instructions.md) once with a structured invocation record containing the original request, resolved constraints and their source, complete UTF-8 outputs, and machine-readable evidence. Its objective package in `src/evals/generate-historic-portrait/` defines only those checks. Report PASS, FAIL, or NOT PASSED — UNVERIFIED with the failing or unavailable verification steps. Do not use model judges, sub-agents, qualitative assessments, weighted scores, or synthetic scenarios. If no package exists for an objectively checkable skill, report NOT PASSED — UNVERIFIED; do not create one during an ordinary skill invocation. If no meaningful objective check is possible for this skill, omit this entire validation section and all Spawn Evals references from the skill.

## Output

Return the rendered portrait with a short caption identifying the main reference and marking the image as a generated reconstruction. Mention any material inference or unresolved mismatch briefly.

For prompt-only or tool fallback, name the main reference in one sentence, then give one copy-ready prompt in a code block. When falling back, include the tool limitation in the opening sentence.
