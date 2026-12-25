# Midjourney V9

Reviewed 25 December 2026 against [version and compatibility](https://docs.midjourney.com/hc/en-us/articles/32199405667853-Version), [prompt basics](https://docs.midjourney.com/hc/en-us/articles/32023408776205-Prompt-Basics), [parameters](https://docs.midjourney.com/hc/en-us/articles/32859204029709-Parameter-List), [image references](https://docs.midjourney.com/hc/en-us/articles/32040250122381-Inspiration-Images) and [style references](https://docs.midjourney.com/hc/en-us/articles/32180011136653-Style-Reference). Browse [129 examples](mid-prompts.md).

## Compose a scene

Put the subject, physical action and setting near the front. Decide how much of the scene viewers should understand in a glance. Choose a vantage point, a visual process and a source of light. Translate emotion into visible evidence. A lonely scene can be an empty chair opposite an untouched place setting, with the occupant barely visible through a window. A longer V9 brief can carry several relationships. Keep each clause visually distinct and avoid synonyms for quality.

```text
Night ferry leaving a steel port, an empty red chair bolted to the foreground deck, a narrow band of fading yellow windows across the water. Low seat-height viewpoint, a diagonal wake taking the eye away from the chair. Grainy color negative, restrained blue shadows and small warm reflections on wet steel --ar 3:2 --v 9
```

For the first comparison retain the chair, distance and crop. Change the medium to a three-ink lithograph. If the second reading is clearer, keep the simplified color groups in the next photographic pass. This isolates what visual simplification gained.

## Direct the controls

- Put parameters after the prose with spaces and double hyphens. Avoid punctuation after the values. Use `--ar 4:5` for a portrait crop, `--ar 3:2` for a wider scene and `--v 9` to make the destination explicit. The version table lists up to 14:1 and a lower 4:1 limit for HD. Check the chosen mode before promising a banner.
- Try `--raw` when the aesthetic treatment overwhelms literal details. Compare stylization on a fixed brief. Record the version and user personalization settings alongside the prompt. A reused seed can assist a comparison but cannot guarantee the same subject across versions.
- For a difficult arrangement compare a rerun with `--thinking`. This uses additional GPU time. Inspect placement before choosing the 4K upscaler. Upscaling a wrong silhouette preserves the wrong decision.
- For repeat patterns use `--tile` for both axes or the V9 forms `--tile x` and `--tile y` for one direction. Specify motif size, spacing and orientation. Repeat the result in a grid and examine both edges at full scale.

## Separate what from how

Use an image prompt when the source should influence broad shapes, composition or color. With a hosted image in the supported interface, place its URL before the text or use the image slot. Start at the default image weight of 1, then compare a different `--iw` within 0–3. Describe the desired final image, including what changes.

Use a style reference for treatment. Give it a distinct role with `--sref` and adjust `--sw` separately. If a forest print is the style source for a harbor scene, describe the harbor clearly and retain only the desired carved edges and ink rhythm. Confirm rights to use references. Check version support before importing an older character or Omni Reference recipe. V9 does not implement every earlier reference mode.

## Repair and migration

For the V7-derived entries MJ-102 through MJ-129, start with the visible idea and rebuild the suffix. V9 editing uses the V8.2 Edit Model according to the compatibility guide. Review faces and small marks again after an edit. When identity must be exact, preserve source pixels in a suitable editor.

Quote intended words using straight double quotes in a production lettering pass. Reduce competing signage and inspect the whole string. For long copy reserve a deliberate text area and typeset separately. A live preview is useful for framing. Judge the final output at the actual delivery size.
