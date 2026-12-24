---
title: Comparison matrix — every cataloged skill against the grooming-owner jobs to be done
domain: skills
type: synthesis
angle: comparison-matrix
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [_taxonomy.md, _gaps-and-opportunities.md, skill-ecosystems-and-collections/comparison.md, pet-specific/comparison.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Comparison matrix: 376 cataloged skills × 8 grooming-owner jobs

One page to get going, then the full tables. New here? Read only **Start here**.

## Start here

A **skill** is a page of instructions that teaches an AI assistant to do one job. A **connector** lets the assistant see or change one of your accounts. You usually need a skill first and a connector later, if at all. No growth skill in this catalog knows the grooming trade, so you must supply your prices, coat types and policies.

### If you own a grooming business

**Five rules that protect you**

- Keep the assistant on "ask first". You approve every text, review reply, price, charge and ad change.
- Text offers, rebooking invitations and "we miss you" notes only to clients with a recorded written opt-in. Leave out anyone who said stop, open complaints, and pets that have died.
- A pet that is hurt or ill goes to a vet, not onto the calendar.
- Ask every client for a review, in person, or by text with a written opt-in. Wait while an injury or complaint is open. Never pay for one.
- Install nothing until someone has read its instructions and scripts. Do not let a new company sign in to your booking software for you until you have read [the risks](pet-specific/cotlet--grooming-software-browser-mcp.md).

Pick the sentence that sounds most like you and do only that this month.

| What hurts | Start with | What you give it | What you get |
|---|---|---|---|
| Regulars have stopped coming | [reactivate](crm-and-automation/anthropic-small-business--reactivate.md) | A client and appointment export | A ranked list, and drafts for the clients you may text |
| I miss or answer inquiries late | [speed-to-lead](lead-handling-and-sales/anthropic-small-business--speed-to-lead.md) | Emails, web forms, pasted texts | Reply drafts in minutes. It does not answer the phone |
| My Google reviews are thin or unanswered | [review-reputation](reviews-referrals-and-reputation/anthropic-small-business--review-reputation.md) | Your reviews, pasted or exported | Reply drafts and what clients complain about |
| New clients cannot find me on Google | [gbp-optimization](seo-and-local-seo/garrettjsmith--gbp-optimization.md) | Your Google profile details | A list of fixes, most useful first |
| I am busy but not making enough | [pricing](strategy-and-planning/coreyhaines31--pricing.md) | Prices, minutes per groom, costs | A price plan. Allow 4 to 6 weeks' notice |
| I pay for ads and cannot tell if they work | [ad-manager](paid-ads/anthropic-small-business--ad-manager.md) | Ad reports and new clients by source | A verdict on each campaign |
| I do not know my numbers | [report-builder](analytics-and-reporting/anthropic-small-business--report-builder.md) | A monthly booking export | The same one-page report every month |

**Set up in this order**

1. Use a paid Claude plan and add [Anthropic's small-business plugin](skill-ecosystems-and-collections/anthropic--small-business-plugin.md). It holds five of the seven skills above. The other two, `gbp-optimization` and `pricing`, come from community packs, so ask someone technical to read them, scripts included, and then add them, or work from our notes on each.
2. Write one page about your business: services, prices by size and coat, minutes per groom, deposit and matting rules, area served.
3. Export clients and appointments from your booking software. Remove card details, home addresses and anything else the job does not need. Use a client number instead of names and phones where you can.
4. Run the skill once and check ten lines by hand.

### If you are building a product for groomers

- **The method exists; the trade knowledge does not.** General skills cover all eight jobs below. None calculates a due date per dog, and none knows a coat type or matting fee.
- **Access to booking data is the bottleneck.** No grooming-software vendor offers an official connector for AI agents. [Square](pet-specific/square--mcp-server.md) does, [Gingr](pet-specific/gingr--partner-api.md) issues its own keys, [MoeGo](pet-specific/moego--open-api-and-ai.md) gates them. Start with file exports, which work for most systems.
- **Build in this order:** business facts, export cleaner, send gate, rebooking list, intake and quote. All five are [specified](_gaps-and-opportunities.md#full-build-specs-for-the-top-five), with [worked examples](_spec-worked-examples.md) on one invented shop.
- **Enforce approval in code, not in a prompt.** Most skills only ask the model to wait. [OpenGMB](reviews-referrals-and-reputation/synectus--opengmb.md) shows approval enforced by the server.
- **Reuse with care.** Licences differ, and new packs appear weekly. Check the licence, last update and reading status in each file before relying on it.
- **Not proven yet:** nothing here was installed or run, and no spec has been built. Fit scores are judgement from reading.

## Which skills to use for which job

Start with [Anthropic's small-business plugin](skill-ecosystems-and-collections/anthropic--small-business-plugin.md) (owner-facing, approval before sending), add [garrettjsmith/localseoskills](skill-ecosystems-and-collections/garrettjsmith--localseoskills.md) for Google Maps, and borrow method from [coreyhaines31/marketingskills](skill-ecosystems-and-collections/coreyhaines31--marketingskills.md). None knows grooming: you supply services, prices by size and coat, rebooking intervals and policies. Before installing any community skill, have someone read its instructions and every script, and install from that exact source.

| Job | Use first | Then add | Watch out for |
|---|---|---|---|
| Get found | [gbp-optimization](seo-and-local-seo/garrettjsmith--gbp-optimization.md), [local-seo-audit](seo-and-local-seo/garrettjsmith--local-seo-audit.md) | [service-area-seo](seo-and-local-seo/garrettjsmith--service-area-seo.md) (mobile); [ai-local-search](ai-search-optimization/garrettjsmith--ai-local-search.md); [NeatListing](seo-and-local-seo/neatlisting--google-business-profile-mcp.md) to make approved profile edits | No grooming categories or services built in |
| Convert leads | [speed-to-lead](lead-handling-and-sales/anthropic-small-business--speed-to-lead.md) | [service-enquiry-reply](lead-handling-and-sales/mohitagw15856--service-enquiry-reply.md); a hosted receptionist for the phone | No pet intake, price range or deposit step. Add a rule that sends hurt or ill pets to a vet; tell callers about AI and recording where your state requires it |
| Fill the book | [social](social-and-video/coreyhaines31--social.md), [offers](strategy-and-planning/coreyhaines31--offers.md) | [Buffer MCP](social-and-video/buffer--buffer-mcp.md) to schedule photos clients approved in writing; [campaign-plan](strategy-and-planning/anthropic-marketing--campaign-plan.md) | No official connector reads your open slots in grooming software |
| Rebook and retain | [reactivate](crm-and-automation/anthropic-small-business--reactivate.md) | [sms](email-and-sms/coreyhaines31--sms.md) for consent rules | Needs a CSV export; no per-dog cycle. These texts are marketing: written opt-in, opt-out line, no one who said stop |
| Raise prices and upsell | [pricing](strategy-and-planning/coreyhaines31--pricing.md) with your own numbers | [emails](email-and-sms/coreyhaines31--emails.md) for the announcement | Software-pricing framing; no add-on skill |
| Reviews and referrals | [review-reputation](reviews-referrals-and-reputation/anthropic-small-business--review-reputation.md), [reviews](reviews-referrals-and-reputation/boringmarketer--reviews.md) | [referral-incentive-design](reviews-referrals-and-reputation/mbfinotti--referral-incentive-design.md) | Do not gate or pay for reviews; approve every reply; pause requests while an injury or complaint is open; no rewards to vets |
| Run ads | [conversion-tracking](paid-ads/coreyhaines31--conversion-tracking.md), so calls and bookings are counted before you spend | [local-services-ads-manager](paid-ads/insightfulpipe--local-services-ads-manager.md) for Local Services Ads; [ad-manager](paid-ads/anthropic-small-business--ad-manager.md) to judge spend; [mardab96's local ads pack](paid-ads/mardab96--local-business-ads-skills.md) for missed-call hours and out-of-area spend | [lsa-ads](paid-ads/garrettjsmith--lsa-ads.md) is useful for planning, but its lead-dispute advice is outdated. Keep write access to ad accounts off, and set a test budget, end date and stop point first |
| Report results | [report-builder](analytics-and-reporting/anthropic-small-business--report-builder.md) | [xlsx](analytics-and-reporting/anthropic--xlsx.md), [validate-data](analytics-and-reporting/anthropic-data--validate-data.md) | Define rebook and no-show rate yourself |


## About this file

Generated from the frontmatter of every skill file in `06-skills/`, so it stays in step with the catalog. For how skills within one category differ, read that category's `comparison.md`; for what is missing, read [_gaps-and-opportunities.md](_gaps-and-opportunities.md).

**How to read it.** A ● means the skill materially helps with that job. `Fit` is a 1–5 judgement: 5 = usable by a groomer as it is; 4 = strong with light changes; 3 = useful, but built for software companies; 2 = marginal; 1 = recorded only because it is well known. `Kind` separates method (a skill that says *how*) from access (an MCP server or plugin that can *read or change* an account). Most jobs need one of each.

**How closely each was read.** 141 files rest on the full skill text and its reference files, 139 on part of it (each says what was not read), 65 on the project's readme or vendor documentation, and 31 on a listing page only. Look for `verification` at the top of each file. Nothing was installed or run.

## Coverage at a glance

| Job | Skills that help | Of which fit 4–5 | Of which can act (MCP server, plugin, template or SaaS agent) |
|---|---|---|---|
| Get found | 108 | 47 | 33 |
| Convert leads | 83 | 26 | 33 |
| Fill the book | 120 | 46 | 42 |
| Rebook & retain | 77 | 31 | 36 |
| Raise prices & upsell | 50 | 23 | 10 |
| Reviews & referrals | 75 | 44 | 34 |
| Run ads | 47 | 15 | 11 |
| Report results | 128 | 55 | 47 |

45 cataloged items map to no revenue job directly (formats, directories, builder tools, developer plugins); they are in the full tables below with an empty row.

| Fit score | Files |
|---|---|
| 5 | 18 |
| 4 | 110 |
| 3 | 146 |
| 2 | 90 |
| 1 | 12 |

| Kind | Files |
|---|---|
| skill-pack | 121 |
| claude-skill | 86 |
| claude-plugin | 71 |
| mcp-server | 57 |
| agent-template | 14 |
| saas-agent | 9 |
| format | 8 |
| custom-gpt | 4 |
| builder-tool | 3 |
| directory | 2 |
| cursor-rule | 1 |

## Shortlist by job (fit 4–5 only)

The strongest starting points for each job, best fit first. Where a job's list is short or dominated by connectors, that is the finding: see the gaps file.

### Get found (`get-found`)

| Skill | Publisher | Kind | Fit | Needs | Cost |
|---|---|---|---|---|---|
| [ai-local-search](ai-search-optimization/garrettjsmith--ai-local-search.md) | Garrett Smith (garrettjsmit… | claude-skill | 5 | none for advice; Local Falcon MCP for AI scans; Local SEO D… | free (skill); AI scans need a paid Local Fal… |
| [canva](design-and-brand/canva--canva-plugin-and-mcp.md) | Canva | claude-plugin | 5 | Canva account, Canva MCP connector (https://mcp.canva.com/m… | free plugin; needs a Canva account, paid Can… |
| [canva-create-flyer](design-and-brand/canva--create-flyer.md) | Canva | claude-skill | 5 | Canva MCP connector | free skill; needs a Canva account |
| [VistaPrint](design-and-brand/vistaprint--ai-connector.md) | VistaPrint | mcp-server | 5 | VistaPrint account for saved designs and cart; an AI assist… | free connector; printed products are paid at… |
| [reviews](reviews-referrals-and-reputation/boringmarketer--reviews.md) | boringmarketer (Boring Mark… | skill-pack | 5 | none; optional FIRECRAWL_API_KEY for review pages that bloc… | free |
| [gbp-optimization](seo-and-local-seo/garrettjsmith--gbp-optimization.md) | Garrett Smith (garrettjsmit… | skill-pack | 5 | none for advice; Local SEO Data MCP (paid credits) for live… | free skill; live data from about $0.01 per l… |
| [gbp-posts](seo-and-local-seo/garrettjsmith--gbp-posts.md) | Garrett Smith (garrettjsmit… | skill-pack | 5 | none; publishing needs a person or a write-capable connector | free |
| [local-seo-audit](seo-and-local-seo/garrettjsmith--local-seo-audit.md) | Garrett Smith (garrettjsmit… | skill-pack | 5 | Local SEO Data MCP for the one-call audit (paid credits); w… | free skill; one-call local_audit is 50 credi… |
| [service-area-seo](seo-and-local-seo/garrettjsmith--service-area-seo.md) | Garrett Smith (garrettjsmit… | skill-pack | 5 | none; geogrid scans need Local SEO Data or Local Falcon (pa… | free skill; a 7x7 geogrid scan is 98 Local S… |
| [Buffer MCP](social-and-video/buffer--buffer-mcp.md) | Buffer | mcp-server | 5 | Buffer account with channels connected, OAuth sign-in | free on Buffer Free plan (3 channels, 10 sch… |
| [Local Falcon MCP Server (@local-falcon/mcp)](ai-search-optimization/local-falcon--mcp-server.md) | Local Falcon | mcp-server | 4 | Local Falcon account on any plan with credits; OAuth sign-i… | needs a Local Falcon subscription; MCP is in… |
| [windsor-ai (plugin; skills include windsor-insights, go…](analytics-and-reporting/windsor-ai--claude-plugin.md) | Windsor.ai | claude-plugin | 4 | Windsor.ai account (OAuth), source accounts connected insid… | free plan: 1 data source, 1 account; Basic $… |
| [copywriting](content-and-copy/coreyhaines31--copywriting.md) | Corey Haines (coreyhaines31) | skill-pack | 4 | none | free |
| [storybrand-messaging](content-and-copy/wondelai--storybrand-messaging.md) | wondelai | skill-pack | 4 | none | free |
| [wix (plugin); key skills wix-manage, wix-headless-kit, …](cro-and-landing-pages/wix--wix-plugin.md) | Wix | claude-plugin | 4 | Wix account (OAuth sign-in to the Wix MCP server at mcp.wix… | free plugin; needs a Wix site (Wix plan pric… |
| [adobe-for-creativity](design-and-brand/adobe--adobe-for-creativity.md) | Adobe | claude-plugin | 4 | Adobe account sign-in, Adobe MCP server (https://adobe-crea… | free plugin; some tools and presets depend o… |
| [adobe-before-and-after-image-edit](design-and-brand/adobe--before-and-after-image-edit.md) | Adobe | claude-skill | 4 | Adobe MCP server, Adobe sign-in; optional local Python with… | free skill; needs an Adobe account |
| [logo-design](design-and-brand/kaankiziltug--logo-design.md) | kaankiziltug | claude-skill | 4 | Python 3; an SVG renderer (cairosvg, rsvg-convert, Inkscape… | free |
| [local-ppc-ads; local-search-ads; lsa-spy-tool](paid-ads/cluster--garrettjsmith-local-ppc-and-map-ads.md) | Garrett Smith (garrettjsmit… | skill-pack | 4 | none for the two advisory skills; lsa-spy-tool needs the LS… | free (LSA Spy pricing not checked) |
| [apify-ultimate-scraper; Apify MCP server](research-and-competitive-intelligence/apify--ultimate-scraper-and-mcp.md) | Apify | mcp-server | 4 | Apify account; Apify CLI v1.5.0+ for the skill, or the host… | connecting is free; Actor runs are billed (f… |
| [firecrawl (plugin; skills local-businesses, prices-and-…](research-and-competitive-intelligence/firecrawl--firecrawl-plugin.md) | Firecrawl | claude-plugin | 4 | Firecrawl account; hosted Firecrawl MCP (https://mcp.firecr… | needs Firecrawl credits (billed per search, … |
| [Send weekly local review intelligence digests from Goog…](research-and-competitive-intelligence/n8n--local-review-intelligence-digest.md) | n8n community template by "… | agent-template | 4 | n8n instance; MintAPI key; OpenAI API key; SMTP or email cr… | template free; MintAPI, OpenAI and n8n hosti… |
| [local-places (with market-finder and competitor-intel)](research-and-competitive-intelligence/nimble--local-places.md) | Nimble (Nimbleway) | claude-plugin | 4 | Nimble plugin or connector with a free browser sign-in, or … | free sign-in needed for the Maps and Yelp te… |
| [Outscraper MCP (hosted) and legacy `outscraper-mcp-server`](research-and-competitive-intelligence/outscraper--mcp.md) | Outscraper | mcp-server | 4 | Outscraper account; OAuth or an API-key URL | previews free; Google Maps businesses and Go… |
| [google-business-profile MCP servers (A1-x-Tech, waseemn…](reviews-referrals-and-reputation/cluster--google-business-profile-mcp-servers.md) | third parties (no official … | mcp-server | 4 | Google Business Profile owner or manager access, and for se… | self-hosted free; Insightful Pipe from $29.9… |
| [review-management](reviews-referrals-and-reputation/garrettjsmith--review-management.md) | Garrett Smith (garrettjsmit… | skill-pack | 4 | optional LocalSEOData MCP (credit-priced) for live review d… | free skill; LocalSEOData calls cost credits … |
| [OpenGMB](reviews-referrals-and-reputation/synectus--opengmb.md) | Synectus | mcp-server | 4 | Google Business Profile owner or manager access, "a hosted … | self-hosted free; hosted $10 a month per acc… |
| [seo-local; seo-maps (inside the seo orchestrator)](seo-and-local-seo/agricidaniel--seo-local-and-seo-maps.md) | Daniel Agrici (AgriciDaniel) | claude-plugin | 4 | none for seo-local; DataForSEO MCP (paid) for geo-grid, liv… | free plugin; DataForSEO usage billed per call |
| [seo-ai-visibility](seo-and-local-seo/anthropic-small-business--seo-ai-visibility.md) | Anthropic (knowledge-work-p… | claude-skill | 4 | none (fetches any public website); optional Wix connector f… | free (Claude plan) |
| [brief; dispatch; geogrid-analysis; local-schema; local-…](seo-and-local-seo/cluster--garrettjsmith-localseoskills-rest.md) | Garrett Smith (garrettjsmit… | skill-pack | 4 | Local SEO Data MCP by default (paid credits); optional Loca… | free skills; data from $0 (400 free credits)… |
| [Local SEO Data MCP; BrightLocal MCP; Ryze google-busine…](seo-and-local-seo/cluster--gbp-and-local-data-mcp-servers.md) | Local SEO Data; BrightLocal… | mcp-server | 4 | vendor account per server; Google Business Profile ownershi… | Local SEO Data free 400 credits then from $5… |
| [local-seo-optimizer; local-seo; rank-local](seo-and-local-seo/cluster--single-file-local-seo-skills.md) | OneWave AI; kostja94; calm-… | skill-pack | 4 | none; OneWave's skill uses web search and fetch | free |
| [seo-audit](seo-and-local-seo/coreyhaines31--seo-audit.md) | Corey Haines (coreyhaines31) | skill-pack | 4 | none; Search Console / analytics access helps; a browser to… | free |
| [local-citations](seo-and-local-seo/garrettjsmith--local-citations.md) | Garrett Smith (garrettjsmit… | skill-pack | 4 | none for manual audit; Local SEO Data MCP for automated cit… | free skill; automated audit 45–58 Local SEO … |
| [local-landing-pages](seo-and-local-seo/garrettjsmith--local-landing-pages.md) | Garrett Smith (garrettjsmit… | skill-pack | 4 | none; keyword data tool optional | free |
| [multi-location-seo; gbp-api-automation](seo-and-local-seo/garrettjsmith--multi-location-seo.md) | Garrett Smith (garrettjsmit… | skill-pack | 4 | none for strategy; Local SEO Data or Local Falcon for per-l… | free skills; data and API usage billed by th… |
| [local-seo; local-seo-audit](seo-and-local-seo/indranilbanerjee--local-seo.md) | Indranil Banerjee (indranil… | claude-plugin | 4 | none; Python 3.10+ for the scoring script; a brand profile … | free |
| [@local-falcon/mcp (with bundled skills local-falcon and…](seo-and-local-seo/local-falcon--mcp.md) | Local Falcon (official vend… | mcp-server | 4 | Local Falcon account on any plan with credits; OAuth sign-i… | needs a Local Falcon subscription; MCP is in… |
| [seo-local (with the gbp-calendar command)](seo-and-local-seo/mangollc--seo-local.md) | mangollc (plugin name seo-a… | claude-plugin | 4 | Firecrawl CLI (account needed); optional DataForSEO account… | free plugin; Firecrawl and optional DataForS… |
| [google-business-profile (NeatListing plugin)](seo-and-local-seo/neatlisting--google-business-profile-mcp.md) | NeatListing (Gronda LLC) | claude-plugin | 4 | Google sign-in as owner or manager of the profile | free, per the README |
| [small-business](skill-ecosystems-and-collections/anthropic--small-business-plugin.md) | Anthropic | skill-pack | 4 | none to start; 35 optional connectors | free plugin; needs a paid Claude plan; conne… |
| [localseoskills (plugin name local-seo-skills)](skill-ecosystems-and-collections/garrettjsmith--localseoskills.md) | Garrett Smith (garrettjsmit… | skill-pack | 4 | Local SEO Data MCP account for live data (free starting cre… | free skills; default data source is a paid, … |
| [social-content-engine](social-and-video/anthropic-small-business--social-content-engine.md) | Anthropic (knowledge-work-p… | claude-skill | 4 | none to draft; optional Canva (graphics), HubSpot Marketing… | free (Claude plan; Canva, HubSpot and other … |
| [social](social-and-video/coreyhaines31--social.md) | Corey Haines (coreyhaines31) | skill-pack | 4 | none; optional scheduler MCP such as Buffer or Postiz to pu… | free |
| [postiz](social-and-video/postiz--postiz-agent.md) | Postiz / Gitroom (Nevo Davi… | claude-plugin | 4 | Postiz account or self-hosted Postiz, Postiz CLI (npm) or h… | needs paid Postiz subscription from $29/mont… |
| [local-business-marketing](strategy-and-planning/celeryhq--local-business-marketing.md) | celeryhq (Simplified) | skill-pack | 4 | Simplified workspace and its social tools for drafting and … | free skill; publishing needs a Simplified ac… |
| [one-page-marketing](strategy-and-planning/wondelai--one-page-marketing.md) | Wondel.ai (wondelai) | skill-pack | 4 | none | free |

### Convert leads (`convert-leads`)

| Skill | Publisher | Kind | Fit | Needs | Cost |
|---|---|---|---|---|---|
| [gbp-optimization](seo-and-local-seo/garrettjsmith--gbp-optimization.md) | Garrett Smith (garrettjsmit… | skill-pack | 5 | none for advice; Local SEO Data MCP (paid credits) for live… | free skill; live data from about $0.01 per l… |
| [CallRail MCP (official, hosted); callrail-mcp (communit…](analytics-and-reporting/callrail--mcp.md) | CallRail; Steve Japalucci /… | mcp-server | 4 | CallRail account with tracking numbers; OAuth sign-in (offi… | needs paid CallRail: Lead Tracking $50/month… |
| [copy-editing](content-and-copy/coreyhaines31--copy-editing.md) | Corey Haines (coreyhaines31) | skill-pack | 4 | none | free |
| [copywriting](content-and-copy/coreyhaines31--copywriting.md) | Corey Haines (coreyhaines31) | skill-pack | 4 | none | free |
| [storybrand-messaging](content-and-copy/wondelai--storybrand-messaging.md) | wondelai | skill-pack | 4 | none | free |
| [crm-autopilot](crm-and-automation/anthropic-small-business--crm-autopilot.md) | Anthropic (knowledge-work-p… | claude-skill | 4 | optional HubSpot / monday / Salesforce / Zoho CRM connector… | free (plugin); needs a paid Claude plan |
| [HighLevel MCP Server (LeadConnector)](crm-and-automation/highlevel--highlevel-mcp-server.md) | HighLevel | mcp-server | 4 | HighLevel sub-account login; a sending phone number for SMS | no plan requirement stated in the docs; High… |
| [appointment-reminders (plugin zapier-home-services)](crm-and-automation/zapier--home-services-appointment-reminders.md) | Zapier | claude-plugin | 4 | Zapier account; a field-service app (Jobber, Housecall Pro,… | free plugin; Zapier plan tasks for standing … |
| [zapier (skills zapier-quickstart, zapier-connect, zapie…](crm-and-automation/zapier--zapier-mcp-plugin.md) | Zapier | claude-plugin | 4 | Zapier account; each app signed in through Zapier | tool calls free until 2027-01-05 per the plu… |
| [frontend-design](cro-and-landing-pages/anthropic--frontend-design.md) | Anthropic | claude-skill | 4 | none | free |
| [design-critique](cro-and-landing-pages/anthropic-design--design-critique.md) | Anthropic (knowledge-work-p… | claude-plugin | 4 | none; optional Figma connector | free |
| [cro](cro-and-landing-pages/coreyhaines31--cro.md) | Corey Haines (coreyhaines31… | skill-pack | 4 | none | free |
| [wix (plugin); key skills wix-manage, wix-headless-kit, …](cro-and-landing-pages/wix--wix-plugin.md) | Wix | claude-plugin | 4 | Wix account (OAuth sign-in to the Wix MCP server at mcp.wix… | free plugin; needs a Wix site (Wix plan pric… |
| [speed-to-lead](lead-handling-and-sales/anthropic-small-business--speed-to-lead.md) | Anthropic (knowledge-work-p… | claude-skill | 4 | none for pasted inquiries; HubSpot plus Gmail or Microsoft … | free (needs a paid Claude plan; connectors a… |
| [speed-to-lead (mirrored as boring-marketing-speed-to-lead)](lead-handling-and-sales/boringmarketer--speed-to-lead.md) | Boring Marketing, LLC (bori… | skill-pack | 4 | a call-log CSV export from the business phone system; Pytho… | free (phone system, texting and automation t… |
| [service-enquiry-reply](lead-handling-and-sales/mohitagw15856--service-enquiry-reply.md) | mohitagw15856 (pm-claude-sk… | claude-skill | 4 | none | free |
| [local-services-ads-manager](paid-ads/insightfulpipe--local-services-ads-manager.md) | InsightfulPipe (Insightful-… | skill-pack | 4 | none; optional InsightfulPipe MCP with Google Ads, CallRail… | free skill; InsightfulPipe MCP pricing not c… |
| [AgentZap for MoeGo; FetchDesk AI; PupPilot AI Front Off…](pet-specific/cluster--ai-receptionists-for-pet-businesses.md) | various vendors | saas-agent | 4 | phone number forwarding; in most cases access to the bookin… | from about $35/month (Carly agents) and $109… |
| [Gingr API](pet-specific/gingr--partner-api.md) | Gingr (Togetherwork) | saas-agent | 4 | Gingr subscription; API key; subdomain header | needs paid Gingr subscription (third-party l… |
| [Groomify AI agents (Receptionist, Scheduling, Booking, …](pet-specific/groomify--ai-agents.md) | Groomify (Sheridan, WY) | saas-agent | 4 | Groomify subscription | from $39/month per van (mobile) or $63/month… |
| [MoeGo Open API (openapi.moego.pet)](pet-specific/moego--open-api-and-ai.md) | MoeGo | saas-agent | 4 | MoeGo subscription, API key issued through a MoeGo Customer… | needs paid MoeGo subscription; API access te… |
| [local-landing-pages](seo-and-local-seo/garrettjsmith--local-landing-pages.md) | Garrett Smith (garrettjsmit… | skill-pack | 4 | none; keyword data tool optional | free |
| [knowledge-work-plugins](skill-ecosystems-and-collections/anthropic--knowledge-work-plugins.md) | Anthropic | skill-pack | 4 | none to start; connectors optional per plugin | free; connected services billed by their pro… |
| [small-business](skill-ecosystems-and-collections/anthropic--small-business-plugin.md) | Anthropic | skill-pack | 4 | none to start; 35 optional connectors | free plugin; needs a paid Claude plan; conne… |
| [n8n workflow templates; Zapier agents / MCP; Lindy temp…](skill-ecosystems-and-collections/cluster--agent-templates-n8n-zapier-lindy.md) | n8n; Zapier; Lindy | format | 4 | an account on the platform; accounts for each connected app | platform subscription; Lindy page advertises… |
| [one-page-marketing](strategy-and-planning/wondelai--one-page-marketing.md) | Wondel.ai (wondelai) | skill-pack | 4 | none | free |

### Fill the book (`fill-the-book`)

| Skill | Publisher | Kind | Fit | Needs | Cost |
|---|---|---|---|---|---|
| [humanizer](content-and-copy/blader--humanizer.md) | blader (GitHub) | claude-skill | 5 | none | free |
| [reactivate](crm-and-automation/anthropic-small-business--reactivate.md) | Anthropic (knowledge-work-p… | claude-skill | 5 | one of CRM / payments (Square, Stripe, PayPal) / storefront… | free (plugin); needs a paid Claude plan |
| [canva](design-and-brand/canva--canva-plugin-and-mcp.md) | Canva | claude-plugin | 5 | Canva account, Canva MCP connector (https://mcp.canva.com/m… | free plugin; needs a Canva account, paid Can… |
| [canva-create-flyer](design-and-brand/canva--create-flyer.md) | Canva | claude-skill | 5 | Canva MCP connector | free skill; needs a Canva account |
| [VistaPrint](design-and-brand/vistaprint--ai-connector.md) | VistaPrint | mcp-server | 5 | VistaPrint account for saved designs and cart; an AI assist… | free connector; printed products are paid at… |
| [gbp-posts](seo-and-local-seo/garrettjsmith--gbp-posts.md) | Garrett Smith (garrettjsmit… | skill-pack | 5 | none; publishing needs a person or a write-capable connector | free |
| [Buffer MCP](social-and-video/buffer--buffer-mcp.md) | Buffer | mcp-server | 5 | Buffer account with channels connected, OAuth sign-in | free on Buffer Free plan (3 channels, 10 sch… |
| [Local Falcon MCP Server (@local-falcon/mcp)](ai-search-optimization/local-falcon--mcp-server.md) | Local Falcon | mcp-server | 4 | Local Falcon account on any plan with credits; OAuth sign-i… | needs a Local Falcon subscription; MCP is in… |
| [brand-review](content-and-copy/anthropic-marketing--brand-review.md) | Anthropic | claude-plugin | 4 | none | free (needs a paid Claude plan) |
| [content-strategy](content-and-copy/anthropic-small-business--content-strategy.md) | Anthropic | claude-plugin | 4 | QuickBooks or PayPal or Square connector (optional; CSV exp… | free (needs a paid Claude plan) |
| [brand-voice](content-and-copy/arnabbagxd--brand-voice.md) | arnabbagxd | skill-pack | 4 | none | free |
| [google-workspace](crm-and-automation/anthropic--google-workspace-skill-and-connectors.md) | Anthropic | claude-skill | 4 | Google account; Google Drive, Docs, Sheets, Slides, Gmail a… | free with a Claude account and a Google acco… |
| [build-connector](crm-and-automation/anthropic-small-business--build-connector.md) | Anthropic (knowledge-work-p… | claude-skill | 4 | Claude connector directory; Zapier MCP for tools with no na… | free (plugin); Zapier plan if a Zap or task-… |
| [HighLevel MCP Server (LeadConnector)](crm-and-automation/highlevel--highlevel-mcp-server.md) | HighLevel | mcp-server | 4 | HighLevel sub-account login; a sending phone number for SMS | no plan requirement stated in the docs; High… |
| [zapier (skills zapier-quickstart, zapier-connect, zapie…](crm-and-automation/zapier--zapier-mcp-plugin.md) | Zapier | claude-plugin | 4 | Zapier account; each app signed in through Zapier | tool calls free until 2027-01-05 per the plu… |
| [adobe-for-creativity](design-and-brand/adobe--adobe-for-creativity.md) | Adobe | claude-plugin | 4 | Adobe account sign-in, Adobe MCP server (https://adobe-crea… | free plugin; some tools and presets depend o… |
| [adobe-before-and-after-image-edit](design-and-brand/adobe--before-and-after-image-edit.md) | Adobe | claude-skill | 4 | Adobe MCP server, Adobe sign-in; optional local Python with… | free skill; needs an Adobe account |
| [pdf, docx, pptx](design-and-brand/cluster--anthropic-document-skills-pdf-docx-pptx.md) | Anthropic | claude-skill | 4 | code execution (Python, Node, LibreOffice in the sandbox) | free with a Claude plan |
| [canva-autofill, canva-bulk-create, canva-template-autof…](design-and-brand/cluster--canva-autofill-and-bulk-create.md) | Canva | claude-skill | 4 | Canva MCP connector, paid Canva plan, a brand template with… | needs paid Canva subscription |
| [activecampaign (plugin with six skills, five commands, …](email-and-sms/activecampaign--activecampaign-plugin.md) | ActiveCampaign | claude-plugin | 4 | ActiveCampaign account, OAuth to ActiveCampaign's MCP server | free plugin; needs a paid ActiveCampaign acc… |
| [n8n workflow templates 6491, 19004, 20316; Zapier templ…](email-and-sms/cluster--n8n-zapier-appointment-reminder-templates.md) | n8n community creators (Mar… | agent-template | 4 | Google Calendar, Twilio account with an SMS-capable number,… | 19004 free; 6491 $2; 20316 $49; Zapier templ… |
| [emails](email-and-sms/coreyhaines31--emails.md) | Corey Haines (coreyhaines31… | skill-pack | 4 | none; optional ESP MCP or the pack's CLI wrappers | free |
| [sms](email-and-sms/coreyhaines31--sms.md) | Corey Haines (coreyhaines31… | skill-pack | 4 | none; an SMS platform to actually send | free |
| [EZ Texting MCP server](email-and-sms/eztexting--mcp-server.md) | EZ Texting | mcp-server | 4 | EZ Texting account with message credits, OAuth sign-in | no extra charge beyond a plan: Launch $25/mo… |
| [Mailchimp MCP server](email-and-sms/mailchimp--mcp-server.md) | Intuit Mailchimp | mcp-server | 4 | Mailchimp account, OAuth sign-in with Read / Write / Send p… | needs a Mailchimp account; plan tier not sta… |
| [ad-creative](paid-ads/coreyhaines31--ad-creative.md) | Corey Haines (coreyhaines31) | skill-pack | 4 | none | free |
| [AgentZap for MoeGo; FetchDesk AI; PupPilot AI Front Off…](pet-specific/cluster--ai-receptionists-for-pet-businesses.md) | various vendors | saas-agent | 4 | phone number forwarding; in most cases access to the bookin… | from about $35/month (Carly agents) and $109… |
| [Gingr API](pet-specific/gingr--partner-api.md) | Gingr (Togetherwork) | saas-agent | 4 | Gingr subscription; API key; subdomain header | needs paid Gingr subscription (third-party l… |
| [Groomify AI agents (Receptionist, Scheduling, Booking, …](pet-specific/groomify--ai-agents.md) | Groomify (Sheridan, WY) | saas-agent | 4 | Groomify subscription | from $39/month per van (mobile) or $63/month… |
| [MoeGo Open API (openapi.moego.pet)](pet-specific/moego--open-api-and-ai.md) | MoeGo | saas-agent | 4 | MoeGo subscription, API key issued through a MoeGo Customer… | needs paid MoeGo subscription; API access te… |
| [Square Model Context Protocol Server](pet-specific/square--mcp-server.md) | Square (Block) | mcp-server | 4 | Square seller account; OAuth for the hosted server or an ac… | free server; reading bookings is expected to… |
| [customer-research](research-and-competitive-intelligence/coreyhaines31--customer-research.md) | Corey Haines (coreyhaines31… | skill-pack | 4 | none; web access for online mining | free |
| [@local-falcon/mcp (with bundled skills local-falcon and…](seo-and-local-seo/local-falcon--mcp.md) | Local Falcon (official vend… | mcp-server | 4 | Local Falcon account on any plan with credits; OAuth sign-i… | needs a Local Falcon subscription; MCP is in… |
| [seo-local (with the gbp-calendar command)](seo-and-local-seo/mangollc--seo-local.md) | mangollc (plugin name seo-a… | claude-plugin | 4 | Firecrawl CLI (account needed); optional DataForSEO account… | free plugin; Firecrawl and optional DataForS… |
| [knowledge-work-plugins](skill-ecosystems-and-collections/anthropic--knowledge-work-plugins.md) | Anthropic | skill-pack | 4 | none to start; connectors optional per plugin | free; connected services billed by their pro… |
| [small-business](skill-ecosystems-and-collections/anthropic--small-business-plugin.md) | Anthropic | skill-pack | 4 | none to start; 35 optional connectors | free plugin; needs a paid Claude plan; conne… |
| [social-content-engine](social-and-video/anthropic-small-business--social-content-engine.md) | Anthropic (knowledge-work-p… | claude-skill | 4 | none to draft; optional Canva (graphics), HubSpot Marketing… | free (Claude plan; Canva, HubSpot and other … |
| [social](social-and-video/coreyhaines31--social.md) | Corey Haines (coreyhaines31) | skill-pack | 4 | none; optional scheduler MCP such as Buffer or Postiz to pu… | free |
| [Metricool MCP](social-and-video/metricool--metricool-mcp.md) | Metricool | mcp-server | 4 | Metricool account with brands and networks connected, OAuth… | free on Metricool free account with limits (… |
| [postiz](social-and-video/postiz--postiz-agent.md) | Postiz / Gitroom (Nevo Davi… | claude-plugin | 4 | Postiz account or self-hosted Postiz, Postiz CLI (npm) or h… | needs paid Postiz subscription from $29/mont… |
| [campaign-plan](strategy-and-planning/anthropic-marketing--campaign-plan.md) | Anthropic | claude-skill | 4 | none | free |
| [marketing-monday](strategy-and-planning/anthropic-small-business--marketing-monday.md) | Anthropic | claude-skill | 4 | one of PayPal / Shopify / HubSpot or file exports; optional… | free (connected tools carry their own subscr… |
| [local-business-marketing](strategy-and-planning/celeryhq--local-business-marketing.md) | celeryhq (Simplified) | skill-pack | 4 | Simplified workspace and its social tools for drafting and … | free skill; publishing needs a Simplified ac… |
| [hundred-million-offers; hormozi-offer](strategy-and-planning/cluster--hormozi-offer-skills.md) | Wondel.ai (wondelai); Alex … | skill-pack | 4 | none | free |
| [offers](strategy-and-planning/coreyhaines31--offers.md) | Corey Haines (coreyhaines31) | skill-pack | 4 | none | free |
| [one-page-marketing](strategy-and-planning/wondelai--one-page-marketing.md) | Wondel.ai (wondelai) | skill-pack | 4 | none | free |

### Rebook & retain (`rebook-and-retain`)

| Skill | Publisher | Kind | Fit | Needs | Cost |
|---|---|---|---|---|---|
| [reactivate](crm-and-automation/anthropic-small-business--reactivate.md) | Anthropic (knowledge-work-p… | claude-skill | 5 | one of CRM / payments (Square, Stripe, PayPal) / storefront… | free (plugin); needs a paid Claude plan |
| [review-reputation](reviews-referrals-and-reputation/anthropic-small-business--review-reputation.md) | Anthropic (knowledge-work-p… | claude-plugin | 5 | none for reviews (pasted or exported); a CRM, payments (Squ… | free (needs a paid Claude plan; connected to… |
| [analyze](analytics-and-reporting/anthropic-data--analyze.md) | Anthropic | claude-skill | 4 | none; optional data-warehouse MCP | free |
| [google-workspace](crm-and-automation/anthropic--google-workspace-skill-and-connectors.md) | Anthropic | claude-skill | 4 | Google account; Google Drive, Docs, Sheets, Slides, Gmail a… | free with a Claude account and a Google acco… |
| [build-connector](crm-and-automation/anthropic-small-business--build-connector.md) | Anthropic (knowledge-work-p… | claude-skill | 4 | Claude connector directory; Zapier MCP for tools with no na… | free (plugin); Zapier plan if a Zap or task-… |
| [crm-autopilot](crm-and-automation/anthropic-small-business--crm-autopilot.md) | Anthropic (knowledge-work-p… | claude-skill | 4 | optional HubSpot / monday / Salesforce / Zoho CRM connector… | free (plugin); needs a paid Claude plan |
| [HighLevel MCP Server (LeadConnector)](crm-and-automation/highlevel--highlevel-mcp-server.md) | HighLevel | mcp-server | 4 | HighLevel sub-account login; a sending phone number for SMS | no plan requirement stated in the docs; High… |
| [appointment-reminders (plugin zapier-home-services)](crm-and-automation/zapier--home-services-appointment-reminders.md) | Zapier | claude-plugin | 4 | Zapier account; a field-service app (Jobber, Housecall Pro,… | free plugin; Zapier plan tasks for standing … |
| [zapier (skills zapier-quickstart, zapier-connect, zapie…](crm-and-automation/zapier--zapier-mcp-plugin.md) | Zapier | claude-plugin | 4 | Zapier account; each app signed in through Zapier | tool calls free until 2027-01-05 per the plu… |
| [pdf, docx, pptx](design-and-brand/cluster--anthropic-document-skills-pdf-docx-pptx.md) | Anthropic | claude-skill | 4 | code execution (Python, Node, LibreOffice in the sandbox) | free with a Claude plan |
| [canva-autofill, canva-bulk-create, canva-template-autof…](design-and-brand/cluster--canva-autofill-and-bulk-create.md) | Canva | claude-skill | 4 | Canva MCP connector, paid Canva plan, a brand template with… | needs paid Canva subscription |
| [activecampaign (plugin with six skills, five commands, …](email-and-sms/activecampaign--activecampaign-plugin.md) | ActiveCampaign | claude-plugin | 4 | ActiveCampaign account, OAuth to ActiveCampaign's MCP server | free plugin; needs a paid ActiveCampaign acc… |
| [n8n workflow templates 6491, 19004, 20316; Zapier templ…](email-and-sms/cluster--n8n-zapier-appointment-reminder-templates.md) | n8n community creators (Mar… | agent-template | 4 | Google Calendar, Twilio account with an SMS-capable number,… | 19004 free; 6491 $2; 20316 $49; Zapier templ… |
| [emails](email-and-sms/coreyhaines31--emails.md) | Corey Haines (coreyhaines31… | skill-pack | 4 | none; optional ESP MCP or the pack's CLI wrappers | free |
| [sms](email-and-sms/coreyhaines31--sms.md) | Corey Haines (coreyhaines31… | skill-pack | 4 | none; an SMS platform to actually send | free |
| [EZ Texting MCP server](email-and-sms/eztexting--mcp-server.md) | EZ Texting | mcp-server | 4 | EZ Texting account with message credits, OAuth sign-in | no extra charge beyond a plan: Launch $25/mo… |
| [Mailchimp MCP server](email-and-sms/mailchimp--mcp-server.md) | Intuit Mailchimp | mcp-server | 4 | Mailchimp account, OAuth sign-in with Read / Write / Send p… | needs a Mailchimp account; plan tier not sta… |
| [Square MCP Server](ops-and-bookkeeping/square--mcp-server.md) | Square (Block, Inc.) | mcp-server | 4 | Square seller account; OAuth for the hosted server or an ac… | free server; reading bookings is expected to… |
| [Gingr API](pet-specific/gingr--partner-api.md) | Gingr (Togetherwork) | saas-agent | 4 | Gingr subscription; API key; subdomain header | needs paid Gingr subscription (third-party l… |
| [Groomify AI agents (Receptionist, Scheduling, Booking, …](pet-specific/groomify--ai-agents.md) | Groomify (Sheridan, WY) | saas-agent | 4 | Groomify subscription | from $39/month per van (mobile) or $63/month… |
| [MoeGo Open API (openapi.moego.pet)](pet-specific/moego--open-api-and-ai.md) | MoeGo | saas-agent | 4 | MoeGo subscription, API key issued through a MoeGo Customer… | needs paid MoeGo subscription; API access te… |
| [Square Model Context Protocol Server](pet-specific/square--mcp-server.md) | Square (Block) | mcp-server | 4 | Square seller account; OAuth for the hosted server or an ac… | free server; reading bookings is expected to… |
| [synthesize-research](research-and-competitive-intelligence/anthropic-product-management--synthesize-research.md) | Anthropic (knowledge-work-p… | claude-skill | 4 | none; optional knowledge-base, user-feedback, analytics and… | free |
| [customer-research](research-and-competitive-intelligence/coreyhaines31--customer-research.md) | Corey Haines (coreyhaines31… | skill-pack | 4 | none; web access for online mining | free |
| [Typeform MCP](research-and-competitive-intelligence/typeform--mcp.md) | Typeform | mcp-server | 4 | Typeform account (OAuth 2.0) | Free plan allows 10 responses a month across… |
| [knowledge-work-plugins](skill-ecosystems-and-collections/anthropic--knowledge-work-plugins.md) | Anthropic | skill-pack | 4 | none to start; connectors optional per plugin | free; connected services billed by their pro… |
| [small-business](skill-ecosystems-and-collections/anthropic--small-business-plugin.md) | Anthropic | skill-pack | 4 | none to start; 35 optional connectors | free plugin; needs a paid Claude plan; conne… |
| [n8n workflow templates; Zapier agents / MCP; Lindy temp…](skill-ecosystems-and-collections/cluster--agent-templates-n8n-zapier-lindy.md) | n8n; Zapier; Lindy | format | 4 | an account on the platform; accounts for each connected app | platform subscription; Lindy page advertises… |
| [campaign-plan](strategy-and-planning/anthropic-marketing--campaign-plan.md) | Anthropic | claude-skill | 4 | none | free |
| [offers](strategy-and-planning/coreyhaines31--offers.md) | Corey Haines (coreyhaines31) | skill-pack | 4 | none | free |
| [one-page-marketing](strategy-and-planning/wondelai--one-page-marketing.md) | Wondel.ai (wondelai) | skill-pack | 4 | none | free |

### Raise prices & upsell (`raise-prices-and-upsell`)

| Skill | Publisher | Kind | Fit | Needs | Cost |
|---|---|---|---|---|---|
| [xlsx](analytics-and-reporting/anthropic--xlsx.md) | Anthropic | claude-skill | 5 | code execution sandbox with openpyxl, pandas, markitdown, L… | free with a Claude plan that includes skills |
| [canva](design-and-brand/canva--canva-plugin-and-mcp.md) | Canva | claude-plugin | 5 | Canva account, Canva MCP connector (https://mcp.canva.com/m… | free plugin; needs a Canva account, paid Can… |
| [canva-create-flyer](design-and-brand/canva--create-flyer.md) | Canva | claude-skill | 5 | Canva MCP connector | free skill; needs a Canva account |
| [brand-review](content-and-copy/anthropic-marketing--brand-review.md) | Anthropic | claude-plugin | 4 | none | free (needs a paid Claude plan) |
| [content-strategy](content-and-copy/anthropic-small-business--content-strategy.md) | Anthropic | claude-plugin | 4 | QuickBooks or PayPal or Square connector (optional; CSV exp… | free (needs a paid Claude plan) |
| [copy-editing](content-and-copy/coreyhaines31--copy-editing.md) | Corey Haines (coreyhaines31) | skill-pack | 4 | none | free |
| [copywriting](content-and-copy/coreyhaines31--copywriting.md) | Corey Haines (coreyhaines31) | skill-pack | 4 | none | free |
| [pdf, docx, pptx](design-and-brand/cluster--anthropic-document-skills-pdf-docx-pptx.md) | Anthropic | claude-skill | 4 | code execution (Python, Node, LibreOffice in the sandbox) | free with a Claude plan |
| [canva-autofill, canva-bulk-create, canva-template-autof…](design-and-brand/cluster--canva-autofill-and-bulk-create.md) | Canva | claude-skill | 4 | Canva MCP connector, paid Canva plan, a brand template with… | needs paid Canva subscription |
| [emails](email-and-sms/coreyhaines31--emails.md) | Corey Haines (coreyhaines31… | skill-pack | 4 | none; optional ESP MCP or the pack's CLI wrappers | free |
| [inventory-planner](ops-and-bookkeeping/anthropic-small-business--inventory-planner.md) | Anthropic | claude-skill | 4 | Square or Shopify connector, or a CSV of sales history plus… | free plugin; needs a paid Claude plan |
| [xlsx, docx, pdf](ops-and-bookkeeping/cluster--anthropic-office-file-skills.md) | Anthropic | claude-skill | 4 | none (code execution environment with Python; LibreOffice f… | free with a Claude plan |
| [Square MCP Server](ops-and-bookkeeping/square--mcp-server.md) | Square (Block, Inc.) | mcp-server | 4 | Square seller account; OAuth for the hosted server or an ac… | free server; reading bookings is expected to… |
| [Square Model Context Protocol Server](pet-specific/square--mcp-server.md) | Square (Block) | mcp-server | 4 | Square seller account; OAuth for the hosted server or an ac… | free server; reading bookings is expected to… |
| [synthesize-research](research-and-competitive-intelligence/anthropic-product-management--synthesize-research.md) | Anthropic (knowledge-work-p… | claude-skill | 4 | none; optional knowledge-base, user-feedback, analytics and… | free |
| [apify-ultimate-scraper; Apify MCP server](research-and-competitive-intelligence/apify--ultimate-scraper-and-mcp.md) | Apify | mcp-server | 4 | Apify account; Apify CLI v1.5.0+ for the skill, or the host… | connecting is free; Actor runs are billed (f… |
| [customer-research](research-and-competitive-intelligence/coreyhaines31--customer-research.md) | Corey Haines (coreyhaines31… | skill-pack | 4 | none; web access for online mining | free |
| [firecrawl (plugin; skills local-businesses, prices-and-…](research-and-competitive-intelligence/firecrawl--firecrawl-plugin.md) | Firecrawl | claude-plugin | 4 | Firecrawl account; hosted Firecrawl MCP (https://mcp.firecr… | needs Firecrawl credits (billed per search, … |
| [Typeform MCP](research-and-competitive-intelligence/typeform--mcp.md) | Typeform | mcp-server | 4 | Typeform account (OAuth 2.0) | Free plan allows 10 responses a month across… |
| [small-business](skill-ecosystems-and-collections/anthropic--small-business-plugin.md) | Anthropic | skill-pack | 4 | none to start; 35 optional connectors | free plugin; needs a paid Claude plan; conne… |
| [hundred-million-offers; hormozi-offer](strategy-and-planning/cluster--hormozi-offer-skills.md) | Wondel.ai (wondelai); Alex … | skill-pack | 4 | none | free |
| [offers](strategy-and-planning/coreyhaines31--offers.md) | Corey Haines (coreyhaines31) | skill-pack | 4 | none | free |
| [one-page-marketing](strategy-and-planning/wondelai--one-page-marketing.md) | Wondel.ai (wondelai) | skill-pack | 4 | none | free |

### Reviews & referrals (`reviews-and-referrals`)

| Skill | Publisher | Kind | Fit | Needs | Cost |
|---|---|---|---|---|---|
| [ai-local-search](ai-search-optimization/garrettjsmith--ai-local-search.md) | Garrett Smith (garrettjsmit… | claude-skill | 5 | none for advice; Local Falcon MCP for AI scans; Local SEO D… | free (skill); AI scans need a paid Local Fal… |
| [humanizer](content-and-copy/blader--humanizer.md) | blader (GitHub) | claude-skill | 5 | none | free |
| [canva](design-and-brand/canva--canva-plugin-and-mcp.md) | Canva | claude-plugin | 5 | Canva account, Canva MCP connector (https://mcp.canva.com/m… | free plugin; needs a Canva account, paid Can… |
| [VistaPrint](design-and-brand/vistaprint--ai-connector.md) | VistaPrint | mcp-server | 5 | VistaPrint account for saved designs and cart; an AI assist… | free connector; printed products are paid at… |
| [review-reputation](reviews-referrals-and-reputation/anthropic-small-business--review-reputation.md) | Anthropic (knowledge-work-p… | claude-plugin | 5 | none for reviews (pasted or exported); a CRM, payments (Squ… | free (needs a paid Claude plan; connected to… |
| [reviews](reviews-referrals-and-reputation/boringmarketer--reviews.md) | boringmarketer (Boring Mark… | skill-pack | 5 | none; optional FIRECRAWL_API_KEY for review pages that bloc… | free |
| [Local Falcon MCP Server (@local-falcon/mcp)](ai-search-optimization/local-falcon--mcp-server.md) | Local Falcon | mcp-server | 4 | Local Falcon account on any plan with credits; OAuth sign-i… | needs a Local Falcon subscription; MCP is in… |
| [windsor-ai (plugin; skills include windsor-insights, go…](analytics-and-reporting/windsor-ai--claude-plugin.md) | Windsor.ai | claude-plugin | 4 | Windsor.ai account (OAuth), source accounts connected insid… | free plan: 1 data source, 1 account; Basic $… |
| [HighLevel MCP Server (LeadConnector)](crm-and-automation/highlevel--highlevel-mcp-server.md) | HighLevel | mcp-server | 4 | HighLevel sub-account login; a sending phone number for SMS | no plan requirement stated in the docs; High… |
| [appointment-reminders (plugin zapier-home-services)](crm-and-automation/zapier--home-services-appointment-reminders.md) | Zapier | claude-plugin | 4 | Zapier account; a field-service app (Jobber, Housecall Pro,… | free plugin; Zapier plan tasks for standing … |
| [zapier (skills zapier-quickstart, zapier-connect, zapie…](crm-and-automation/zapier--zapier-mcp-plugin.md) | Zapier | claude-plugin | 4 | Zapier account; each app signed in through Zapier | tool calls free until 2027-01-05 per the plu… |
| [wix (plugin); key skills wix-manage, wix-headless-kit, …](cro-and-landing-pages/wix--wix-plugin.md) | Wix | claude-plugin | 4 | Wix account (OAuth sign-in to the Wix MCP server at mcp.wix… | free plugin; needs a Wix site (Wix plan pric… |
| [adobe-for-creativity](design-and-brand/adobe--adobe-for-creativity.md) | Adobe | claude-plugin | 4 | Adobe account sign-in, Adobe MCP server (https://adobe-crea… | free plugin; some tools and presets depend o… |
| [adobe-before-and-after-image-edit](design-and-brand/adobe--before-and-after-image-edit.md) | Adobe | claude-skill | 4 | Adobe MCP server, Adobe sign-in; optional local Python with… | free skill; needs an Adobe account |
| [pdf, docx, pptx](design-and-brand/cluster--anthropic-document-skills-pdf-docx-pptx.md) | Anthropic | claude-skill | 4 | code execution (Python, Node, LibreOffice in the sandbox) | free with a Claude plan |
| [canva-autofill, canva-bulk-create, canva-template-autof…](design-and-brand/cluster--canva-autofill-and-bulk-create.md) | Canva | claude-skill | 4 | Canva MCP connector, paid Canva plan, a brand template with… | needs paid Canva subscription |
| [n8n workflow templates 6491, 19004, 20316; Zapier templ…](email-and-sms/cluster--n8n-zapier-appointment-reminder-templates.md) | n8n community creators (Mar… | agent-template | 4 | Google Calendar, Twilio account with an SMS-capable number,… | 19004 free; 6491 $2; 20316 $49; Zapier templ… |
| [Groomify AI agents (Receptionist, Scheduling, Booking, …](pet-specific/groomify--ai-agents.md) | Groomify (Sheridan, WY) | saas-agent | 4 | Groomify subscription | from $39/month per van (mobile) or $63/month… |
| [MoeGo Open API (openapi.moego.pet)](pet-specific/moego--open-api-and-ai.md) | MoeGo | saas-agent | 4 | MoeGo subscription, API key issued through a MoeGo Customer… | needs paid MoeGo subscription; API access te… |
| [synthesize-research](research-and-competitive-intelligence/anthropic-product-management--synthesize-research.md) | Anthropic (knowledge-work-p… | claude-skill | 4 | none; optional knowledge-base, user-feedback, analytics and… | free |
| [apify-ultimate-scraper; Apify MCP server](research-and-competitive-intelligence/apify--ultimate-scraper-and-mcp.md) | Apify | mcp-server | 4 | Apify account; Apify CLI v1.5.0+ for the skill, or the host… | connecting is free; Actor runs are billed (f… |
| [customer-research](research-and-competitive-intelligence/coreyhaines31--customer-research.md) | Corey Haines (coreyhaines31… | skill-pack | 4 | none; web access for online mining | free |
| [firecrawl (plugin; skills local-businesses, prices-and-…](research-and-competitive-intelligence/firecrawl--firecrawl-plugin.md) | Firecrawl | claude-plugin | 4 | Firecrawl account; hosted Firecrawl MCP (https://mcp.firecr… | needs Firecrawl credits (billed per search, … |
| [Send weekly local review intelligence digests from Goog…](research-and-competitive-intelligence/n8n--local-review-intelligence-digest.md) | n8n community template by "… | agent-template | 4 | n8n instance; MintAPI key; OpenAI API key; SMTP or email cr… | template free; MintAPI, OpenAI and n8n hosti… |
| [local-places (with market-finder and competitor-intel)](research-and-competitive-intelligence/nimble--local-places.md) | Nimble (Nimbleway) | claude-plugin | 4 | Nimble plugin or connector with a free browser sign-in, or … | free sign-in needed for the Maps and Yelp te… |
| [Outscraper MCP (hosted) and legacy `outscraper-mcp-server`](research-and-competitive-intelligence/outscraper--mcp.md) | Outscraper | mcp-server | 4 | Outscraper account; OAuth or an API-key URL | previews free; Google Maps businesses and Go… |
| [Typeform MCP](research-and-competitive-intelligence/typeform--mcp.md) | Typeform | mcp-server | 4 | Typeform account (OAuth 2.0) | Free plan allows 10 responses a month across… |
| [google-business-profile MCP servers (A1-x-Tech, waseemn…](reviews-referrals-and-reputation/cluster--google-business-profile-mcp-servers.md) | third parties (no official … | mcp-server | 4 | Google Business Profile owner or manager access, and for se… | self-hosted free; Insightful Pipe from $29.9… |
| [review-management](reviews-referrals-and-reputation/garrettjsmith--review-management.md) | Garrett Smith (garrettjsmit… | skill-pack | 4 | optional LocalSEOData MCP (credit-priced) for live review d… | free skill; LocalSEOData calls cost credits … |
| [review-response](reviews-referrals-and-reputation/indranilbanerjee--review-response.md) | Indranil Banerjee (indranil… | claude-plugin | 4 | none; optional brand profile created by the plugin's brand-… | free |
| [review-reply](reviews-referrals-and-reputation/ryze-ai--review-reply.md) | Ryze AI (Ryze-AI-Adgent/goo… | claude-skill | 4 | none for drafting (pasted reviews, CSV or screenshots); opt… | free skill; Ryze connector pricing not state… |
| [OpenGMB](reviews-referrals-and-reputation/synectus--opengmb.md) | Synectus | mcp-server | 4 | Google Business Profile owner or manager access, "a hosted … | self-hosted free; hosted $10 a month per acc… |
| [Zapier MCP (google-business-profile, nicejob, podium, b…](reviews-referrals-and-reputation/zapier--review-and-referral-mcp-tools.md) | Zapier | mcp-server | 4 | Zapier account, connected account in each app (and a paid s… | each successful tool call normally uses 2 Za… |
| [Local SEO Data MCP; BrightLocal MCP; Ryze google-busine…](seo-and-local-seo/cluster--gbp-and-local-data-mcp-servers.md) | Local SEO Data; BrightLocal… | mcp-server | 4 | vendor account per server; Google Business Profile ownershi… | Local SEO Data free 400 credits then from $5… |
| [local-seo-optimizer; local-seo; rank-local](seo-and-local-seo/cluster--single-file-local-seo-skills.md) | OneWave AI; kostja94; calm-… | skill-pack | 4 | none; OneWave's skill uses web search and fetch | free |
| [@local-falcon/mcp (with bundled skills local-falcon and…](seo-and-local-seo/local-falcon--mcp.md) | Local Falcon (official vend… | mcp-server | 4 | Local Falcon account on any plan with credits; OAuth sign-i… | needs a Local Falcon subscription; MCP is in… |
| [seo-local (with the gbp-calendar command)](seo-and-local-seo/mangollc--seo-local.md) | mangollc (plugin name seo-a… | claude-plugin | 4 | Firecrawl CLI (account needed); optional DataForSEO account… | free plugin; Firecrawl and optional DataForS… |
| [google-business-profile (NeatListing plugin)](seo-and-local-seo/neatlisting--google-business-profile-mcp.md) | NeatListing (Gronda LLC) | claude-plugin | 4 | Google sign-in as owner or manager of the profile | free, per the README |
| [knowledge-work-plugins](skill-ecosystems-and-collections/anthropic--knowledge-work-plugins.md) | Anthropic | skill-pack | 4 | none to start; connectors optional per plugin | free; connected services billed by their pro… |
| [small-business](skill-ecosystems-and-collections/anthropic--small-business-plugin.md) | Anthropic | skill-pack | 4 | none to start; 35 optional connectors | free plugin; needs a paid Claude plan; conne… |
| [n8n workflow templates; Zapier agents / MCP; Lindy temp…](skill-ecosystems-and-collections/cluster--agent-templates-n8n-zapier-lindy.md) | n8n; Zapier; Lindy | format | 4 | an account on the platform; accounts for each connected app | platform subscription; Lindy page advertises… |
| [localseoskills (plugin name local-seo-skills)](skill-ecosystems-and-collections/garrettjsmith--localseoskills.md) | Garrett Smith (garrettjsmit… | skill-pack | 4 | Local SEO Data MCP account for live data (free starting cre… | free skills; default data source is a paid, … |
| [marketing-monday](strategy-and-planning/anthropic-small-business--marketing-monday.md) | Anthropic | claude-skill | 4 | one of PayPal / Shopify / HubSpot or file exports; optional… | free (connected tools carry their own subscr… |
| [one-page-marketing](strategy-and-planning/wondelai--one-page-marketing.md) | Wondel.ai (wondelai) | skill-pack | 4 | none | free |

### Run ads (`run-ads`)

| Skill | Publisher | Kind | Fit | Needs | Cost |
|---|---|---|---|---|---|
| [performance-report](analytics-and-reporting/anthropic-marketing--performance-report.md) | Anthropic | claude-skill | 4 | none; optional Supermetrics or Amplitude connector | free |
| [growth-pulse](analytics-and-reporting/anthropic-small-business--growth-pulse.md) | Anthropic (knowledge-work-p… | claude-skill | 4 | none (exports work); optional HubSpot, Square / Stripe / Pa… | free (Claude plan) |
| [CallRail MCP (official, hosted); callrail-mcp (communit…](analytics-and-reporting/callrail--mcp.md) | CallRail; Steve Japalucci /… | mcp-server | 4 | CallRail account with tracking numbers; OAuth sign-in (offi… | needs paid CallRail: Lead Tracking $50/month… |
| [attribution](analytics-and-reporting/coreyhaines31--attribution.md) | Corey Haines (coreyhaines31) | skill-pack | 4 | none for interpretation; a website plus an analytics tool f… | free |
| [windsor-ai (plugin; skills include windsor-insights, go…](analytics-and-reporting/windsor-ai--claude-plugin.md) | Windsor.ai | claude-plugin | 4 | Windsor.ai account (OAuth), source accounts connected insid… | free plan: 1 data source, 1 account; Basic $… |
| [ad-manager](paid-ads/anthropic-small-business--ad-manager.md) | Anthropic (knowledge-work-p… | claude-skill | 4 | none to start (CSV export of the ads report); optional TikT… | free (Claude plan; ad spend, Zapier and Canv… |
| [local-ppc-ads; local-search-ads; lsa-spy-tool](paid-ads/cluster--garrettjsmith-local-ppc-and-map-ads.md) | Garrett Smith (garrettjsmit… | skill-pack | 4 | none for the two advisory skills; lsa-spy-tool needs the LS… | free (LSA Spy pricing not checked) |
| [ad-creative](paid-ads/coreyhaines31--ad-creative.md) | Corey Haines (coreyhaines31) | skill-pack | 4 | none | free |
| [conversion-tracking](paid-ads/coreyhaines31--conversion-tracking.md) | Corey Haines (coreyhaines31) | skill-pack | 4 | none; Google Tag Manager access helps; the user performs ad… | free |
| [local-lead-ads-planner](paid-ads/insightfulpipe--local-lead-ads-planner.md) | InsightfulPipe (Insightful-… | skill-pack | 4 | none; optional InsightfulPipe MCP with CallRail, Google Bus… | free skill; InsightfulPipe MCP pricing not c… |
| [local-services-ads-manager](paid-ads/insightfulpipe--local-services-ads-manager.md) | InsightfulPipe (Insightful-… | skill-pack | 4 | none; optional InsightfulPipe MCP with Google Ads, CallRail… | free skill; InsightfulPipe MCP pricing not c… |
| [local-business-ads-claude-skills (20 skills)](paid-ads/mardab96--local-business-ads-skills.md) | mardab96 (AdLume) | skill-pack | 4 | CSV exports from Google Ads or Meta, booking or client list… | free; the publisher sells an ad agent called… |
| [apify-ultimate-scraper; Apify MCP server](research-and-competitive-intelligence/apify--ultimate-scraper-and-mcp.md) | Apify | mcp-server | 4 | Apify account; Apify CLI v1.5.0+ for the skill, or the host… | connecting is free; Actor runs are billed (f… |
| [small-business](skill-ecosystems-and-collections/anthropic--small-business-plugin.md) | Anthropic | skill-pack | 4 | none to start; 35 optional connectors | free plugin; needs a paid Claude plan; conne… |
| [localseoskills (plugin name local-seo-skills)](skill-ecosystems-and-collections/garrettjsmith--localseoskills.md) | Garrett Smith (garrettjsmit… | skill-pack | 4 | Local SEO Data MCP account for live data (free starting cre… | free skills; default data source is a paid, … |

### Report results (`report-results`)

| Skill | Publisher | Kind | Fit | Needs | Cost |
|---|---|---|---|---|---|
| [xlsx](analytics-and-reporting/anthropic--xlsx.md) | Anthropic | claude-skill | 5 | code execution sandbox with openpyxl, pandas, markitdown, L… | free with a Claude plan that includes skills |
| [report-builder](analytics-and-reporting/anthropic-small-business--report-builder.md) | Anthropic (knowledge-work-p… | claude-skill | 5 | none (CSV or XLSX upload works); optional ledger, HubSpot, … | free (needs a paid Claude plan) |
| [review-reputation](reviews-referrals-and-reputation/anthropic-small-business--review-reputation.md) | Anthropic (knowledge-work-p… | claude-plugin | 5 | none for reviews (pasted or exported); a CRM, payments (Squ… | free (needs a paid Claude plan; connected to… |
| [local-seo-audit](seo-and-local-seo/garrettjsmith--local-seo-audit.md) | Garrett Smith (garrettjsmit… | skill-pack | 5 | Local SEO Data MCP for the one-call audit (paid credits); w… | free skill; one-call local_audit is 50 credi… |
| [Buffer MCP](social-and-video/buffer--buffer-mcp.md) | Buffer | mcp-server | 5 | Buffer account with channels connected, OAuth sign-in | free on Buffer Free plan (3 channels, 10 sch… |
| [Local Falcon MCP Server (@local-falcon/mcp)](ai-search-optimization/local-falcon--mcp-server.md) | Local Falcon | mcp-server | 4 | Local Falcon account on any plan with credits; OAuth sign-i… | needs a Local Falcon subscription; MCP is in… |
| [analyze](analytics-and-reporting/anthropic-data--analyze.md) | Anthropic | claude-skill | 4 | none; optional data-warehouse MCP | free |
| [build-dashboard](analytics-and-reporting/anthropic-data--build-dashboard.md) | Anthropic | claude-skill | 4 | none; optional data-warehouse MCP | free |
| [explore-data](analytics-and-reporting/anthropic-data--explore-data.md) | Anthropic | claude-skill | 4 | none; optional data-warehouse MCP | free |
| [validate-data](analytics-and-reporting/anthropic-data--validate-data.md) | Anthropic | claude-skill | 4 | none | free |
| [performance-report](analytics-and-reporting/anthropic-marketing--performance-report.md) | Anthropic | claude-skill | 4 | none; optional Supermetrics or Amplitude connector | free |
| [business-pulse](analytics-and-reporting/anthropic-small-business--business-pulse.md) | Anthropic (knowledge-work-p… | claude-skill | 4 | none (owner-supplied numbers work); optional ledger (QuickB… | free (needs a paid Claude plan) |
| [growth-pulse](analytics-and-reporting/anthropic-small-business--growth-pulse.md) | Anthropic (knowledge-work-p… | claude-skill | 4 | none (exports work); optional HubSpot, Square / Stripe / Pa… | free (Claude plan) |
| [CallRail MCP (official, hosted); callrail-mcp (communit…](analytics-and-reporting/callrail--mcp.md) | CallRail; Steve Japalucci /… | mcp-server | 4 | CallRail account with tracking numbers; OAuth sign-in (offi… | needs paid CallRail: Lead Tracking $50/month… |
| [monday-brief, report-pack](analytics-and-reporting/cluster--anthropic-small-business-briefs-and-reports.md) | Anthropic (knowledge-work-p… | claude-skill | 4 | none; whatever business-pulse and report-builder can reach;… | free (Claude plan) |
| [attribution](analytics-and-reporting/coreyhaines31--attribution.md) | Corey Haines (coreyhaines31) | skill-pack | 4 | none for interpretation; a website plus an analytics tool f… | free |
| [windsor-ai (plugin; skills include windsor-insights, go…](analytics-and-reporting/windsor-ai--claude-plugin.md) | Windsor.ai | claude-plugin | 4 | Windsor.ai account (OAuth), source accounts connected insid… | free plan: 1 data source, 1 account; Basic $… |
| [content-strategy](content-and-copy/anthropic-small-business--content-strategy.md) | Anthropic | claude-plugin | 4 | QuickBooks or PayPal or Square connector (optional; CSV exp… | free (needs a paid Claude plan) |
| [google-workspace](crm-and-automation/anthropic--google-workspace-skill-and-connectors.md) | Anthropic | claude-skill | 4 | Google account; Google Drive, Docs, Sheets, Slides, Gmail a… | free with a Claude account and a Google acco… |
| [build-connector](crm-and-automation/anthropic-small-business--build-connector.md) | Anthropic (knowledge-work-p… | claude-skill | 4 | Claude connector directory; Zapier MCP for tools with no na… | free (plugin); Zapier plan if a Zap or task-… |
| [wix (plugin); key skills wix-manage, wix-headless-kit, …](cro-and-landing-pages/wix--wix-plugin.md) | Wix | claude-plugin | 4 | Wix account (OAuth sign-in to the Wix MCP server at mcp.wix… | free plugin; needs a Wix site (Wix plan pric… |
| [activecampaign (plugin with six skills, five commands, …](email-and-sms/activecampaign--activecampaign-plugin.md) | ActiveCampaign | claude-plugin | 4 | ActiveCampaign account, OAuth to ActiveCampaign's MCP server | free plugin; needs a paid ActiveCampaign acc… |
| [Mailchimp MCP server](email-and-sms/mailchimp--mcp-server.md) | Intuit Mailchimp | mcp-server | 4 | Mailchimp account, OAuth sign-in with Read / Write / Send p… | needs a Mailchimp account; plan tier not sta… |
| [speed-to-lead (mirrored as boring-marketing-speed-to-lead)](lead-handling-and-sales/boringmarketer--speed-to-lead.md) | Boring Marketing, LLC (bori… | skill-pack | 4 | a call-log CSV export from the business phone system; Pytho… | free (phone system, texting and automation t… |
| [month-end-prep](ops-and-bookkeeping/anthropic-small-business--month-end-prep.md) | Anthropic | claude-skill | 4 | a ledger connector (QuickBooks / Xero / Zoho Books / MYOB /… | free plugin; needs a paid Claude plan and yo… |
| [xlsx, docx, pdf](ops-and-bookkeeping/cluster--anthropic-office-file-skills.md) | Anthropic | claude-skill | 4 | none (code execution environment with Python; LibreOffice f… | free with a Claude plan |
| [quickbooks (onboard, configure, categorize-transactions…](ops-and-bookkeeping/intuit--quickbooks-plugin.md) | Intuit | claude-plugin | 4 | QuickBooks Online company, Intuit account, Intuit QuickBook… | free plugin on every Claude plan in the US; … |
| [bookkeeping-close](ops-and-bookkeeping/onewave-ai--bookkeeping-close.md) | OneWave AI (onewave-ai, com… | claude-skill | 4 | bank or card statement and ledger exports (CSV / OFX), or Q… | free |
| [Square MCP Server](ops-and-bookkeeping/square--mcp-server.md) | Square (Block, Inc.) | mcp-server | 4 | Square seller account; OAuth for the hosted server or an ac… | free server; reading bookings is expected to… |
| [ad-manager](paid-ads/anthropic-small-business--ad-manager.md) | Anthropic (knowledge-work-p… | claude-skill | 4 | none to start (CSV export of the ads report); optional TikT… | free (Claude plan; ad spend, Zapier and Canv… |
| [conversion-tracking](paid-ads/coreyhaines31--conversion-tracking.md) | Corey Haines (coreyhaines31) | skill-pack | 4 | none; Google Tag Manager access helps; the user performs ad… | free |
| [local-lead-ads-planner](paid-ads/insightfulpipe--local-lead-ads-planner.md) | InsightfulPipe (Insightful-… | skill-pack | 4 | none; optional InsightfulPipe MCP with CallRail, Google Bus… | free skill; InsightfulPipe MCP pricing not c… |
| [local-services-ads-manager](paid-ads/insightfulpipe--local-services-ads-manager.md) | InsightfulPipe (Insightful-… | skill-pack | 4 | none; optional InsightfulPipe MCP with Google Ads, CallRail… | free skill; InsightfulPipe MCP pricing not c… |
| [local-business-ads-claude-skills (20 skills)](paid-ads/mardab96--local-business-ads-skills.md) | mardab96 (AdLume) | skill-pack | 4 | CSV exports from Google Ads or Meta, booking or client list… | free; the publisher sells an ad agent called… |
| [Gingr API](pet-specific/gingr--partner-api.md) | Gingr (Togetherwork) | saas-agent | 4 | Gingr subscription; API key; subdomain header | needs paid Gingr subscription (third-party l… |
| [Groomify AI agents (Receptionist, Scheduling, Booking, …](pet-specific/groomify--ai-agents.md) | Groomify (Sheridan, WY) | saas-agent | 4 | Groomify subscription | from $39/month per van (mobile) or $63/month… |
| [MoeGo Open API (openapi.moego.pet)](pet-specific/moego--open-api-and-ai.md) | MoeGo | saas-agent | 4 | MoeGo subscription, API key issued through a MoeGo Customer… | needs paid MoeGo subscription; API access te… |
| [Square Model Context Protocol Server](pet-specific/square--mcp-server.md) | Square (Block) | mcp-server | 4 | Square seller account; OAuth for the hosted server or an ac… | free server; reading bookings is expected to… |
| [google-business-profile MCP servers (A1-x-Tech, waseemn…](reviews-referrals-and-reputation/cluster--google-business-profile-mcp-servers.md) | third parties (no official … | mcp-server | 4 | Google Business Profile owner or manager access, and for se… | self-hosted free; Insightful Pipe from $29.9… |
| [OpenGMB](reviews-referrals-and-reputation/synectus--opengmb.md) | Synectus | mcp-server | 4 | Google Business Profile owner or manager access, "a hosted … | self-hosted free; hosted $10 a month per acc… |
| [seo-local; seo-maps (inside the seo orchestrator)](seo-and-local-seo/agricidaniel--seo-local-and-seo-maps.md) | Daniel Agrici (AgriciDaniel) | claude-plugin | 4 | none for seo-local; DataForSEO MCP (paid) for geo-grid, liv… | free plugin; DataForSEO usage billed per call |
| [brief; dispatch; geogrid-analysis; local-schema; local-…](seo-and-local-seo/cluster--garrettjsmith-localseoskills-rest.md) | Garrett Smith (garrettjsmit… | skill-pack | 4 | Local SEO Data MCP by default (paid credits); optional Loca… | free skills; data from $0 (400 free credits)… |
| [Local SEO Data MCP; BrightLocal MCP; Ryze google-busine…](seo-and-local-seo/cluster--gbp-and-local-data-mcp-servers.md) | Local SEO Data; BrightLocal… | mcp-server | 4 | vendor account per server; Google Business Profile ownershi… | Local SEO Data free 400 credits then from $5… |
| [seo-audit](seo-and-local-seo/coreyhaines31--seo-audit.md) | Corey Haines (coreyhaines31) | skill-pack | 4 | none; Search Console / analytics access helps; a browser to… | free |
| [multi-location-seo; gbp-api-automation](seo-and-local-seo/garrettjsmith--multi-location-seo.md) | Garrett Smith (garrettjsmit… | skill-pack | 4 | none for strategy; Local SEO Data or Local Falcon for per-l… | free skills; data and API usage billed by th… |
| [local-seo; local-seo-audit](seo-and-local-seo/indranilbanerjee--local-seo.md) | Indranil Banerjee (indranil… | claude-plugin | 4 | none; Python 3.10+ for the scoring script; a brand profile … | free |
| [@local-falcon/mcp (with bundled skills local-falcon and…](seo-and-local-seo/local-falcon--mcp.md) | Local Falcon (official vend… | mcp-server | 4 | Local Falcon account on any plan with credits; OAuth sign-i… | needs a Local Falcon subscription; MCP is in… |
| [google-business-profile (NeatListing plugin)](seo-and-local-seo/neatlisting--google-business-profile-mcp.md) | NeatListing (Gronda LLC) | claude-plugin | 4 | Google sign-in as owner or manager of the profile | free, per the README |
| [knowledge-work-plugins](skill-ecosystems-and-collections/anthropic--knowledge-work-plugins.md) | Anthropic | skill-pack | 4 | none to start; connectors optional per plugin | free; connected services billed by their pro… |
| [small-business](skill-ecosystems-and-collections/anthropic--small-business-plugin.md) | Anthropic | skill-pack | 4 | none to start; 35 optional connectors | free plugin; needs a paid Claude plan; conne… |
| [localseoskills (plugin name local-seo-skills)](skill-ecosystems-and-collections/garrettjsmith--localseoskills.md) | Garrett Smith (garrettjsmit… | skill-pack | 4 | Local SEO Data MCP account for live data (free starting cre… | free skills; default data source is a paid, … |
| [MCP servers / connectors](skill-ecosystems-and-collections/mcp--servers-and-connectors.md) | Model Context Protocol proj… | format | 4 | an account with the connected service; sometimes a paid pla… | protocol free; the service behind a connecto… |
| [Metricool MCP](social-and-video/metricool--metricool-mcp.md) | Metricool | mcp-server | 4 | Metricool account with brands and networks connected, OAuth… | free on Metricool free account with limits (… |
| [postiz](social-and-video/postiz--postiz-agent.md) | Postiz / Gitroom (Nevo Davi… | claude-plugin | 4 | Postiz account or self-hosted Postiz, Postiz CLI (npm) or h… | needs paid Postiz subscription from $29/mont… |
| [marketing-monday](strategy-and-planning/anthropic-small-business--marketing-monday.md) | Anthropic | claude-skill | 4 | one of PayPal / Shopify / HubSpot or file exports; optional… | free (connected tools carry their own subscr… |

## Full matrix by category

Columns: GF = get found, CL = convert leads, FB = fill the book, RR = rebook and retain, PU = raise prices and upsell, RV = reviews and referrals, AD = run ads, RP = report results.

### skill-ecosystems-and-collections (28 files) — [overview](skill-ecosystems-and-collections/_overview.md) · [comparison](skill-ecosystems-and-collections/comparison.md)

| Skill | Publisher | Kind | Fit | GF | CL | FB | RR | PU | RV | AD | RP |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [Claude plugins (Claude Code, Cowork, claude.ai) and mar…](skill-ecosystems-and-collections/anthropic--claude-plugins-and-marketplaces.md) | Anthropic | format | 5 |  |  |  |  |  |  |  |  |
| [Claude Skills (SKILL.md folders)](skill-ecosystems-and-collections/anthropic--claude-skills-format.md) | Anthropic | format | 5 |  |  |  |  |  |  |  |  |
| [claude.com/plugins directory; claude-plugins-official; …](skill-ecosystems-and-collections/cluster--official-directories.md) | Anthropic; Model Contex… | directory | 5 |  |  |  |  |  |  |  |  |
| [cowork-plugin-customizer; create-cowork-plugin](skill-ecosystems-and-collections/anthropic--cowork-plugin-management.md) | Anthropic | builder-tool | 4 |  |  |  |  |  |  |  |  |
| [knowledge-work-plugins](skill-ecosystems-and-collections/anthropic--knowledge-work-plugins.md) | Anthropic | skill-pack | 4 |  | ● | ● | ● |  | ● |  | ● |
| [skill-creator](skill-ecosystems-and-collections/anthropic--skill-creator.md) | Anthropic | builder-tool | 4 |  |  |  |  |  |  |  |  |
| [small-business](skill-ecosystems-and-collections/anthropic--small-business-plugin.md) | Anthropic | skill-pack | 4 | ● | ● | ● | ● | ● | ● | ● | ● |
| [n8n workflow templates; Zapier agents / MCP; Lindy temp…](skill-ecosystems-and-collections/cluster--agent-templates-n8n-zapier-lindy.md) | n8n; Zapier; Lindy | format | 4 |  | ● |  | ● |  | ● |  |  |
| [smb-onboard / smb-router / build-agent](skill-ecosystems-and-collections/cluster--anthropic-small-business-onboarding-router-and-builders.md) | Anthropic (knowledge-wo… | claude-plugin | 4 |  |  |  |  |  |  |  |  |
| [localseoskills (plugin name local-seo-skills)](skill-ecosystems-and-collections/garrettjsmith--localseoskills.md) | Garrett Smith (garrettj… | skill-pack | 4 | ● |  |  |  |  | ● | ● | ● |
| [MCP servers / connectors](skill-ecosystems-and-collections/mcp--servers-and-connectors.md) | Model Context Protocol … | format | 4 |  |  |  |  |  |  |  | ● |
| [Agent Skills specification + `npx skills` (skills.sh)](skill-ecosystems-and-collections/agentskills--open-standard-and-npx-skills.md) | agentskills organisatio… | format | 3 |  |  |  |  |  |  |  |  |
| [claude-seo (v3.0.0); claude-ads / paid-ads (v3.0.0)](skill-ecosystems-and-collections/agricidaniel--claude-seo-and-claude-ads.md) | AgriciDaniel | skill-pack | 3 | ● |  |  |  |  |  | ● | ● |
| [claude-skills (marketplace name claude-code-skills)](skill-ecosystems-and-collections/alirezarezvani--claude-skills.md) | Alireza Rezvani (alirez… | skill-pack | 3 | ● |  | ● |  | ● | ● | ● | ● |
| [anthropics/skills (anthropic-agent-skills marketplace)](skill-ecosystems-and-collections/anthropic--skills-repo.md) | Anthropic | skill-pack | 3 |  |  |  |  |  |  |  |  |
| [marketing-engineering-skills; notfair-plugin; wondelai/…](skill-ecosystems-and-collections/cluster--other-marketing-packs.md) | Ryze AI (Ryze-AI-Adgent… | skill-pack | 3 | ● |  |  |  | ● | ● | ● | ● |
| [marketingskills (plugin name marketing-skills)](skill-ecosystems-and-collections/coreyhaines31--marketingskills.md) | Corey Haines (coreyhain… | skill-pack | 3 | ● |  | ● | ● | ● | ● | ● | ● |
| [Custom GPTs (retiring) and ChatGPT / Codex plugins](skill-ecosystems-and-collections/openai--custom-gpts-and-chatgpt-plugins.md) | OpenAI | format | 3 |  |  |  |  |  |  |  |  |
| [plugin-dev](skill-ecosystems-and-collections/anthropic--plugin-dev.md) | Anthropic | builder-tool | 2 |  |  |  |  |  |  |  |  |
| [compounding-marketing (v1.6.0)](skill-ecosystems-and-collections/classicchins--compounding-marketing.md) | classicchins | skill-pack | 2 |  |  | ● |  | ● |  |  |  |
| [skills.sh; skillsmp.com; tessl.io/registry; claudeplugi…](skill-ecosystems-and-collections/cluster--community-directories.md) | Vercel; unnamed operato… | directory | 2 |  |  |  |  |  |  |  |  |
| [Gemini CLI extensions; Codex plugins](skill-ecosystems-and-collections/cluster--gemini-extensions-and-codex-plugins.md) | Google (Gemini CLI); Op… | format | 2 |  |  |  |  |  |  |  |  |
| [claude-marketing](skill-ecosystems-and-collections/dgtldept--claude-marketing.md) | dgtldept (skills author… | skill-pack | 2 |  |  | ● |  |  |  | ● | ● |
| [digital-marketing-pro (v3.48.0)](skill-ecosystems-and-collections/indranilbanerjee--digital-marketing-pro.md) | Indranil Banerjee (indr… | skill-pack | 2 | ● |  | ● | ● |  |  | ● | ● |
| [marketing-skills](skill-ecosystems-and-collections/kostja94--marketing-skills.md) | kostja94 | skill-pack | 2 | ● |  | ● |  |  |  | ● |  |
| [openclaudia-skills](skill-ecosystems-and-collections/openclaudia--openclaudia-skills.md) | OpenClaudia | skill-pack | 2 | ● |  | ● |  |  | ● | ● | ● |
| [AI Marketing Suite for Claude Code (/market)](skill-ecosystems-and-collections/zubair-trabzada--ai-marketing-claude.md) | Zubair Trabzada (zubair… | skill-pack | 2 | ● |  | ● |  |  |  | ● |  |
| [Cursor rules (.cursor/rules/*.mdc) and AGENTS.md](skill-ecosystems-and-collections/cursor--rules.md) | Cursor | format | 1 |  |  |  |  |  |  |  |  |

### strategy-and-planning (23 files) — [overview](strategy-and-planning/_overview.md) · [comparison](strategy-and-planning/comparison.md)

| Skill | Publisher | Kind | Fit | GF | CL | FB | RR | PU | RV | AD | RP |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [campaign-plan](strategy-and-planning/anthropic-marketing--campaign-plan.md) | Anthropic | claude-skill | 4 |  |  | ● | ● |  |  |  |  |
| [marketing-monday](strategy-and-planning/anthropic-small-business--marketing-monday.md) | Anthropic | claude-skill | 4 |  |  | ● |  |  | ● |  | ● |
| [local-business-marketing](strategy-and-planning/celeryhq--local-business-marketing.md) | celeryhq (Simplified) | skill-pack | 4 | ● |  | ● |  |  |  |  |  |
| [hundred-million-offers; hormozi-offer](strategy-and-planning/cluster--hormozi-offer-skills.md) | Wondel.ai (wondelai); A… | skill-pack | 4 |  |  | ● |  | ● |  |  |  |
| [offers](strategy-and-planning/coreyhaines31--offers.md) | Corey Haines (coreyhain… | skill-pack | 4 |  |  | ● | ● | ● |  |  |  |
| [product-marketing](strategy-and-planning/coreyhaines31--product-marketing.md) | Corey Haines (coreyhain… | skill-pack | 4 |  |  |  |  |  |  |  |  |
| [one-page-marketing](strategy-and-planning/wondelai--one-page-marketing.md) | Wondel.ai (wondelai) | skill-pack | 4 | ● | ● | ● | ● | ● | ● |  |  |
| [product-brainstorming](strategy-and-planning/anthropic-product-management--product-brainstorming.md) | Anthropic | claude-skill | 3 |  |  |  |  | ● |  |  |  |
| [marketing-council](strategy-and-planning/coreyhaines31--marketing-council.md) | Corey Haines (coreyhain… | skill-pack | 3 |  |  | ● |  | ● |  |  |  |
| [marketing-loops](strategy-and-planning/coreyhaines31--marketing-loops.md) | Corey Haines (coreyhain… | skill-pack | 3 | ● |  |  | ● |  |  |  | ● |
| [marketing-plan](strategy-and-planning/coreyhaines31--marketing-plan.md) | Corey Haines (coreyhain… | skill-pack | 3 | ● |  | ● | ● | ● | ● |  | ● |
| [marketing-psychology](strategy-and-planning/coreyhaines31--marketing-psychology.md) | Corey Haines (coreyhain… | skill-pack | 3 |  | ● |  | ● | ● |  |  |  |
| [pricing](strategy-and-planning/coreyhaines31--pricing.md) | Corey Haines (coreyhain… | skill-pack | 3 |  |  |  |  | ● |  |  |  |
| [yearly-planner (with growth-plan)](strategy-and-planning/indranilbanerjee--yearly-planner.md) | Indranil Banerjee (indr… | claude-plugin | 3 |  |  | ● | ● |  |  |  | ● |
| [Local Marketing Kit — [Business Name]" (template; exact…](strategy-and-planning/openai-academy--small-business-gpt-templates.md) | OpenAI (OpenAI Academy) | custom-gpt | 3 |  |  | ● |  |  |  |  |  |
| [monetizing-innovation](strategy-and-planning/wondelai--monetizing-innovation.md) | Wondel.ai (wondelai) | skill-pack | 3 |  |  |  |  | ● |  |  |  |
| [cmo-advisor; cfo-advisor; ceo-advisor](strategy-and-planning/cluster--alirezarezvani-c-level-advisors.md) | Alireza Rezvani (alirez… | skill-pack | 2 |  |  |  |  |  |  |  | ● |
| [pricing-strategist; pricing-strategy; marketing-strateg…](strategy-and-planning/cluster--alirezarezvani-pricing-skills.md) | Alireza Rezvani (alirez… | skill-pack | 2 |  |  |  |  | ● |  |  |  |
| [co-marketing; events; free-tools](strategy-and-planning/cluster--coreyhaines31-partnerships-events-free-tools.md) | Corey Haines (coreyhain… | skill-pack | 2 | ● |  | ● |  |  | ● |  |  |
| [campaign-plan; media-plan; pricing-test](strategy-and-planning/cluster--digital-marketing-pro-campaign-and-pricing.md) | Indranil Banerjee (indr… | claude-plugin | 2 |  |  | ● |  | ● |  | ● |  |
| [pricing-strategy; discount-marketing-strategy; integrat…](strategy-and-planning/cluster--kostja94-pricing-and-discounts.md) | kostja94 | skill-pack | 2 |  |  | ● |  | ● |  |  |  |
| [launch](strategy-and-planning/coreyhaines31--launch.md) | Corey Haines (coreyhain… | skill-pack | 2 |  |  | ● |  |  |  |  |  |
| [marketing-ideas](strategy-and-planning/coreyhaines31--marketing-ideas.md) | Corey Haines (coreyhain… | skill-pack | 2 |  |  | ● |  |  |  |  |  |

### seo-and-local-seo (24 files) — [overview](seo-and-local-seo/_overview.md) · [comparison](seo-and-local-seo/comparison.md)

| Skill | Publisher | Kind | Fit | GF | CL | FB | RR | PU | RV | AD | RP |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [gbp-optimization](seo-and-local-seo/garrettjsmith--gbp-optimization.md) | Garrett Smith (garrettj… | skill-pack | 5 | ● | ● |  |  |  |  |  |  |
| [gbp-posts](seo-and-local-seo/garrettjsmith--gbp-posts.md) | Garrett Smith (garrettj… | skill-pack | 5 | ● |  | ● |  |  |  |  |  |
| [local-seo-audit](seo-and-local-seo/garrettjsmith--local-seo-audit.md) | Garrett Smith (garrettj… | skill-pack | 5 | ● |  |  |  |  |  |  | ● |
| [service-area-seo](seo-and-local-seo/garrettjsmith--service-area-seo.md) | Garrett Smith (garrettj… | skill-pack | 5 | ● |  |  |  |  |  |  |  |
| [seo-local; seo-maps (inside the seo orchestrator)](seo-and-local-seo/agricidaniel--seo-local-and-seo-maps.md) | Daniel Agrici (AgriciDa… | claude-plugin | 4 | ● |  |  |  |  |  |  | ● |
| [seo-ai-visibility](seo-and-local-seo/anthropic-small-business--seo-ai-visibility.md) | Anthropic (knowledge-wo… | claude-skill | 4 | ● |  |  |  |  |  |  |  |
| [brief; dispatch; geogrid-analysis; local-schema; local-…](seo-and-local-seo/cluster--garrettjsmith-localseoskills-rest.md) | Garrett Smith (garrettj… | skill-pack | 4 | ● |  |  |  |  |  |  | ● |
| [Local SEO Data MCP; BrightLocal MCP; Ryze google-busine…](seo-and-local-seo/cluster--gbp-and-local-data-mcp-servers.md) | Local SEO Data; BrightL… | mcp-server | 4 | ● |  |  |  |  | ● |  | ● |
| [local-seo-optimizer; local-seo; rank-local](seo-and-local-seo/cluster--single-file-local-seo-skills.md) | OneWave AI; kostja94; c… | skill-pack | 4 | ● |  |  |  |  | ● |  |  |
| [seo-audit](seo-and-local-seo/coreyhaines31--seo-audit.md) | Corey Haines (coreyhain… | skill-pack | 4 | ● |  |  |  |  |  |  | ● |
| [local-citations](seo-and-local-seo/garrettjsmith--local-citations.md) | Garrett Smith (garrettj… | skill-pack | 4 | ● |  |  |  |  |  |  |  |
| [local-landing-pages](seo-and-local-seo/garrettjsmith--local-landing-pages.md) | Garrett Smith (garrettj… | skill-pack | 4 | ● | ● |  |  |  |  |  |  |
| [multi-location-seo; gbp-api-automation](seo-and-local-seo/garrettjsmith--multi-location-seo.md) | Garrett Smith (garrettj… | skill-pack | 4 | ● |  |  |  |  |  |  | ● |
| [local-seo; local-seo-audit](seo-and-local-seo/indranilbanerjee--local-seo.md) | Indranil Banerjee (indr… | claude-plugin | 4 | ● |  |  |  |  |  |  | ● |
| [@local-falcon/mcp (with bundled skills local-falcon and…](seo-and-local-seo/local-falcon--mcp.md) | Local Falcon (official … | mcp-server | 4 | ● |  | ● |  |  | ● |  | ● |
| [seo-local (with the gbp-calendar command)](seo-and-local-seo/mangollc--seo-local.md) | mangollc (plugin name s… | claude-plugin | 4 | ● |  | ● |  |  | ● |  |  |
| [google-business-profile (NeatListing plugin)](seo-and-local-seo/neatlisting--google-business-profile-mcp.md) | NeatListing (Gronda LLC) | claude-plugin | 4 | ● |  |  |  |  | ● |  | ● |
| [local-seo-manager](seo-and-local-seo/alirezarezvani--local-seo-manager.md) | alirezarezvani (skill a… | skill-pack | 3 | ● |  |  |  |  | ● |  |  |
| [Generate and approve Google Business Profile posts with…](seo-and-local-seo/cluster--n8n-gbp-post-templates.md) | Bitclick Solutions (185… | agent-template | 3 | ● |  | ● |  |  |  |  |  |
| [schema](seo-and-local-seo/coreyhaines31--schema.md) | Corey Haines (coreyhain… | skill-pack | 3 | ● |  |  |  |  |  |  |  |
| [seo-local; local-gmb-visibility](seo-and-local-seo/seranking--seo-local-and-local-gmb-visibility.md) | SE Ranking (with Planab… | skill-pack | 3 | ● |  |  |  |  |  |  | ● |
| [seo-audit](seo-and-local-seo/anthropic-marketing--seo-audit.md) | Anthropic | claude-skill | 2 | ● |  |  |  |  |  |  | ● |
| [site-architecture; programmatic-seo; link-building; dir…](seo-and-local-seo/cluster--coreyhaines31-site-structure-and-offsite.md) | Corey Haines (coreyhain… | skill-pack | 2 | ● |  |  |  |  |  |  |  |
| [Ahrefs MCP; Semrush MCP; SE Ranking MCP; DataForSEO MCP…](seo-and-local-seo/cluster--seo-data-mcp-servers.md) | Ahrefs; Semrush; SE Ran… | mcp-server | 2 | ● |  |  |  |  |  |  | ● |

### ai-search-optimization (14 files) — [overview](ai-search-optimization/_overview.md) · [comparison](ai-search-optimization/comparison.md)

| Skill | Publisher | Kind | Fit | GF | CL | FB | RR | PU | RV | AD | RP |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [ai-local-search](ai-search-optimization/garrettjsmith--ai-local-search.md) | Garrett Smith (garrettj… | claude-skill | 5 | ● |  |  |  |  | ● |  |  |
| [Local Falcon MCP Server (@local-falcon/mcp)](ai-search-optimization/local-falcon--mcp-server.md) | Local Falcon | mcp-server | 4 | ● |  | ● |  |  | ● |  | ● |
| [seo-geo](ai-search-optimization/agricidaniel--seo-geo.md) | AgriciDaniel (claude-se… | claude-skill | 3 | ● |  |  |  |  |  |  |  |
| [aeo-geo; aeo-audit; geo-monitor; entity-audit (plus gsc…](ai-search-optimization/cluster--digital-marketing-pro-aeo-geo.md) | Indranil Banerjee (indr… | claude-plugin | 3 | ● |  |  |  |  |  |  | ● |
| [ai-seo](ai-search-optimization/coreyhaines31--ai-seo.md) | Corey Haines (coreyhain… | claude-skill | 3 | ● |  |  |  |  |  |  |  |
| [Track weekly brand visibility in ChatGPT and Perplexity…](ai-search-optimization/incrementors--n8n-ai-brand-visibility-tracker.md) | Incrementors (n8n commu… | agent-template | 3 | ● |  |  |  |  |  |  | ● |
| [geo (orchestrator) plus geo-audit, geo-citability, geo-…](ai-search-optimization/zubair-trabzada--geo-seo-claude.md) | zubair-trabzada | skill-pack | 3 | ● |  |  |  |  |  |  | ● |
| [aeo](ai-search-optimization/alirezarezvani--aeo.md) | Alireza Rezvani (alirez… | claude-skill | 2 | ● |  |  |  |  |  |  |  |
| [optimize-for-ai](ai-search-optimization/calm-north--optimize-for-ai.md) | SEOJuice (calm-north/se… | claude-skill | 2 | ● |  |  |  |  |  |  |  |
| [Profound MCP; Peec AI MCP Server; OtterlyAI MCP Server;…](ai-search-optimization/cluster--ai-visibility-tracker-mcp-servers.md) | Profound; Peec AI; Otte… | mcp-server | 2 | ● |  |  |  |  |  |  | ● |
| [geo-llmstxt; llms-txt; llms-txt-creator; llms-txt-gener…](ai-search-optimization/cluster--llms-txt-generators.md) | zubair-trabzada; thatre… | claude-skill | 2 | ● |  |  |  |  |  |  |  |
| [seo-geo; seo-ai-search-share-of-voice; ai-search-gaps-t…](ai-search-optimization/cluster--seranking-ai-search-skills.md) | SE Ranking (seranking/s… | skill-pack | 2 | ● |  |  |  |  |  |  | ● |
| [generative-engine-optimization](ai-search-optimization/kostja94--generative-engine-optimization.md) | kostja94 (marketing-ski… | claude-skill | 2 | ● |  |  |  |  |  |  |  |
| [aeo-geo-optimizer](ai-search-optimization/thatrebeccarae--aeo-geo-optimizer.md) | Rebecca Rae Barton (tha… | claude-skill | 2 | ● |  |  |  |  |  |  |  |

### content-and-copy (22 files) — [overview](content-and-copy/_overview.md) · [comparison](content-and-copy/comparison.md)

| Skill | Publisher | Kind | Fit | GF | CL | FB | RR | PU | RV | AD | RP |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [humanizer](content-and-copy/blader--humanizer.md) | blader (GitHub) | claude-skill | 5 |  |  | ● |  |  | ● |  |  |
| [brand-review](content-and-copy/anthropic-marketing--brand-review.md) | Anthropic | claude-plugin | 4 |  |  | ● |  | ● |  |  |  |
| [content-strategy](content-and-copy/anthropic-small-business--content-strategy.md) | Anthropic | claude-plugin | 4 |  |  | ● |  | ● |  |  | ● |
| [brand-voice](content-and-copy/arnabbagxd--brand-voice.md) | arnabbagxd | skill-pack | 4 |  |  | ● |  |  |  |  |  |
| [copy-editing](content-and-copy/coreyhaines31--copy-editing.md) | Corey Haines (coreyhain… | skill-pack | 4 |  | ● |  |  | ● |  |  |  |
| [copywriting](content-and-copy/coreyhaines31--copywriting.md) | Corey Haines (coreyhain… | skill-pack | 4 | ● | ● |  |  | ● |  |  |  |
| [storybrand-messaging](content-and-copy/wondelai--storybrand-messaging.md) | wondelai | skill-pack | 4 | ● | ● |  |  |  |  |  |  |
| [ux-copy](content-and-copy/anthropic-design--ux-copy.md) | Anthropic | claude-plugin | 3 |  | ● |  |  |  |  |  |  |
| [doc-coauthoring](content-and-copy/anthropic-skills--doc-coauthoring.md) | Anthropic | claude-skill | 3 |  |  |  |  | ● |  |  |  |
| [content-production, content-humanizer, copywriting, cop…](content-and-copy/cluster--alirezarezvani-content-skills.md) | Alireza Rezvani (alirez… | skill-pack | 3 | ● | ● |  |  |  |  |  |  |
| [content-creation, draft-content](content-and-copy/cluster--anthropic-marketing-content-drafting.md) | Anthropic | claude-plugin | 3 | ● |  | ● |  |  |  |  |  |
| [copywriting, article-content](content-and-copy/cluster--kostja94-copywriting-and-article.md) | kostja94 | skill-pack | 3 | ● | ● |  |  |  |  |  |  |
| [content-strategy](content-and-copy/coreyhaines31--content-strategy.md) | Corey Haines (coreyhain… | skill-pack | 3 | ● |  |  |  |  |  |  |  |
| [lead-magnets](content-and-copy/coreyhaines31--lead-magnets.md) | Corey Haines (coreyhain… | skill-pack | 3 |  | ● | ● |  |  |  |  |  |
| [brand-voice (discover-brand, guideline-generation, bran…](content-and-copy/tribe-ai--brand-voice.md) | Tribe AI (partner-built… | claude-plugin | 3 |  |  | ● |  |  |  |  |  |
| [internal-comms](content-and-copy/anthropic-skills--internal-comms.md) | Anthropic | claude-skill | 2 |  |  |  |  |  |  |  |  |
| [landing-copy (parweb/leverage-dev-rules), writing-copy …](content-and-copy/cluster--cursor-copy-rules.md) | parweb; spencerpauly | cursor-rule | 2 |  | ● |  |  |  |  |  |  |
| [Copywriter GPT, Blog Content Writer, Content Marketing …](content-and-copy/cluster--custom-gpts-copywriting.md) | various GPT Store build… | custom-gpt | 2 | ● |  | ● |  |  |  |  |  |
| [public-relations](content-and-copy/coreyhaines31--public-relations.md) | Corey Haines (coreyhain… | skill-pack | 2 | ● |  |  |  |  |  |  |  |
| [content-engine (with brand-setup, content-brief, verify…](content-and-copy/indranilbanerjee--content-engine.md) | Indranil Banerjee (indr… | claude-plugin | 2 | ● |  | ● |  |  |  |  |  |
| [Automate blog creation in brand voice with AI (n8n work…](content-and-copy/jimleuk-n8n--brand-voice-blog-workflow.md) | Jimleuk (n8n community … | agent-template | 2 | ● |  |  |  |  |  |  |  |
| [direct-response-copy](content-and-copy/robpalmer99--direct-response-copy.md) | Rob Palmer (robpalmer99) | claude-skill | 2 |  | ● | ● |  |  |  |  |  |

### social-and-video (21 files) — [overview](social-and-video/_overview.md) · [comparison](social-and-video/comparison.md)

| Skill | Publisher | Kind | Fit | GF | CL | FB | RR | PU | RV | AD | RP |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [Buffer MCP](social-and-video/buffer--buffer-mcp.md) | Buffer | mcp-server | 5 | ● |  | ● |  |  |  |  | ● |
| [social-content-engine](social-and-video/anthropic-small-business--social-content-engine.md) | Anthropic (knowledge-wo… | claude-skill | 4 | ● |  | ● |  |  |  |  |  |
| [social](social-and-video/coreyhaines31--social.md) | Corey Haines (coreyhain… | skill-pack | 4 | ● |  | ● |  |  |  |  |  |
| [Metricool MCP](social-and-video/metricool--metricool-mcp.md) | Metricool | mcp-server | 4 |  |  | ● |  |  |  |  | ● |
| [postiz](social-and-video/postiz--postiz-agent.md) | Postiz / Gitroom (Nevo … | claude-plugin | 4 | ● |  | ● |  |  |  |  | ● |
| [social-content / social-media-manager / social-media-an…](social-and-video/cluster--alirezarezvani-social-skills.md) | Alireza Rezvani (alirez… | skill-pack | 3 |  |  | ● |  |  |  |  | ● |
| [social-strategy / content-calendar / schedule-social / …](social-and-video/cluster--digital-marketing-pro-social-and-video.md) | Indranil Banerjee (indr… | claude-plugin | 3 |  |  | ● |  |  |  |  | ● |
| [tiktok-captions / pinterest-posts / video-marketing / c…](social-and-video/cluster--kostja94-platform-and-video-skills.md) | kostja94 | skill-pack | 3 | ● |  | ● |  |  |  |  |  |
| [image](social-and-video/coreyhaines31--image.md) | Corey Haines (coreyhain… | skill-pack | 3 |  |  | ● |  |  |  |  |  |
| [influencer-marketing](social-and-video/coreyhaines31--influencer-marketing.md) | Corey Haines (coreyhain… | skill-pack | 3 | ● |  |  |  |  | ● |  |  |
| [video](social-and-video/coreyhaines31--video.md) | Corey Haines (coreyhain… | skill-pack | 3 |  |  | ● |  |  |  |  |  |
| [hyperframes (with hyperframes-cli, media-use, slideshow…](social-and-video/heygen--hyperframes.md) | HeyGen | claude-plugin | 3 |  |  | ● |  |  |  |  |  |
| [ayrshare](social-and-video/ayrshare--ayrshare-claude-plugin.md) | Ayrshare | claude-plugin | 2 |  |  | ● |  |  |  |  | ● |
| [ig-mcp (and adelaidasofia/instagram-mcp, AleemHaider/in…](social-and-video/cluster--instagram-graph-api-mcp.md) | jlbadano (community); o… | mcp-server | 2 |  | ● | ● |  |  |  |  | ● |
| [community-marketing](social-and-video/coreyhaines31--community-marketing.md) | Corey Haines (coreyhain… | skill-pack | 2 |  |  |  | ● |  | ● |  |  |
| [text-to-speech, speech-to-text, sound-effects, music, d…](social-and-video/elevenlabs--skills-and-mcp.md) | ElevenLabs | skill-pack | 2 |  |  | ● |  |  |  |  |  |
| [heygen-avatar / heygen-video / heygen-translate](social-and-video/heygen--heygen-skills.md) | HeyGen | skill-pack | 2 |  |  | ● | ● |  |  |  |  |
| [Hootsuite MCP (Perch / Nest / Lumen / Parliament)](social-and-video/hootsuite--mcp-servers.md) | Hootsuite | mcp-server | 2 |  | ● | ● |  |  |  |  | ● |
| [Create and publish Instagram posts with OpenAI and Face…](social-and-video/n8n--instagram-openai-graph-api-template.md) | Paolo Ronco (n8n commun… | agent-template | 2 |  |  | ● |  |  |  |  |  |
| [remotion-best-practices](social-and-video/remotion--remotion-best-practices.md) | Remotion (remotion-dev) | skill-pack | 2 |  |  | ● |  |  |  |  |  |
| [runway-dev (plus runway-dev-models, -model-routers, -ch…](social-and-video/runway--runway-api.md) | Runway | claude-plugin | 1 |  |  |  |  |  |  |  |  |

### email-and-sms (19 files) — [overview](email-and-sms/_overview.md) · [comparison](email-and-sms/comparison.md)

| Skill | Publisher | Kind | Fit | GF | CL | FB | RR | PU | RV | AD | RP |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [activecampaign (plugin with six skills, five commands, …](email-and-sms/activecampaign--activecampaign-plugin.md) | ActiveCampaign | claude-plugin | 4 |  |  | ● | ● |  |  |  | ● |
| [n8n workflow templates 6491, 19004, 20316; Zapier templ…](email-and-sms/cluster--n8n-zapier-appointment-reminder-templates.md) | n8n community creators … | agent-template | 4 |  |  | ● | ● |  | ● |  |  |
| [emails](email-and-sms/coreyhaines31--emails.md) | Corey Haines (coreyhain… | skill-pack | 4 |  |  | ● | ● | ● |  |  |  |
| [sms](email-and-sms/coreyhaines31--sms.md) | Corey Haines (coreyhain… | skill-pack | 4 |  |  | ● | ● |  |  |  |  |
| [EZ Texting MCP server](email-and-sms/eztexting--mcp-server.md) | EZ Texting | mcp-server | 4 |  |  | ● | ● |  |  |  |  |
| [Mailchimp MCP server](email-and-sms/mailchimp--mcp-server.md) | Intuit Mailchimp | mcp-server | 4 |  |  | ● | ● |  |  |  | ● |
| [email-sequence](email-and-sms/alirezarezvani--email-sequence.md) | Alireza Rezvani (alirez… | skill-pack | 3 |  |  | ● | ● |  |  |  |  |
| [email-sequence](email-and-sms/anthropic-marketing--email-sequence.md) | Anthropic (knowledge-wo… | claude-skill | 3 |  |  | ● | ● | ● |  |  |  |
| [Brevo MCP server](email-and-sms/brevo--mcp-server.md) | Brevo | mcp-server | 3 |  |  | ● | ● |  |  |  | ● |
| [Customer.io MCP; Loops MCP; Constant Contact connector;…](email-and-sms/cluster--esp-mcp-customerio-loops-constant-contact-hubspot.md) | Customer.io; Loops; Con… | mcp-server | 3 |  |  | ● | ● |  |  |  | ● |
| [email-sequence; email-subject-lines; newsletter](email-and-sms/cluster--openclaudia-email-skills.md) | OpenClaudia (OpenClaudi… | skill-pack | 3 |  |  | ● | ● |  |  |  |  |
| [Gmail connector](email-and-sms/google--gmail-connector.md) | Google | mcp-server | 3 |  | ● |  | ● |  | ● |  |  |
| [send-email-campaign (with companion email-sequence)](email-and-sms/indranilbanerjee--send-email-campaign.md) | Indranil Banerjee (indr… | claude-plugin | 3 |  |  | ● | ● | ● |  |  | ● |
| [send-sms](email-and-sms/indranilbanerjee--send-sms.md) | Indranil Banerjee (indr… | claude-plugin | 3 |  |  | ● | ● |  |  |  |  |
| [Klaviyo MCP server](email-and-sms/klaviyo--mcp-server.md) | Klaviyo | mcp-server | 3 |  |  | ● | ● |  |  |  | ● |
| [email-marketing](email-and-sms/kostja94--email-marketing.md) | kostja94 (kostja94/mark… | skill-pack | 3 |  |  |  | ● |  |  |  | ● |
| [resend (plugin: resend, email-best-practices, react-ema…](email-and-sms/resend--resend-skills.md) | Resend | claude-plugin | 2 |  |  |  | ● |  |  |  |  |
| [klaviyo-analyst](email-and-sms/thatrebeccarae--klaviyo-analyst.md) | Rebecca Rae Barton (tha… | skill-pack | 2 |  |  |  | ● |  |  |  | ● |
| [twilio-developer-kit (57 skills incl. twilio-compliance…](email-and-sms/twilio--twilio-developer-kit.md) | Twilio | claude-plugin | 2 |  |  | ● | ● |  |  |  |  |

### paid-ads (19 files) — [overview](paid-ads/_overview.md) · [comparison](paid-ads/comparison.md)

| Skill | Publisher | Kind | Fit | GF | CL | FB | RR | PU | RV | AD | RP |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [ad-manager](paid-ads/anthropic-small-business--ad-manager.md) | Anthropic (knowledge-wo… | claude-skill | 4 |  |  |  |  |  |  | ● | ● |
| [local-ppc-ads; local-search-ads; lsa-spy-tool](paid-ads/cluster--garrettjsmith-local-ppc-and-map-ads.md) | Garrett Smith (garrettj… | skill-pack | 4 | ● |  |  |  |  |  | ● |  |
| [ad-creative](paid-ads/coreyhaines31--ad-creative.md) | Corey Haines (coreyhain… | skill-pack | 4 |  |  | ● |  |  |  | ● |  |
| [conversion-tracking](paid-ads/coreyhaines31--conversion-tracking.md) | Corey Haines (coreyhain… | skill-pack | 4 |  |  |  |  |  |  | ● | ● |
| [local-lead-ads-planner](paid-ads/insightfulpipe--local-lead-ads-planner.md) | InsightfulPipe (Insight… | skill-pack | 4 |  |  |  |  |  |  | ● | ● |
| [local-services-ads-manager](paid-ads/insightfulpipe--local-services-ads-manager.md) | InsightfulPipe (Insight… | skill-pack | 4 |  | ● |  |  |  |  | ● | ● |
| [local-business-ads-claude-skills (20 skills)](paid-ads/mardab96--local-business-ads-skills.md) | mardab96 (AdLume) | skill-pack | 4 |  |  |  |  |  |  | ● | ● |
| [paid-ads (root skill `ads`, plus 33 `ads-*` sub-skills)](paid-ads/agricidaniel--paid-ads.md) | Daniel Agrici (AgriciDa… | claude-plugin | 3 |  |  |  |  |  |  | ● | ● |
| [windsor-ai plugin; Pipeboard meta-ads-mcp; Ads by Marki…](paid-ads/cluster--third-party-ads-mcp-servers.md) | Windsor.ai; Pipeboard; … | mcp-server | 3 |  |  |  |  |  |  | ● | ● |
| [ads](paid-ads/coreyhaines31--ads.md) | Corey Haines (coreyhain… | skill-pack | 3 |  |  |  |  |  |  | ● | ● |
| [lsa-ads](paid-ads/garrettjsmith--lsa-ads.md) | Garrett Smith (garrettj… | skill-pack | 3 | ● | ● |  |  |  |  | ● |  |
| [google-ads; meta-ads; paid-ads-strategy (plus 8 other p…](paid-ads/kostja94--google-ads.md) | kostja94 | skill-pack | 3 |  |  |  |  |  |  | ● |  |
| [Meta ads MCP server](paid-ads/meta--ads-mcp.md) | Meta | mcp-server | 3 |  |  | ● |  |  |  | ● | ● |
| [Analyze Google Ads search terms and get negative keywor…](paid-ads/n8n--google-ads-search-terms-template.md) | Zeljislav Petrovic (zep… | agent-template | 3 |  |  |  |  |  |  | ● | ● |
| [google-ads (siblings facebook-ads, microsoft-ads, linke…](paid-ads/thatrebeccarae--google-ads.md) | Rebecca Rae Barton (tha… | claude-plugin | 3 |  |  |  |  |  |  | ● | ● |
| [paid-ads; ad-creative](paid-ads/alirezarezvani--paid-ads.md) | Alireza Rezvani (alirez… | skill-pack | 2 |  |  |  |  |  |  | ● |  |
| [Microsoft Advertising MCP server; TikTok for Business M…](paid-ads/cluster--other-platform-ads-connectors.md) | Microsoft; TikTok; Spot… | mcp-server | 2 |  |  |  |  |  |  | ● |  |
| [google-ads-mcp](paid-ads/google--ads-mcp.md) | Google (googleads) | mcp-server | 2 |  |  |  |  |  |  | ● | ● |
| [paid-advertising; ad-creative; launch-ad-campaign](paid-ads/indranilbanerjee--paid-advertising.md) | Indranil Banerjee (indr… | claude-plugin | 2 |  |  |  |  |  |  | ● |  |

### cro-and-landing-pages (20 files) — [overview](cro-and-landing-pages/_overview.md) · [comparison](cro-and-landing-pages/comparison.md)

| Skill | Publisher | Kind | Fit | GF | CL | FB | RR | PU | RV | AD | RP |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [frontend-design](cro-and-landing-pages/anthropic--frontend-design.md) | Anthropic | claude-skill | 4 |  | ● |  |  |  |  |  |  |
| [design-critique](cro-and-landing-pages/anthropic-design--design-critique.md) | Anthropic (knowledge-wo… | claude-plugin | 4 |  | ● |  |  |  |  |  |  |
| [cro](cro-and-landing-pages/coreyhaines31--cro.md) | Corey Haines (coreyhain… | skill-pack | 4 |  | ● |  |  |  |  |  |  |
| [wix (plugin); key skills wix-manage, wix-headless-kit, …](cro-and-landing-pages/wix--wix-plugin.md) | Wix | claude-plugin | 4 | ● | ● |  |  |  | ● |  | ● |
| [accessibility-review](cro-and-landing-pages/anthropic-design--accessibility-review.md) | Anthropic (knowledge-wo… | claude-plugin | 3 |  | ● |  |  |  |  |  |  |
| [build-with-wordpress (commands quick-build, preview-des…](cro-and-landing-pages/automattic--build-with-wordpress.md) | Automattic | claude-plugin | 3 |  | ● |  |  |  |  |  |  |
| [page-cro / form-cro / popup-cro / signup-flow-cro / ab-…](cro-and-landing-pages/cluster--alirezarezvani-cro-suite.md) | Alireza Rezvani (alirez… | skill-pack | 3 |  | ● |  |  |  |  |  |  |
| [debug-optimize-lcp / a11y-debugging (chrome-devtools-mc…](cro-and-landing-pages/cluster--core-web-vitals-and-pagespeed.md) | Google Chrome DevTools … | mcp-server | 3 | ● | ● |  |  |  |  |  |  |
| [popups](cro-and-landing-pages/coreyhaines31--popups.md) | Corey Haines (coreyhain… | skill-pack | 3 |  | ● | ● |  |  |  |  |  |
| [cro / landing-page-audit / ab-test-plan](cro-and-landing-pages/digital-marketing-pro--cro.md) | Indranil Banerjee (indr… | claude-plugin | 3 |  | ● |  |  |  |  |  | ● |
| [hostinger (plugin); skills hostinger-headless, deploy-t…](cro-and-landing-pages/hostinger--hostinger-plugin.md) | Hostinger | claude-plugin | 3 |  | ● |  |  |  |  |  |  |
| [Landing Page Creator from HubSpot](cro-and-landing-pages/hubspot--landing-page-creator-gpt.md) | HubSpot | custom-gpt | 3 |  | ● | ● |  |  |  |  |  |
| [lovable (plugin); commands build, iterate, db; skills l…](cro-and-landing-pages/lovable--lovable-plugin.md) | Lovable | claude-plugin | 3 |  | ● |  |  |  |  |  |  |
| [landing / landing-page-generator](cro-and-landing-pages/cluster--alirezarezvani-landing-page-generators.md) | Alireza Rezvani (alirez… | skill-pack | 2 |  | ● |  |  |  |  |  |  |
| [signup / onboarding / paywalls](cro-and-landing-pages/cluster--coreyhaines31-saas-funnel-skills.md) | Corey Haines (coreyhain… | skill-pack | 2 |  | ● |  |  |  |  |  |  |
| [ab-testing](cro-and-landing-pages/coreyhaines31--ab-testing.md) | Corey Haines (coreyhain… | skill-pack | 2 |  |  |  |  |  |  |  | ● |
| [page-builder (with page-content-adapter; companion repo…](cro-and-landing-pages/kostja94--pagina-page-builder.md) | kostja94 | skill-pack | 2 |  | ● |  |  |  |  |  |  |
| [web-design-guidelines](cro-and-landing-pages/vercel--web-design-guidelines.md) | Vercel (vercel-labs/age… | skill-pack | 2 |  | ● |  |  |  |  |  |  |
| [shopify-ai-toolkit / base44 / netlify-skills / vercel](cro-and-landing-pages/cluster--developer-platform-plugins.md) | Shopify; Base44; Netlif… | claude-plugin | 1 |  |  |  |  |  |  |  |  |
| [experiments (in the growthbook plugin, with feature-fla…](cro-and-landing-pages/growthbook--experiments.md) | GrowthBook | claude-plugin | 1 |  |  |  |  |  |  |  | ● |

### reviews-referrals-and-reputation (18 files) — [overview](reviews-referrals-and-reputation/_overview.md) · [comparison](reviews-referrals-and-reputation/comparison.md)

| Skill | Publisher | Kind | Fit | GF | CL | FB | RR | PU | RV | AD | RP |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [review-reputation](reviews-referrals-and-reputation/anthropic-small-business--review-reputation.md) | Anthropic (knowledge-wo… | claude-plugin | 5 |  |  |  | ● |  | ● |  | ● |
| [reviews](reviews-referrals-and-reputation/boringmarketer--reviews.md) | boringmarketer (Boring … | skill-pack | 5 | ● |  |  |  |  | ● |  |  |
| [google-business-profile MCP servers (A1-x-Tech, waseemn…](reviews-referrals-and-reputation/cluster--google-business-profile-mcp-servers.md) | third parties (no offic… | mcp-server | 4 | ● |  |  |  |  | ● |  | ● |
| [review-management](reviews-referrals-and-reputation/garrettjsmith--review-management.md) | Garrett Smith (garrettj… | skill-pack | 4 | ● |  |  |  |  | ● |  |  |
| [review-response](reviews-referrals-and-reputation/indranilbanerjee--review-response.md) | Indranil Banerjee (indr… | claude-plugin | 4 |  |  |  |  |  | ● |  |  |
| [review-reply](reviews-referrals-and-reputation/ryze-ai--review-reply.md) | Ryze AI (Ryze-AI-Adgent… | claude-skill | 4 |  |  |  |  |  | ● |  |  |
| [OpenGMB](reviews-referrals-and-reputation/synectus--opengmb.md) | Synectus | mcp-server | 4 | ● |  |  |  |  | ● |  | ● |
| [Zapier MCP (google-business-profile, nicejob, podium, b…](reviews-referrals-and-reputation/zapier--review-and-referral-mcp-tools.md) | Zapier | mcp-server | 4 |  |  |  |  |  | ● |  |  |
| [referral-program](reviews-referrals-and-reputation/alirezarezvani--referral-program.md) | Alireza Rezvani (alirez… | skill-pack | 3 |  |  |  |  |  | ● |  |  |
| [n8n workflow templates 19885, 20580, 18425](reviews-referrals-and-reputation/cluster--n8n-google-review-automation-templates.md) | n8n community creators … | agent-template | 3 |  |  |  |  |  | ● |  |  |
| [Zapier template "Automatically reply to Google Business…](reviews-referrals-and-reputation/cluster--zapier-make-review-reply-templates.md) | Zapier; Make | agent-template | 3 |  |  |  |  |  | ● |  |  |
| [referrals](reviews-referrals-and-reputation/coreyhaines31--referrals.md) | Corey Haines (coreyhain… | skill-pack | 3 |  |  |  |  |  | ● |  |  |
| [reputation-management](reviews-referrals-and-reputation/indranilbanerjee--reputation-management.md) | Indranil Banerjee (indr… | claude-plugin | 3 |  |  |  |  |  | ● |  |  |
| [referral-incentive-design](reviews-referrals-and-reputation/mbfinotti--referral-incentive-design.md) | Maya-Beth Finotti (mbfi… | skill-pack | 3 |  |  |  |  |  | ● |  |  |
| [Birdeye MCP Server](reviews-referrals-and-reputation/birdeye--mcp-server.md) | Birdeye | mcp-server | 2 |  |  |  |  |  | ● |  | ● |
| [testimonial-collector](reviews-referrals-and-reputation/brianrwagner--testimonial-collector.md) | Brian R. Wagner (brianr… | skill-pack | 2 |  |  |  |  |  | ● |  |  |
| [Friendbuy MCP; ReferralCandy MCP; Referral Rock toolkit…](reviews-referrals-and-reputation/cluster--referral-platform-mcp-servers.md) | Friendbuy; ReferralCand… | mcp-server | 2 |  |  |  |  |  | ● |  | ● |
| [Yelp Fusion AI MCP; HasData Yelp and Trustpilot MCP; Re…](reviews-referrals-and-reputation/cluster--review-data-readers.md) | Yelp; HasData; Reputati… | mcp-server | 2 |  |  |  |  |  | ● |  | ● |

### lead-handling-and-sales (24 files) — [overview](lead-handling-and-sales/_overview.md) · [comparison](lead-handling-and-sales/comparison.md)

| Skill | Publisher | Kind | Fit | GF | CL | FB | RR | PU | RV | AD | RP |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [speed-to-lead](lead-handling-and-sales/anthropic-small-business--speed-to-lead.md) | Anthropic (knowledge-wo… | claude-skill | 4 |  | ● |  |  |  |  |  |  |
| [speed-to-lead (mirrored as boring-marketing-speed-to-lead)](lead-handling-and-sales/boringmarketer--speed-to-lead.md) | Boring Marketing, LLC (… | skill-pack | 4 |  | ● |  |  |  |  |  | ● |
| [service-enquiry-reply](lead-handling-and-sales/mohitagw15856--service-enquiry-reply.md) | mohitagw15856 (pm-claud… | claude-skill | 4 |  | ● |  |  |  |  |  |  |
| [handle-objection](lead-handling-and-sales/anthropic-sales--handle-objection.md) | Anthropic (knowledge-wo… | claude-skill | 3 |  | ● |  |  | ● |  |  |  |
| [ticket-triage, draft-response, customer-escalation, kb-…](lead-handling-and-sales/cluster--anthropic-customer-support-and-inbox.md) | Anthropic (knowledge-wo… | claude-plugin | 3 |  | ● |  | ● |  | ● |  |  |
| [n8n workflows 22664, 15103, 7783, 20386; Zapier templat…](lead-handling-and-sales/cluster--automation-templates-missed-call-and-dm-booking.md) | n8n community creators … | agent-template | 3 |  | ● |  |  |  |  |  |  |
| [tradie-receptionist; ai-receptionist-skills (12 policy …](lead-handling-and-sales/cluster--community-receptionist-skills.md) | dazzadify; nguyenbui110… | skill-pack | 3 |  | ● |  |  |  |  |  |  |
| [sales-enablement](lead-handling-and-sales/coreyhaines31--sales-enablement.md) | Corey Haines (coreyhain… | skill-pack | 3 |  | ● |  |  | ● |  |  |  |
| [ai-receptionist-for-hair-beauty-salons (also sold in th…](lead-handling-and-sales/kissmyskills--ai-receptionist-hair-beauty-salons.md) | KissMySkills (footer cr… | claude-skill | 3 |  | ● |  |  |  |  |  |  |
| [AI Receptionist ("Answer Calls and Book Appointments")](lead-handling-and-sales/lindy--ai-receptionist.md) | Lindy | saas-agent | 3 |  | ● |  |  |  |  |  |  |
| [ai-setter](lead-handling-and-sales/othmantmoulik--ai-setter.md) | othmantmoulik | claude-plugin | 3 |  | ● |  |  |  |  |  |  |
| [synthflow (call-review, call-report, diagnose-call, pro…](lead-handling-and-sales/synthflow--synthflow-plugin.md) | Synthflow | claude-plugin | 3 |  | ● |  |  |  |  |  |  |
| [VapiAI/skills (create-assistant, vapi-prompt-builder, c…](lead-handling-and-sales/vapi--vapi-skills.md) | Vapi | skill-pack | 3 |  | ● |  |  |  |  |  |  |
| [lead-triage (with its wrapper call-list)](lead-handling-and-sales/anthropic-small-business--lead-triage.md) | Anthropic (knowledge-wo… | claude-skill | 2 |  | ● |  |  |  |  |  |  |
| [proposal-builder](lead-handling-and-sales/anthropic-small-business--proposal-builder.md) | Anthropic (knowledge-wo… | claude-skill | 2 |  | ● |  |  | ● |  |  |  |
| [lead-triage, route-lead, schedule-meeting, call-prep, d…](lead-handling-and-sales/cluster--anthropic-sales-plugin-rep-skills.md) | Anthropic (knowledge-wo… | claude-plugin | 2 |  | ● |  |  |  |  |  |  |
| [grow-pipeline / lead-finder / outreach-composer](lead-handling-and-sales/cluster--anthropic-small-business-pipeline.md) | Anthropic (knowledge-wo… | claude-plugin | 2 |  |  | ● |  |  | ● |  |  |
| [prospecting, cold-email](lead-handling-and-sales/cluster--coreyhaines31-prospecting-and-cold-email.md) | Corey Haines (coreyhain… | skill-pack | 2 |  |  |  |  |  | ● |  |  |
| [Retell MCP server; ElevenLabs `agents` skill and hosted…](lead-handling-and-sales/cluster--retell-and-elevenlabs-voice-agent-servers.md) | Retell AI; ElevenLabs | mcp-server | 2 |  | ● |  |  |  |  |  |  |
| [revops](lead-handling-and-sales/coreyhaines31--revops.md) | Corey Haines (coreyhain… | skill-pack | 2 |  | ● |  |  |  |  |  | ● |
| [hubspot-sales (call-prep, contact-lookup, daily-brief, …](lead-handling-and-sales/hubspot--hubspot-sales.md) | HubSpot | claude-plugin | 2 |  | ● |  | ● |  |  |  |  |
| [Sales-Skills (122 skills, including objection-handling,…](lead-handling-and-sales/louisblythe--sales-skills.md) | louisblythe (built by A… | skill-pack | 2 |  | ● |  |  |  |  |  |  |
| [twilio-developer-kit (twilio-ai-agent-architect, twilio…](lead-handling-and-sales/twilio--twilio-developer-kit.md) | Twilio | skill-pack | 2 |  | ● |  |  |  |  |  |  |
| [apollo, clay, lusha, zoominfo, hunter, leadfeeder, vibe…](lead-handling-and-sales/cluster--b2b-prospecting-data-plugins.md) | Apollo.io, Clay, Lusha,… | claude-plugin | 1 |  |  |  |  |  |  |  |  |

### crm-and-automation (20 files) — [overview](crm-and-automation/_overview.md) · [comparison](crm-and-automation/comparison.md)

| Skill | Publisher | Kind | Fit | GF | CL | FB | RR | PU | RV | AD | RP |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [reactivate](crm-and-automation/anthropic-small-business--reactivate.md) | Anthropic (knowledge-wo… | claude-skill | 5 |  |  | ● | ● |  |  |  |  |
| [google-workspace](crm-and-automation/anthropic--google-workspace-skill-and-connectors.md) | Anthropic | claude-skill | 4 |  |  | ● | ● |  |  |  | ● |
| [build-connector](crm-and-automation/anthropic-small-business--build-connector.md) | Anthropic (knowledge-wo… | claude-skill | 4 |  |  | ● | ● |  |  |  | ● |
| [crm-autopilot](crm-and-automation/anthropic-small-business--crm-autopilot.md) | Anthropic (knowledge-wo… | claude-skill | 4 |  | ● |  | ● |  |  |  |  |
| [HighLevel MCP Server (LeadConnector)](crm-and-automation/highlevel--highlevel-mcp-server.md) | HighLevel | mcp-server | 4 |  | ● | ● | ● |  | ● |  |  |
| [appointment-reminders (plugin zapier-home-services)](crm-and-automation/zapier--home-services-appointment-reminders.md) | Zapier | claude-plugin | 4 |  | ● |  | ● |  | ● |  |  |
| [zapier (skills zapier-quickstart, zapier-connect, zapie…](crm-and-automation/zapier--zapier-mcp-plugin.md) | Zapier | claude-plugin | 4 |  | ● | ● | ● |  | ● |  |  |
| [airtable (8 skills incl. airtable-overview, sales-ops, …](crm-and-automation/airtable--airtable-plugin.md) | Airtable | claude-plugin | 3 |  |  |  | ● |  |  |  | ● |
| [Calendly MCP server](crm-and-automation/calendly--calendly-mcp.md) | Calendly | mcp-server | 3 |  | ● | ● | ● |  |  |  |  |
| [memory-management / task-management / start / update](crm-and-automation/cluster--anthropic-productivity-memory-and-tasks.md) | Anthropic (knowledge-wo… | claude-plugin | 3 |  |  |  |  |  |  |  |  |
| [Square MCP server; Jobber Connector for Claude; cal-mcp…](crm-and-automation/cluster--booking-and-field-service-connectors.md) | Square (Block); Jobber;… | mcp-server | 3 |  | ● | ● | ● |  |  |  |  |
| [churn-prevention; customer-success-manager](crm-and-automation/cluster--saas-churn-and-customer-success-skills.md) | Corey Haines (coreyhain… | skill-pack | 3 |  |  |  | ● |  |  |  |  |
| [n8n templates 17123 and 6491; Zapier template "Send tex…](crm-and-automation/cluster--sheet-to-sms-reminder-templates.md) | Manik Chandra Dhor (you… | agent-template | 3 |  |  | ● | ● |  | ● |  |  |
| [HubSpot MCP server (mcp.hubspot.com); plugin skills hub…](crm-and-automation/hubspot--mcp-server-and-connector.md) | HubSpot | mcp-server | 3 |  | ● |  | ● |  |  |  | ● |
| [Make MCP server](crm-and-automation/make--make-mcp-server.md) | Make | mcp-server | 3 |  |  | ● | ● |  |  |  |  |
| [monday-crm (10 skills incl. workspace-builder, automate…](crm-and-automation/monday--monday-crm-plugin.md) | monday.com | claude-plugin | 3 |  | ● |  | ● |  |  |  |  |
| [Composio; Activepieces MCP; Pipedream MCP; Zapier Agents](crm-and-automation/cluster--meta-connectors.md) | Composio; Activepieces;… | mcp-server | 2 |  |  | ● | ● |  |  |  |  |
| [Pipedrive MCP server; Zoho MCP; (Keap: none official); …](crm-and-automation/cluster--other-crm-connectors.md) | Pipedrive; Zoho; Salesf… | mcp-server | 2 |  | ● |  |  |  |  |  |  |
| [n8n-mcp (MCP server) and n8n-skills (14 skills incl. n8…](crm-and-automation/czlonkowski--n8n-mcp-and-n8n-skills.md) | Romuald Czlonkowski (cz… | mcp-server | 2 |  |  | ● | ● |  |  |  |  |
| [Notion plugin (skills incl. notion-database-designer, k…](crm-and-automation/notion--notion-plugin.md) | Notion Labs | claude-plugin | 2 |  |  |  |  |  |  |  | ● |

### analytics-and-reporting (26 files) — [overview](analytics-and-reporting/_overview.md) · [comparison](analytics-and-reporting/comparison.md)

| Skill | Publisher | Kind | Fit | GF | CL | FB | RR | PU | RV | AD | RP |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [xlsx](analytics-and-reporting/anthropic--xlsx.md) | Anthropic | claude-skill | 5 |  |  |  |  | ● |  |  | ● |
| [report-builder](analytics-and-reporting/anthropic-small-business--report-builder.md) | Anthropic (knowledge-wo… | claude-skill | 5 |  |  |  |  |  |  |  | ● |
| [analyze](analytics-and-reporting/anthropic-data--analyze.md) | Anthropic | claude-skill | 4 |  |  |  | ● |  |  |  | ● |
| [build-dashboard](analytics-and-reporting/anthropic-data--build-dashboard.md) | Anthropic | claude-skill | 4 |  |  |  |  |  |  |  | ● |
| [explore-data](analytics-and-reporting/anthropic-data--explore-data.md) | Anthropic | claude-skill | 4 |  |  |  |  |  |  |  | ● |
| [validate-data](analytics-and-reporting/anthropic-data--validate-data.md) | Anthropic | claude-skill | 4 |  |  |  |  |  |  |  | ● |
| [performance-report](analytics-and-reporting/anthropic-marketing--performance-report.md) | Anthropic | claude-skill | 4 |  |  |  |  |  |  | ● | ● |
| [business-pulse](analytics-and-reporting/anthropic-small-business--business-pulse.md) | Anthropic (knowledge-wo… | claude-skill | 4 |  |  |  |  |  |  |  | ● |
| [growth-pulse](analytics-and-reporting/anthropic-small-business--growth-pulse.md) | Anthropic (knowledge-wo… | claude-skill | 4 |  |  |  |  |  |  | ● | ● |
| [CallRail MCP (official, hosted); callrail-mcp (communit…](analytics-and-reporting/callrail--mcp.md) | CallRail; Steve Japaluc… | mcp-server | 4 |  | ● |  |  |  |  | ● | ● |
| [monday-brief, report-pack](analytics-and-reporting/cluster--anthropic-small-business-briefs-and-reports.md) | Anthropic (knowledge-wo… | claude-skill | 4 |  |  |  |  |  |  |  | ● |
| [attribution](analytics-and-reporting/coreyhaines31--attribution.md) | Corey Haines (coreyhain… | skill-pack | 4 |  |  |  |  |  |  | ● | ● |
| [windsor-ai (plugin; skills include windsor-insights, go…](analytics-and-reporting/windsor-ai--claude-plugin.md) | Windsor.ai | claude-plugin | 4 | ● |  |  |  |  | ● | ● | ● |
| [campaign-analytics](analytics-and-reporting/alirezarezvani--campaign-analytics.md) | Alireza Rezvani (alirez… | skill-pack | 3 |  |  |  |  |  |  | ● | ● |
| [metrics-review](analytics-and-reporting/anthropic-product-management--metrics-review.md) | Anthropic | claude-skill | 3 |  |  |  | ● |  |  |  | ● |
| [create-viz, data-visualization, statistical-analysis](analytics-and-reporting/cluster--anthropic-data-viz-and-stats.md) | Anthropic | claude-skill | 3 |  |  |  |  |  |  |  | ● |
| [google-analytics, looker-studio, utm-attribution-strategy](analytics-and-reporting/cluster--dgtldept-ga4-and-looker-studio.md) | Rebecca Rae Barton (dgt… | skill-pack | 3 |  |  |  |  |  |  | ● | ● |
| [performance-report, analytics-insights, client-report (…](analytics-and-reporting/cluster--digital-marketing-pro-reporting.md) | Indranil Banerjee (indr… | claude-plugin | 3 |  |  |  |  |  |  | ● | ● |
| [analytics](analytics-and-reporting/coreyhaines31--analytics.md) | Corey Haines (coreyhain… | skill-pack | 3 |  |  |  |  |  |  | ● | ● |
| [google-analytics-mcp (PyPI package analytics-mcp)](analytics-and-reporting/google--analytics-mcp.md) | Google (googleanalytics… | mcp-server | 3 |  |  |  |  |  |  | ● | ● |
| [clarity-mcp-server (npm @microsoft/clarity-mcp-server)](analytics-and-reporting/microsoft--clarity-mcp.md) | Microsoft | mcp-server | 3 |  | ● |  |  |  |  |  | ● |
| [sql-queries, write-query, data-context-extractor](analytics-and-reporting/cluster--anthropic-data-sql-and-context.md) | Anthropic | claude-skill | 2 |  |  |  |  |  |  |  | ● |
| [Supermetrics MCP, Dataslayer MCP, Funnel MCP, Coupler.i…](analytics-and-reporting/cluster--marketing-data-pipes-mcp.md) | Supermetrics; Dataslaye… | mcp-server | 2 |  |  |  |  |  |  | ● | ● |
| [posthog, amplitude, fullstory, looker](analytics-and-reporting/cluster--product-analytics-plugins.md) | PostHog; Amplitude; Ful… | claude-plugin | 2 |  |  |  |  |  |  |  | ● |
| [Send AI-written multi-channel ad performance PDFs with …](analytics-and-reporting/n8n--monthly-multichannel-report-template.md) | Rahul Joshi (n8n commun… | agent-template | 2 |  |  |  |  |  |  | ● | ● |
| [product-tracking-model-product, -audit-current-tracking…](analytics-and-reporting/accoil--product-tracking-skills.md) | Accoil | claude-plugin | 1 |  |  |  |  |  |  |  |  |

### research-and-competitive-intelligence (21 files) — [overview](research-and-competitive-intelligence/_overview.md) · [comparison](research-and-competitive-intelligence/comparison.md)

| Skill | Publisher | Kind | Fit | GF | CL | FB | RR | PU | RV | AD | RP |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [synthesize-research](research-and-competitive-intelligence/anthropic-product-management--synthesize-research.md) | Anthropic (knowledge-wo… | claude-skill | 4 |  |  |  | ● | ● | ● |  |  |
| [apify-ultimate-scraper; Apify MCP server](research-and-competitive-intelligence/apify--ultimate-scraper-and-mcp.md) | Apify | mcp-server | 4 | ● |  |  |  | ● | ● | ● |  |
| [customer-research](research-and-competitive-intelligence/coreyhaines31--customer-research.md) | Corey Haines (coreyhain… | skill-pack | 4 |  |  | ● | ● | ● | ● |  |  |
| [firecrawl (plugin; skills local-businesses, prices-and-…](research-and-competitive-intelligence/firecrawl--firecrawl-plugin.md) | Firecrawl | claude-plugin | 4 | ● |  |  |  | ● | ● |  |  |
| [Send weekly local review intelligence digests from Goog…](research-and-competitive-intelligence/n8n--local-review-intelligence-digest.md) | n8n community template … | agent-template | 4 | ● |  |  |  |  | ● |  |  |
| [local-places (with market-finder and competitor-intel)](research-and-competitive-intelligence/nimble--local-places.md) | Nimble (Nimbleway) | claude-plugin | 4 | ● |  |  |  |  | ● |  |  |
| [Outscraper MCP (hosted) and legacy `outscraper-mcp-server`](research-and-competitive-intelligence/outscraper--mcp.md) | Outscraper | mcp-server | 4 | ● |  |  |  |  | ● |  |  |
| [Typeform MCP](research-and-competitive-intelligence/typeform--mcp.md) | Typeform | mcp-server | 4 |  |  |  | ● | ● | ● |  |  |
| [market-research](research-and-competitive-intelligence/alirezarezvani--market-research.md) | Alireza Rezvani (alirez… | skill-pack | 3 |  |  |  |  |  |  |  | ● |
| [deep-research](research-and-competitive-intelligence/anthropic--deep-research.md) | Anthropic (built-in ski… | claude-skill | 3 | ● |  |  |  | ● |  |  | ● |
| [competitive-brief](research-and-competitive-intelligence/anthropic-marketing--competitive-brief.md) | Anthropic (knowledge-wo… | claude-skill | 3 | ● |  | ● |  | ● |  |  |  |
| [competitive-brief](research-and-competitive-intelligence/anthropic-product-management--competitive-brief.md) | Anthropic (knowledge-wo… | claude-skill | 3 |  |  | ● |  | ● |  |  |  |
| [brightdata-plugin (skills scrape, search, fetch, browse…](research-and-competitive-intelligence/brightdata--brightdata-plugin.md) | Bright Data | claude-plugin | 3 | ● |  |  |  |  | ● |  |  |
| [user-research; research-synthesis](research-and-competitive-intelligence/cluster--anthropic-design-user-research-and-research-synthesis.md) | Anthropic (knowledge-wo… | claude-skill | 3 |  |  |  | ● |  | ● |  |  |
| [competitor-analysis; competitor-monitor; competitor-alerts](research-and-competitive-intelligence/cluster--digital-marketing-pro-competitor-skills.md) | Indranil Banerjee (indr… | claude-plugin | 3 | ● |  |  |  | ● |  | ● |  |
| [competitor-profiling](research-and-competitive-intelligence/coreyhaines31--competitor-profiling.md) | Corey Haines (coreyhain… | skill-pack | 3 | ● |  | ● |  | ● |  |  |  |
| [reverse-engineer-marketing](research-and-competitive-intelligence/coreyhaines31--reverse-engineer-marketing.md) | Corey Haines (coreyhain… | skill-pack | 3 | ● |  | ● |  |  | ● | ● |  |
| [Maps Experience agent tools (MCP server `mapstools.goog…](research-and-competitive-intelligence/google--maps-experience-agent-tools-mcp.md) | Google (Google Maps Pla… | mcp-server | 3 | ● |  |  |  |  |  |  |  |
| [competitive-teardown; competitive-intel](research-and-competitive-intelligence/cluster--alirezarezvani-competitive-teardown-and-competitive-intel.md) | Alireza Rezvani (alirez… | skill-pack | 2 | ● |  |  |  | ● |  |  |  |
| [exa; tavily; youdotcom-agent-skills; zyte-web-data](research-and-competitive-intelligence/cluster--search-api-connectors.md) | Exa; Tavily; You.com; Z… | claude-plugin | 2 |  |  |  |  |  |  |  | ● |
| [Similarweb MCP](research-and-competitive-intelligence/similarweb--mcp.md) | Similarweb | mcp-server | 1 |  |  |  |  |  |  |  | ● |

### design-and-brand (22 files) — [overview](design-and-brand/_overview.md) · [comparison](design-and-brand/comparison.md)

| Skill | Publisher | Kind | Fit | GF | CL | FB | RR | PU | RV | AD | RP |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [canva](design-and-brand/canva--canva-plugin-and-mcp.md) | Canva | claude-plugin | 5 | ● |  | ● |  | ● | ● |  |  |
| [canva-create-flyer](design-and-brand/canva--create-flyer.md) | Canva | claude-skill | 5 | ● |  | ● |  | ● |  |  |  |
| [VistaPrint](design-and-brand/vistaprint--ai-connector.md) | VistaPrint | mcp-server | 5 | ● |  | ● |  |  | ● |  |  |
| [adobe-for-creativity](design-and-brand/adobe--adobe-for-creativity.md) | Adobe | claude-plugin | 4 | ● |  | ● |  |  | ● |  |  |
| [adobe-before-and-after-image-edit](design-and-brand/adobe--before-and-after-image-edit.md) | Adobe | claude-skill | 4 | ● |  | ● |  |  | ● |  |  |
| [brand-identity](design-and-brand/arnabbagxd--brand-identity.md) | arnabbagxd | skill-pack | 4 |  |  |  |  |  |  |  |  |
| [pdf, docx, pptx](design-and-brand/cluster--anthropic-document-skills-pdf-docx-pptx.md) | Anthropic | claude-skill | 4 |  |  | ● | ● | ● | ● |  |  |
| [canva-autofill, canva-bulk-create, canva-template-autof…](design-and-brand/cluster--canva-autofill-and-bulk-create.md) | Canva | claude-skill | 4 |  |  | ● | ● | ● | ● |  |  |
| [logo-design](design-and-brand/kaankiziltug--logo-design.md) | kaankiziltug | claude-skill | 4 | ● |  |  |  |  |  |  |  |
| [design-critique](design-and-brand/anthropic-design--design-critique.md) | Anthropic | claude-skill | 3 |  | ● |  |  |  |  |  |  |
| [canvas-design](design-and-brand/anthropic-skills--canvas-design.md) | Anthropic | claude-skill | 3 |  |  | ● |  |  |  |  |  |
| [brand-style](design-and-brand/anthropic-small-business--brand-style.md) | Anthropic (knowledge-wo… | claude-skill | 3 |  |  |  |  |  |  |  |  |
| [canva-creator](design-and-brand/anthropic-small-business--canva-creator.md) | Anthropic (knowledge-wo… | claude-skill | 3 |  |  | ● |  |  |  |  |  |
| [brand-guidelines, theme-factory](design-and-brand/cluster--anthropic-brand-guidelines-and-theme-factory.md) | Anthropic | claude-skill | 3 |  |  |  |  |  |  |  |  |
| [canva-brand-check, canva-design-feedback](design-and-brand/cluster--canva-brand-check-and-design-feedback.md) | Canva | claude-skill | 3 |  |  |  |  |  |  |  |  |
| [Canva (GPT), Logo Creator (GPT)](design-and-brand/cluster--design-custom-gpts.md) | Canva; Logo Creator's a… | custom-gpt | 3 |  |  | ● |  |  |  |  |  |
| [Recraft MCP, Replicate MCP, fal MCP](design-and-brand/cluster--image-generation-mcp-servers.md) | Recraft; Replicate; fal | mcp-server | 3 | ● |  | ● |  |  |  |  |  |
| [image](design-and-brand/coreyhaines31--image.md) | Corey Haines (coreyhain… | skill-pack | 3 | ● |  | ● |  |  |  |  |  |
| [imagegen](design-and-brand/openai--imagegen.md) | OpenAI | claude-skill | 3 |  |  | ● |  |  |  |  |  |
| [lob-mcp](design-and-brand/optimize-overseas--lob-mcp.md) | optimize-overseas (comm… | mcp-server | 3 | ● |  | ● | ● |  |  |  |  |
| [design-system, accessibility-review](design-and-brand/cluster--anthropic-design-system-and-accessibility-review.md) | Anthropic | claude-skill | 2 |  | ● |  |  |  |  |  |  |
| [figma (figma-use, figma-generate-design, figma-create-n…](design-and-brand/cluster--figma-plugin-skills.md) | Figma | claude-plugin | 2 |  |  |  |  |  |  |  |  |

### ops-and-bookkeeping (27 files) — [overview](ops-and-bookkeeping/_overview.md) · [comparison](ops-and-bookkeeping/comparison.md)

| Skill | Publisher | Kind | Fit | GF | CL | FB | RR | PU | RV | AD | RP |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [inventory-planner](ops-and-bookkeeping/anthropic-small-business--inventory-planner.md) | Anthropic | claude-skill | 4 |  |  |  |  | ● |  |  |  |
| [month-end-prep](ops-and-bookkeeping/anthropic-small-business--month-end-prep.md) | Anthropic | claude-skill | 4 |  |  |  |  |  |  |  | ● |
| [xlsx, docx, pdf](ops-and-bookkeeping/cluster--anthropic-office-file-skills.md) | Anthropic | claude-skill | 4 |  |  |  |  | ● |  |  | ● |
| [job-post-builder, hiring-screener](ops-and-bookkeeping/cluster--anthropic-small-business-hiring.md) | Anthropic | claude-skill | 4 |  |  |  |  |  |  |  |  |
| [quickbooks (onboard, configure, categorize-transactions…](ops-and-bookkeeping/intuit--quickbooks-plugin.md) | Intuit | claude-plugin | 4 |  |  |  |  |  |  |  | ● |
| [bookkeeping-close](ops-and-bookkeeping/onewave-ai--bookkeeping-close.md) | OneWave AI (onewave-ai,… | claude-skill | 4 |  |  |  |  |  |  |  | ● |
| [employee-handbook-builder](ops-and-bookkeeping/onewave-ai--employee-handbook-builder.md) | OneWave AI (onewave-ai,… | claude-skill | 4 |  |  |  |  |  |  |  |  |
| [sop-creator](ops-and-bookkeeping/owner-rx--sop-creator.md) | OwnerRx (owner-rx, comm… | claude-skill | 4 |  |  |  |  |  |  |  |  |
| [Square MCP Server](ops-and-bookkeeping/square--mcp-server.md) | Square (Block, Inc.) | mcp-server | 4 |  |  |  | ● | ● |  |  | ● |
| [process-doc (also capacity-plan, vendor-review, complia…](ops-and-bookkeeping/anthropic-operations--process-doc.md) | Anthropic | claude-skill | 3 |  |  |  |  |  |  |  |  |
| [ap-processor](ops-and-bookkeeping/anthropic-small-business--ap-processor.md) | Anthropic | claude-skill | 3 |  |  |  |  |  |  |  |  |
| [cash-flow-snapshot](ops-and-bookkeeping/anthropic-small-business--cash-flow-snapshot.md) | Anthropic | claude-skill | 3 |  |  |  |  |  |  |  | ● |
| [contract-review](ops-and-bookkeeping/anthropic-small-business--contract-review.md) | Anthropic | claude-skill | 3 |  |  |  |  |  |  |  |  |
| [payroll-prep](ops-and-bookkeeping/anthropic-small-business--payroll-prep.md) | Anthropic | claude-skill | 3 |  |  |  |  |  |  |  |  |
| [tax-season-organizer](ops-and-bookkeeping/anthropic-small-business--tax-season-organizer.md) | Anthropic | claude-skill | 3 |  |  |  |  |  |  |  |  |
| [Gusto MCP Server](ops-and-bookkeeping/gusto--mcp-server.md) | Gusto | mcp-server | 3 |  |  |  |  |  |  |  |  |
| [legalzoom (review-contract command, attorney-assist skill)](ops-and-bookkeeping/legalzoom--legal-plugin.md) | LegalZoom | claude-plugin | 3 |  |  |  |  |  |  |  |  |
| [Stripe MCP (and the `stripe` Claude plugin)](ops-and-bookkeeping/stripe--mcp-server.md) | Stripe | mcp-server | 3 |  |  |  | ● |  |  |  | ● |
| [Xero MCP Server](ops-and-bookkeeping/xero--mcp-server.md) | Xero (XeroAPI on GitHub) | mcp-server | 3 |  |  |  |  |  |  |  | ● |
| [month-end-close, financial-analyst, process-mapper, cap…](ops-and-bookkeeping/cluster--alirezarezvani-finance-and-bizops.md) | alirezarezvani (communi… | skill-pack | 2 |  |  |  |  |  |  |  | ● |
| [reconciliation, variance-analysis, financial-statements…](ops-and-bookkeeping/cluster--anthropic-finance-plugin.md) | Anthropic | claude-plugin | 2 |  |  |  |  |  |  |  | ● |
| [interview-prep, draft-offer, onboarding, comp-analysis,…](ops-and-bookkeeping/cluster--anthropic-human-resources-plugin.md) | Anthropic | claude-plugin | 2 |  |  |  |  |  |  |  |  |
| [review-contract, compliance-check, legal-risk-assessmen…](ops-and-bookkeeping/cluster--anthropic-legal-plugin.md) | Anthropic | claude-plugin | 2 |  |  |  |  |  |  |  |  |
| [Post bank statement transactions to QuickBooks Online u…](ops-and-bookkeeping/cluster--n8n-quickbooks-bookkeeping-templates.md) | InfyOm Technologies (12… | agent-template | 2 |  |  |  |  |  |  |  |  |
| [PayPal MCP server (and the `paypal` Claude plugin)](ops-and-bookkeeping/paypal--mcp-server.md) | PayPal | mcp-server | 2 |  |  |  |  |  |  |  | ● |
| [wingspan (checking-payments, connect, creating-draft-pa…](ops-and-bookkeeping/wingspan--contractor-payments-plugin.md) | Wingspan | claude-plugin | 2 |  |  |  |  |  |  |  |  |
| [invoice-chase / grant-rfp-writer](ops-and-bookkeeping/cluster--anthropic-small-business-invoice-chase-and-grants.md) | Anthropic (knowledge-wo… | claude-plugin | 1 |  |  |  |  |  |  |  |  |

### pet-specific (28 files) — [overview](pet-specific/_overview.md) · [comparison](pet-specific/comparison.md)

| Skill | Publisher | Kind | Fit | GF | CL | FB | RR | PU | RV | AD | RP |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [AgentZap for MoeGo; FetchDesk AI; PupPilot AI Front Off…](pet-specific/cluster--ai-receptionists-for-pet-businesses.md) | various vendors | saas-agent | 4 |  | ● | ● |  |  |  |  |  |
| [Gingr API](pet-specific/gingr--partner-api.md) | Gingr (Togetherwork) | saas-agent | 4 |  | ● | ● | ● |  |  |  | ● |
| [Groomify AI agents (Receptionist, Scheduling, Booking, …](pet-specific/groomify--ai-agents.md) | Groomify (Sheridan, WY) | saas-agent | 4 |  | ● | ● | ● |  | ● |  | ● |
| [MoeGo Open API (openapi.moego.pet)](pet-specific/moego--open-api-and-ai.md) | MoeGo | saas-agent | 4 |  | ● | ● | ● |  | ● |  | ● |
| [Square Model Context Protocol Server](pet-specific/square--mcp-server.md) | Square (Block) | mcp-server | 4 |  |  | ● | ● | ● |  |  | ● |
| [pet-service-provider-comms-kit](pet-specific/agensi--pet-service-provider-comms-kit.md) | Ahmed Albadri, distribu… | claude-skill | 3 |  |  |  | ● |  | ● |  |  |
| [aihive-en-pet-grooming-portfolio-builder (with source s…](pet-specific/ai-hive--pet-grooming-portfolio-builder.md) | AI-HIVE (Beijing Jirui … | claude-skill | 3 | ● |  | ● |  |  |  |  |  |
| [gingr](pet-specific/bdunk881--gingr.md) | bdunk881 (paperclipai r… | claude-skill | 3 |  |  | ● | ● |  |  |  | ● |
| [n8n 12746 "Send AI pet grooming reminders and follow-up…](pet-specific/cluster--agent-templates-and-prompt-packs.md) | hyrum-hurst (QuarterSma… | agent-template | 3 | ● | ● | ● | ● |  |  |  |  |
| [Fresha AI Concierge; Booksy partner API; Acuity Schedul…](pet-specific/cluster--general-booking-tools.md) | Fresha; Booksy; Acuity … | saas-agent | 3 |  | ● |  | ● |  |  |  |  |
| [niche-seo-content (30 vertical SEO skills); dental-soci…](pet-specific/cluster--other-local-service-vertical-skills.md) | keupera; sergebulaev; t… | skill-pack | 3 | ● | ● |  |  |  | ● |  |  |
| [ProPet Open API; PetExec API; Time To Pet Zapier app an…](pet-specific/cluster--pet-software-with-partial-surface.md) | ProPet Software; PetExe… | saas-agent | 3 |  | ● |  | ● |  |  |  | ● |
| [salon-owner; beauty-salon-marketing; barber; salon-spa-…](pet-specific/cluster--salon-barber-spa-skills.md) | aiunlocked1412; kursku … | skill-pack | 3 |  |  |  | ● | ● |  |  |  |
| [OpenVet animal-meridian; alexclowe veterinarian plugin;…](pet-specific/cluster--veterinary-skills.md) | OpenVet-Projects; alexc… | skill-pack | 3 | ● |  |  |  |  | ● |  |  |
| [moego-mcp, gingr-mcp, groomerio-mcp (one server, many a…](pet-specific/cotlet--grooming-software-browser-mcp.md) | Cotlet (Take Group sp. … | mcp-server | 3 |  |  | ● | ● |  |  |  | ● |
| [ferris-pet-grooming-business-operations-manager](pet-specific/kissmyskills--ferris-pet-grooming-business-manager.md) | KissMySkills ("Made by … | claude-skill | 3 |  |  | ● |  | ● |  |  |  |
| [pet-business-marketing](pet-specific/kursku--pet-business-marketing.md) | Cafe Code AI, in the ku… | claude-skill | 3 | ● |  | ● |  |  | ● | ● |  |
| [dog-grooming-video](pet-specific/nemovideo--dog-grooming-video.md) | NemoVideo backend; text… | claude-skill | 3 | ● |  | ● |  |  |  |  |  |
| [seldonframe (MCP package @seldonframe/mcp; Claude Code …](pet-specific/seldonframe--ai-front-office.md) | SeldonFrame | mcp-server | 3 | ● | ● |  |  |  |  |  |  |
| [Vagaro Public APIs, Webhooks and Vera Receptionist](pet-specific/vagaro--api-and-vera.md) | Vagaro | saas-agent | 3 |  | ● |  | ● |  |  |  |  |
| [moego-monday-sync](pet-specific/andymclucas--moego-monday-sync.md) | andymclucas (project re… | claude-skill | 2 |  |  |  |  |  |  |  | ● |
| [pet-groomer](pet-specific/ferroxlabs--pet-groomer.md) | FerroxLabs (skill metad… | claude-skill | 2 |  |  |  | ● |  |  |  |  |
| [book-pet-grooming](pet-specific/lokuli--book-pet-grooming.md) | Lokuli (skill text mirr… | mcp-server | 2 | ● | ● |  |  |  |  |  |  |
| [pet-groomer](pet-specific/theneoai--pet-groomer.md) | theNeoAI | claude-skill | 2 |  |  |  |  |  |  |  |  |
| [pet-grooming-business; pet-grooming-operations; pet-gro…](pet-specific/cluster--boilerplate-and-consumer-pet-skills.md) | lionelsimai; crawlora-o… | skill-pack | 1 |  |  |  |  |  |  |  |  |
| [none](pet-specific/cluster--grooming-software-no-agent-surface.md) | Pawfinity; Groomer.io; … | saas-agent | 1 |  |  |  |  |  |  |  |  |
| [mcp-petsmart; ezyvet-mcp; pet-care-ai-mcp; PetMath; Paw…](pet-specific/cluster--pet-mcp-servers.md) | Strider Labs (markswend… | mcp-server | 1 |  |  |  |  |  |  |  |  |
| [recon-pet-grooming](pet-specific/uphiago--recon-pet-grooming.md) | uphiago (also carried i… | claude-skill | 1 |  |  |  |  |  |  |  |  |

## How a groomer makes money with this

1. Pick the one job that is leaking most money, have someone read that row's first skill and its scripts, install only that, and run it on real data this week.
2. Export clients and appointments once from your booking software; rebooking and reporting both start from that file.
3. Example prompt: "From this export, list dogs more than two weeks past their usual interval with no future booking. Leave out pets that have died, open complaints, and anyone who replied STOP. Draft a text with an opt-out line only for clients with a recorded written opt-in to marketing texts, and list the rest separately. Drafts only."
