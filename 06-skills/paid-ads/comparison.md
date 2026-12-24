---
title: Paid ads skills and connectors compared
domain: skills
type: paid-ads
angle: comparison
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, ../../01-marketing/paid-search/_overview.md, ../../04-ai/risks-and-compliance/_overview.md, ../_taxonomy.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Paid ads skills and connectors compared

Everything here was observed on 2026-12-24. The table is split three ways because the difference that matters most is what the thing can touch: advice only, read access to an ad account, or the power to change one.

## Side by side

### A. Advisory skills (strategy, audit, copy). No account access of their own.

| Skill | Publisher | Kind | Runs on | Scope | Depth | Opinionatedness | Required tools | Output | Local fit | Cost |
|---|---|---|---|---|---|---|---|---|---|---|
| [ads](coreyhaines31--ads.md) | coreyhaines31 | skill pack | Any Agent Skills host | Strategy, diagnosis, audit; Google, Meta, LinkedIn | Deep | High; thresholds in 17 playbooks | None | Markdown plan ending in facts, hypotheses, missing data | 3 | Free |
| [ad-creative](coreyhaines31--ad-creative.md) | coreyhaines31 | skill pack | Any | Ad copy and creative strategy | Deep | High; refuses ungrounded batches | None | Copy sets with test hypotheses | 4 | Free |
| [conversion-tracking](coreyhaines31--conversion-tracking.md) | coreyhaines31 | skill pack | Any | Tracking set-up and audit, including call conversions | Deep | Very high; eight non-negotiables | None (GTM helps) | Import files, snippets, click steps, verification status | 4 | Free |
| [ad-manager](anthropic-small-business--ad-manager.md) | Anthropic (small-business) | Claude skill | Cowork, Claude Code, Claude chat | Is the spend paying, and what to change; Google, Meta, TikTok by export | Medium-deep | High; dollars not percentages, one approval per change | None (CSV); TikTok or Zapier connection to act | Verdict per campaign, change list, three copy variants | 4 | Free |
| [Paid Ads](agricidaniel--paid-ads.md) | AgriciDaniel | plugin, 34 skills | Claude Code, claude.ai ZIP, Codex | Audit and operations, 12 platforms | Deep | Very high; unknown is an answer, drafts only | CSV exports; Python for full use | Validated JSON, HTML or PDF report, Editor CSV | 3 | Free |
| [google-ads](thatrebeccarae--google-ads.md) | thatrebeccarae | plugin | Claude Code, Cursor, others | Scored Google audit, 74 checks | Medium to deep | High; eight hard rules | None | Scored audit | 3 | Free |
| [paid-advertising, ad-creative](indranilbanerjee--paid-advertising.md) | indranilbanerjee | plugin | Claude Code, Cowork | Strategy and copy, many platforms | Deep | Medium; change-log style | Brand profile, Python | Plans, copy | 2 | Free (AGPL) |
| [google-ads, meta-ads, paid-ads-strategy](kostja94--google-ads.md) | kostja94 | skill pack | Cursor, Claude Code | Platform set-up and strategy | Medium | High; explicit small-budget mode | None | Structure, keyword plan, gate checklist | 3 | Free |
| [paid-ads, ad-creative](alirezarezvani--paid-ads.md) | alirezarezvani | skill pack | Claude Code, Codex, others | Strategy, health score, copy validation | Shallow to medium | Medium | Python scripts | Plan, numeric score, validated copy | 2 | Free |
| [lsa-ads](garrettjsmith--lsa-ads.md) | garrettjsmith | skill pack | Any | Local Services Ads strategy | Medium | Medium | None | Advice, next-step table | 3 | Free |
| [local-ppc-ads, local-search-ads](cluster--garrettjsmith-local-ppc-and-map-ads.md) | garrettjsmith | skill pack | Any | Local Google Ads and map-pack ads | Medium | Medium | None | Checklists | 4 | Free |
| [local-lead-ads-planner](insightfulpipe--local-lead-ads-planner.md) | InsightfulPipe | skill pack | Any | Yelp, Nextdoor, Angi, Thumbtack by booked job | Deep | High; owner's margin sets every ceiling | None (paste) | Dated report, credit drafts | 4 | Free |
| [Local Business Ads Claude Skills](mardab96--local-business-ads-skills.md) | mardab96 (AdLume) | skill pack, 20 skills | Claude Code | Google and Meta checks by booked job, answer rate, service area, search terms | Medium-deep | High; 31 numbered thresholds, "needs data" below 20 bookings | None (CSV); Python | Verdict table with evidence and confidence | 4 | Free |
| [n8n template 15385](n8n--google-ads-search-terms-template.md) | zepix on n8n | workflow template | n8n | Search terms to negative suggestions | Shallow | Low | Google Ads API, model key, Sheets | Spreadsheet | 3 | Free plus hosting |

