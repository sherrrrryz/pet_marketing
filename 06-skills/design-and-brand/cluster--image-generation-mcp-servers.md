---
title: Image-generation MCP servers, Recraft, Replicate and fal (vendor-official)
domain: skills
type: design-and-brand
angle: cluster--image-generation-mcp-servers
skill_name: Recraft MCP, Replicate MCP, fal MCP
publisher: Recraft; Replicate; fal
source_url: https://www.recraft.ai/docs/mcp-reference/remote-server
kind: mcp-server
runs_on: [claude-ai, claude-code, chatgpt, gemini, cursor, codex, any-mcp-client]
requires: [vendor account; Replicate needs an API token]
licence: proprietary hosted services
cost: usage-based; Recraft free accounts get 30 credits a day up to 100 a month
maintenance: "vendor docs read 2026-12-24; Recraft's older GitHub server (59 stars) is archived in favor of the hosted one"
verification: read-readme
jobs: [fill-the-book, get-found]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [coreyhaines31--image.md, openai--imagegen.md, kaankiziltug--logo-design.md, adobe--adobe-for-creativity.md, comparison.md, ../social-and-video/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Image-generation MCP servers: Recraft, Replicate and fal

## What it is

Three hosted MCP servers, each documented by its vendor, that let an agent generate and edit images. I read each vendor's documentation page, not tool schemas.

- **Recraft**: `https://mcp.recraft.ai/mcp`, sign-in with a Recraft account ([docs](https://www.recraft.ai/docs/mcp-reference/remote-server)).
- **Replicate**: hosted at `mcp.replicate.com`, or local via the `replicate-mcp` npm package ([docs](https://replicate.com/docs/reference/mcp)).
- **fal**: `https://mcp.fal.ai/mcp-relay`, browser sign-in ([docs](https://fal.ai/docs/documentation/setting-up/mcp/claude)).

## What it does

Recraft's server covers generation, editing, vectorization, upscaling, background removal and replacement, and custom styles. Replicate's is general API access: search, compare and run any model on the platform and fetch results, so image work is one use among many. fal's lets the agent find models and generate media.

## Trigger conditions

No skill text. The agent uses them when asked for a generated or edited image and the connector is present.

## Inputs and outputs

Input: a text prompt, optionally reference or source images. Output: image files or URLs. Recraft can return vector (SVG) output, which is the format sign shops and embroiderers want.

## Tools and connectors required

Recraft lists Claude, ChatGPT, Gemini, Claude Code, Codex, Cursor and VS Code as clients and bills from the same subscription credits as its app. Replicate requires an API token. fal uses OAuth and is added as a custom connector in Claude; its Claude setup page does not describe billing. Custom connectors may be restricted by the AI plan; Recraft's docs note that Claude's free plan allows only one.

## Method it encodes

None. These are capabilities without opinions: no guidance on when to generate, how to prompt, or how to keep a brand consistent. A community pack, [fal-ai-community/skills](https://github.com/fal-ai-community/skills) (299 stars, MIT, last push 2026-12-17), adds skills named `branded-graphics`, `photo-editing` and `ecommerce-product-photography`. The two I opened are short wrappers that point to a production guide I did not read, so they are noted but not catalogued. The `image` skill from coreyhaines31 is the better source of method.

## Quality and depth

Reliable infrastructure, zero craft guidance. Recraft is the most self-contained for a non-developer: one sign-in, a free daily allowance and vector output. Replicate is the most flexible and the least friendly.

## Maintenance, licence and cost

All three are vendor-run and current. Costs are per use and change often; check each pricing page. None of the pages I read stated commercial-use or ownership terms, so read the vendor terms before putting generated art on a sign.

## Fit for a grooming business

No vendor-published MCP server could be confirmed for OpenAI image models, Google's Gemini image models or Ideogram in this session (see the overview's "Checked and dropped"), so these three are the verified options.

Moderate. A groomer's best images are real photos of real dogs, and a generated "after" photo would be deceptive advertising. Generation earns its place for things with no real-photo alternative: seasonal backdrops, illustrated mascots, icon sets for a service menu, a pattern for gift cards. Editing tools are more useful than generation: background removal for a clean cutout, upscaling an old phone photo, vectorizing a logo that exists only as a small JPEG.

## How a groomer makes money with this

- Vectorize the existing logo once so the van-wrap shop and embroiderer do not charge a redraw fee.
- With the owner's written permission for marketing use, remove the cluttered salon background from your best finished-groom photos for postcards and the website header.
- Make a set of matching holiday graphics for the "book your holiday slot" push.

Example prompt: "Using Recraft, vectorize my logo from this PNG and give me an SVG. Then remove the background from this photo of a groomed doodle and place it on a plain cream background, 1080 x 1350."
