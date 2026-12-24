---
title: Pet-specific skills, grooming-software agent surfaces and nearest substitutes - overview
domain: skills
type: pet-specific
angle: overview
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [comparison.md, ../_taxonomy.md, ../_agent-brief.md, ../../02-pet-grooming/_taxonomy.md, ../../03-pet-marketing/_taxonomy.md, ../../04-ai/_taxonomy.md, ../../05-lead-conversion/_taxonomy.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Pet-specific: overview

## What this category covers

Everything packaged for AI agents that is built for pet businesses (groomers, vets, boarding, daycare, trainers, walkers, pet retail), plus three things that decide what a groomer growth agent can actually do:

1. **Grooming and booking software surfaces**: which systems have a public API, an MCP server or agent skill, and built-in AI.
2. **AI agents sold as SaaS to pet businesses** (receptionists, front-office agents, AI-first grooming software).
3. **Nearest-substitute vertical skills** for other appointment-based local services (salon, barber, spa, dental, med-spa, home services), which show what a grooming version would look like.

Generic marketing, SEO, review, ads and CRM skills are owned by the other sixteen categories and only linked from here.

## Why it matters for grooming revenue

A growth agent earns money for a groomer only when it can see the calendar and client list and when its instructions know the trade (coat-type intervals, pet intake before quoting, scope of practice). This category answers both questions for December 2026, and the answer to both is "barely". That makes it the main source for the root gaps file.

## The landscape in a paragraph

After searching skills.sh, SkillsMP, Tessl, claudemarketplaces.com, skillsdirectory.com, vibehackers.io, kissmyskills.com, agensi.io, GitHub code search (fifteen query variants against `SKILL.md`), MCP directories, the n8n template gallery and the open web, I found about a dozen skills with a pet-business name. Only four have business intent and none is a usable English growth skill: a paid 35-line operations persona (Ferris), a closed client-communications kit with four uses (Agensi), a Portuguese marketing skill for Brazil (kursku), and a photo-portfolio process wrapper (AI-HIVE). The rest are consumer pet-care guides, a penetration-testing playbook that happens to own the "pet grooming" keyword, consumer booking and video-API wrappers, and mass-generated empty templates. Publishers are individuals and content mills; no grooming software vendor, no major skill author and no Anthropic plugin covers pets. On the software side, MoeGo and Gingr have real APIs (MoeGo's gated behind an account manager), ProPet and PetExec have partial ones, Square has the only official MCP server, and most grooming-native systems expose nothing. Veterinary is far better served than grooming on every axis. Install counts for every pet skill on skills.sh are in single or low double digits.

## Files in this folder

| File | One line |
|---|---|
| [comparison.md](comparison.md) | Side-by-side table, software x API/MCP/AI table, decision table, 22 specific gaps |
| **Pet-specific skills** | |
| [kissmyskills--ferris-pet-grooming-business-manager.md](kissmyskills--ferris-pet-grooming-business-manager.md) | Paid ($9) grooming operations persona skill; listing only, 35 lines |
| [agensi--pet-service-provider-comms-kit.md](agensi--pet-service-provider-comms-kit.md) | Report cards, incident reports, intake forms for pet businesses; right subject, text not public, unproven |
| [kursku--pet-business-marketing.md](kursku--pet-business-marketing.md) | The only substantive pet-business marketing skill; Portuguese, Brazil |
| [ai-hive--pet-grooming-portfolio-builder.md](ai-hive--pet-grooming-portfolio-builder.md) | Portfolio from real photos with consent and honesty rules; Chinese intake-sheet sibling |
| [nemovideo--dog-grooming-video.md](nemovideo--dog-grooming-video.md) | Grooming video scripts plus a cloud editing API wrapper |
| [ferroxlabs--pet-groomer.md](ferroxlabs--pet-groomer.md) | 480-line pet-owner grooming guide; coat-interval table is reusable |
| [theneoai--pet-groomer.md](theneoai--pet-groomer.md) | Groomer craft persona |
| [uphiago--recon-pet-grooming.md](uphiago--recon-pet-grooming.md) | Security recon skill for pet-care websites; not a business skill |
| [lokuli--book-pet-grooming.md](lokuli--book-pet-grooming.md) | Consumer-side MCP booking of groomers through a California marketplace |
| [andymclucas--moego-monday-sync.md](andymclucas--moego-monday-sync.md) | One salon's private MoeGo reconciliation skill; best integration lessons found |
| [bdunk881--gingr.md](bdunk881--gingr.md) | Community Gingr integration skill; unlicensed, header differs from spec |
| [cluster--boilerplate-and-consumer-pet-skills.md](cluster--boilerplate-and-consumer-pet-skills.md) | Empty template "grooming" skills and owner-side pet skills to skip |
| [cluster--veterinary-skills.md](cluster--veterinary-skills.md) | Vet clinical, communication and SEO skills; what transfers to grooming |
| [cluster--pet-mcp-servers.md](cluster--pet-mcp-servers.md) | PetSmart (unofficial), ezyVet (community), Pet Care AI, PetMath pay simulator, PawsRx published prices |
| [cluster--agent-templates-and-prompt-packs.md](cluster--agent-templates-and-prompt-packs.md) | Two n8n grooming templates (the reminder one is miswired), a Jotform agent, a prompt guide; GPT Store findings |
| **Grooming and booking software** | |
| [moego--open-api-and-ai.md](moego--open-api-and-ai.md) | Documented REST API and webhooks, key via account manager; Smart Schedule; no official MCP, no free-form messaging |
| [gingr--partner-api.md](gingr--partner-api.md) | 208-operation read-write API with self-issued key; no official MCP, no messaging, no native AI found |
| [cotlet--grooming-software-browser-mcp.md](cotlet--grooming-software-browser-mcp.md) | Unofficial hosted browser that lets an agent work inside MoeGo, Gingr, Groomer.io and others as you; new, with privacy and contract risks |
| [square--mcp-server.md](square--mcp-server.md) | Official Square MCP server (beta): reads and writes bookings and customers; booking writes need a paid Appointments plan |
| [vagaro--api-and-vera.md](vagaro--api-and-vera.md) | Gated API, webhooks, Vera chat and SMS receptionist |
| [cluster--pet-software-with-partial-surface.md](cluster--pet-software-with-partial-surface.md) | ProPet (beta API), PetExec, Time To Pet (Zapier triggers), DaySmart Pet |
| [cluster--general-booking-tools.md](cluster--general-booking-tools.md) | Fresha (AI Concierge), Booksy, Acuity (open API), GlossGenius |
| [cluster--grooming-software-no-agent-surface.md](cluster--grooming-software-no-agent-surface.md) | Pawfinity, Groomer.io, Groomsoft, PetLinx, Easy Busy Pets, PetPocketbook, Kennel Connection |
| **SaaS agents** | |
| [groomify--ai-agents.md](groomify--ai-agents.md) | New grooming software sold as eight AI agents; closed, unproven |
| [cluster--ai-receptionists-for-pet-businesses.md](cluster--ai-receptionists-for-pet-businesses.md) | AgentZap, FetchDesk, PupPilot, Scritch, PetDesk, Carly and general tools: what each really claims |
| **Nearest substitutes** | |
| [cluster--salon-barber-spa-skills.md](cluster--salon-barber-spa-skills.md) | Thai salon-owner playbook, Portuguese salon marketing, barber role, consumer booking CLIs |
| [cluster--other-local-service-vertical-skills.md](cluster--other-local-service-vertical-skills.md) | Vertical SEO pack, dental skills, generic local packs, n8n salon templates |
| [seldonframe--ai-front-office.md](seldonframe--ai-front-office.md) | Open-source site, booking, intake, CRM and agent bundle for local businesses |

## Choices made

- Software vendors with something real each got a file where the surface is substantial (MoeGo, Gingr, Square, Vagaro, Groomify); smaller surfaces are grouped in three cluster files with one section or row per vendor, to stay near the brief's file target.
- Square's MCP server is filed here because it is the only official MCP route to a groomer's booking data; `ops-and-bookkeeping/` and `crm-and-automation/` should link to it.
- `source_url` in a cluster file is the first source opened; the other sources are linked in the body.
- Prices and star counts are as observed on 2026-12-24.

## Checked and dropped

- **Enterprise-DNA-OS/pet-grooming-for-claude-code**: appeared in web search as a salon system run from Claude Code; the repository returns 404. Not catalogued.
- **Vinkius "MoeGo MCP server"**: appeared in search; page returned 404. Not catalogued. Truto's MoeGo and Gingr integrations are noted in those files.
- **Voiceflow "AI Agent for Pet Groomers"**: page returned 410 Gone.
- **Wonderchat "Pet Grooming Booking AI Agent Template"**: generic product landing page, not a template.
- **Ciela "pet grooming booking recovery" n8n template**: redirected to a different domain; not followed.
- **Scritch**: third-party profiles only; the domain tried did not resolve. Mentioned as unverified in the receptionist cluster.
- **"Goodcall for groomers"**: no such product found; Goodcall is a general phone agent with a veterinary guide.
- **PetDesk as an AI receptionist for groomers**: not supported by PetDesk's homepage (vet-only; AI product is a scribe).
- **FetchDesk AI**: a landing page and directory listings, with very few reviews. One five-star review reports 149 bookings in 30 days but does not name its trade. Results are unverified.
- **discoveraiskills.com book-pet-grooming pages**: HTTP 402; the skill text was read from a GitHub mirror instead.
- **Custom GPTs** ("Data Privacy for Pet Grooming Services", "Pet Grooming Guru", "PetCare Guru"): seen in search and third-party directories, not opened in ChatGPT; not catalogued.
- **Consumer pet skills** (agensi `pet-care-routine`, FerroxLabs `pet-trainer`, `pet-behaviorist`, `new-pet-guide`, `dog-training-fundamentals`, jeffreytse crate-training, hermes-hq travel-with-pet, PawLine guides MCP, pet product recall MCP, weather-pet-forecast): for owners, not businesses.
- **Pet retail API skills** (scavio `petz-api`, `cobasi-api`; Swagger "petstore" demos; yihui-dev pet-store theme): Brazilian retailer price lookups and API demos; irrelevant.
- **Virtual-pet and desktop-pet skills** (`hatch-pet` and many others): dominate "pet" searches on skills.sh and SkillsMP; unrelated.
- **"Grooming" skills that are backlog grooming or 3D hair grooming** (Blender, Maya, scrum): unrelated.
- **carlosmsanchezm/daycare-agent**: a children's daycare operations agent, not pet daycare.
- **K-Dense veterinary-microbiologist, proophboard animal-shelter-academy, taiwan-animal-shelter**: research, a training example and a Taiwanese shelter data skill; out of scope.
- **claudepluginhub.com, claude-plugins.dev, agentskill.sh, cursor.directory**: search pages returned no results to a non-browser fetch; no pet entries could be confirmed or ruled out there.
- **Tessl registry**: search for "grooming" returned only unrelated developer skills.
- **Smithery and PulseMCP**: no pet-business servers surfaced in web search; not searched through their own UIs.
- **Zapier, Make, Lindy, Relevance template galleries**: no grooming or vet template surfaced in search; Zapier has app pages for Time To Pet (triggers only). The Gingr Zapier URL tried returned 404.

## Could not verify

- Gingr's help-centre API articles (HTTP 403). The API spec gives one place to create a key and third parties give another; which is current is unconfirmed.
- That Square's Free Appointments plan allows seller-level booking reads: this rests on a Square staff forum reply.
- Booksy's partner API and Fresha's lack of one (third-party sources only).
- Acuity's developer site was read by keyword scan after the page fetcher was rate-limited.
- Groomsoft, Kennel Connection (pages unreadable); PetLinx, Easy Busy Pets, PetPocketbook (keyword scan only).
- The text of Ferris, the Agensi comms kit, and the full body of recon-pet-grooming.

## Related knowledge in the other domains

- Trade and operations: [../../02-pet-grooming/_taxonomy.md](../../02-pet-grooming/_taxonomy.md), [capacity and scheduling](../../02-pet-grooming/capacity-scheduling/_overview.md), [no-shows and deposits](../../02-pet-grooming/no-shows-deposits/_overview.md), [pricing](../../02-pet-grooming/pricing/_overview.md), [add-ons](../../02-pet-grooming/add-ons-upsells/_overview.md), [safety and handling](../../02-pet-grooming/safety-animal-handling/_overview.md).
- Pet marketing: [../../03-pet-marketing/_taxonomy.md](../../03-pet-marketing/_taxonomy.md), [rebooking and retention](../../03-pet-marketing/rebooking-and-retention/_overview.md), [reminders and win-back](../../03-pet-marketing/reminders-email-sms-winback/_overview.md), [reviews](../../03-pet-marketing/reviews-and-reputation/_overview.md), [Google Business Profile](../../03-pet-marketing/google-business-profile-local-seo/_overview.md), [referrals](../../03-pet-marketing/referral-programs/_overview.md).
- AI: [../../04-ai/_taxonomy.md](../../04-ai/_taxonomy.md) (types B1 `ai-receptionist-and-phone`, B2 `grooming-software-ai-features`, D9 `data-and-integrations`, D12 `ai-growth-agent-opportunity`), [grooming software integration access](../../04-ai/no-code-workflows/grooming-software-integration-access.md), [risks and compliance](../../04-ai/risks-and-compliance/_overview.md).
- Lead conversion: [../../05-lead-conversion/_taxonomy.md](../../05-lead-conversion/_taxonomy.md), `../../05-lead-conversion/pet-industry-specifics/grooming-intake-before-quoting/`.
- General marketing: [booking funnel](../../01-marketing/booking-funnel/_overview.md), [legal compliance](../../01-marketing/legal-compliance/_overview.md).

## How a groomer makes money with this

- Skip the pet-named skills for growth work; use the generic local-business skills in the other categories with your own salon fact sheet.
- Check your software's row in the table in [comparison.md](comparison.md) and take the most direct data route it allows, read-only to start: Square MCP, a Gingr or ProPet key, a MoeGo request to your account manager, or a monthly export.
- Start with three habits that need no vendor: a report card with the next due date after every groom (held if the pet was hurt or unwell, so a person calls instead); a weekly overdue list, texting only clients with a written opt-in to marketing texts and leaving out STOP replies, open complaints and pets that have died; and one missed-call text-back with intake questions and "if your pet is hurt or ill, please call your vet now".
