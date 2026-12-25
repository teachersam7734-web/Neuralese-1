# OpenAI GPT Image 2.6

Read the [release overview](https://openai.com/index/introducing-images-2-6/), [prompting guide](https://developers.openai.com/api/docs/guides/image-prompting?model=gpt-image-2.6) and [generation guide](https://developers.openai.com/api/docs/guides/image-generation?model=gpt-image-2.6). Reviewed 25 December 2026. Browse [129 examples](gpt-prompts.md), including 33 transfers from 2.5.

## Select the working mode

In ChatGPT describe the intended outcome and request a revision against the selected image. In an API integration set controls in request fields outside the natural-language prompt. Confirm which endpoint and formats the client exposes. Use `gpt-image-2.6-flare` for fast exploration and compare `gpt-image-2.6-sunburst` on demanding layouts or delicate edits. Treat the choice as an experiment against the actual brief. Do not promise that a chat interface exposes an API selector.

A good first prompt answers five questions. What is the asset for? What should be visible? Where does each important element go? What must survive unchanged? What would make the output unusable? Give concrete visible answers and omit unnecessary instructions. A short product edit can fit in two sentences. A technical handout benefits from distinct lines for hierarchy, verified content and exclusions.

```text
Create a landscape classroom slide for a fictional lending library.
Headline “WEEKEND LOANS” across the top. Below it show three left-aligned horizontal bars from a shared zero baseline.
Use exactly these rows from top to bottom “Fri 6”, “Sat 12”, “Sun 9”. The second bar is twice the first, the third is halfway between them.
Use solid navy ink on pale gray. Highlight Saturday in orange. Keep labels outside the bars and leave the right margin clear. No legend, extra numbers or invented source line.
```

Proof the three values and compare lengths before judging visual polish. If the chart will drive a decision, draw the bars from data in a charting tool. Use generation for the surrounding illustration or layout study.

## Distinguish planning from detail

- `complexity` manages planning. The documented low, medium and high choices default to high on these variants. A missing row, wrong relation or misbound reference calls for clearer constraints and a planning comparison.
- `quality` controls rendered detail. Options include auto, low, medium, high, xhigh and max where available. If layout is correct but tiny lettering breaks, hold complexity fixed and compare quality. Check endpoint limits and costs before a large run.
- Use auto or a supported size such as 1024×1024, 1536×1024 or 1024×1536. Match composition to the destination early. Cropping a landscape scene into a narrow cover can discard the visual argument.
- For real transparency set background to transparent and choose PNG or WebP for raster work. Check alpha, not just the preview. Compression applies to JPEG and WebP. Preserve a lossless master when later editing will matter.

## Reference binding and revisions

Identify the first image as the base, then assign each additional image one function. A reference for a jacket should not silently replace the sitter. Declare which features must remain fixed. On a subsequent turn name only the requested change and any physical consequence it needs. Keep a clean copy of each approved milestone.

```text
Edit the first image. Replace the striped chair upholstery with the small green woven pattern from image two. Follow the cushion seams and foreshorten the pattern on the away-facing panel. Keep the wooden legs, sitter, hands, window reflection, camera position and all wall art unchanged. The arrow marks only the cushion and must disappear.
```

For the supported edit markup field, supply a transparent PNG overlay matching the first image’s pixel dimensions. Use clear arrows or boundaries and explain their meaning. Inspect both the target and an unrelated high-detail region. Markup guides the model. For exact preservation, compare the pixels and composite the original untouched area back in an editor when needed.

## SVG and animated GIF

For a scalable graphic, ask for a restrained shape vocabulary and grouped geometry. In the Images generations workflow use output_format svg, one output, and omit streaming, partial images and compression controls that do not apply. Check the SVG in the target application and inspect paths, text and dependencies. Treat any generated markup as untrusted until reviewed.

For a short GIF give a start state, one motion path, a readable extreme and a seam. A useful generation test is 512×512 with output_format gif, frame_count 9 and frame_duration_ms 200, giving 1.8 seconds. Keep the camera fixed. Check that the last-to-first step resembles adjacent steps and does not double the resting pose. A sequence of panels is a different deliverable. For a client without GIF support offer a storyboard and identify the remaining animation step.

## Reuse a 2.5 idea deliberately

Start with the same subject, objective, references and acceptance criteria. Remove obsolete model IDs and client-specific switches. Test a new version with the composition unchanged, record the variant, size, quality and complexity, and score the same requirements. Change only one control at a time. If the earlier example depended on an unavailable edit feature, state the limitation and describe the desired visible result directly.

For GP-129, count six panels, trace the pilot’s suit and confirm each latch closes exactly once. If a panel repeats, specify the six states in order and remove competing background action. When a layout passes, improve fine edges in a separate pass. Keep the source version on the record even after a successful transfer.
