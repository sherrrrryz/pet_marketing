---
title: Content and copy skills — overview
domain: skills
type: content-and-copy
angle: overview
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [comparison.md, ../_taxonomy.md, ../../01-marketing/website-conversion-optimization/_overview.md, ../../01-marketing/local-seo-google-business-profile/_overview.md, ../../03-pet-marketing/price-increases-and-communication/_overview.md, ../../01-marketing/legal-compliance/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Content and copy skills

## What this category covers

Packaged agent capabilities whose main job is producing or improving written words for a business: page copywriting, copy editing, content planning, long-form and blog drafting, brand-voice definition and review, "humanizer" skills that strip machine-sounding prose, lead-magnet planning and public relations. Social posts, email and SMS copy, and ad copy are owned by other categories (`../social-and-video/`, `../email-and-sms/`, `../paid-ads/`) and appear here only as links. Visual brand identity belongs to `../design-and-brand/`; page building to `../cro-and-landing-pages/`; offers and pricing to `../strategy-and-planning/`.

## Why it matters for grooming revenue

A groomer's written surface is small and every piece of it touches money: service pages decide whether a searcher books; the price-increase letter decides how many clients stay; deposit, matting and no-show policies decide whether fees are paid or argued; the voice across all of it decides whether a client feels they are dealing with a person they trust with their dog. Most owners write these once, in a hurry, and never revisit them. Skills in this category make a good first version and a yearly edit cheap. They do not make copy true or local; the owner still has to supply facts, proof and place.

## Files in this folder

| File | One line |
|---|---|
| [comparison.md](comparison.md) | Side-by-side table, how the skills differ, which to pick per grooming job, gaps |
| [cluster--anthropic-marketing-content-drafting.md](cluster--anthropic-marketing-content-drafting.md) | Anthropic marketing plugin `content-creation` + `draft-content`: template-driven drafts for six content types (installed) |
| [anthropic-marketing--brand-review.md](anthropic-marketing--brand-review.md) | Review against a voice guide, severity-rated, with an always-on claims screen; includes a voice-guide template (installed) |
| [anthropic-design--ux-copy.md](anthropic-design--ux-copy.md) | Microcopy for buttons, errors, empty states, confirmations (installed) |
| [anthropic-small-business--content-strategy.md](anthropic-small-business--content-strategy.md) | Reads sales data and writes a 30-day "what to promote" brief; built for owner-operators |
| [tribe-ai--brand-voice.md](tribe-ai--brand-voice.md) | Partner plugin: discover brand material, generate guidelines, enforce voice |
| [anthropic-skills--internal-comms.md](anthropic-skills--internal-comms.md) | Example skill for staff updates, newsletters and FAQs; a pattern more than a tool |
| [anthropic-skills--doc-coauthoring.md](anthropic-skills--doc-coauthoring.md) | Three-stage document workflow ending in a fresh-reader test |
| [coreyhaines31--copywriting.md](coreyhaines31--copywriting.md) | Page copy with diagnosis, a three-question gate, claim-substantiation rules and an AI-tell blacklist |
| [coreyhaines31--copy-editing.md](coreyhaines31--copy-editing.md) | Seven Sweeps editing, expert-panel scoring, content refresh |
| [coreyhaines31--content-strategy.md](coreyhaines31--content-strategy.md) | Pillars, clusters, weighted topic scoring, information-gain gate |
| [coreyhaines31--lead-magnets.md](coreyhaines31--lead-magnets.md) | Format, gate, delivery and promotion plan for a free download |
| [coreyhaines31--public-relations.md](coreyhaines31--public-relations.md) | Earned media and crisis response, written for software companies |
| [blader--humanizer.md](blader--humanizer.md) | 26-pattern rewrite that protects facts and matches a writing sample; mentions Sepia as an alternative |
| [cluster--alirezarezvani-content-skills.md](cluster--alirezarezvani-content-skills.md) | Six skills: an article pipeline and a humanizer with Python scorers, plus relatives of the Haines copy skills |
| [cluster--kostja94-copywriting-and-article.md](cluster--kostja94-copywriting-and-article.md) | Dense, compliance-cited rules for short copy and articles; topic-swap test |
| [indranilbanerjee--content-engine.md](indranilbanerjee--content-engine.md) | Agency-grade gated pipeline with brand profiles, claim verification and bring-your-own-words mode |
| [robpalmer99--direct-response-copy.md](robpalmer99--direct-response-copy.md) | Classic direct-response craft and seven copywriters' frameworks |
| [wondelai--storybrand-messaging.md](wondelai--storybrand-messaging.md) | StoryBrand seven-part messaging with a 10-point diagnostic |
| [arnabbagxd--brand-voice.md](arnabbagxd--brand-voice.md) | Seven questions in, eight-part voice guide out |
| [jimleuk-n8n--brand-voice-blog-workflow.md](jimleuk-n8n--brand-voice-blog-workflow.md) | n8n template: learn voice from past posts, draft to WordPress (listing only) |
| [cluster--custom-gpts-copywriting.md](cluster--custom-gpts-copywriting.md) | Five GPT Store writing GPTs known only from a third-party roundup (listing only) |
| [cluster--cursor-copy-rules.md](cluster--cursor-copy-rules.md) | A Cursor rule and a Cursor skill for landing-page copy |

## The landscape

Writing is the most crowded skill category. GitHub repository searches run on 2026-12-24 for copywriting, humanizer, brand-voice, StoryBrand, Hormozi and direct-response skills each returned many repositories, and skills.sh lists several skills under each of those names. Twenty-two files here cover about forty individual skills, templates and GPTs chosen for being installed, official, most starred, or representative of a family.

Four kinds of publisher matter:

- **Anthropic**, through the `marketing`, `design` and `small-business` knowledge-work plugins, the partner-built `brand-voice` plugin, and the example skills repository. Broad, safe, shallow to medium in depth; the small-business plugin is the only one written for owner-operators.
- **Corey Haines's marketingskills** (68.2k stars), the reference pack for marketing skills: deep, versioned, frequently revised, and the source that other packs resemble. The same-named skills in alirezarezvani/claude-skills (31.6k stars) share its structure and much of its wording at an earlier revision, with Python scoring scripts added.
- **Single-purpose specialists.** blader/humanizer (84.0k stars) is the most starred skill reviewed here. Book-to-skill packs such as wondelai/skills (3.8k) package named frameworks. Practitioner sets such as Rob Palmer's package direct-response craft.
- **Heavy pipelines for agencies**, chiefly digital-marketing-pro, with scripts, gates and audit trails.

Outside Claude-style skills, equivalents are thinner: custom GPTs exist in number but cannot be inspected, n8n templates automate blog production without editorial judgment, and Cursor has almost no copy rules of its own.

Two shifts are visible across the better skills in 2026. First, anti-AI-writing rules have moved from word lists ("delve") to sentence shapes (staged contrasts, negation lists, tidy closers), and the most careful authors say plainly that their detectors are weak. Second, rules against inventing proof have become explicit, with placeholders such as `[NEED: ...]` and labels for unverified claims, sometimes citing FTC rules.

Nothing in this category was written for a local service business, let alone for groomers. The closest are the Anthropic small-business plugin (owner-operator framing) and StoryBrand (service-business examples).

## Checked and dropped

- **anthropics/skills `brand-guidelines`**: exists, but it applies Anthropic's own colours and fonts to documents. Visual, and not a writing skill; left to design-and-brand.
- **alirezarezvani `content-creator`**: exists only as a deprecated redirect; covered inside the cluster file. Its `brand-guidelines` skill is mainly visual identity.
- **kostja94 page skills (services, pricing, refund policy)**: now stubs pointing to kostja94/pagina `page-builder`; the service-page reference there was spot-checked and is written for B2B service and solution pages. Left to cro-and-landing-pages.
- **Anthropic small-business `brand-style`**: sets colours and output format, not voice. Left to design-and-brand.
- **Nanako0129/sepia** (4.1k stars, MIT): a real and interesting de-AI skill, but its document routes are fiction and software-team writing. Mentioned in the humanizer file only.
- **op7418/Humanizer-zh** (25.5k stars): Chinese-language port of humanizer; out of scope for an English-only US audience.
- **Hormozi-named skills** (zacker-tech/hormozi-skills, itsfromgaurav/grand-slam-offer-skill, Jakeschincariol/founder-skill, wondelai `hundred-million-offers`): they exist, but they are about offers and business diagnosis. Left to strategy-and-planning; not opened here.
- **Other StoryBrand skills** (vjanma/storybrand, karnonson and guia-matthieu listings on skills.sh): seen in search results only; one representative was catalogued.
- **Other direct-response sets** (coleschaffer/copywritingskills-rmbc with 42 skills, brandonuttley/direct-response-copywriting-skill, igoroliveirg/claude-copy): file trees seen, skill text not read. The RMBC set is aimed at direct-to-consumer product funnels.
- **OpenClaudia `copywriting`**: opening lines read; a generic direct-response copy skill with nothing distinctive. onewave-ai/claude-skills and thatrebeccarae/claude-marketing (now redirecting to dgtldept/claude-marketing): repositories confirmed to exist, content skills not opened.
- **arturseo-geo/marketing-skill, matt-kenyon/claude-code-copywriting-skill**: small framework-collection skills seen in search; not opened.
- **cursor.directory**: no dedicated copywriting rule found.
- **Individual GPT Store pages**: not machine-readable; see the custom-GPT cluster.
- **Other n8n blog templates** (workflows 6117, 3974, 7962 and others in search results): not opened.

## Related knowledge in the other domains

- Service and pricing page structure, trust signals: [../../01-marketing/website-conversion-optimization/_overview.md](../../01-marketing/website-conversion-optimization/_overview.md)
- Local landing pages and Google Business Profile content: [../../01-marketing/local-seo-google-business-profile/_overview.md](../../01-marketing/local-seo-google-business-profile/_overview.md) and [../../03-pet-marketing/google-business-profile-local-seo/_overview.md](../../03-pet-marketing/google-business-profile-local-seo/_overview.md)
- Price-increase letters: [../../03-pet-marketing/price-increases-and-communication/_overview.md](../../03-pet-marketing/price-increases-and-communication/_overview.md)
- Claims, testimonials and consent rules: [../../01-marketing/legal-compliance/_overview.md](../../01-marketing/legal-compliance/_overview.md)
- Policies, service menu and the trade itself: [../../02-pet-grooming/_taxonomy.md](../../02-pet-grooming/_taxonomy.md)
- AI prompts, workflows and risks: [../../04-ai/_taxonomy.md](../../04-ai/_taxonomy.md)
- Lead handling scripts: [../../05-lead-conversion/_taxonomy.md](../../05-lead-conversion/_taxonomy.md)

## Choices made

- `content-creation` and `draft-content` were merged into one cluster file because they cover identical ground.
- Two finds outside the starting list were added because they are official and directly relevant: the Anthropic `small-business` plugin's `content-strategy` and the partner-built `brand-voice` plugin.
- Star counts, push dates and licences were read from the GitHub API on 2026-12-24.

## How a groomer makes money with this

Before installing any community skill, have someone read its instructions and every script, and install from that exact source.

1. Write a one-page voice guide once (`brand-voice` or the template inside `brand-review`).
2. Rewrite the homepage and the top three service pages with a copy skill that refuses to invent proof, then collect the proof it asks for.
3. Run every page and letter through a humanizer with three samples of the owner's real writing.
4. Before each price increase, draft the letter, review it for tone and claims, and reader-test it. Keep signed policies in their approved wording; any rewrite needs a fresh check.
5. Publish one locally specific article a month only if it passes an information-gain or topic-swap test; otherwise spend the hour on service pages.

The decision table in [comparison.md](comparison.md) names the skill for each step.
