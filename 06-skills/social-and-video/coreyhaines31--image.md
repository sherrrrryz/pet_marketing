---
title: image (coreyhaines31/marketingskills)
domain: skills
type: social-and-video
angle: coreyhaines31--image
skill_name: image
publisher: Corey Haines (coreyhaines31)
source_url: https://github.com/coreyhaines31/marketingskills/blob/main/skills/image/SKILL.md
kind: skill-pack
runs_on: [claude-code, claude-ai, cowork, codex, cursor, gemini-cli]
requires: [none to plan; image-model API key (Gemini, Flux, Ideogram, GPT Image) or Canva to produce]
licence: MIT
cost: free skill; image models charge per image
maintenance: "68.2k stars, last push 2026-12-22, skill version 2.1.0"
verification: read-skill-text-partial
unread: "no record of reading its one reference file"
jobs: [fill-the-book]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [comparison.md, coreyhaines31--social.md, coreyhaines31--video.md, ../../04-ai/risks-and-compliance/copyright-and-ai-content.md, ../../04-ai/_taxonomy.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# image (coreyhaines31/marketingskills)

## What it is

The marketing-image skill in Corey Haines' `marketingskills` pack: 367 lines plus one reference on prompting image models. It covers generating, editing, designing and optimizing images for posts, blog headers, banners and link previews. Filed here because its main grooming use is post graphics; brand identity and Canva itself belong to the design category.

## What it does

Chooses between six routes (AI generation, AI editing, design tools, screenshot plus overlay, code-built UI, stock) and then writes prompts, sizes and export settings for the chosen one. It includes a platform size table for social graphics.

## Trigger conditions

Loads when the user wants to create, generate, edit or optimize marketing images, or asks whether to generate, design or photograph. Ad images go to `ad-creative`; video goes to `video`.

## Inputs and outputs

Asks for image type, placement, dimensions, existing brand assets, photorealistic versus illustrative, one-off versus template, API keys and budget. Reads `.agents/brand.md` for colours, type and logo files and is told to place the real logo file, not redraw it. Outputs prompts in a subject + setting + style + lighting + composition + technical pattern, a model recommendation, sizes per platform and an optimization step (compress, WebP).

## Tools and connectors required

None to plan. Producing an image needs a model key or a design tool. The skill rates Canva as better with a human in the loop and Figma as agent-readable through its MCP server.

## Method it encodes

- A dated model-family table (Gemini image, Flux, Ideogram, GPT Image, Midjourney, Recraft, Stable Diffusion) with what each vendor says it is for, presented as options to compare and not as rankings.
- A decision tree: text in the image points to Ideogram, Gemini or GPT Image; editing an existing photo points to Gemini, Flux or GPT Image; many sizes of one design points to Canva.
- Use overlays for anything longer than a short headline, since models still garble text.
- Recurring social templates belong in a design tool, not in a generator.
- Never generate product interfaces; use real screenshots. The local-business equivalent is never generate the result of your work.
- Social sizes: 1080x1080 or 1080x1350 for the Instagram feed, 1080x1920 for Stories, 1200x630 for Facebook link shares.

## Quality and depth

Medium-deep, carefully hedged, with links to vendor pricing pages. Its weakness for a groomer is that every worked example is a SaaS asset (blog hero, product mockup, Open Graph card). Nothing covers enhancing a real phone photo of a pet, building a before/after split, or watermarking.

## Maintenance, licence and cost

MIT, free; 68.2k stars, pushed 2026-12-22. The author checked the model table on 2026-11-19.

## Fit for a grooming business

Useful, with one firm limit: a groomer's best images are real photos, and a generated "after" picture of a dog is a misrepresentation of the service. What transfers is the editing route (clean a cluttered background, fix lighting on a real photo), the template route (one branded before/after frame and one price or offer card reused weekly) and the size table. An owner would need to supply a brand file with colours and a logo. Check AI-content labelling rules before posting edited pet photos; see [../../04-ai/risks-and-compliance/copyright-and-ai-content.md](../../04-ai/risks-and-compliance/copyright-and-ai-content.md).

## How a groomer makes money with this

Before installing, have someone read the instructions and any scripts, and keep that exact version. Use only photos and clips whose owners gave written permission to post them.

1. Build three reusable templates once: before/after split, "this week's openings" card, seasonal offer card.
2. Use AI editing only for lighting and background on real photos; keep the coat exactly as groomed.
3. Export the 4:5 feed size and the 9:16 Story size from the same design.
4. Post the openings card on any day with unfilled slots; one filled $80 slot a week is about $4,000 a year in sales, before groomer pay and supplies (illustrative arithmetic, not a benchmark).

Example prompt: "Use the image skill. I have a logo and two brand colours (teal #1E7F86, cream #FFF6E5). Design a reusable 1080x1350 before/after frame for Instagram with space for the pet's name and breed, and a matching 1080x1920 Story card that says 'Openings this week' with three time slots. Tell me which tool to build each in and what not to use AI generation for."