### B. Connectors that read account data and write little or nothing

| Connector | Publisher | Runs on | Reads | Writes | Required | Local fit | Cost |
|---|---|---|---|---|---|---|---|
| [Google Ads MCP](google--ads-mcp.md) | Google | Any MCP client, self-run | Any GAQL query | Assets, labels, negative keywords and shared negative sets only, each behind propose-and-confirm | Cloud project, OAuth, Python | 2 as-is | Free |
| [Microsoft Advertising MCP](cluster--other-platform-ads-connectors.md) | Microsoft | Claude, ChatGPT, Copilot | Campaigns, keywords, metrics | None mentioned | Ad account | 2 | Free to connect |
| [cohnen/mcp-google-ads](cluster--third-party-ads-mcp-servers.md) | cohnen | Claude, Cursor | Accounts, queries, performance | None seen | Own API credentials | 1 (stale) | Free |
| [lsa-spy-tool](cluster--garrettjsmith-local-ppc-and-map-ads.md) | garrettjsmith (wrapper) | Any | Competitor LSA rankings | None | LSA Spy account | 3 | Not checked |

### C. Connectors and skills that can change campaigns

| Connector | Publisher | Platforms | What it can change | Stated safeguard | Local fit | Cost |
|---|---|---|---|---|---|---|
| [Meta ads MCP](meta--ads-mcp.md) | Meta | Meta | Create, edit, delete campaigns, ad sets, ads, audiences, catalogs | Account-level rules: read-only or approval-required postures | 3 | Not stated |
| [Windsor.ai plugin](cluster--third-party-ads-mcp-servers.md) | Windsor.ai | Google, Meta, TikTok, LinkedIn, Microsoft and more | Status, budgets, bids, negatives, new campaigns | Confirm each change; created paused; preview token on spend changes | 3 | Free tier; from $23 a month |
| [Pipeboard](cluster--third-party-ads-mcp-servers.md) | Pipeboard | Meta plus others | Campaigns, creatives, budgets | Confirm writes; created paused | 2 | Free tier; paid |
| [Ads by Markifact](cluster--third-party-ads-mcp-servers.md) | Markifact | 50+ | Campaigns, budgets, bids, keywords | Every write waits for approval | 2 | $79 a month Pro |
| [Adspirer](cluster--third-party-ads-mcp-servers.md) | Adspirer | Six ad platforms | Create Search and PMax, pause, enable; autonomous agents offered | Not described on page read | 2 | Free 15 calls; $49+ |
| [Ryze AI](cluster--third-party-ads-mcp-servers.md) | Ryze | Five ad platforms | Applies changes | Approve and deny in demo | 2 | Not shown |
| [TikTok MCP](cluster--other-platform-ads-connectors.md) | TikTok | TikTok | Create campaigns, targeting, budgets | None stated | 1 | Not stated |
| [spotify-ads-api](cluster--other-platform-ads-connectors.md) | Spotify | Spotify | Create campaigns, ad sets, ads | Request validation against API spec | 1 | Not stated |
| [launch-ad-campaign](indranilbanerjee--paid-advertising.md) | indranilbanerjee | Via any connected ads MCP | Creates campaigns | Typed yes, created paused, second approval to activate, logged | 2 | Free |
| [local-services-ads-manager](insightfulpipe--local-services-ads-manager.md) | InsightfulPipe | Google LSA | Audit; can change the LSA budget when its MCP is connected | Evidence rules; raise only when capped and under target | 4 | Free skill |

