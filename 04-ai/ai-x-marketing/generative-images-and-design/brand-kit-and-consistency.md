---
title: Brand kit and visual consistency with AI tools
domain: ai
type: generative-images-and-design
angle: brand-kit-and-consistency
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, tool-comparison.md, playbook.md, prompts-and-templates.md, print-and-signage.md, licensing-and-authenticity.md, ../generative-copywriting/brand-voice-setup.md, ../../../01-marketing/positioning-branding/brand-identity-basics.md, ../../../01-marketing/positioning-branding/naming.md, ../../../03-pet-marketing/positioning-and-niches/niche-selection-framework.md, ../../../06-skills/design-and-brand/_overview.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Brand kit and visual consistency

AI makes it easy to produce a different-looking graphic every day. That is the problem. A pet owner who sees your van, then your Instagram, then a door hanger should recognize one business. This file sets up a brand kit once, in about 90 minutes, so that every later graphic is a five-minute job that looks like yours. Brand strategy itself (who you are for, what you stand for) is in [01-marketing/positioning-branding](../../../01-marketing/positioning-branding/brand-identity-basics.md); the written equivalent of this file is [brand-voice-setup.md](../generative-copywriting/brand-voice-setup.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## What goes in the kit

| Item | Rule | Why |
|---|---|---|
| Logo | Three files: full color, one-color dark, one-color white. Vector (SVG or PDF) plus transparent PNG | The white version goes on photos and on the van |
| Colors | 1 primary, 1 accent, 1 dark text color, 1 light background. Written as hex codes | AI tools and printers need the codes, not "teal" |
| Fonts | 1 heading font, 1 body font. No script font for prices or phone numbers | Legibility at a distance |
| Photo style | One sentence: "Real dogs, natural light, plain background, eye level" | Tells staff what to shoot and what to reject |
| Illustration style | One sentence plus 2-3 reference images, or "none" | Stops AI art from drifting to a new style each week |
| Layout rules | Logo position, margin, where the offer goes | Makes templates |
| Never list | No AI-generated dogs presented as clients, no more than two fonts, no stretched logo | See [licensing-and-authenticity.md](licensing-and-authenticity.md) |

Canva tier limits (as of Dec 2026): Canva's pricing table lists 1 brand kit on Free (three colors maximum), 5 on Pro, 100 on Business ([Canva pricing](https://www.canva.com/pricing/)). Third-party comparisons report that font upload and transparent-background export need Pro ([Style Factory](https://www.stylefactoryproductions.com/?p=11539); unverified, check Canva). A single-location shop needs exactly one kit.

## 90-minute setup

**Step 1 (15 min): extract what you already have.** Upload a photo of your sign, van or business card to a chat assistant:

```
This is my grooming business's current sign. Extract: (1) the 3-5 main
colors as hex codes, (2) the closest free Google Fonts to the lettering,
(3) a one-sentence description of the visual style. Then tell me what is
inconsistent or hard to read at a distance. Do not redesign anything.
```

Check the hex codes with a color picker in Canva; assistants estimate colors from a photo and are often a shade off.

**Step 2 (15 min): choose the palette.** If you are starting from nothing:

```
I run a [gentle-handling / doodle-specialist / luxury spa / mobile] dog grooming
business in [city]. Typical client: [description]. Propose 3 color palettes,
each with: primary, accent, dark text, light background as hex codes. For
each, state the contrast ratio of dark text on the light background and of
white text on the primary. Reject any palette where either is under 4.5:1.
One sentence each on what feeling it gives. No pink-and-paw-print clichés
unless I ask.
```

The 4.5:1 figure is the WCAG AA contrast threshold for normal text (model knowledge). It matters for the 60-year-old client reading your price menu.

**Step 3 (20 min): load the kit.** In Canva: Brand > Brand Kit. Add logo files, the four hex codes (your main three on Canva Free) and both fonts. In Adobe Express the equivalent is Brands (feature names from model knowledge; unverified — check vendor site).

**Step 4 (30 min): build six master templates** (list below). Use real text and a real photo so you see the true result.

**Step 5 (10 min): write the one-page style sheet** and pin it by the front desk. Template at the bottom of this file.

## The six templates that cover 90% of what a shop posts

| # | Template | Sizes | Fixed parts | Variable parts |
|---|---|---|---|---|
| 1 | Before/after frame | 1080x1350 feed, 1080x1920 story | Logo corner, "Before / After" labels, colored border | Two real photos, dog's name, only with the owner's written yes to posting (a separate yes for paid ads) |
| 2 | Offer card | Feed, story, 4x6 print | Headline band, price circle, booking line | Offer, price, deadline |
| 3 | Opening / last-minute slot | Story | "Opening tomorrow" header, book button text. Read a new client's answers on bites, health, age and vaccines before confirming | Day, time, size limit |
| 4 | Review quote | Feed | Quote marks, logo; stars only if they match that review | Client's exact words and first name, with their permission |
| 5 | Tip / education | Feed carousel | Numbered header, body font | The tip |
| 6 | Notice (holiday hours, price change, closure) | Feed, story, door sign | Plain layout, large date | Dates and hours |

With Canva Pro's resize, one design becomes all the sizes in a click (Pro-only per [Canva pricing](https://www.canva.com/pricing/)). On Free, build the feed and story versions by hand once and duplicate them.

## Keeping AI-generated art on-brand

Generators have no memory of your brand unless you give it to them each time. Three methods, in order of effort:

1. **Style block.** Paste the same paragraph at the end of every image prompt. Example: "Flat vector illustration, thick rounded outlines, limited palette of #1F6F78, #F4A259, #FFF8F0 and #2B2B2B only, no gradients, no text, plenty of empty space top-left."
2. **Reference image.** Upload a previous graphic you liked and say "match this style exactly". ChatGPT and Gemini both accept image references (model knowledge; behavior varies by version).
3. **Canva brand kit.** Generate the art anywhere, then place it in a Canva template where colors, fonts and logo are applied by the kit. This is the reliable one. Generators regularly ignore hex codes; the template never does.

Check every generated image against the kit: are the colors actually yours? Recolor in Canva if not.

## Logo: what AI should and should not do

A logo is the one design job where a small spend on a human is still justified.

| Route | Cost (as of Dec 2026) | Result |
|---|---|---|
| AI logo maker (Looka) | About $20 for a PNG, $65 for vector files ([Review42](https://resources.review42.com/how-much-to-charge-for-logo-design/)) | Generic; other businesses can get near-identical marks |
| Canva logo template | Included | Canva says rights to a template logo are non-exclusive and it cannot be registered as a trademark ([Canva help](https://www.canva.com/help/trademarks-logo/)) |
| ChatGPT / Ideogram concept, then a freelancer redraws it as a vector | Subscription plus roughly $50-300 for a budget freelancer (range from 2026 pricing guides in search results, not traced to one page) | Original mark, proper files. Recommended |
| Design contest or experienced freelancer | 99designs contests reported at $249-$1,050 ([Review42](https://resources.review42.com/how-much-to-charge-for-logo-design/)); experienced freelancers commonly $300-$2,500 (pricing guides, as above) | Best quality; worth it for multi-location |

Why the redraw matters: an AI logo is a flat pixel image with small flaws (uneven curves, half-formed letters). A sign shop, embroiderer or wrap installer needs a vector. And the US Copyright Office's position is that prompts alone do not make you the author of an AI image ([Skadden summary](https://www.skadden.com/insights/publications/2025/02/copyright-office-publishes-report)), so a human-drawn final mark gives you something clearer to own. Details: [licensing-and-authenticity.md](licensing-and-authenticity.md).

Logo test before you commit:

- [ ] Readable at 1 inch wide (appointment card) and from 50 feet (van)
- [ ] Works in one color
- [ ] Business name legible without the icon
- [ ] A reverse image search and a USPTO name search show no near-twin grooming or pet business (search steps from model knowledge; a trademark attorney is the real check)

## One-page style sheet (copy, fill in, print)

```
[BUSINESS NAME] — how our stuff looks

LOGO: use the files in Canva > Brand Kit only. Never stretch, recolor or
      put it on a busy photo. White version on dark photos.
COLORS: Primary #______  Accent #______  Text #______  Background #______
FONTS: Headings ________  Body ________  Nothing else.
PHOTOS: real dogs we groomed, with a signed release. Natural light,
      plain wall, dog's eye level. Background clean-up is OK. Changing
      the dog or the coat is never OK.
AI ART: backgrounds, seasonal decorations and our mascot only, in this
      style: ____________________________________________
OFFERS: price in the circle, deadline under it, "Book: [link/phone]".
WHO APPROVES: __________ looks at every graphic before it posts or prints.
```

## Multi-location notes

- Use Canva Business (or Express team plans) so templates can be locked and each location edits only the variable fields. Lock and approval features: unverified — check vendor site.
- One brand kit per brand, not per location. Location differences are a text field (address, phone), not a color.
- Keep a "do not post" folder of rejected examples; new managers learn faster from wrong examples.
- A quarterly five-minute audit: screenshot each location's last nine Instagram posts side by side. If you can tell which location made which, the kit is not being used.

## How a groomer makes money with this

- **Recognition compounds across touches.** A mobile groomer whose van, door hangers and Facebook posts match gets counted as one business seen three times, not three unknowns. Route-density marketing depends on this: [03-pet-marketing/mobile-route-density-marketing](../../../03-pet-marketing/mobile-route-density-marketing/_overview.md).
- **Templates cut production time.** A new offer graphic from a blank page takes 30-45 minutes; from template 2 it takes about 5 (unsourced estimate). At four graphics a week that is roughly 7 hours a month back. It is worth cash only if you book dogs into it: two extra grooms a month at $75 is $150 for a home-based groomer, about $140 of it kept.
- **A proper logo file avoids reprint costs.** One banner or wrap rejected for a blurry logo can cost more than the $50-300 redraw (unsourced estimate).
- **Do this first:** steps 1-5 above, this week, before generating a single new image.
