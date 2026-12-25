# Research and release record

25 December 2026 · Neuralese-1 2.1.0 · Image Trinity 2.0.0

The [initial comparison](UPGRADE-REPORT.md) records the V1 and V2 evaluation. The V2-based release now distinguishes research on the assistant running a skill from research on the work that skill performs. The [shared pipeline](../plugins/neuralese-1/skills/neuralese-upgrade/pipelines/modernize.md) gives skills, prompts and agents one order of operations. The two main quality controls are a resident practitioner who directs and corrects every draft, and a separate release review.

## Sample and attribution

The [prompt finder](https://teachersam7734-web.github.io/Neuralese-1/prompts/) uses the same Markdown records as the plugin. Each of the 624 entries has a unique starting example, a fresh brief, art direction, settings and a visible check. Reusable craft instructions recur where appropriate. Follow the pinned source link to read the library version. Dates and model names in the [guides](../plugins/image-trinity/skills/image-trinity/references/library.md) distinguish current controls from transferred ideas.

| Destination | Total | Source collections and counts | Transfers |
|---|---:|---|---|
| [Nano Banana 3](../plugins/image-trinity/skills/image-trinity/references/nano.md) | 125 | [BeatAPI](https://github.com/BeatAPI/awesome-nano-banana-3-prompts/tree/ac89305a559f2224ae761c29ff6944c67dfe1dc2) 88, [nexu-io](https://github.com/nexu-io/awesome-nano-banana-3-prompts/tree/33542910e53a8970411f3f5deec666fdbc39a5e0) 37 | Provider and creator examples |
| [GPT Image 2.6](../plugins/image-trinity/skills/image-trinity/references/gpt.md) | 129 | [RaphaelAI-OpenLab](https://github.com/RaphaelAI-OpenLab/awesome-gpt-image-2.6-prompts/tree/fd82ab9e07128113680ac140d773a74b40c5180c) 63, [Evolink-AI](https://github.com/Evolink-AI/awesome-gpt-image-2-6-prompts-and-api/tree/7fac7a7c73f3c9f681a1acbd8bf0af8b6b520b7b) 47, [BeatAPI](https://github.com/BeatAPI/awesome-gpt-image-2-6-prompts/tree/cd4753ca9c32e10b6eaf236e34f8f3030ca1d84f) 19 | 33 from GPT Image 2.5 |
| [Midjourney V9](../plugins/image-trinity/skills/image-trinity/references/mid.md) | 129 | [BeatAPI](https://github.com/BeatAPI/awesome-midjourney-v9-prompts/tree/9ba01b865ace2ed426ea34e69e37e178832580fe) 101, [Pixmind-io](https://github.com/Pixmind-io/awesome-midjourney-v7-example-prompts/tree/e48e898fcd381b0f560cf0f2a56128f67299d5b5) 28 | 28 from V7 |
| [Seedream 5.5](../plugins/image-trinity/skills/image-trinity/references/seed.md) | 121 | [BeatAPI](https://github.com/BeatAPI/awesome-seedream-5-5-prompts/tree/8e6c867b5b3019290252e62ddbb525d05b0d06df) 29, [velokey-ai](https://github.com/velokey-ai/awesome-seedream-5.0-pro-prompts/tree/b769a4ab3ea39cf4cdadac240c7e384681cc0c78) 47, [fujc683](https://github.com/fujc683/awesome-seedream-5-prompts/tree/eaa08d73097a51373b60e7a68b24b55bb5fd4622) 45 | 47 from 5.0 Pro and 45 from 5.0 |
| [Z-Image-Turbo](../plugins/image-trinity/skills/image-trinity/references/zimg.md) | 120 | [camenduru](https://github.com/camenduru/awesome-z-image-turbo/tree/8752d7c1cd0c6b45c8e14ed1d52afa4d5c0f36dc) 100, [weshopai](https://github.com/weshopai/awesome-Z-Image-prompts/tree/b3b20ecfe349208857cdb716345eee5129df5023) 20 | 20 from the broader Z-Image family |

Selection favored common jobs, diverse techniques and examples with identifiable origins. Public curation does not establish a global ranking. The library version labels are reported provenance. The prompts are newly written interpretations with changed subjects, layouts or directions and shared art-direction patterns. Source collections can share contributors. The credits in each entry refer to the public starting point. Keep applicable attribution and [CC BY 4.0 notices](https://creativecommons.org/licenses/by/4.0/) when reusing credited material. No source artwork is included.

## What was checked

- 49 script tests passed, including a missing role in a second child skill, a role inside a code sample, a translated role and seven deliberately broken evidence ledgers.
- The release builder checks one Image Trinity entry, the 12 style routes, eight portrait sections, 16 transformations, model guides, per-model quotas, pinned URLs, distinct subjects, supplier counts and reproducible archives. The main entry is 7,578 bytes. Guides and examples are loaded as needed.
- Both plugins installed from the local marketplace into an isolated Codex profile. All five collections appeared in the installed copy. Eight ZIPs were rebuilt and checked. Claude and ChatGPT account imports were not executed for this update.
- The browser ran in headless Chrome at 1280 and 370 pixels. Tests covered overflow, paging, model and category filters, 33 migration results for 2.5, GP-129, empty results, reset and the payload sent to a simulated clipboard.

## Manual instruction walkthroughs

| Request or seeded defect | Decision reached by tracing the new instructions |
|---|---|
| Combine inviting hands with a photocopiable poster | The art director retains the gesture, limits the palette to two inks and reserves unknown event details. See the [workshop](../plugins/image-trinity/skills/image-trinity/references/art-direction.md). |
| Keep a label fixed while recoloring the whole bottle | Limit the recolor to exposed material and preserve the label. Compare against the source before delivery. |
| A six-panel sequence includes only five distinct beats | GP-129 now specifies entry, feet, waist, forearms, helmet and status. Count the resulting panels when rendered. |
| A JSON-only prompt asks for a visible expert explanation | Put review in the instructions, preserve the JSON-only return shape and validate keys. |
| A support agent can route a refund but promises payment | Remove the promise, preserve the tool boundary, return the escalation details and check the handoff. |
| An invoice export loses a blank amount | The specialist compares the export against a hand-counted sample and preserves the distinction between blank and zero. |

These walkthroughs evaluate written instructions. No paid image runs, visual benchmarks or live model adherence tests were performed. Recheck vendor settings and local client support when using a new release. For rollback use the [previous release tree](https://github.com/teachersam7734-web/Neuralese-1/tree/5a3181917a9419c595ca8f716963dfc9b5afc7a0) and its matching downloads.
