---
title: landing and landing-page-generator (alirezarezvani/claude-skills)
domain: skills
type: cro-and-landing-pages
angle: cluster--alirezarezvani-landing-page-generators
skill_name: landing / landing-page-generator
publisher: Alireza Rezvani (alirezarezvani/claude-skills)
source_url: https://github.com/alirezarezvani/claude-skills/tree/main/marketing/landing/skills/landing
kind: skill-pack
runs_on: [claude-code, claude-ai, codex, cursor, gemini-cli]
requires: [python3 for validators (optional), "Next.js + Tailwind project for landing-page-generator"]
licence: MIT
cost: free
maintenance: "31.6k stars, last push 2026-12-05 (observed 2026-12-24); landing skill version 1.0.0"
verification: read-skill-text-partial
unread: "reference files and scripts"
jobs: [convert-leads]
grooming_fit: 2
applies_to: [salon, mobile, home-based]
revenue_lever: acquisition
related: [comparison.md, anthropic--frontend-design.md, kostja94--pagina-page-builder.md, cluster--alirezarezvani-cro-suite.md, ../../01-marketing/website-conversion-optimization/_overview.md, ../../01-marketing/website-conversion-optimization/website-platforms.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# landing and landing-page-generator (alirezarezvani/claude-skills)

## What it is

Two page-generating skills in the same repository that the author explicitly distinguishes from each other. [`landing`](https://github.com/alirezarezvani/claude-skills/tree/main/marketing/landing/skills/landing) emits one self-contained animated HTML file. [`landing-page-generator`](https://github.com/alirezarezvani/claude-skills/tree/main/product-team/skills/landing-page-generator) emits Next.js/React (TSX) components styled with Tailwind. Both were read (main file; reference and script folders seen in listing only).

## What it does

- `landing`: asks four questions, then writes a single `.html` page with inline CSS and JS, Google Fonts and GSAP loaded from a CDN: hero, features, closing call to action, with entrance animation, mouse parallax and scroll-triggered cards.
- `landing-page-generator`: scaffolds hero (five variants), features, pricing table, FAQ with schema markup, testimonials, CTA and footer as TSX, with copy written in a chosen framework and an SEO checklist pass.

## Trigger conditions

`landing`: requests such as "create a landing page", "one-pager", "sales page", "I need a web page for X", when a premium single-file page is wanted. `landing-page-generator`: a landing, marketing or campaign page wanted as a Next.js component with Tailwind.

## Inputs and outputs

`landing` takes: product or service name with a one-to-two sentence pitch; audience register (technical, business, consumer, internal); brand colours as hex or "default"; tone (professional, playful, authoritative, minimal). Output: one HTML file on disk in Claude Code, or an HTML artifact in claude.ai.

`landing-page-generator` takes a structured brief: product, tagline, audience, pain point, key benefit, pricing tiers, one of four design styles, one of three copy frameworks. Output: TSX files with Tailwind classes, SEO meta and structured data.

## Tools and connectors required

`landing` ships `brand_palette_validator.py` and `html_validator.py`; `landing-page-generator` ships a scaffolder script and can call a brand-voice analyzer from another skill in the pack. All optional. Neither deploys anything: the owner still needs somewhere to host the file.

## Method it encodes

`landing` is opinionated about process and look. It asks its four questions one at a time, each with a stated reason, pushes back once on a vague pitch and then proceeds with a "generic positioning" caveat rather than stalling. If input is thin it invents copy and marks it with HTML comments. The default look is dark navy with a teal accent and Inter type, with a fixed list of animation patterns.

`landing-page-generator` maps brand voice to one of four style kits (dark SaaS, clean minimal, bold startup, enterprise) and to a copy framework (problem-agitate-solution, attention-interest-desire-action, before-after-bridge), generates sections in a fixed order, and sets explicit Core Web Vitals targets.

## Quality and depth

Both are long (10k to 15k characters) and concrete, with real code. But the taste is exactly what Anthropic's `frontend-design` skill calls a generated-page tell: dark background with one bright accent, gradient hero, identical rounded cards. `landing` permits invented copy, which for a local business means invented claims.

## Maintenance, licence and cost

MIT, free, in an actively pushed repository.

## Fit for a grooming business

Low. The section set is a software product page: hero, features, pricing tiers, closing CTA. There is no slot for hours, address and map, service menu with prices by size, before/after photos, Google review count, a booking embed or a tap-to-call button. Dark navy with parallax is the wrong register for a pet salon, and scroll animation costs load time on the phones that most local visitors use. `landing-page-generator` additionally assumes a Next.js codebase that no typical groomer has.

Where it could earn a place: a one-off **campaign page** (a holiday de-shedding special, a new-location announcement, a mobile-route launch) produced as a single HTML file and published through a host that accepts static files (see `wix--wix-plugin.md` and `hostinger--hostinger-plugin.md`). Even then, pair it with `frontend-design` for the look and `coreyhaines31--cro.md` for the structure, and replace every inferred line with real facts.

## How a groomer makes money with this

- Before installing, have someone technical read the instructions and scripts (the scripts were not opened here), and keep to that version.
- Use `landing` to get a campaign page drafted in minutes, override the palette with brand colours, set tone to playful, and delete the animation blocks.
- Add by hand what the skill omits: a `tel:` link button, the booking link, real prices, three real reviews used with permission. For a puppy offer, state your vaccine rule beside the price.
- Point one Google Business Profile post, or one ad with a spending cap and an end date, at the page and count bookings from it.

Example prompt: "Use the landing skill to draft a single-file page for my 'Puppy's First Groom' offer: $45, dogs under 6 months, Tuesdays to Thursdays. Beside the price, say: "Puppies must have the vaccines your vet says they need before a salon visit. Ask your vet when it is safe." Audience: consumers. Colours: #F4A7B9 primary, #2D4A53 accent. Tone: playful. No parallax or scroll animation. Do not invent any claim; leave a marked placeholder where a fact is missing. The only buttons are Book online (link) and Call (tel:)."
