---
title: Design and brand skills — overview
domain: skills
type: design-and-brand
angle: overview
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [comparison.md, ../_taxonomy.md, ../../03-pet-marketing/_taxonomy.md, ../../01-marketing/_taxonomy.md, ../../02-pet-grooming/_taxonomy.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Design and brand skills — overview

## What this category covers

Packaged agent capabilities that make, edit, review or print visual and document assets: brand identity and logo skills, Canva, Adobe and Figma plugins and their MCP servers, image-generation servers and skills, design critique, document builders (pdf, docx, pptx), and print or direct-mail connectors. Website building belongs to `cro-and-landing-pages/`; social posting and video to `social-and-video/`.

## Why it matters for grooming revenue

A groomer's visual assets are small in number and repeat constantly: logo, van or storefront sign, price menu, flyers and door hangers, before-and-after photos, report cards, gift certificates, policy sheets. Each is either an acquisition surface (the van, the flyer, the Google photo) or a pricing and retention surface (the menu, the report card with a rebook date, the signed policy that makes a no-show fee collectable). Owners do this work themselves at night. A skill that turns an hour in Canva into five minutes, and catches the wrong phone number before 1,000 copies are printed, is worth more to them than a clever one.

## Files in this folder

| File | One line |
|---|---|
| [canva--canva-plugin-and-mcp.md](canva--canva-plugin-and-mcp.md) | Canva's official plugin: MCP server plus 15 skills; the best overall fit |
| [canva--create-flyer.md](canva--create-flyer.md) | Fact-checked single-page flyer in Canva |
| [cluster--canva-autofill-and-bulk-create.md](cluster--canva-autofill-and-bulk-create.md) | Fill brand templates from data; one design per row (report cards, gift certificates) |
| [cluster--canva-brand-check-and-design-feedback.md](cluster--canva-brand-check-and-design-feedback.md) | Read-only review of a Canva design, with or without a brand kit |
| [adobe--adobe-for-creativity.md](adobe--adobe-for-creativity.md) | Adobe's official plugin: Express templates, batch photo edits, cutouts |
| [adobe--before-and-after-image-edit.md](adobe--before-and-after-image-edit.md) | Labeled side-by-side comparison of two photos |
| [cluster--figma-plugin-skills.md](cluster--figma-plugin-skills.md) | Figma's 17 skills; product-design tooling, low fit |
| [anthropic-design--design-critique.md](anthropic-design--design-critique.md) | Structured critique of any screenshot or design |
| [cluster--anthropic-design-system-and-accessibility-review.md](cluster--anthropic-design-system-and-accessibility-review.md) | Component-library audit and WCAG review; marginal |
| [cluster--anthropic-document-skills-pdf-docx-pptx.md](cluster--anthropic-document-skills-pdf-docx-pptx.md) | Built-in file makers for policies, price lists, forms, decks |
| [anthropic-skills--canvas-design.md](anthropic-skills--canvas-design.md) | Art-directed posters as PNG or PDF |
| [cluster--anthropic-brand-guidelines-and-theme-factory.md](cluster--anthropic-brand-guidelines-and-theme-factory.md) | Fixed-palette styling skills; a pattern for a salon's own brand skill |
| [anthropic-small-business--brand-style.md](anthropic-small-business--brand-style.md) | Captures colors, logo and delivery format once for every small-business plugin output |
| [anthropic-small-business--canva-creator.md](anthropic-small-business--canva-creator.md) | Turns an approved campaign brief into a calendar, Canva graphics, captions and a post queue |
| [coreyhaines31--image.md](coreyhaines31--image.md) | Decision guide for generating, designing or photographing marketing images |
| [kaankiziltug--logo-design.md](kaankiziltug--logo-design.md) | Full logo process in SVG with test tooling; deepest skill here |
| [arnabbagxd--brand-identity.md](arnabbagxd--brand-identity.md) | Visual identity brief: logo direction, palette, type, photo style |
| [vistaprint--ai-connector.md](vistaprint--ai-connector.md) | Design and cart-load printed products from chat |
| [optimize-overseas--lob-mcp.md](optimize-overseas--lob-mcp.md) | Community MCP server for Lob postcards and letters, with spend safeguards |
| [cluster--image-generation-mcp-servers.md](cluster--image-generation-mcp-servers.md) | Recraft, Replicate and fal hosted MCP servers |
| [openai--imagegen.md](openai--imagegen.md) | OpenAI's Codex image skill; the non-Claude equivalent |
| [cluster--design-custom-gpts.md](cluster--design-custom-gpts.md) | Canva GPT and Logo Creator GPT (listing-only) |
| [comparison.md](comparison.md) | Side-by-side table, decision table, gaps |

## The landscape

Design is one of the better-served categories, and the supply comes from vendors more than hobbyists. Canva (15 active skills), Adobe (26 skill folders) and Figma (17 skills) each publish an official plugin that pairs a hosted MCP server with skills, and all three are in the official Claude Code marketplace. Anthropic contributes the document skills, a handful of example design skills a small `design` plugin aimed at product teams, and two owner-oriented skills in its `small-business` plugin (brand-style and canva-creator). The community adds advisory skills (the `image` skill in coreyhaines31/marketingskills) and a few deep single-purpose ones (logo-design at about 9.9k stars). Image generation is reachable through vendor-hosted MCP servers from Recraft, Replicate and fal. Print is the newest piece: VistaPrint has a directory-listed connector, while Lob is covered only by third-party wrappers. On skills.sh, the first 15 results each for "logo" and "brand identity" held about ten relevant skills between them; the rest were interface-design or unrelated skills. Nothing in the category is written for pet businesses or specifically for a local service business.

## Checked and dropped

- `algorithmic-art` (anthropics/skills): generative p5.js art; opened, no grooming use.
- `slack-gif-creator` (anthropics/skills): GIFs sized for Slack emoji; opened, irrelevant to client marketing.
- `superdesign` (marketplace plugin): opened; drives a CLI for interface design with codebase context. Mentions flyers and social graphics but needs a shell and is built for developers.
- `ui-theme-designer` (marketplace plugin, SAP): SAP Fiori theming; irrelevant.
- `cloudinary` (marketplace plugin): six MCP servers and developer skills for media pipelines and storefronts; the plugin repo reports no licence (its skills declare MIT) and has 2 stars. Its transformations skill instructs the agent to fetch a version-check URL carrying usage details. Developer tool, dropped.
- `frontend-design`: belongs to `cro-and-landing-pages/`.
- Canva `inactive-skills` (branded-presentation, generate-deck and three others): present in the repo but not loaded by the plugin.
- remove.bg: no vendor-published MCP server found; only third-party wrappers appeared in search. One third-party page claimed a shutdown date, which I could not confirm.
- Photoroom: only a zero-star community repo from 2025.
- Printful: community MCP servers only (largest: Purple-Horizons/printful-mcp, 38 stars); print-on-demand merchandise is a side business for a groomer, not core.
- Lob official MCP server: none found.
- `rknall/claude-skills` svg-logo-designer: last push 2025-10, no licence; superseded by logo-design.
- `google-gemini/gemini-skills`: no image-generation skill in the tree. No Google- or OpenAI-published image MCP server was confirmed. Ideogram: no official server found.
- `fal-ai-community/skills` branded-graphics and photo-editing: thin wrappers around a guide I did not open; mentioned inside the image-generation cluster only.
- Other community brand skills seen in search but not opened: `claude-office-skills` brand-guidelines-generator, `leonxlnx/imagegen-skills` brandkit, the rest of arnabbagxd's pack (brand-naming belongs to `strategy-and-planning/`).

## Choices made

- Canva and Adobe are each split into a plugin-level file plus the one or two skills that map to a grooming artifact.
- `design-critique` is filed here in full; the CRO category should link to it.
- The `image` skill is filed here as a design decision guide even though `social-and-video/` owns image generation for posts.

## Related knowledge in other domains

- [03-pet-marketing taxonomy](../../03-pet-marketing/_taxonomy.md): the planned types brand-identity-and-naming, van-wraps-signage-storefront, direct-mail-and-print and pet-photo-and-video-production are where the knowledge these skills apply should live. Those folders did not exist on 2026-12-24, so links point to the taxonomy.
- [01-marketing taxonomy](../../01-marketing/_taxonomy.md) for offers, pricing psychology and local marketing.
- [02-pet-grooming taxonomy](../../02-pet-grooming/_taxonomy.md) for no-show policies and service menus that the document skills format.

## How a groomer makes money with this

Before installing any community skill, have someone read its instructions and every script, and install from that exact source.

1. Decide the brand once: run a brand-identity brief, then a logo process, and store the result as a Canva brand kit and a short personal brand skill.
2. Build three Canva brand templates (price menu, promo flyer, report card) and let the agent fill them from then on.
3. Photograph every finished dog from the same spot and batch-edit weekly. Post only pets whose owners gave written permission, and never retouch the groom itself.
4. Put policies and price changes into clean PDFs with the built-in document skills. A tidy PDF does not make a fee enforceable: have the wording checked locally and get each client's agreement before charging.
5. Send print through a connector that leaves checkout to you, and proof every piece against a fact sheet first.