## How they actually differ

**Scope.** Three packs try to cover all of paid media: coreyhaines31, AgriciDaniel and indranilbanerjee. Two cover local paid specifically: garrettjsmith (strategy) and InsightfulPipe (audit by booked job). Everything else is a single platform or a connector.

**Owner-facing versus specialist-facing.** ad-manager is the only one written for an owner who cannot tell whether ads pay. It gives each campaign a plain verdict, sets the platform's conversions beside the business's own records, and prices each change in dollars a month. It has no keyword, match-type, negative or bidding method, so it complements the specialist packs. It sits in table A because its normal route is a CSV and click instructions, but with TikTok or a Zapier connection it can make an approved change.

**Depth and style.** coreyhaines31 puts judgement in reference playbooks and routes to them. AgriciDaniel puts it in code: Python computes waste before the model writes. thatrebeccarae sits between, with a prose checklist and a weighted score. kostja94 is a dense one-pager per platform. The garrettjsmith skills are readable checklists with few numbers. InsightfulPipe's two skills are the most operational, down to query text and day windows.

**Opinionatedness.** The strongest shared opinion among the better skills is evidence discipline: label missing inputs, return unknown, never estimate (coreyhaines31, AgriciDaniel, thatrebeccarae, InsightfulPipe, ad-manager). They disagree on negatives: AgriciDaniel refuses to produce any negative list without a search terms report, while garrettjsmith and thatrebeccarae hand out starter themes such as jobs and free.

