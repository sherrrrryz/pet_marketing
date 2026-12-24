---
title: Pet-specific skills, grooming-software agent surfaces and nearest substitutes - comparison
domain: skills
type: pet-specific
angle: comparison
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [_overview.md, ../_taxonomy.md, ../_gaps-and-opportunities.md, ../_comparison-matrix.md, ../../02-pet-grooming/_taxonomy.md, ../../03-pet-marketing/_taxonomy.md, ../../04-ai/_taxonomy.md, ../../04-ai/no-code-workflows/grooming-software-integration-access.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Pet-specific: comparison

All facts observed 2026-12-24. "Not found" means searched for and not found, not proven absent. Verification level for each item is in its own file.

## 1. Everything pet-specific that exists (side by side)

| Skill | Publisher | Kind | Runs on | Scope | Depth | Opinionatedness | Required tools | Output format | Local-business fit (1-5) | Cost |
|---|---|---|---|---|---|---|---|---|---|---|
| [Ferris Pet Grooming Business Manager](kissmyskills--ferris-pet-grooming-business-manager.md) | KissMySkills | claude-skill (paid file) | Claude, ChatGPT, Gemini, Cursor, Codex | Salon ops: time per breed, buffers, retail margin, commission, handling | Shallow (35 lines per listing) | Low to medium: three scheduling steps previewed, rest not public | None | Chat text | 3 | $9 |
| [Pet Service Provider Comms Kit](agensi--pet-service-provider-comms-kit.md) | Ahmed Albadri / Agensi | claude-skill via MCP | Any MCP client | Report cards, incident reports, intake forms, daycare updates | Unknown (listing only) | Medium: observe-do-not-diagnose, describe-do-not-label | Agensi MCP sign-in | Ready-to-send messages | 3 | Free per listing |
| [pet-business-marketing](kursku--pet-business-marketing.md) | Cafe Code AI / kursku | claude-skill | Claude | Pet shop, vet, grooming, pet e-commerce marketing (Brazil, Portuguese) | Medium (176 lines) | Medium: concrete radii, budgets, timelines | None | Plans, captions, templates | 3 | Free |
| [Pet Grooming Portfolio Builder](ai-hive--pet-grooming-portfolio-builder.md) | AI-HIVE | claude-skill | Any skills agent | Portfolio from real photos; intake and handover sheets (Chinese sibling) | Medium process, no grooming knowledge | High on honesty and consent rules | None; vendor MCP for media | Folder, CSV, checklist, manifest | 3 | Free; paid media models |
| [dog-grooming-video](nemovideo--dog-grooming-video.md) | NemoVideo / ClawHub | claude-skill + cloud API | OpenClaw, Cursor | Scripts, captions and cloud editing of grooming video | Shallow | Low | NEMO_TOKEN | Scripts; rendered video | 3 | Free credits then paid |
| [pet-groomer (FerroxLabs)](ferroxlabs--pet-groomer.md) | FerroxLabs | claude-skill | Any skills agent | Pet-owner grooming guide | Deep for consumers (480 lines) | Low | None | Guide with tables | 2 | Free |
| [pet-groomer persona](theneoai--pet-groomer.md) | theNeoAI | claude-skill (persona) | Any skills agent | Groomer craft persona | Shallow main file | Low; safety rules | None | Chat advice | 2 | Free |
| [recon-pet-grooming](uphiago--recon-pet-grooming.md) | uphiago | claude-skill (security) | Claude Code | Security recon of pet-care websites | Medium | High, for pen-testers | Security CLI tools | Findings | 1 | Free |
| [book-pet-grooming](lokuli--book-pet-grooming.md) | Lokuli | mcp-server + skill | Any MCP client | Consumer finds and books a groomer | Shallow | None | Lokuli MCP | Booking | 2 | Free |
| [moego-monday-sync](andymclucas--moego-monday-sync.md) | andymclucas (one salon) | project skill | Claude Code | MoeGo export reconciliation | Deep (671 lines) | Very high; incident-driven rules | MoeGo export, own scripts | Divergence report | 2 (not reusable) | Free to read |
| [gingr](bdunk881--gingr.md) | bdunk881 | claude-skill | Any skills agent | Gingr data model and routines | Medium (219 lines) | Medium | Gingr API key | Messages, reports | 3 | Free |
| [Template and consumer pet skills](cluster--boilerplate-and-consumer-pet-skills.md) | lionelsimai, crawlora, Canifi, aiunlocked | skill-pack | Any skills agent | Name-only grooming "plans"; Rover lookups; owner pet care | None to shallow | None | None / Crawlora key | Generic tables; JSON | 1 | Free |
| [Veterinary skills](cluster--veterinary-skills.md) | OpenVet, alexclowe, keupera, manypicom | skill-pack | Claude Code, Cowork | Clinical evidence; client comms; vet SEO; selling to vets | Medium to deep | High in comms and SEO skills | None | Drafts, checklists | 3 | Free |
| [Pet MCP servers](cluster--pet-mcp-servers.md) | Strider Labs, NoBanks, MEOK, mayleaf, PawsRx | mcp-server | Any MCP client | PetSmart consumer booking; ezyVet records; pay-model simulator (PetMath); published salon prices (PawsRx); pet-care utilities | Shallow | None | Varies | Tool results | 1 | Free |
| [Cotlet](cotlet--grooming-software-browser-mcp.md) | Cotlet (Take Group) | mcp-server (unofficial, hosted browser) | Claude, ChatGPT, any MCP client | Agent works in your signed-in MoeGo, Gingr, Groomer.io and other software | Shallow | Low; asking first is only an instruction | Your software login, Cotlet credits | Page text, lists, on-screen changes | 3 | Trial, then from $29 per credit pack |
| [n8n / Jotform templates, prompt guide](cluster--agent-templates-and-prompt-packs.md) | n8n community, Jotform, Beginners in AI | agent-template | n8n, Jotform, any chat assistant | Reminders and follow-ups; photo-to-post; booking chat agent; seven prompts | Shallow; the reminder workflow is miswired | Low | Twilio, Sheets, Slack, Telegram | Texts, posts, calendar events | 3 | Free plus usage |
| [MoeGo Open API](moego--open-api-and-ai.md) | MoeGo | vendor API (no official MCP) | HTTP | Read-write: customers, pets, leads, appointments. Read only: orders, memberships, reviews. No free-form messaging | Deep | n/a | Key via account manager | JSON | 4 | Subscription |
| [Gingr API](gingr--partner-api.md) | Gingr | vendor API (no MCP) | HTTP | 208 operations, read-write: bookings, owners, pets, invoices, payments. No messaging | Deep | n/a | X-Api-Key | JSON | 4 | Subscription |
| [Square MCP server](square--mcp-server.md) | Square | mcp-server (official, beta) | Claude, ChatGPT, Cursor, others | Reads and writes customers, orders, catalog and bookings; seller-level booking writes need a paid Appointments plan | Deep | n/a | OAuth or token | Tool results | 4 | Free |
| [Vagaro API and Vera](vagaro--api-and-vera.md) | Vagaro | vendor API + built-in AI | Vagaro | Gated API, 4 webhook families, chat and SMS AI | Medium | Narrow by design | Approval | JSON; chat replies | 3 | Subscription |
| [ProPet, PetExec, Time To Pet, DaySmart Pet](cluster--pet-software-with-partial-surface.md) | various | vendor surfaces | HTTP, Zapier | Partial APIs, triggers, vendor AI | Medium | n/a | Keys / Zapier | JSON | 3 | Subscription |
| [Fresha, Booksy, Acuity, GlossGenius](cluster--general-booking-tools.md) | various | vendor surfaces | Vendor products | One open API (Acuity), one voice AI (Fresha), two closed | Medium | n/a | Varies | Varies | 3 | Subscription |
| [No-surface grooming software](cluster--grooming-software-no-agent-surface.md) | Pawfinity, Groomer.io and five more | none | Vendor products | Nothing connectable found | None | n/a | Exports only | CSV | 1 | Subscription |
| [Groomify](groomify--ai-agents.md) | Groomify | saas-agent | Groomify | Eight built-in AI agents across phone, schedule, CRM, routes, marketing | Broad claims, unproven | Medium | Subscription | Bookings, messages, dashboards | 4 | From $39/month; receptionist from $109 |
| [AI receptionists for pet businesses](cluster--ai-receptionists-for-pet-businesses.md) | AgentZap, FetchDesk, PupPilot, Carly and others | saas-agent | Hosted | Call and text answering, booking | Varies | High in AgentZap's intake and refusal rules | Calendar access | Bookings, summaries | 4 | About $35 to $500/month |
| [Salon, barber, spa skills](cluster--salon-barber-spa-skills.md) | aiunlocked, kursku, wonsukchoi, printing-press | skill-pack | Any skills agent | Owner playbook (Thai), marketing (Portuguese), craft, consumer CLIs | Medium | High in salon-owner | None / CLI | Tables, scripts | 3 | Free |
| [Other local-service vertical skills](cluster--other-local-service-vertical-skills.md) | keupera, boringmarketer, GTMify, dental authors | skill-pack | Any skills agent | Vertical SEO, dental social and reputation, generic local packs | Medium to deep | High | None | Audits, plans | 3 | Free |
| [SeldonFrame](seldonframe--ai-front-office.md) | SeldonFrame | mcp-server + plugin | Claude Code | Site, booking, intake, CRM and chat agent for a local business | Deep (product) | Medium | Hosted workspace or self-host | Live workspace | 3 | Free start; paid plans |

## 2. Grooming and booking software x (API / MCP / AI)

The MCP column covers connections built on a vendor's own API. Separately, [Cotlet](cotlet--grooming-software-browser-mcp.md) lists most of these products (MoeGo, Gingr, Groomer.io, DaySmart, Pawfinity, PetExec, PetLinx, ProPet, Kennel Connection, Square, Vagaro, Acuity, Booksy, Fresha, GlossGenius). It drives your signed-in browser, is not approved by the vendors as far as we found, and is about four weeks old.

| Software | Public API | MCP server or agent skill | Built-in AI features | Notes |
|---|---|---|---|---|
| **MoeGo** | Yes: REST at openapi.moego.pet, OpenAPI 3.0, HMAC webhooks. Key issued via Customer Success Manager; eligibility not stated | None official. Truto lists a third-party MCP (beta, 98 tools, needs MoeGo credentials) | Smart Schedule (gap filling, staff matching, route-aware). MoeGo Calling closed beta on Ultimate plan with AI transcription; no AI answering | Best documented; access gated |
| **Gingr** | Yes: v1.9.5, 208 operations, read-write, X-Api-Key plus subdomain header | None official. Truto offers a third-party MCP; one unlicensed community skill | None found on vendor site; roadmap claims unverified | Most open; help-centre docs blocked bots |
| **PetExec** | Yes per vendor page, with interactive reference | None | None | Now part of Gingr family |
| **ProPet** | Yes, beta, self-issued scoped keys, webhooks; reservations read-only; included in every account | None | None mentioned | Also lists Zapier, QuickBooks, Mailchimp, Square |
| **DaySmart Pet (123Pet)** | Not found | None | Parent "DaySmart AI" suite (advisor, website builder, review help, description generator); not tied to the Pet product on the page | Closed |
| **Time To Pet** | Webhooks; Zapier app with 5 triggers, no actions | Zapier MCP exposes the 5 triggers | None found | Walkers and sitters |
| **Pawfinity** | Not mentioned (directories conflict) | None | None; route-assist tool not called AI | Closed |
| **Groomer.io** | Not mentioned | None | None; automated reminders and en-route calls | Closed |
| **Groomsoft** | Not determined | None found | Not determined | Site unreadable to fetch |
| **PetLinx** | Not found | None found | None found | Keyword scan only |
| **Easy Busy Pets** | Not found on site; one directory claims API | None found | None found | Keyword scan only |
| **PetPocketbook** | Not found | None found | None found | Keyword scan only |
| **Kennel Connection** | Not determined | None found | Not determined | Site unreadable to fetch |
| **Groomify** | None mentioned | None | Eight AI agents incl. voice receptionist add-on | Closed, new |
| **Vet systems (brief)** | Vetspire: public GraphQL docs. ezyVet: API | ezyVet community MCP (8 tools, writes gated). None for Vetspire | PupPilot, Scritch and others sit on top | Vet side is more open than grooming |
| **Square Appointments** | Yes, full developer platform | **Official MCP server (beta)**, hosted and local; bookings and customers read-write; read-only switch on the local one | Not assessed here | Only official MCP in the set |
| **Vagaro** | Yes, by application (about 5 business days) | None official; consumer-side community CLI skill | Vera Receptionist: chat and SMS, sends booking links, no voice | No pet intake |
| **Booksy** | Partner API reported by third parties; gated | None official; consumer-side community CLI skill | None found | Unverified on vendor site |
| **Fresha** | None public (third-party trackers) | None | AI Concierge: phone and messages, books and reschedules; English markets first | Closed to outside agents |
| **Acuity Scheduling** | Yes: API, OAuth2, webhooks, agent-readable docs index | None found | None found | Most open general tool after Square |
| **GlossGenius** | Not found | None | None found for receptionist | Closed |

## How they actually differ

**Almost nothing here is a growth skill.** Of the items with "pet" or "groom" in the name, three are the same empty template (lionelsimai), two are owner-facing care guides (FerroxLabs, theNeoAI), one is a penetration-testing playbook (uphiago, and its fork in entrovyx/hermes-agent-offsec), one is consumer booking (Lokuli), and one is a video API wrapper (NemoVideo). That leaves four with business intent: Ferris (paid, 35 lines, unread), the Agensi comms kit (listing only, 4 uses), kursku's marketing skill (Portuguese, Brazil), and AI-HIVE's portfolio builder (process without grooming knowledge). None touches rebooking cadence, win-back, Google Business Profile, reviews, pricing, ads or reporting for a groomer in English.

**Near-duplicates and forks.** The three lionelsimai grooming skills are identical apart from the name; its boarding, shelter and veterinary skills use the same template. `recon-pet-grooming` exists in two repos (original and fork). `book-pet-grooming`, `book-dog-walker` and `book-dog-trainer` are one Lokuli template; `dog-grooming-video`, `dog-training-video` and `daycare-center-video` are one NemoVideo template; kursku's `pet-business-marketing`, `beauty-salon-marketing` and `dental-marketing` share a structure. FerroxLabs' pet skills are mirrored across its two repos. Mirrors (skills.volces.com, modbender/skill-library-mcp, majiayu000 registries) multiply the apparent count further.

**Depth sits in the wrong places.** The deepest pet-related skill work is veterinary clinical evidence (OpenVet) and one salon's private MoeGo reconciliation notes. The deepest local-business growth work is generic (boringmarketer's local pack). Grooming gets neither.

