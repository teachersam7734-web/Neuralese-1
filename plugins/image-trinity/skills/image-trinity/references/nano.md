# Google Nano Banana 3

Use the [model guide](https://docs.cloud.google.com/gemini/platform/models/guides/gemini-nano-banana-3), [image best practices](https://docs.cloud.google.com/gemini/platform/models/capabilities/gemini-image-generation-best-practices), [Google’s prompting guide](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana) and [launch overview](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/) for capability checks. Model ID on the documented Google surface is `gemini-nano-banana-3`. Reviewed 25 December 2026. Start from the [125 examples](nano-prompts.md).

## Start with the job

Specify what the viewer should do, where the image will appear and which element deserves the first glance. Then describe the subject in action, spatial relationships, viewpoint, material, light and finish in connected sentences. Keep the highest-cost error explicit. A packaging team may tolerate a different countertop but cannot use a different cap. A teacher needs the number and order of stages more than decorative realism.

For an exact layout give each region an owner. Replace “balanced collage” with a large left panel for a demonstration, two equal right panels for details and one clear strip for a heading. Use approximate fractions for composition. For pixel-exact output, reserve a clean area and composite final type or marks in a layout tool. Give color codes with a material and location, then check the rendered color under the actual lighting.

```text
A vertical 4:5 poster for a bicycle repair workshop. The top quarter reads “CHAIN CARE” in bold condensed navy capitals on warm paper. Below, three equally sized drawings show one rear sprocket from the same side. Left, a dry brush clears debris. Middle, a single drop lands on a roller. Right, a cloth removes the excess. Keep chain pitch and tooth count consistent. Use #D85C32 only for the tool or material acting in each step. Leave the lower strip blank for scheduling.
```

Check the sequence, contact points and spelling before evaluating the paper texture. If two actions collapse into one, request three framed cells first. Lock that arrangement and add detail in the next pass.

## References and edits

1. Assign inputs according to visible evidence. A may supply the product, B the lighting, C a hand-drawn layout. Declare precedence if B also contains an unrelated product. The documented model accepts up to 14 reference images in supported configurations. Use the smallest useful set and check the specific operation's limits.
2. For a local change, name the target, material substitution and necessary consequences. Preserve the rest in one concise sentence. Leave aspect ratio and size unset for a straightforward same-frame edit where supported. Repeating the entire scene description can invite a redraw.
3. For an ambiguous boundary annotate a working copy and ask that marks disappear. For a hard selection use the documented base image and mask roles, `BASE_IMAGE` and `MASK`. Match their dimensions. In a binary mask white marks the editable area. Include the contact shadow when removing a prop. The mask workflow is limited to 2K. Work on a suitable copy, then upscale the accepted result.
4. Maintain conversational context with the SDK’s handling of thought signatures or the appropriate Interactions continuation using `previous_interaction_id`. Keep the last accepted image as a recovery point. If an edit drifts, return to that point and describe the smaller delta.

```text
Use A for all geometry and printed copy. Take only the woven texture from B. Replace the canvas on the front pocket inside the marked area, following its existing folds. Keep the zipper teeth, seam line and strap crossing in front untouched. Remove the annotation and retain A’s crop and exposure.
```

## Plan the deliverable

- **Draft and finish.** Use 1K for composition and 2K for detail. The documented 4K and 8K paths involve upscaling. For a direct UPSCALE to 8K start with at least 2K. Inspect a detail crop before committing to a large delivery. Custom width-by-height values and aspectRatio are alternative controls. Check the accepted size range for the chosen endpoint.
- **Planning effort.** Test minimal for quick composition, medium for routine work and high for crowded text, diagrams or registered layers. High thinking cannot validate factual labels. Supply the facts, then proof them.
- **True alpha.** For a cutout request a complete silhouette with internal holes intact. Configure imageConfig.background as TRANSPARENT and request PNG. Avoid naming a white studio floor or a painted checkerboard. Inspect the decoded alpha channel and composite over two opposite backgrounds.
- **Raster layers.** Use the layer task and leave background unset or AUTO as documented. Specify bottom-to-top order, a full inpainted background and ownership of shadows. For a chair and cushion, explain which surface must appear when the cushion is hidden. Start at 2K with high planning. Toggle each layer and compare their composite against the original.
- **Editable SVG.** Use SVG_LAYERING when movable objects and live typography matter. Request a reconstructed background and editable text with exact strings and a supported Google font. Expect embedded raster content in this workflow and a 2K limit. Open the file in the intended editor, change one title, move one foreground object and look for an exposed hole. For pure paths inspect and rebuild any raster regions.

## Repair by symptom

If a product changes color across a series, use the same approved product reference for every derivative. If a posed hand loses contact, specify which fingers wrap behind and which lie in front. If a dense poster misses words, shorten only optional copy, increase its allotted region and move secondary copy to a separate typesetting pass. For grounded visuals check each date, place and quantity against the underlying source. Never present a plausible map or diagram as verified by its appearance.
