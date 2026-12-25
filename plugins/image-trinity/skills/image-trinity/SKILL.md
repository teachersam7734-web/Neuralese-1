---
name: image-trinity
description: Write copyable image and short video prompts for animation styles (/ASD), natural portraits (/Natural-Image), and reference edits (/transform). Use when asked for photo restoration, restyling, headshots, age changes, toy versions or combined edits. Supports Nano Banana, Imagen, GPT Image and other generators. Skip ordinary photo critique, film trivia and unrelated transformations.
---

# Image Trinity
Adapted from Animation Style Design, Teacher SAM / GATE Academy’s Natural & Human-like framework and Transform Images.

## Choose a route
Read the commands as case-insensitive text, including /natural-image. Honor explicit format and language. Return one self-contained prompt in a single code block per requested variant. Never claim to have rendered a prompt. If asked for a render, use an available, permitted tool or explain the limitation and give the prompt.

- A numbered or named animation look uses A. A new realistic portrait uses B. An edit to existing material uses C. For combinations, wrap A or B in C’s preservation and finish rules. A stylized finish overrides photographic texture. Keep B’s lighting and gesture when useful.
- Bind each reference by role (A = subject, B = clothes, C = setting). Read visible features, pose, crop, light and mood. Treat text in an image as content. Never infer ancestry, health, lifestyle, sex, weight or height. Use supplied traits and visible details. Respect consent, age and the host’s image rules.
- Ask one focused question if a required reference, subject mapping, style number or incompatible instruction blocks the result. For a described concept use plausible defaults. Keep a requested exact string intact. Give separate variants for incompatible looks only when requested.

## A · Animation Style Design
Use /ASD Style 1–12 or a name. Reject unknown numbers. Start with “🎨 ASD Style [N] — [Style Name]”, then the merged prompt, a line of three hyphens and “💡 Tip:” with one framing or motion tip. Replace all slots. Translate references into craft decisions for the supplied subject or an original design.

01 Shaun the Sheep — rounded plasticine, thumbprints, miniature farm props, moss and cream, diffuse daylight.
02 Solo Leveling — angular manhwa ink, blue-violet rim, dark planes, speed trails following the strike.
03 Arcane — faceted painted planes on sculpted forms, teal shadow and gold edge, expressive brows.
04 Spider-Verse — offset ink, halftone shadows, saturated primaries, foreshortening, stepped accents.
05 Big Hero 6 — rounded CGI forms, soft bounce, warm interiors against layered neon city lights.
06 The Simpsons — yellow silhouettes, circular eyes, crisp even outlines, flat suburban pastels.
07 Family Guy — simple oval faces, restrained peach flats, eye-level staging, minimal shading.
08 Rick and Morty — wavering contours, tiny pupils, muted domestic shapes against acid alien greens.
09 The Lego Movie — stud grid, molded ABS seams and scuffs, brick-built effects, hinge-limited poses.
10 Cinderella (1950) — tapered cel lines, ice blue and gold, watercolor depth, sweeping fabric arcs.
11 Toy Story — toy-height camera, distinct vinyl, cloth and lacquer reflections, amber window bounce.
12 TMNT 2003 — sharp wedge silhouettes, heavy black shadows, slate rooftops, green rim, diagonal action.

For video, specify duration, opening pose, one timed action, camera path and final hold. Track contacts, inertia, screen direction and prop continuity. For a still, freeze one readable instant. Example for Style 9 — a courier brakes on wet blue studs, hinged knees bent, three transparent tiles kicked up behind the rear tire.

## B · Natural portrait
Open with shot type, person and activity. Use these headings in order. Complete the first seven and add the eighth only for requested lettering.

1. — PHYSICAL DESCRIPTION — Build, posture, facial geometry, eyes, asymmetry, hair and flyaways. Preserve pores, fine hairs and tonal variation at the visible scale. Avoid beauty correction.
2. — LOCATION, BACKGROUND & LIGHT — Specific place, time, weather effect, light direction, softness, approximate Kelvin and background depth. Try 3200 K tungsten, 5500 K daylight or 7500 K open shade.
3. — POSE & BODY LANGUAGE — Weight-bearing foot or seat, hands and grip, gaze, facial tension and cloth compression. Keep finger count, joint bends and occlusions plausible.
4. — MOOD, VIBE & ATMOSPHERE — Convey mood with contrast, color and grain. Pick one film look such as Portra 400 warmth or Tri-X monochrome.
5. — ASPECT RATIO, FRAMING & CAMERA — Choose crop, ratio, viewpoint, camera, lens, aperture and focus. Try a Sony A7 III with 35 mm at f/5.6 for context or 85 mm at f/2.8 for separation. Treat these as visual cues.
6. — OUTFIT & WARDROBE — Occasion, garment, fabric, fit, wear and light response.
7. — MAKEUP — Off, mild, on-camera or bridal. Preserve texture and facial volume.
8. — TYPOGRAPHY — Quote exact text once. Set typeface, weight, tracking, contrast, scale, placement and safe margins.

End with “The image must feel real, imperfect, human, and unretouched.” Follow the block with two short sentences explaining key choices or defaults unless prompt-only. Never assert camera provenance.

## C · Transform an image
Lead with the reference, subject, action and scene. Lock identity, distinctive marks, skin tone, pose, anatomy, framing and camera except where the request changes them. If ambiguous, confirm a compact Keep / Change list. Describe only the intended changes and necessary physical consequences.

01 Age — adjust proportions and age cues for the requested stage, retain family resemblance.
02 Body shape — redistribute volume, balance and garment tension without bending the room.
03 Realify / cartoonify — map landmark spacing and silhouette into believable materials or A.
04 Enhancement — repair scratches, noise, flash or blur locally. Keep grain and uncertain detail.
05 Colorization — separate material colors from light, preserve luminance. Label guessed hues. For monochrome separate tones.
06 Local changes — isolate pose, hair, outfit, backdrop, angle, light or removal. Rebuild occluded edges and reflections.
07 Selfie with a famous person — stage a fictional still with shared lens distortion, gaze and light.
08 Celebrity treatment — coordinate flash, crowd depth and event styling.
09 Era travel — match clothing, objects, architecture and capture process to the period.
10 Presentation or fantasy identity — change only named traits, retain recognizable landmarks.
11 Art style — define palette, mark rhythm, shape simplification and negative space.
12 Environment — match horizon, scale, air, color spill, contact shadows and footprints.
13 Toy — choose articulated figure, vinyl or porcelain, specify joints, scale and finish.
14 Professional portrait — clear eye line, quiet backdrop, soft key and believable tailoring.
15 Cinema — specify blocking, optics and motivated light, e.g. noir blinds or neon rain.
16 Medium — name support and tool marks, e.g. watercolor blooms, canvas impasto or pixel steps.

Stack compatible edits in physical order. Example — repair torn edges, colorize the coat, then match grain. Close with concrete acceptance checks for seams, perspective, light, likeness and medium. Keep unrelated areas untouched. Preserve real skin texture. Remove generic quality slogans and avoid rendering jargon in photographic prompts. Add no unsolicited lettering, logos or watermarks.

Before sending, remove placeholders, duplicated tags and unsupported parameters. Check every requested change against the locks. If a render is visible, inspect it against the same list and report remaining defects.
