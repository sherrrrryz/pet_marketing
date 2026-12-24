---
title: Social and video skills — overview
domain: skills
type: social-and-video
angle: overview
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [comparison.md, ../_taxonomy.md, ../../03-pet-marketing/_taxonomy.md, ../../01-marketing/_taxonomy.md, ../../04-ai/_taxonomy.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Social and video skills

## What this category covers

Packaged agent capabilities for organic social media and short video: skills that write posts and plan calendars, connectors that publish and schedule, skills and tools that produce video or audio, and skills for creator, ambassador and community programs. Paid social belongs to `../paid-ads/`; Canva, Figma and brand identity to `../design-and-brand/`; long-form copy to `../content-and-copy/`; voice and chat agents to `../lead-handling-and-sales/`.

## Why it matters for grooming revenue

Grooming is a visual, local, repeat service. A before/after of a real dog is the cheapest proof a salon has, and it is produced as a by-product of every appointment. The constraint is the owner's time between dogs, not ideas. The useful question for each skill here is therefore narrow: does it shorten the path from two phone photos to a published post on Instagram, Facebook, TikTok and Google Business Profile, with the pet owner's consent and a booking link, without the groomer sitting at a computer?

## Files in this folder

| File | One line |
|---|---|
| [comparison.md](comparison.md) | Side-by-side table, write vs publish vs video split, decision table, gaps |
| [coreyhaines31--social.md](coreyhaines31--social.md) | Deepest post-writing and calendar skill; writes only, hands off to a scheduler |
| [anthropic-small-business--social-content-engine.md](anthropic-small-business--social-content-engine.md) | Owner-facing rolling calendar with voice-matched captions and Canva graphics; schedules only through HubSpot, else CSV |
| [coreyhaines31--video.md](coreyhaines31--video.md) | Router for choosing a video production route and tool |
| [coreyhaines31--image.md](coreyhaines31--image.md) | Chooses generate, edit, design or photograph; social sizes |
| [coreyhaines31--influencer-marketing.md](coreyhaines31--influencer-marketing.md) | Creator and ambassador deals with firm FTC disclosure rules |
| [coreyhaines31--community-marketing.md](coreyhaines31--community-marketing.md) | Owned communities and advocate programs |
| [cluster--alirezarezvani-social-skills.md](cluster--alirezarezvani-social-skills.md) | Post writer, strategy and calendar planner, metrics calculator with scripts |
| [cluster--digital-marketing-pro-social-and-video.md](cluster--digital-marketing-pro-social-and-video.md) | Strategy, calendar, approval-gated scheduling, video scripts and packaging |
| [cluster--kostja94-platform-and-video-skills.md](cluster--kostja94-platform-and-video-skills.md) | TikTok search captions, Pinterest, video strategy, creator programs |
| [postiz--postiz-agent.md](postiz--postiz-agent.md) | Official marketplace plugin; CLI and MCP that publish to 28+ channels |
| [buffer--buffer-mcp.md](buffer--buffer-mcp.md) | Official hosted MCP; publishes and schedules on a free plan |
| [ayrshare--ayrshare-claude-plugin.md](ayrshare--ayrshare-claude-plugin.md) | Official plugin and MCP with validation and confirmation hook; $149/month and up |
| [metricool--metricool-mcp.md](metricool--metricool-mcp.md) | Vendor MCP centred on analytics, best times, competitors; also schedules |
| [hootsuite--mcp-servers.md](hootsuite--mcp-servers.md) | Four vendor MCP servers: publishing, inbox, listening, advocacy |
| [cluster--instagram-graph-api-mcp.md](cluster--instagram-graph-api-mcp.md) | Community servers that post, read comments and messages on one Instagram account |
| [heygen--hyperframes.md](heygen--hyperframes.md) | Official marketplace plugin; HTML rendered to video, good for reusable templates |
| [remotion--remotion-best-practices.md](remotion--remotion-best-practices.md) | Official Remotion skills; React video, licence threshold at 3 people |
| [heygen--heygen-skills.md](heygen--heygen-skills.md) | Avatar and presenter video, translation, official MCP |
| [runway--runway-api.md](runway--runway-api.md) | Official marketplace plugin, but for developers integrating Runway's API |
| [elevenlabs--skills-and-mcp.md](elevenlabs--skills-and-mcp.md) | Voice isolation, transcription, voiceover, dubbing |
| [n8n--instagram-openai-graph-api-template.md](n8n--instagram-openai-graph-api-template.md) | Non-Claude equivalent: fixed workflow with email approval before publishing |

## The landscape in a paragraph

Twenty-one items are cataloged, covering roughly forty individual skills and servers. They fall into three layers that rarely overlap. Writing skills come from community packs: coreyhaines31/marketingskills (68.2k stars) sets the pattern, alirezarezvani/claude-skills (31.6k) reuses much of it, and kostja94 and digital-marketing-pro add platform rules and process control. Anthropic's `social-content-engine` is the one skill that spans writing, graphics and scheduling, the last only with a paid HubSpot tier. Publishing is done by vendor connectors: Buffer, Postiz, Metricool, Hootsuite and Ayrshare all now run official MCP servers or plugins, and two video vendors plus Postiz sit in the official Claude Code plugin marketplace. Video production is dominated by developer frameworks (HyperFrames at 113k stars, Remotion at 81k) and vendor generation tools (HeyGen, Runway, ElevenLabs). Almost everything is free or free-tier at the skill level; cost sits in the scheduler subscription and in generation credits. Nothing in the category is written specifically for a local service business, and nothing mentions pets.

## Choices made

- Near-identical skills from one publisher are grouped in `cluster--` files.
- Counts of stars are as returned by the GitHub API on 2026-12-24.
- The Anthropic `marketing` plugin's `content-creation` and `draft-content` skills include social post formatting; they are owned by `../content-and-copy/` and not duplicated here.
- Canva is owned by `../design-and-brand/`; the coreyhaines31 `image` skill is filed here because its grooming use is post graphics.
- Google Business Profile posting is noted where a scheduler supports it; profile optimisation belongs to `../seo-and-local-seo/`.

## Checked and dropped

- `ayrshare/marketingskills`: exists, but is an older 25-skill copy of the coreyhaines31 pack with no Ayrshare content. Noted inside the Ayrshare file.
- kostja94 Instagram, Facebook, Nextdoor and YouTube Shorts skills: do not exist in the repository tree. Its `youtube`, `x`, `linkedin`, `reddit` and other platform skills exist but were not read.
- digital-marketing-pro platform-specific Instagram, TikTok, Facebook and Nextdoor skills: none found; it has general social, influencer and video skills only.
- Later MCP: no official server found; only a third-party marketplace listing. Dropped.
- TikTok official MCP for organic publishing: not found. Third-party servers and vendor claims were seen in search results and not verified.
- Meta official MCP for organic Instagram or Facebook posting: not found; Meta's hosted connector is described elsewhere as ads-only. Community Instagram servers are cataloged instead.
- Nextdoor: no agent skill found. Search results show an approval-gated publishing API and third-party servers, one using browser login; none verified, none cataloged.
- CapCut: no official MCP server or skill found; several unofficial community projects seen in search results, not opened.
- Custom GPTs for social captions: the GPT Store page returned no readable content and no specific GPT could be opened, so none is cataloged.
- `metricool/mcp-metricool` GitHub repository: named by the vendor but returned "not found"; the Metricool file relies on the vendor page and the PyPI README, which disagree on the plan needed.
- alirezarezvani `x-twitter-growth`, `youtube-full`, `video-content-strategist`, six LinkedIn skills and a `video/` folder of director-style skills: exist, not read; low relevance to grooming.
- ElevenLabs local MCP repository: deprecated by its own README in favour of a hosted server; covered inside the ElevenLabs file.

## Related knowledge in other domains

- What to post and how to shoot it for groomers: `social-media-content` and `pet-photo-and-video-production` in [../../03-pet-marketing/_taxonomy.md](../../03-pet-marketing/_taxonomy.md).
- Organic social and creative production in general: `organic-social-short-video` and `creative-production-photo-video` in [../../01-marketing/_taxonomy.md](../../01-marketing/_taxonomy.md).
- Endorsements, giveaways and disclosure: [../../01-marketing/legal-compliance/ftc-reviews-and-endorsements.md](../../01-marketing/legal-compliance/ftc-reviews-and-endorsements.md), [../../01-marketing/legal-compliance/sweepstakes-and-contests.md](../../01-marketing/legal-compliance/sweepstakes-and-contests.md).
- AI content labelling and copyright: [../../04-ai/risks-and-compliance/ai-disclosure-laws-by-state.md](../../04-ai/risks-and-compliance/ai-disclosure-laws-by-state.md), [../../04-ai/risks-and-compliance/copyright-and-ai-content.md](../../04-ai/risks-and-compliance/copyright-and-ai-content.md).
- Google Business Profile posts: [../../03-pet-marketing/google-business-profile-local-seo/_overview.md](../../03-pet-marketing/google-business-profile-local-seo/_overview.md).
- Referral and ambassador programs: [../../03-pet-marketing/referral-programs/_overview.md](../../03-pet-marketing/referral-programs/_overview.md).

## How a groomer makes money with this

Before installing any community skill, have someone read its instructions and every script, and install from that exact source.

1. Start with one writing skill and one publishing connector: `social-content-engine` (keeps the calendar) or coreyhaines31 `social` (stronger hooks), plus Buffer's free plan.
2. Make consent a habit at check-in: a separate, optional tick-box for photo and video use that the owner signs or ticks themselves, recorded with the client.
3. From every standout groom of a pet with that permission, capture a before photo, an after photo and a ten-second clip; dictate two sentences.
4. Batch once a week: have the assistant turn the week's material into drafts for Instagram, Facebook and Google Business Profile, approve on a phone.
5. Put one booking action on every post and ask every new client how they found you.
6. Add video templating or analytics connectors only after posting is consistent for a month.
