# Tongyi-MAI Z-Image-Turbo

Reviewed 25 December 2026 against the [model card](https://huggingface.co/Tongyi-MAI/Z-Image-Turbo), [official repository](https://github.com/Tongyi-MAI/Z-Image) and [Diffusers pipeline documentation](https://huggingface.co/docs/diffusers/api/pipelines/z_image). Browse [120 examples](zimg-prompts.md). Target the distilled Turbo text-to-image checkpoint. Base, Edit and community workflows can require different settings.

## Give the model a complete scene

Start with one visible subject and a physical relationship that fixes its scale. Describe the camera position, dominant material, lighting direction, palette and one small irregularity. The example library includes objects, collectible figures, architectural miniatures, portraits and short English or Chinese lettering. Prefer a positive statement of what occupies the frame. Replace a long list of exclusions with an uncluttered shelf, a single unmarked label and a blank wall.

```text
A palm-sized ceramic railway station on an oak workbench. Three-quarter view from just above the platform roof. The station has a folded teal canopy, a tiny clock and a single rectangular sign reading “南站”. A full-sized carpenter’s pencil lies beside the platform to show scale. Warm light from the left follows the uneven glaze, throwing a short shadow toward the right. Matte plaster wall behind the model, clean counter space in front.
```

Inspect the two characters, clock placement, scale cue and support points. If the sign becomes noisy, enlarge the front facade and simplify its surroundings. If the perspective is wrong, change the viewpoint clause first. Avoid asking for an overhead plan and an eye-level facade on the same object.

## Establish a reproducible baseline

The vendor’s six-billion-parameter Turbo example uses a square 1024-pixel canvas, nine inference steps and guidance scale 0.0. The sample explains that this corresponds to eight model forward evaluations. Keep the pipeline's distinction between step settings and actual evaluations. Do not copy the longer schedule of a different checkpoint into the Turbo baseline.

1. Record the checkpoint, runtime, scheduler, seed, height, width, steps, guidance and exact prompt. Start with a supported local configuration. A hosted wrapper may hide or reinterpret these controls.
2. Hold seed and settings constant while comparing two descriptions. Change one relationship, such as the object’s distance from the edge. At zero classifier-free guidance, a conventional negative prompt is not a useful steering mechanism. State the desired alternative in the main prompt.
3. Choose the better composition and repeat with a small set of different seeds. A fixed seed is a comparison aid within the same setup. Hardware and library differences can change the output.
4. Evaluate at thumbnail and full scale. Check silhouette, edge join, lettering and material separation. Record the failure that changed the next prompt.

## Transfer other workflows carefully

A reference-driven transformation in a public gallery may depend on extra tools. For a text-only Turbo workflow describe the target appearance from scratch. For example, turn a photo-to-figurine request into a vinyl cyclist with a red enamel helmet, two visible wheel spokes crossing near the hub and a textured display plinth. Clarify that this cannot guarantee a particular person’s identity.

If the task requires untouched pixels, inpainting or an exact likeness, check for a compatible editing pipeline and the required input rather than promising it from plain text generation. For transparent delivery choose a clean contrasting ground and plan a separate extraction pass when the active surface lacks alpha output. For print typography proof glyphs individually or reserve space for typesetting.

## Common repairs

A toy may appear life-sized because everything in frame is miniature. Add one ordinary object with familiar dimensions. An accessory may merge with the subject when values match. Move it onto a contrasting plane and give its edge a narrow highlight. A busy room may overwhelm the face. Keep the same sitter, reduce the number of background shapes and tell the model where the sharpest focus falls. For bilingual signage isolate each line, preserve exactly supplied characters and verify the language with a competent reader.