**Overlap and forks.** alirezarezvani's `paid-ads` opens with the same text as coreyhaines31's `ads` and is best treated as an older derivative with scoring scripts added. The scored-audit idea appears three times (AgriciDaniel, thatrebeccarae, alirezarezvani). coreyhaines31's audit guardrails and AgriciDaniel's status contract use the same pass, fail, unknown vocabulary. garrettjsmith's `lsa-ads` and InsightfulPipe's LSA skill overlap on topic but not on job: one plans, the other audits. They contradict each other on lead disputes, and InsightfulPipe is right: Google says manual disputes are no longer supported ([Google](https://support.google.com/google-ads/answer/18550592?hl=en)).

**Generic versus local.** Every general pack is framed for software or ecommerce. Benchmarks, examples and conversion events all need translating. ad-manager assumes an owner-operator with service-trade examples. Only the two local packs start from a service area, a phone and a Business Profile.

**Skill text goes stale.** digital-marketing-pro's connector table calls Google's MCP server strictly read-only; Google's current page lists six write tools. The n8n template still asks for a developer token that Google says it retired. Dated claims inside skills need re-checking before an agent acts on them.

## The four things checked specifically for groomers

| Question | Answer |
|---|---|
| Does any skill cover Google Local Services Ads? | Yes, two, both from small local-marketing packs: [lsa-ads](garrettjsmith--lsa-ads.md) and [local-services-ads-manager](insightfulpipe--local-services-ads-manager.md). None of the large general packs does; digital-marketing-pro mentions LSA only as API field notes. Neither LSA skill mentions pet grooming, and neither covers the 2026 move of LSA into Performance Max pay-per-lead campaigns. |
| Performance Max for local or store goals? | No skill covers it in working depth. [local-search-ads](cluster--garrettjsmith-local-ppc-and-map-ads.md) has one short passage. General Performance Max guidance (coreyhaines31, thatrebeccarae, kostja94) is ecommerce and lead-gen shaped; kostja94 says not to run it on small budgets. |
| Call tracking? | Yes, one deep treatment: the call-conversions section of [conversion-tracking](coreyhaines31--conversion-tracking.md). `local-ppc-ads` and thatrebeccarae's checklist say to have it; InsightfulPipe's skills read CallRail when connected (self-declared untested). |
| Budgets of $300 to $1,500 a month? | No skill is written for exactly this range. The nearest is [mardab96's local ads pack](mardab96--local-business-ads-skills.md), which has a small-account mode. Also useful: kostja94's small-budget mode (Search only, exact and phrase, no Performance Max, manual bidding under 30 conversions a month), digital-marketing-pro's one-platform rule under $5,000, and coreyhaines31's consolidation rule. AgriciDaniel explicitly refuses fixed minimum budgets. [ad-manager](anthropic-small-business--ad-manager.md) gives usable evidence rules: 30 days or 50 results before pausing, whichever comes first, and 15 results per ad variant before naming a winner. An account with 5 to 20 conversions a month can therefore judge a pause monthly but seldom an ad test. |

## The risk of letting an agent write to an ad account

An ad account is a payment instrument. A write is a spending decision, and several kinds of mistake cost money before anyone looks.

1. **Budget and bid errors.** Google money fields are in micros; Windsor.ai's skill makes the agent show both figures for this reason. A delta applied as an absolute, or a daily budget read as weekly, multiplies spend.
2. **Activation.** A campaign created active with default settings (interest-based location targeting, broad match, partner networks) can spend a month's grooming budget in days. This is why the better connectors create objects paused, and why digital-marketing-pro makes activation a second approval.
3. **Learning resets and deletions.** Edits restart automated bidding, and some changes cannot be undone. Meta's connector can delete campaigns and audiences.
4. **Over-blocking.** A bad negative keyword silently removes good traffic. Google's server checks for conflicts with active keywords and shows how many campaigns a shared list touches.
5. **Instructions hidden in data.** Search terms, ad comments, lead notes and reviews are text written by strangers. Several skills tell the agent to treat them as data; a connector alone gives no such protection.
6. **Third-party access.** A hosted connector holds standing access to the account. Pipeboard's public repository being archived in December 2026 shows how fast these products change.
7. **Approval fatigue.** "Confirm each change" protects only an owner who reads the confirmation.

What the careful designs have in common: read-only by default; a dry run that returns a checksum or token before any write (Google, Windsor.ai); created paused; one change per approval; ceilings set by the owner; a log of before and after. For a groomer the practical rule is narrow. Let an agent read everything. Let it write negative keywords and pauses after confirmation. Keep budget increases, new campaigns and activation as things the owner does by hand. Set the spending cap inside the ad platform itself, where no agent can override it. More on agent risk: `../../04-ai/risks-and-compliance/_overview.md`.

## Which to choose for which job

| Grooming job | Best pick | Runner-up | Why |
|---|---|---|---|
| Decide whether to run ads and where | [coreyhaines31 ads](coreyhaines31--ads.md) plus [our paid-search notes](../../01-marketing/paid-search/_overview.md) | [kostja94 paid-ads-strategy](kostja94--google-ads.md) | Payback logic and missing-data discipline; needs local facts supplied |
| Build a first local Search campaign | [local-ppc-ads](cluster--garrettjsmith-local-ppc-and-map-ads.md) | [kostja94 google-ads](kostja94--google-ads.md) | Written for a service area; kostja94 adds the small-budget rules |
| Set up or assess Local Services Ads | [lsa-ads](garrettjsmith--lsa-ads.md) | [local-services-ads-manager](insightfulpipe--local-services-ads-manager.md) | Plan with `lsa-ads` but ignore its dispute and manual-bidding advice; audit once leads exist |
| Write ad copy | [coreyhaines31 ad-creative](coreyhaines31--ad-creative.md) | `local-ppc-ads` copy section | Review-grounded copy; add city and call conventions |
| Track calls and bookings | [coreyhaines31 conversion-tracking](coreyhaines31--conversion-tracking.md) | none comparable | Only skill with a real call-conversion method. Bookings count only where your booking tool is supported or returns clients to your own site; texts are not covered |
| Decide whether a campaign is paying, and what to pause | [ad-manager](anthropic-small-business--ad-manager.md) from CSV exports | [Paid Ads (AgriciDaniel)](agricidaniel--paid-ads.md) | Plain verdicts, cost per closed job, dollar effect of each change; click-by-click export steps cover Google and TikTok, not Meta. It may label a campaign a problem after 14 days, but pause only after 30 days or 50 results |
| Find wasted spend monthly | [Paid Ads (AgriciDaniel)](agricidaniel--paid-ads.md) from CSV exports | [thatrebeccarae google-ads](thatrebeccarae--google-ads.md) | Deterministic waste math; the runner-up is lighter to install |
| Find hours when ads run and nobody answers | [mardab96 local ads pack](mardab96--local-business-ads-skills.md) | none | Compares spend and answered calls hour by hour; treats it as a staffing problem first |
| Judge Yelp and Nextdoor spend | [local-lead-ads-planner](insightfulpipe--local-lead-ads-planner.md) | none | Only skill on these platforms; needs 10 or more valid leads per platform in 90 days |
| Ask questions of live Google data | [Windsor.ai free tier](cluster--third-party-ads-mcp-servers.md) | [Google Ads MCP](google--ads-mcp.md) if someone technical sets it up | Sign-in set-up versus a cloud project |
| Let an agent add negatives | [Google Ads MCP](google--ads-mcp.md) | Windsor.ai | Narrowest write surface with conflict checks |
| Draft a Meta campaign for slow weeks | [Meta ads MCP](meta--ads-mcp.md) in an approval-required posture | Windsor.ai | First-party, simple sign-in |

## What is missing

1. **No skill is built for pet grooming ads.** No grooming keyword sets, negative themes (jobs, schools, supplies, self-wash, veterinary), seasonal patterns or service-level offers are packaged anywhere.
2. **No LSA skill reflects the 2026 change** in which Google began folding Local Services Ads into Performance Max pay-per-lead campaigns, and none addresses pet-care eligibility or hidden-address mobile groomers.
3. **No full small-budget operating model.** ad-manager partly fills this with minimum evidence before a pause, a trend call or a creative winner. [mardab96's local ads pack](mardab96--local-business-ads-skills.md) goes further: it pools 90 days for small accounts and answers "needs data" below 20 bookings. Nothing yet covers keyword-level decisions on an account with 5 to 20 conversions a month, such as how to judge a keyword on six clicks.
4. **Capacity-aware spending is absent.** No skill links ad spend to open appointment slots, although a full book is the main reason a groomer should pause ads. `local-services-ads-manager` can suggest more budget without checking openings.
5. **Booked client, not lead.** InsightfulPipe's skills follow a lead to a booking, and ad-manager steers by cost per closed job from the owner's records, but both price one job. None uses the value of a recurring client.
6. **No grooming booking software in tracking skills.** MoeGo, Gingr, DaySmart and Square Appointments are not in the detection lists read. No skill read here tracks leads that arrive by text message.
7. **No official connector for Yelp Ads or Nextdoor Ads,** and no skill that reads Local Services leads through a first-party connector without a vendor in between.
8. **No Performance Max skill for a single storefront** with calls, directions and bookings as goals.
9. **No portable guardrail skill for owners.** Safety logic lives inside individual vendors and skills; ad-manager's one-approval-per-change rule binds only while that skill is in use. Nothing portable says "this agent may read, may add negatives, may never raise a budget" across connectors.

## How a groomer makes money with this

Before sharing an export, delete card details, addresses and anything the job does not need, and use a client number instead of names and phones where you can.

- This week: before installing any community skill, have someone who reads code check the instructions and scripts, and keep that exact version. Then install one local planning skill and one tracking skill. Set a test budget you can afford to lose, a stop date and a platform spending cap. Then build or fix a single Search campaign with presence-only targeting and counted calls and bookings.
- Each week, ten minutes: paste or pull the search terms report and approve negatives. This is the highest-return use of any tool in this folder.
- Each month: give `ad-manager` your exports and new-client list by source, ask which campaigns pay, and work out cost per booked new client. Compare it with the ceiling from your first-year gross profit per client (after groomer pay and supplies), not sales.
- If Local Services Ads are open to you: plan with `lsa-ads` (skip its dispute and manual-bidding advice), then audit monthly by booked client and missed calls.
- Keep write access narrow. Reading and negatives through an agent; budgets and launches by hand; a platform-level spending cap always on.
- When the book is full, pause. No skill here will tell you to, so make it your own rule.
