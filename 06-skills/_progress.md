# 06-skills progress log

## 2026-12-24

- Interpreted "skills" as AI agent skills (Claude Skills, plugins, cross-agent skill packs, custom GPTs, Cursor rules, agent templates, MCP servers). Decision: add a 17th category, `skill-ecosystems-and-collections/`, so whole packs and formats can be compared as such; individual skills are filed once, by primary job.
- Decision: category 10 widened to `reviews-referrals-and-reputation` so referral-program skills have a home.
- Phase 1 local survey: found Anthropic `marketing`, `data`, `design`, `product-management`, `productivity` plugins, Accoil tracking skills, PostHog and Figma plugins, built-in Anthropic skills, and the cached official marketplace (316 plugins). `~/.claude/skills` is empty.
- Phase 1 web survey: confirmed `coreyhaines31/marketingskills` (README fetched; ~53 skills, names recently shortened), `garrettjsmith/localseoskills`, `AgriciDaniel/claude-seo`, several directories (skills.sh, skillsmp, tessl, claudepluginhub), official Google Ads and Meta Ads MCP servers, and three pet-specific leads (Ferris on kissmyskills, recon-pet-grooming, ferroxlabs-pet-groomer) — all to be verified per category.
- Wrote `_taxonomy.md` and `_agent-brief.md` (skill-file format; every skill file carries `jobs:` and `grooming_fit:` frontmatter so the root matrix can be generated from the files).
- Dispatching one subagent per category.
- All 17 category writers dispatched (parallel subagents), each to write `_overview.md`, per-skill files and `comparison.md` in its folder.
- ai-search-optimization: done — 14 skill files + overview + comparison. Thin: no custom GPT verified; Semrush/AthenaHQ MCP AI-visibility data unverified; n8n template listing-only.
- strategy-and-planning: done — 23 skill files covering 37 skills. Finding: Anthropic's public knowledge-work-plugins repo has a `small-business` plugin not installed locally; scheduled a dedicated second-wave pass to file its skills across categories. Thin: OpenAI Academy GPT template listing-only; skillsmp/tessl not searched for this category.
- design-and-brand: done — 20 skill files. Thin: Canva plan requirements unverified (help pages 403), VistaPrint connector and design GPTs listing-only. Gaps: van-wrap/signage, before-after photo, grooming print templates.
- paid-ads: done — 17 skill files. Found: Google Ads MCP v0.0.7 has guarded write tools; Meta ads MCP in open beta with full write; LSA covered only by garrettjsmith and InsightfulPipe local packs (new pack: Insightful-Pipe/local-skills). Thin: Microsoft/TikTok/n8n entries listing-only; no custom GPT verified; two LSA skills contradict on disputes.
- social-and-video: done — 20 skill files. Thin: Hootsuite, Metricool and n8n entries rest on vendor/listing pages; no custom GPT verified. TODO dedupe: `coreyhaines31--image` filed in both social-and-video and design-and-brand.
- cro-and-landing-pages: done — 20 skill files. Thin: HubSpot GPT and Lovable templates listing-only; platform prices unchecked. TODO dedupe: `design-critique` filed in both cro-and-landing-pages and design-and-brand.
- email-and-sms: done — 19 skill files. Found: verified send paths are EZ Texting, Klaviyo, Mailchimp (schedule/test), Customer.io, Brevo; Twilio official MCP is docs-only; no connector checks consent or quiet hours. Thin: vendor pricing unchecked; n8n/Zapier templates listing-only; GPT Store not searched.
- research-and-competitive-intelligence: done — 21 skill files. Recommended teardown pairing: competitor-profiling + Firecrawl + customer-research/synthesize-research. Thin: vendor pricing and MCP tool names unverified; no custom GPT verified; scraping terms only partly read.
- content-and-copy: done — 22 skill files (incl. Anthropic small-business `content-strategy`, Tribe AI brand-voice). Thin: custom GPTs from one third-party roundup (listing-only); n8n workflow listing-only.
- reviews-referrals-and-reputation: done — 17 skill files (incl. Anthropic small-business `review-reputation`, boringmarketer `reviews`, 4 community GBP MCP servers). Thin: skillsmp/claudepluginhub returned 403; Zapier/Make/n8n items listing-only; no custom GPT verified.
- analytics-and-reporting: done — 22 skill files. Monthly one-pager pick: built-in xlsx + marketing performance-report + data validate-data (+ Windsor.ai for GBP numbers). Note: thatrebeccarae/claude-marketing now redirects to dgtldept/claude-marketing. Thin: Supermetrics/Dataslayer/Funnel/Coupler and n8n listing-only; CallRail tool list not captured.
- seo-and-local-seo: done — 22 skill files; garrettjsmith/localseoskills is the strongest local pack (several fit-5 skills). No official Google Business Profile MCP; Local Falcon is the only verified server that writes to a live profile. Thin: BrightLocal and Ahrefs MCP docs unreadable; SE Ranking local-over-MCP unclear; local skills contradict each other on several points; TODO dedupe: Local Falcon MCP filed in both seo-and-local-seo and ai-search-optimization.
- crm-and-automation: done — 20 skill files (incl. Anthropic small-business `reactivate`, `crm-autopilot`, `build-connector`; Zapier home-services appointment-reminders; official HighLevel MCP). Thin: Acuity/Housecall Pro/Keap 'no MCP' rests on search only; templates listing-only; monday/Airtable/Notion read in part.
- ops-and-bookkeeping: done — 26 skill files (Anthropic small-business back-office skills, finance/operations/HR/legal plugins, QuickBooks, Square, Xero, Gusto, Stripe, PayPal connectors). Thin: Xero hosted endpoint and Square appointment data unverified; Intuit plugin marked '[Retiring]'; GPT Store not searched.
- lead-handling-and-sales: done — 23 skill files (two speed-to-lead skills, service-enquiry-reply, voice-agent plugins Synthflow/Vapi/Retell/ElevenLabs, Lindy, n8n missed-call templates). Only ~5 items encode inbound consumer appointment booking; none pet-specific. Thin: KissMySkills, Lindy, n8n/Zapier listing-only; vendor pricing not researched.
- skill-ecosystems-and-collections: done — 27 files (8 formats/runtimes, 2 directory clusters, 14 packs, 3 builder tools). Recommendation: start from Anthropic small-business, add garrettjsmith/localseoskills, borrow method from coreyhaines31, write the grooming layer with skill-creator. To re-verify: Cursor rules docs URL (reported redirect to docs.grok.com), the OpenAI custom-GPT retirement date, the Snyk 36.82% figure and the Vercel 2026-12-21 bulletin.
- pet-specific: done — 27 files. Almost nothing usable exists in English for grooming growth; no MCP server for any grooming-native software (MoeGo API gated, Gingr API open but unwrapped, Square the only official MCP); corrected leads (Ferris is $9 and listing-only; recon-pet-grooming is a pen-testing skill; PetDesk/PupPilot/'Goodcall for groomers' are not groomer AI receptionists). 22 gaps specced in its comparison. Thin: several vendor sites unreadable; some directories need a browser.
- Link check: 324 of 328 unique source URLs returned HTTP 200; exceptions: Friendbuy help page and npm page (403 bot blocks), OpenAI Academy page (404, already marked listing-only), one local path.
- Second wave started: remaining Anthropic small-business skills being filed across categories; `_gaps-and-opportunities.md` being synthesized from all 17 comparisons.
- Dedupe decision: four cross-filed skills (design-critique, coreyhaines31 image, Twilio kit, Square MCP) and Local Falcon MCP kept in both categories with category-specific assessments; recorded as explicit exceptions in `_taxonomy.md`.
- Re-verified: cursor.com/docs/context/rules does redirect to docs.grok.com (HTTP 200 at the destination); the Snyk and Vercel statistics carry their source links in the files that cite them.
- The second-wave filing pass and the gaps writer both stopped on a model usage limit; the run resumed on a different model with no further subagents.
- Finished by hand: three remaining small-business cluster files (pipeline; invoice-chase and grants; onboarding, router and builder; read at description and outline level only), second-pass links in each affected overview and comparison, and the coverage-by-job section in the plugin file.
- `_gaps-and-opportunities.md` had been completed before the limit. `_comparison-matrix.md` generated (372 skill files) with the job-by-job recommendation at the top.
- Relative links checked across the folder: 4,578, one broken and fixed.