**Opinionatedness.** The useful opinions found: observe-do-not-diagnose and describe-do-not-label (Agensi); real work only, no staged distress, never auto-publish (AI-HIVE); match on pet and client and date, report before write, hold back in-progress dogs (moego-monday-sync); collect breed, size, coat, matting, temperament and vaccination before booking and refuse what cannot be priced (AgentZap); tiered no-guilt cost conversations (alexclowe vet plugin); reply to every review (keupera vet SEO).

**Required tools.** Skills need none and therefore see no data. Connectors exist for Square (official MCP), Gingr and ProPet (self-issued keys), Acuity (API), and MoeGo and Vagaro (gated). Everything else is exports, or an unofficial browser session through [Cotlet](cotlet--grooming-software-browser-mcp.md), which we advise testing read-only if at all.

**Built-in AI is diverging by vendor type.** Beauty platforms ship proprietary receptionists (Vagaro Vera for text, Fresha AI Concierge for voice) and keep outsiders out. Grooming-native incumbents ship scheduling optimisation and little else. A new entrant (Groomify) leads with eight agents and no API. Independent receptionist vendors fill the phone gap on MoeGo and Gingr.

**Vet versus groom.** Vets have open practice-system APIs, a community MCP server, an AI front-office market (PupPilot claims 130-plus system integrations) and several skill packs. Groomers have none of these.