## Where this ended (2026-12-24, before the review round; superseded by the Handoff below)

**Covered:** 17 categories, each with `_overview.md`, per-skill files and `comparison.md`; root taxonomy, matrix and gaps files.

**Thin:**
- Many entries are listing-only or partly read (see each file's `verification` field and read notes).
- The GPT Store was not readable; custom GPTs are barely covered.
- Some directories needed a browser and were not searched.
- Vendor prices mostly unchecked.
- Comparison tables written before the second pass list the small-business skills only in the addendum tables, and their "which to choose" rows were not all revised.
- No skill was installed or run, so fit scores are judgement from reading.

**Next steps:**
1. Try the matrix's recommended skills on a real (or sample) grooming export and revise the fit scores.
2. Fold the second-pass addenda into the main comparison tables.
3. Re-verify listing-only entries and prices before relying on them.
4. Start with the foundation skills in the gaps file: business context, export normalizer, send gate.

## Review round (2026-12-24, later)

- `_gaps-and-opportunities.md`: top five gaps expanded into full build specs (trigger, inputs, steps, outputs, guardrails, tests, exact knowledge files). The short entries now point to them. Specs are untested designs.
- Correction: three small-business cluster files from the earlier session were labelled `read-skill-text` although only their descriptions and outlines had been read. Being re-read in full.
- Three reviewers running: small-business skills and addenda; recommended community skills; central connectors and listing-only entries.
- Reviewer 1 done: the three mislabelled files rewritten from full reads; eight small-business entries and the plugin's job-coverage section corrected; addenda merged into the main tables of eight categories, with "which to choose" rows revised.
- Reviewer 2 done: 22 community-skill entries corrected; `lsa-ads` and `local-seo-manager` fit 4 to 3. Google's help page confirms manual lead disputes in Local Services Ads are no longer supported.
- Reviewer 3 done: 29 connector and listing-only entries corrected; four fit scores 4 to 3 (Agensi comms kit, pet-specific template cluster, n8n review templates, sheet-to-SMS templates). Its edits to files owned by others were applied afterwards.
- Matrix regenerated (372 files). Checks: 2,404 inline and 2,260 frontmatter relative links, none broken; every skill, overview and comparison file ends with the money section; comparison and overview table columns consistent. External URLs were not re-checked this round.
- Process note: in the earlier session eight `SKILL.md` texts were saved to a scratch folder, against the no-download rule. They were never run and have been deleted.

## Second session (2026-12-24)

**Reading status**
- New label `read-skill-text-partial`, with an `unread:` line saying what was not read. Before: 277 entries claimed the full text. After: see the counts at the top of `_comparison-matrix.md`.
- How: each repo's file list was compared with what the entry says was read. Entries that did not say were marked partial, with "no record of reading". Some of those may in fact have been read.
- Read in full (main text and references): every skill the matrix recommends from coreyhaines31, boringmarketer, mbfinotti and Anthropic's small-business plugin, and other high scorers. `conversion-tracking` stays partial because its 22 scripts were not read. `buffer--buffer-mcp` stays `read-readme`: it is a hosted server with no skill text to read.
- Scores changed: `cash-flow-snapshot` 4 to 3 (counts only money already owed) and `tax-season-organizer` 4 to 3 (outdated $600 1099 threshold; $2,000 for 2026). Many facts and cautions were corrected without a score change.

**Specs**
- All five checked against the knowledge files they cite. Changes: one coat-interval table for all specs; marketing-text window narrowed to 10 am-7 pm Monday to Saturday, never Sundays or legal holidays; Pennsylvania and Canadian consent expiry added; Quebec limits on kept deposits flagged; rules for choosing between owner, habit and default intervals made consistent.
- Hairless breeds decided at 4 weeks, assuming weekly home baths. Four files elsewhere should change; they are listed in the gaps file and in the shared notes.
- `_spec-worked-examples.md` added: all five specs worked by hand on one invented shop.

**New entries (found by searching for recent releases)**
- `pet-specific/cotlet--grooming-software-browser-mcp`: overturns "no agent access to grooming software exists". Claims across the folder were reworded to "no official connector".
- `seo-and-local-seo/neatlisting--google-business-profile-mcp`, `reviews-referrals-and-reputation/synectus--opengmb`, `paid-ads/mardab96--local-business-ads-skills`.
- PetMath and PawsRx added to `pet-specific/cluster--pet-mcp-servers`.
- Checked and left out: `manavbudhia-dev/gmbmcp` (no licence, untested), `Enterprise-DNA-OS/pet-grooming-for-claude-code` (404).
- Seen in search, not opened: `meestierolff/rankbyai-skills`, `rakoo04/small-business-claude-skills`, `noelsaw1/marketing-minder-skill`, `amirjahfar1/Google-Business-Profile-GBP-MCP`, `apanchoo/agency-agents-professions` (animal groomer), QuoteIQ's MCP.

**Links**
- 626 external URLs checked. One dead page (OpenAI Academy template, already labelled listing-only). 11 returned 403 to automated checks and could not be confirmed. All 102 skill repositories exist and none is archived; `thatrebeccarae/claude-marketing` was renamed to `dgtldept/claude-marketing`.
- Internal links, table columns, labels and closing sections were checked by script; none is broken.

**Process notes**
- Two command outputs were too long and the app saved them automatically in its own tool-results folder: about 10 KB including a referral skill's test cases, and text from Cotlet's website. Nothing was installed or run.

## Third round (2026-12-24): serious-problem pass

**What was done.** Every entry (376), comparison (17), overview (17) and the three reader-facing root files were read whole for advice that could cost money, break a law or hurt a pet. Tool results show 97% to 99.9% of the lines in the entries and comparisons were actually read.

**As found: 169 of 413 files (41%) had a serious problem.** By group: 157 of 393 entries and comparisons, 9 of 17 overviews, 3 of 3 root files. "Told to install code with no read-it-first step" counts as serious here, which is a strict reading and a large share of the total.

**Commonest patterns**
- Installing or running community packs, scripts or templates before anyone had read them.
- Win-back, rebooking, open-slot and review texts with no written opt-in, opt-out line, or exclusion of STOP replies, open complaints and pets that have died, often inside the sample prompt.
- Client-pet photos posted with no written permission.
- Hurt or ill pets offered a booking.
- Injury reviews answered before the insurer was called.
- Clients told what to write in a review.
- Sales presented as profit; ads with no stop rule.
- Client exports handed over with personal details still in them.

**Fixed.** All problems found were corrected in place. The gaps file now opens with seven rules that every prompt and spec must follow. Specs 2, 4 and 5 gained missing conditions: opt-outs survive a merge, pets with open health problems leave the rebooking list, and a health question comes before a slot is confirmed.

**Measured afterwards, by a reader who made no edits**
- First fresh random 15: 5 files (33%) still had a serious problem, plus 4 of the 20 root files and overviews. All were missing conditions. The main causes were packs run before review and client files shared with personal details.
- Those were fixed, and a line was added at the top of the action section in 202 files: 153 on reading code before installing, 37 on stripping exports, 20 on read-only access and approvals (some files got two).
- Second fresh random 15 (entries and comparisons not in the first sample): 2 files (13%). Both fixed, and the same two mistakes were searched for across the folder.
- With samples of 15 the true rate could be well above or below 13%. The last two samples' fixes were not re-audited.
- One reader found two A or B problems in overviews the main session had graded clean, so a single clean read is not proof.

**Also corrected:** Q&A seeding dropped from the profile audit; Gingr has no read-only key as far as our file shows; the coat-interval defaults are described as judgment; two files relabelled partly read. Logs: `06-pass-*.tsv`, `06-random15*.tsv` and `06-second-read-root.tsv` in the shared notes folder.

## Handoff

**State:** finished. No edit is half-applied. Nothing in the catalog was installed or run, so fit scores are judgement from reading.

### Open: needs a person or real data
1. **No spec has been built or tested.** Order: business context, export normalizer, send gate, rebook cadence, intake and quote. Build the shared test salon first.
2. **Real booking-software exports** from at least three vendors, with personal data replaced.
3. **Legal review** of the send gate's message classes and time window.
4. **Vendor terms:** whether MoeGo, Gingr and Groomer.io allow automated access to a client's account. Their terms could not be read.
5. **Hairless interval:** owners of 02, 04 and 05 to update the four files listed in the gaps file.
6. **Unsettled connector facts:** Square bookings on the Free plan; Square's hosted tool list; plans that HighLevel and Metricool require; BrightLocal write access; how a Gingr key is created; whether Ryze can post replies; which QuickBooks connector the small-business plugin uses after January 2027.

### Open: more reading, low value
- To list partly read entries: `grep -rl "^verification: read-skill-text-partial" --include="*--*.md" .` Most score 3 or lower, or are missing only scripts.
- Many entries now run past 800 words, because safety lines were added and little was cut.
- Vendor prices are list prices or claims, mostly unchecked.
- NeatListing, OpenGMB and Cotlet are weeks old. Re-check them in about two months, before recommending them more strongly.

### Decisions to keep
- Specced gaps 1, 2, 3, 5 and 10. `groomer-agent-guardrails` (4) stays a short entry because its rules are written into each spec.
- Rebooking invitations are treated as marketing texts by default, the cautious reading. The 31-day export limit and the once-in-seven-days limit are design choices, not law.
- For ads, `conversion-tracking` comes first. `lsa-ads` is for planning only, without its dispute and bidding advice.
- `_comparison-matrix.md` is generated. In the shared side-session notes folder, run `python3 -I collect.py rows.json`, then `python3 -I matrix.py`. "Start here" and the recommendations are in `rec.md` there. Do not hand-edit the matrix.