## Which to choose for which job

| Grooming job | Best pick | Runner-up | Why |
|---|---|---|---|
| `get-found` | Generic local pack (boringmarketer `google-business-profile`, GTMify `local-marketing`; see `../seo-and-local-seo/`) | keupera `veterinary-clinic-seo` adapted | No pet-specific option; the generic profile audits are concrete and current |
| `convert-leads` (phone) | An AI receptionist that does pet intake before booking (AgentZap on MoeGo; Fresha AI Concierge if on Fresha) | Jotform appointment agent template for web and chat | Missed calls are the main leak; intake rules prevent bad bookings |
| `convert-leads` (text and web) | Vagaro Vera if on Vagaro | SeldonFrame intake and chat for a new business | Built in; otherwise a form plus fast human reply |
| `fill-the-book` | Export or API pull plus a general assistant (Square MCP, Gingr API) | n8n grooming posts template for social | Gap-filling needs the calendar; only a few systems expose it |
| `rebook-and-retain` | A report card written with a general assistant, plus FerroxLabs coat-interval table as the cadence seed | Agensi comms kit (text unread) | Report card with next date is the highest-leverage retention habit. Avoid n8n 12746 as shipped: it emails "missed appointment" notes before the appointment |
| `raise-prices-and-upsell` | Thai `salon-owner` structure rebuilt for grooming | Ferris (if $9 is worth skipping the prompt writing) | No English grooming pricing skill exists |
| `reviews-and-referrals` | Generic reviews skill (`../reviews-referrals-and-reputation/`) with the vet SEO skill's reply rule | Dental reputation benchmark ported | Nothing pet-specific |
| `run-ads` | Generic ads skills (`../paid-ads/`); kursku's premium-launch workflow as a campaign outline | none | Nothing pet-specific in English |
| `report-results` | Square MCP or Gingr API read-only pulls into the installed Anthropic `data` skills | moego-monday-sync's rules as a checklist for any reconciliation | Data access decides everything |
| Staff training and SOPs | theNeoAI or FerroxLabs as drafting aids, owner-edited | none | Craft content only |

## What is missing

The field is nearly empty. Each gap below is a skill or connector worth building, with a one-line spec.

1. **Grooming business context skill.** A fill-in fact sheet (services, prices, time per service by size and coat, policies, service area, software, tone) that every other skill reads; none of the generic packs has a pet version.
2. **Coat-type rebooking cadence skill.** Input a client and appointment export; output each dog's due date by breed and coat interval, the overdue list ranked by value, and a message per client. Nothing found does this.
3. **Lapsed-client win-back skill for groomers.** Segments by weeks overdue, picks an offer rule (none, add-on, deposit waiver), drafts SMS with consent checks. Absent.
4. **Pet intake and quote skill.** Asks breed, weight, age, last groom, matting, behaviour, vaccination; returns slot length and a price range from the salon's own table, with refusal rules. Exists only inside AgentZap's and Groomify's closed products.
5. **Google Business Profile audit for groomers.** Checks primary and secondary categories, services by coat type and size, attributes, photo mix, Q&A seeds and booking link against grooming norms. Generic audits exist; none knows grooming categories or services.
6. **Grooming review request and reply skill.** Timing rule after pickup, skip on incident days, replies that never discuss a pet's health or blame an owner, complaint scenarios (nick, shave-down, price, wait). Absent.
7. **Report card and incident writer that is open and connected.** The Agensi kit is closed text behind a sign-in; an open version should take dictated notes plus the appointment record and append the next due date and booking link.
8. **Price increase and menu redesign skill.** Reads 12 months of tickets, computes revenue per groomer hour by service, proposes new prices and good-better-best packages, and drafts the client notice. Only a Thai human-salon analogue exists.
9. **Add-on and retail upsell skill.** Recommends add-ons by breed, coat, season and history and writes the drop-off script. Absent.
10. **Missed-call and speed-to-lead audit for groomers.** From a call log and booking export, counts missed first-time callers and their value, then configures text-back wording with pet intake questions. A generic version exists (boringmarketer); no grooming one.
11. **MoeGo MCP server (read-first, write-gated).** Tools for clients, pets, appointments, open capacity, orders, reviews and leads over MoeGo's Open API. No official one exists; Truto's third-party beta is built for developers and is not read-first; Cotlet's works through the screen, not the API.
12. **Gingr MCP server.** Same shape over Gingr's 208-operation API, read-only by default. No official one exists; only Truto's developer-oriented server and an unlicensed skill whose auth header differs from the official spec.
13. **Grooming-software export normaliser.** One skill that ingests CSV or XLSX exports from MoeGo, Gingr, DaySmart Pet, Pawfinity, Groomer.io, Square and Vagaro into one client-pet-appointment schema with the matching rules from moego-monday-sync (pet and client and date; never write by default). This unlocks every closed system.
14. **Mobile groomer route and territory skill.** Clusters clients by ZIP and day, proposes zone days and a minimum-stop rule, drafts the "we are in your area Tuesday" message. MoeGo and Groomify keep this inside the product.
15. **No-show and deposit policy skill.** Scores repeat no-show risk from history, sets deposit rules by risk and service, writes the policy and the reminder sequence. Absent.
16. **Membership and package designer.** Models a maintenance plan (for example bath every 3 weeks, groom every 6) with breakeven and churn assumptions and writes the offer. Absent.
17. **Seasonal grooming campaign calendar.** Holiday rush pre-booking, spring deshed, summer, puppy season, with posts, texts and profile updates per moment. Dental has an equivalent; grooming does not.
18. **Monthly owner report skill.** New clients by source, rebooking rate, average ticket, add-on rate, no-show rate, revenue per groomer hour, with three actions. Generic reporting skills exist; none knows these grooming metrics.
19. **Groomer scope-of-practice and compliance guard.** A shared rule file: no diagnosis, no medication advice, photo consent, TCPA consent for texts, AI-call disclosure, state licensing notes. Pieces are scattered across the Agensi, AI-HIVE and vet skills.
20. **Multi-location benchmarking skill.** Compares locations on fill rate, rebooking, ticket and reviews. Nothing found for any pet business.
21. **An English pet-business marketing skill at all.** The only substantive one is in Portuguese for Brazil.
22. **A custom GPT or Cursor rule with real grooming growth content.** Searches found one privacy GPT and nothing else of substance; cursor.directory returned nothing.

## How a groomer makes money with this

Before sharing an export, delete card details, addresses and anything the job does not need, and use a client number instead of names and phones where you can.

- Do not shop for a "grooming skill"; today there is nothing worth installing for growth. Use the generic local packs from the other categories plus your own fact sheet, and have someone read a pack's instructions and scripts before you install that exact version.
- Find out what your software exposes (table 2). If you are on Square, connect the official MCP server and grant only the read permissions for appointments and customers. If on Gingr or ProPet, issue a key with read-only or the lowest permissions. If on MoeGo, ask your account manager. Otherwise set a monthly export routine.
- First three routines, in order of payback: a report card with the next due date after every normal groom (hold it if there was an injury or complaint); a weekly overdue-client list with a personal text you send yourself; missed-call text-back with intake questions that sends ill or hurt pets to a vet first. For the overdue texts, include only clients with a recorded written opt-in, add an opt-out line, and leave out STOP replies, open complaints and pets that have died. Each is a few hours to set up with tools already described here.
- Before paying for an AI receptionist, measure missed calls for two weeks and test the vendor with a matted-doodle call.
- For anyone building the groomer growth agent: gaps 1, 2, 4, 13 and 18 are the minimum viable set, and they work for every groomer regardless of software.
