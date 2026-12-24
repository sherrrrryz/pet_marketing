# 01-marketing — Progress log

Owner: kg-marketing session. Started 2026-12-24.

## Decisions made without asking (user asleep)

- 38 types in the taxonomy; standard angle set per type plus type-specific extra angles (see `_taxonomy.md`).
- Each type is written by one subagent with web research; batches of ~8 types in parallel, tier A first.
- Added types beyond the brief: upsell / average ticket, lapsed-customer reactivation, competitive analysis, consumer psychology, customer experience and service recovery, local listings beyond Google, seasonal calendar, launch marketing, growth strategy frameworks, influencer / UGC, creative production, marketing team / agencies.
- Boundary with `03-pet-marketing/`: this domain explains the general discipline with grooming-shop worked examples; pet-owner-specific behavior, pet channels and grooming case studies are left to 03 and linked.

## Log

- 03:45 — Read CONVENTIONS.md, wrote `_taxonomy.md` (38 types).
- 03:55 — Batch 1 launched (13 agents): rows 1-12 and 38.
- referrals-word-of-mouth first pass done: 18 files, ~20.5k words, 132 source links. Thin: no grooming-specific referral benchmarks exist (academic evidence is from other industries); software referral features unverified. Launched paid-social, organic-social-short-video.
- upsell-cross-sell-average-ticket first pass done: 20 files (added pre-authorization-and-consent). Thin: no independent grooming attach-rate benchmark; some figures from search summaries (Bark, Booksy, PubMed blocked). Candidate type: capacity / yield management. Launched positioning-branding, sales-phone-scripts.
- booking-funnel first pass done (20 files). Thin: target bands and recovery rates are unsourced; software/receptionist prices conflict across listing sites; no audited grooming funnel case. Candidate: payments-and-checkout (chargebacks, PCI, tipping).
- website-conversion-optimization first pass done (20 files). Thin: platform prices from third-party trackers (vendor pages rate-limited); ADA credit figures unsourced. Candidate: website privacy / cookies / session-replay law.
- lapsed-customer-reactivation first pass done (17 files). Thin: segment thresholds and reactivation rates are estimates; several vendor/FTC pages rate-limited, claims rest on search summaries. Candidate: groomer-departure client retention / buying a client book.
- Note: WebFetch is being rate-limited with ~13 agents in parallel; keeping concurrency near 10 and scheduling a re-verification pass in Phase 3.
- Launched market-research-segmentation, customer-experience-service-recovery, marketing-analytics-attribution.
- reviews-reputation first pass done (18 files). Thin: Yelp/Apple/Nextdoor rules from secondary sources; vendor pricing unpublished. Finding: MoeGo Review Booster's rating-threshold routing is review gating under Google policy (flagged in files). Candidate angles: review-crisis-and-viral-incidents, ai-review-summaries-and-aeo.
- retention-loyalty-memberships first pass done (19 files). Thin: no authoritative grooming retention benchmarks; no independent-groomer membership case with numbers; deposit effect on no-shows only vendor claims. Candidates: client-communication-report-cards type; state table of deposit / cancellation-fee / unclaimed-property rules.
- Launched competitive-analysis, copywriting-persuasion.
- email-sms-marketing first pass done (19 files). Thin: benchmarks are ecommerce/vendor data; Klaviyo/Omnisend/SimpleTexting/EZ Texting figures from search summaries (re-check SlickText click-rate attribution first); several vendor prices not researched. Candidates: abandoned-booking-recovery angle (booking-funnel), two-way-messaging-inbox-operations type.
- offers-pricing-psychology first pass done (20 files, includes an evidence ledger by replication strength). Thin: classic papers cited from memory without links; no grooming price-increase attrition data; research at search-result level. Candidates: state-by-state all-in pricing law angle; peak / dynamic / zone pricing (yield management) type.
- Launched consumer-psychology-buyer-behavior, partnerships-community-marketing.
- local-seo-google-business-profile first pass done (20 files). Thin: exact GBP category labels and limits unsourced; no real grooming GBP case; local-pack CTR studies conflict. Candidates: ai-search-visibility (Ask Maps, AI Overviews, ChatGPT local), Apple Business Connect / Reserve with Google deep-dive.
- Launched direct-mail-offline, local-listings-marketplaces-directories.
- customer-lifetime-value-unit-economics first pass done (20 files, incl. 44-cell spreadsheet model and four hypothetical businesses; arithmetic script-checked). Thin: no audited grooming benchmarks for retention, utilization, CAC by channel. Candidates: membership-and-prepaid-economics angle; staff economics type (with 02).
- Launched marketing-automation-crm, marketing-budgeting-planning.
- paid-search first pass done (21 files). Findings: LSA migrating into Google Ads as PMax pay-per-lead (phased from Aug 2026); pet grooming in Google's supported-vertical directory; LocaliQ Animals & Pets CPC $4.06 / CPL $31.50. Thin: LSA eligibility by ZIP and real grooming lead prices unverified; WordStream/SEL/SEJ cited from search summaries; all examples hypothetical.
- Launched seasonal-promotional-calendar, launch-grand-opening-marketing.
- legal-compliance first pass done (19 files, incl. added rule-status-tracker with confidence per row; skipped frameworks/benchmarks/by-stage/examples as non-distinct). Thin: federalregister.gov and law-firm pages rate-limited, so FCC Sept 2026 revocation order, Texas AG opinion, Bradford decision, Oregon HB 3865 and some state auto-renewal rows rest on summaries — top priority for Phase 3 re-verification. Candidates: per-state quick reference for top grooming states; demand-letter response.
- Launched content-marketing, growth-strategy-frameworks.
- organic-social-short-video first pass done (20 files). Thin: tool prices from third-party comparisons; Nextdoor free-post limits conflict on Nextdoor's own pages; only two named (viral outlier) cases. Candidate angle: staff-social-policy (account ownership, departing groomers).
- Launched experimentation-testing, pr-events.
- local-listings-marketplaces-directories first pass done (18 files). Thin: Thumbtack/Rover/Angi/Bark pricing from summaries (pro pages 403); Yelp prices via third party; whether Yelp Request a Quote covers groomers unverified. Candidates: AI assistant local recommendations; booking-software marketplaces angle (Booksy, MoeGo, Square new-client fees).
- Launched influencer-creator-ugc, creative-production-photo-video.
- paid-social first pass done (20 files). Thin: no published pet-category Facebook CPL, no TikTok/Nextdoor cost benchmarks; Meta Help Center would not load so UI labels/minimums are unverified. Candidate: recruiting-ads angle.
- competitive-analysis first pass done (18 files). Thin: Petco, Woof Gang, Scenthound facts and several legal points rest on search summaries / model knowledge (flagged inline). Candidates: state call-recording table; labor-market-competition type.
- Launched franchise-multi-location-marketing, marketing-team-outsourcing-agencies. All 38 types are now started.
- Added Phase 3 types 39-44 to taxonomy (capacity-yield-management, ai-search-visibility, client-communication-report-cards, route-density-neighborhood-marketing, employer-brand-staff-marketing, payments-checkout-tipping), from gaps reported by writers. Will launch as slots free.
- marketing-analytics-attribution first pass done (20 files, incl. four-tab Sheets dashboard spec). Thin: only MoeGo's GA4 / source-field support confirmed among booking tools; ~10 sources cited from search summaries. Candidate: offline conversion import / first-party data for multi-location.
- Launched capacity-yield-management (row 39).
- positioning-branding first pass done (20 files). Thin: classic frameworks cited by book from model knowledge; DBA / state trademark rules only for CA, TX, FL; Canadian naming rules one unsourced line; no real niche-groomer cases with numbers.
- Launched ai-search-visibility (row 40).
- customer-experience-service-recovery first pass done (19 files). Thin: most academic citations rest on search summaries (SAGE/PwC/NBER/HBR blocked); first-visit drop-off from vendor blogs; no named groomer recovery case.
- Launched client-communication-report-cards (row 41).
- partnerships-community-marketing first pass done (19 files, incl. one-page agreement template). Found: NJ N.J.A.C. 13:44-4.5 bans vet referral fees (opened); Arkansas rule copy dated 1996 (verify). Thin: partner-yield assumptions unsourced; many sources unopened (403s).
- Launched route-density-neighborhood-marketing (row 42).
- sales-phone-scripts first pass done (21 files, added call-recording-consent.md with 13 all-party states). Thin: no grooming phone-conversion study; Justia survey blocked; OR/NV/MI nuances unsourced. Candidate angle: outbound calls (win-back, confirmation, waitlist).
- Launched employer-brand-staff-marketing (row 43), payments-checkout-tipping (row 44).
- market-research-segmentation first pass done (19 files, incl. worked 3-ZIP sizing). Thin: AVMA/APPA primary figures not reachable (via GlobalPETS/dvm360 and search summaries); no Canadian dog-household rate. Candidate angle: breed mix by ZIP from dog-license open data.
- All 44 types are now started. Beginning Phase 3 deepening on finished types in parallel: legal-compliance primary-source re-verification first.
- consumer-psychology-buyer-behavior first pass done (18 files; tools-and-vendors skipped as non-distinct). Weakest sourcing so far: only one page opened, all other citations marked † as search-summary. Launched a deepening pass to open the originals.
- Launched deepening pass on legal-compliance (primary-source re-verification + 5 new angle files).
- marketing-automation-crm first pass done (19 files; vendor pricing pages opened 24 Dec 2026 for MoeGo, Gingr, DaySmart Pet, Pawfinity, PetLinx, Square, Zapier, Make, HubSpot). Thin: automation behavior per vendor untested; Square Marketing/Loyalty prices from summaries. Candidate angle: client-data-privacy-and-security.
- direct-mail-offline first pass done (19 files; EDDM Retail $0.26/piece read on usps.com; full postcard break-even math). Thin: DMM sizes via secondary page; response rates and list prices from summaries; no grooming mail case.
- Launched deepening passes: offers-pricing-psychology, retention-loyalty-memberships.
- seasonal-promotional-calendar first pass done (18 files, 2027 US + Canada calendar). Thin: no public monthly grooming appointment data (Google Trends returned 429); a few holiday dates flagged unverified; several sponsor pages unopened. Candidate angle: weather-and-regional-calendars.
- Launched deepening passes: booking-funnel, email-sms-marketing.
- copywriting-persuasion first pass done (20 files; swipe-file character counts script-checked). Thin: platform character limits partly from summaries, Meta and Nextdoor limits conflict across sources. Candidate angles: review-reply-copy, policy-and-difficult-message-copy.
- Launched deepening passes: reviews-reputation, local-seo-google-business-profile.
- launch-grand-opening-marketing first pass done (20 files; added mobile-van-launch and home-based-launch). Thin: every channel count and the ramp model are estimates; ~10 sources unopened. Candidate angle: buying an existing salon / change of ownership (partly covered by employer-brand-staff-marketing/buying-a-client-book).
- Launched deepening passes: paid-search, upsell-cross-sell-average-ticket.
- marketing-budgeting-planning first pass done (19 files). Thin: percent-of-revenue bands unsourced (SBA archived post, Gartner, CMO Survey all failed to open); no grooming marketing-spend benchmark. Candidates: FDD Item 11 ad-requirement table; cash-flow / financing of growth.
- Launched deepening passes: referrals-word-of-mouth, lapsed-customer-reactivation.
- content-marketing first pass done (20 files; added ai-search-and-informational-content). Thin: tool prices from third-party trackers; ~9 sources cited from summaries; two named cases unverified (flagged); no small-groomer content case.
- Launched deepening passes: customer-lifetime-value-unit-economics, website-conversion-optimization.
- INTERRUPTION: Fable usage limit stopped all running agents (and the session). Resumed on Sonnet per supervisor. Disk audit: 30+ types complete; 12 types partial or empty (31-37, 39-44). Deepening passes were cut off mid-way (no files left without the closing section; overview maps to be checked in review).
- New rules: max 3 writers, 8-12 files per type, no further deepening until every type has a first pass, then one review round.
- Limit reset: cap raised to 6 writers. 13 remaining types split across 6 running writers. New agents launched from here on run on Opus 5.6. Next: review rounds (verify summary-only sources, fix links, trim duplication, deepen thin files), repeated.
- growth-strategy-frameworks (19 files) and route-density-neighborhood-marketing (10 files) first passes done. Thin: capacity thresholds, drive-time and building-day assumptions are estimates; some growth files cite unopened summaries (labelled).
- Review round 1 started: legal-compliance (highest cost if wrong).
- pr-events and influencer-creator-ugc first passes done (16 files each). Thin: many newer claims rest on search summaries (vanity-award fees, usage-rights uplifts, marketplace pricing); some files under 500 words.
- Review round 1: consumer-psychology-buyer-behavior launched (most weak-source flags in the domain).
- creative-production-photo-video (15 files) and marketing-team-outsourcing-agencies (16 files) first passes done. Thin: Upwork rates from search summary; SEO ramp time and operating targets are estimates.
- Review round 1: direct-mail-offline launched.
- experimentation-testing, ai-search-visibility, client-communication-report-cards first passes done (16 files each). Thin: AI-tracker and inbox-tool pricing, several AI-platform dates and the New York pricing law not opened; no grooming benchmark for report cards or AI-search revenue.
- Review round 1: local-listings-marketplaces-directories launched.
- employer-brand-staff-marketing (13 files) and franchise-multi-location-marketing (15 files) first passes done. Thin: state non-compete thresholds (IL, CO, TN and others), BizBuySell multiples and franchise fees rest on search summaries.
- Review round 1: employer-brand-staff-marketing launched (state employment-law figures need primary sources).
- capacity-yield-management (11 files) and payments-checkout-tipping (15 files) first passes done. ALL 44 TYPES NOW HAVE A FIRST PASS.
- Review round 1: payments-checkout-tipping launched (card-network caps and state surcharge rules need primary sources). Running: legal-compliance, consumer-psychology, direct-mail, local-listings, employer-brand, payments.
- Round 1 queue after these: capacity-yield, ai-search-visibility, client-communication, route-density (thin); then customer-experience, seasonal, copywriting, competitive-analysis, market-research, launch, partnerships, content, analytics (many unopened sources); then the ten types whose earlier deepening was cut off.
- employer-brand-staff-marketing DEEPENED (13 files, ~11.2k words). Verified: FTC non-compete rule vacated, WA thresholds, ND statute, Meta Employment category limits, BLS median, pay-posting IL/NJ/MN/VA. Still open for round 2: IL, OK, TN, CO covenant statutes at source; 2027 CO and WA thresholds; MD/HI/DC pay posting; CA and MN rows not re-opened.
- Review round 1: capacity-yield-management launched.
- direct-mail-offline DEEPENED (20 files; added new-mover-programs). USPS rates and size rules confirmed at source; CallRail and new-mover prices corrected. Open: ANA response-rate reports (member login), some city sign rules, list prices. Recheck USPS rates after 2027-01-17.
- Review round 1: ai-search-visibility launched.
- Carried direct-mail corrections into lapsed-customer-reactivation (PostGrid $0.902 and dependent totals), marketing-budgeting-planning, paid-search and local-seo (CallRail $50).
- local-listings-marketplaces-directories DEEPENED (added booking-software-marketplaces). Corrected: Apple Business Connect replaced by Apple Business (2026-04-14), Apple Maps ads live, Thumbtack narrow refunds, Angi and Bing figures, Nextdoor free posts. Open: Rover fee and Thumbtack/Angi/Bark grooming lead prices need a real provider account. Recheck Fresha fee rule after 2027-01-01.
- Review round 1: client-communication-report-cards launched.
- Renamed Apple Business Connect to Apple Business in 4 folders; added the hidden-address caveat to local-seo citations-and-nap.
- payments-checkout-tipping DEEPENED (15 files; surcharge-state-rules has a per-state verification log). Added KS, MN, NJ; corrected VA, LA, FL. Open: Mastercard rules (403), KS/LA/NJ/PR from excerpts, court opinions not read, no settlement ruling as of 2026-12-24; states not listed are unchecked.
- Review round 1: route-density-neighborhood-marketing launched.
- Sibling 03 session reported three legal points (FCC 26-67 in force 2026-11-25; FTC penalty $53,088; Texas registration partly unsettled). Passed to the legal reviewer to open and confirm; other folders to be aligned after that.
- consumer-psychology-buyer-behavior DEEPENED (added local-service-choice-research). Corrected: Anderson & Magruder Yelp figures, recovery paradox is satisfaction only, nudge effect near zero after bias correction, towel-study replication failure. Open: Keaveney, Nunes & Dreze, Burnham, East need library access.
- Review round 1: customer-experience-service-recovery launched (told about the corrected recovery and nudge findings).
- Copywriting: towel-study claim corrected to match the verified replication result.
- client-communication-report-cards DEEPENED (14 files; examples merged into benchmarks, mistakes into playbook). Vendor prices and report-card features checked. Finding: MoeGo report-card reviews do not post to Google. Open: some vendor allowances; no independent link between report cards and rebooking.
- Review round 1: seasonal-promotional-calendar launched.
- Read sibling notes and SUPERVISOR.md. Added a check for invented, back-fitted or double-counted figures to the review brief. Compliance gaps flagged by 05 sent to the legal reviewer. Queued for the retention review: the 4.9 visits-a-year figure (weak vendor source, no traceable origin).
- ai-search-visibility DEEPENED (17 files; added monthly-prompt-check, fix-list-by-finding, service-facts-page; merged examples and frameworks). Corrected: review requests must not suggest content (Google policy); AI-use, AI-traffic and AI Overview figures re-dated and scoped. Recheck by mid-2027.
- Review round 1: reviews-reputation launched, moved up because of the review-request wording issue.
- Fixed three tips (local-seo x2, consumer-psychology) that told owners to ask clients for specific review content.
- Review round 1: retention-loyalty-memberships launched.
- capacity-yield-management DEEPENED (15 files). Revenue model: arithmetic checked; headline changed from $25,000 (summed overlapping moves) to a $12,500 planning figure. Open: US salons publishing weekend prices; no controlled study of peak pricing in grooming.
- route-density-neighborhood-marketing DEEPENED (18 files, 8 added). Corrected the playbook budget ($1,107) and building-day economics ($61 an hour). Open: controlled neighbor-postcard evidence; blocked city-code pages. Checked: the $130 mobile ticket is a Wag'n Tails survey average cited by MoeGo's Paragon guide (the reviewer's doubt was mistaken).
- Review round 1: copywriting-persuasion launched.
- legal-compliance DEEPENED (5 files added). Three legal points confirmed by our reviewer; Bradford date corrected to Feb 25. Texting window now 10am-7pm recipient time, Mon-Sat, no legal holidays, driven by Pennsylvania Act 47. Open: "check locally" cells (OH, MI, GA, NC, ON), CASL/CRTC detail, unclaimed property, vet referral rules in CA/TX/NY/FL.
- Review round 1: competitive-analysis launched.
- Aligned opt-out and texting-hour wording in booking-funnel, email-sms and lapsed-customer files with the reviewed legal folder. The remaining price-notice wording in retention goes to its running reviewer.
- seasonal-promotional-calendar DEEPENED (2027 dates verified; ~20 awareness days without a confirmed sponsor or date moved to a "removed" table; weather-and-regional-calendars added). Grooming seasonality is still low-confidence. Open: one agreed holiday-booking schedule.
- reviews-reputation DEEPENED (34-reply library and velocity plan added). Google policy opened and applied; unsourced review targets and two invented-looking lift claims removed. Open: replace the assumed 15% publish rate with real data.
- Review round 1: market-research-segmentation and launch-grand-opening-marketing launched.
- Pennsylvania Act 47 read from the act's text: added registration exemptions and the inquiry-consent limit (raised by the 05 session) to legal-compliance and email-sms. Holiday booking dates in the annual calendar now match the seasonal type.
- customer-experience-service-recovery DEEPENED (compensation-guide and handoff-to-a-new-groomer added). Recovery now modeled as loss avoided, not extra loyalty. Open: academic papers read as abstracts only; PwC figures secondary; injury wording needs an insurer or lawyer.
- Touch-up promise standardized at 7 days across 01 (was 48 hours, 72 hours, 3 days or 7 days). Chosen as the most common in our files; it is a policy choice, not a researched number.
- Review round 1: partnerships-community-marketing launched.
- retention-loyalty-memberships DEEPENED (membership-and-prepaid-economics and standing-appointments added). The 4.9 visits figure was not on the cited page and is gone; revenue model cut from $30,000-$45,000 to $13,000-$31,000 with open slots, $8,500 cap when nearly full. Open: no published grooming membership churn.
- Dojo Business retention figures reworded or marked weak in lapsed-customer (5 files) and CLV (2 files): no source named, contradicts itself.
- Review round 1: content-marketing launched.
- copywriting-persuasion DEEPENED (claims-you-can-and-cannot-make and situation-copy added). Corrected mint-tip and "because" studies, Google Ads and profile limits; removed an implied itch-relief claim. Open: Fear Free and NDGAA written usage terms (needs the owner to ask them), some platform limits.
- Google profile description templates: prices and links removed (local-seo, local-listings).
- Review round 1: marketing-analytics-attribution launched.
- competitive-analysis DEEPENED (win-loss-tracking and new-competitor-opens-nearby added). Petco store and price facts from filings and store page; a combined effect that added incompatible levers removed; underpricing gain halved after counting groomer commission. Commission check added to the review brief.
- Price-rise examples in budgeting (2), email-sms, copywriting and consumer-psychology now show what the owner keeps after 50% commission (about 43.5% of the increase, from the CLV cost model).
- Review round 1: offers-pricing-psychology launched.
- content-marketing DEEPENED (twenty-local-content-ideas and when-content-is-not-worth-it added). Revenue model rebuilt after triple counting: full library about 0.8:1 in year one, four core pages about 2.5:1, on an assumed booking lift. Several untraceable lift figures removed.
- Review round 1: website-conversion-optimization launched, moved up because its revenue model claims a lift on the same 600 visitors.
- market-research-segmentation DEEPENED (size-your-local-market-worksheet with a real ZIP, and client-survey-kit added). Dog-home base rate now Census 38%; solo-van territory gain cut from 25% to a 10% planning case. Open: Census website steps need a person to click through; refresh when 2021-2025 ACS arrives.
- Review round 1: booking-funnel launched.
- launch-grand-opening-marketing DEEPENED (launch-budget-templates and first-100-clients-plan added). Back-fitted ramp rebuilt: about $4,300 net in 26 weeks, not $11,000, before any owner pay.
- Applied `08-industry-data/_conflicts.md`: dog homes 53%/45% to Census 38%; mobile ticket $130 to $107 (van model recalculated); business counts; mileage rate; 76% search figure. Booking-funnel, offers-pricing and email-sms items went to their running reviewers.
- CORRECTION to my earlier note: the $130 is on MoeGo's page, but the van maker's survey supports $107. The route-density reviewer's doubt was justified, though for a different reason.
- Review round 1: email-sms-marketing launched.
- marketing-analytics-attribution DEEPENED (one-page-tracking-setup and monthly-marketing-review-template added). New-client value now $365.50 kept, first year; reallocation gain cut from $49,000 to about $11,000 in 12 months.
- DECISION, standard example salon for all of 01: $85 ticket; 55% of kept new clients become regulars; 7 first-year visits for a regular, first included; $365.50 first-year revenue per kept new client; $33.89 contribution per visit (39.9%) in a 50% commission shop. These are assumptions, not benchmarks. 55%, 7 and $85 match 05; the margin is ours because its costs are itemized. The CLV review will write the reference page; other models then align or state why they differ.
- Review round 1: customer-lifetime-value-unit-economics launched.
- partnerships-community-marketing DEEPENED (partner-outreach-kit and partner-scorecard added). Vet offers now carry no per-referral pay and require disclosure. Revenue models recomputed; the salon low case loses money. Open: no published rates for clients per partner.
- Legal file: vet-referral rules added for CA, NY, FL and TX after a separate reading of the statute pages. CA and NY reach referrals to anyone; FL and TX name veterinary providers only.
- Review round 1: local-seo-google-business-profile launched.
- booking-funnel DEEPENED (reserve-with-google-and-booking-links and outbound-confirmation-and-waitlist-calls added; abandoned-booking-recovery skipped, 05 covers it). Revenue model rebuilt: about $43,000 of revenue became a planning figure of $2,200 owner contribution on commission, or $8,150 hourly or owner-groomed. Phorest online/offline no-show figures withdrawn (page gone).
- website-conversion-optimization DEEPENED (page-copy-templates, local-business-schema-and-technical-basics and one-weekend-website-build added). The $17,000-$19,000 gain was sales, not cash kept; base case is now $4,600 sales, of which the owner keeps $4,300 (owner-groomer, before their wage) or $1,800 (50% commission). Open: run the schema example through Google's Rich Results Test; the 4-8% conversion target has no study behind it.
- customer-lifetime-value-unit-economics DEEPENED (standard-assumptions, model-spreadsheet and sensitivity-and-scenarios added). The old new-client formula counted the first visit twice; salon lifetime contribution per new client is now $537, not $603. Accepted: mobile 70%, home 65%, chain 50% regular rates (match 05), and 76 cents a mile.
- Launch: comparison with 03's rebuilt model rewritten.
- offers-pricing-psychology DEEPENED (price-objections-and-communication, matting-difficulty-and-variable-fees added). The "$52,000 combined gain" was invented and is now $8,100-$13,100 to the owner. A 50% commission salon breaks even at 10.6% of visits lost on a 10% price rise, not 19%. No measured grooming client-loss rate exists. Open: read the 2026 price-increase experiment in full; check Ohio's estimate rule.
- Analytics files moved to the new CLV figures ($90 allowable, $146 first year).
- Buyer-psychology files no longer say "only a fifth choose on price" (20% v 21% for the top answer; 47% in 2023). Upsell price-list wording no longer promises free shave-downs.
- email-sms-marketing DEEPENED (message-calendar-and-frequency, copy-library, rcs-and-whatsapp added). $28,690 double-counted visits and skipped groomer pay; now $17,725 revenue, $6,959 contribution, about $4,760 after costs, and only with free slots. Removed as untraceable: $74 per consented client, $30,600 holdout gain, "1 in 18 clicks", "65% prefer text". Open: Constant Contact, Brevo and MoeGo prices.
- local-seo-google-business-profile DEEPENED (gbp-services-products-and-booking, local-link-building, local-seo-audit-checklist added). Replaced the $650 client value and $31,000 a year; removed the invented weak/typical/strong table. A Whitespark Texas case reported as real was imaginary. Open: check category, services and chat options in a live groomer profile.
- Session closed at 27 of 44 on the supervisor's instruction; the next session continues round 1.
- Session continued at the supervisor's request. direct-mail-offline moved to the standard salon: $130.73 per new client with the $15 offer (was $118.88), break-even 15 clients or 0.30% of homes per drop; mobile $537 before owner pay, $227 after.
- Round 1 reviews launched: marketing-budgeting-planning, growth-strategy-frameworks, paid-social, paid-search, lapsed-customer-reactivation.
- Orphan pages: 24 pages in reviewed types now linked from their type's playbook. Those in unreviewed types are in the reviewers' brief.
- Assumption survey for the alignment step. Furthest from the standard salon: reviews-reputation (50% margin, 8 visits, 50% regulars), customer-experience (60% margin, 8.7 visits), competitive-analysis (45% commission, 50% margin), consumer-psychology ($80, 50% margin), local-listings (45-50% margin, 8.7 visits), partnerships (8 visits), content ($75, 60% regulars). Launch models a solo owner and can stay if it says so.
- paid-social DEEPENED (first-small-test added). Allowable cost moved to $90 salon, $146 mobile, $59 home, $86 chain. A back-fitted $22 cost per lead now sits beside LocaliQ's $38.09 for Personal Services; at $94-$151 per client, cold ads roughly break even in year one. Open: Meta minimum audience size and 20% edit threshold, Nextdoor objective names, TikTok customer-list terms.
- Launched: upsell-cross-sell-average-ticket.
- growth-strategy-frameworks DEEPENED (which-bottleneck-first, second-groomer-or-second-van added). Combined scenarios now stop at 92% full. At 92% full a second groomer earns about $30,000 after the owner's lost table time; an employee-run van at $107 earns about $1,400. Scenthound average sales are $461,041 (114 shops), not $507,000.
- Launched: referrals-word-of-mouth.
- marketing-budgeting-planning DEEPENED (paying-for-growth-cash-flow added; "what to cut first" skipped, 03's when-cash-is-tight covers it). Example plan now 29 new clients a month, 14 paid, $1,130 a month. Removed an invented "3% to 6% of revenue" gain; the plan returns about +$4,500 of contribution in year one, then about $13,400 a year. Spending bands are labelled as judgement. Open: CMO Survey PDFs, archived SBA post.
- Launched: marketing-team-outsourcing-agencies.
- lapsed-customer-reactivation DEEPENED (lapsed-list-spreadsheet-method, phone-win-back-call-guide, why-they-left-survey added). The model now subtracts clients who would have returned anyway: $1,551 contribution for $466 of cost, and the low case loses $232 (was $7,950 contribution). Return rates 20/8/3% are estimates. Open: run the spreadsheet formulas in Sheets or Excel.
- Launched: sales-phone-scripts.
- Copywriting revenue model moved to the standard salon and given an owner column: $15,000-$22,000 of revenue is $6,000-$9,000 to the owner. Value of a returning client aligned to $243 in launch, legal, CLV and budgeting.
- Sibling notes applied: no-show fee default 50%, not 50-100%; Quebec no-show fee ban; New York City home-grooming ban; prize tax form threshold $2,000; Aussie Pet Mobile is now Bark & Mane (franchise folder to follow in its review). The four Scenthound lines were already corrected.
- paid-search DEEPENED (first-30-days-launch-log, when-not-to-run-ads, competitor-and-brand-bidding, booking-software-conversion-tracking-matrix added). Google's US pages list pet grooming for Local Services Ads, with insurance required. Call-only ads: creation ended February 2026, existing ads stop February 2027. Bing reconciled at 10.3% of US searches, all devices. Open: LSA badge and hidden-address rules; Gingr, Vagaro and Acuity tracking pages.
- Launched: franchise-multi-location-marketing.
- upsell-cross-sell-average-ticket DEEPENED (add-on-catalog-with-economics, pre-visit-upsell-in-booking-flow, thirty-day-ticket-lift-sprint added). The owner keeps $15,950 of the modeled gains, or about $6,820 when every day is full; attach rate 10% to 30% keeps $3,360 of $8,400. Staff bonus pool cut from $300, which lost money, to $60. No grooming attach rate is published. Open: paw balm price ($10 against $5 found).
- Launched: marketing-automation-crm.
- referrals-word-of-mouth DEEPENED (referral-cards-and-physical-kits, first-visit-referral-moment, referral-program-90-day-rollout added). $20/$20 rewards leave a commission shop $6.11 behind on the first visit; start at $15/$15. Salon base net fell from $8,892 to $1,782. "16% more", "92% trust" and "83% willing" traced to a German bank, a 2011 Nielsen survey and financial-advice clients; none is from grooming.
- Launched: influencer-creator-ugc (it still uses the old $327 client value).
- sales-phone-scripts DEEPENED (objections trimmed from 16 to nine, call sheet moved to the top). $28,050 became $5,700 of contribution by December 31, open slots only and separate from booking-funnel. Oregon is one-party consent for phone calls; Michigan is treated as all-party. Doodle quote $150-$175 (survey goldendoodle average $167). Open: Illinois statute, Canada's privacy guidance; call-tracking-and-qa and front-desk-training still overlap 05.
- Launched: experimentation-testing.
- franchise-multi-location-marketing DEEPENED (advertising-obligations-before-signing added). A franchisee keeps about $28.36 a visit after a 7.5% royalty and brand fund, so the most to pay for a new client is about $71, not $86. Scenthound's required payments are about 13% of sales for an average shop and 17% in the bottom quarter. Bark & Mane rename confirmed. Open: read Items 6 and 11 in the filings; Scenthound's 5.5% local rule rests on a summary.
- Launched: organic-social-short-video.
- marketing-team-outsourcing-agencies DEEPENED (agency-interview-scorecard and agency-takeover-checklist added). A $1,000 monthly retainer needs about 7 extra kept clients a month to pay back within a year, about 11 at the $90 ceiling. All old CLV values in 01 have now been replaced in reviewed folders. Open: Upwork and Fiverr prices, Meta partner access, ICANN 60-day lock.
- Launched: creative-production-photo-video.
- creative-production-photo-video DEEPENED (no new file: 03 already covers the photo station, so it is linked). A $900 shoot needs 7 extra kept clients for the standard salon, 4 for mobile, 10 for home; a $2,400 program needs 17, not 13. Extra clients from better photos are an assumption. Open: equipment prices (sites blocked), Canva logo terms, Illinois minimum damages and minor consent.
- Launched: positioning-branding.
- experimentation-testing DEEPENED (no file added; tables recalculated, three sample sizes corrected). Testing is worth about $7,000 a year, or $2,000 in the first year after owner time, not $12,500. Break-even client loss on a $6 rise is 7.2%, not 11.8%. Holdouts are drawn at random by household; phone digits are a fallback; reminders are never held out. Open: ICE scores in the backlog look high; California Civil Code 51.6.
- Launched: pr-events (the last type).
- influencer-creator-ugc DEEPENED (no new file: 03 has the one-page agreement, so it is linked). A groom traded for a post costs a commission salon about $99 in an empty slot or $133 in a slot that would have sold, admin time included; aim for two new clients per trade. The old $327 client value is gone. Open: Collabstr paid averages, Canada's T4A threshold.
- ALIGNMENT started: customer-experience-service-recovery (from $735 a year, 60% margin and 8.7 visits to the standard salon). Next: reviews-reputation, competitive-analysis, consumer-psychology, local-listings, partnerships, content, retention, ai-search.
- organic-social-short-video DEEPENED (monthly-batch-filming added). The old $35,800 total ignored groomer pay and counted slots twice; it is gone. Five hours a month of social needs about 17 kept clients a year to pay back in a commission salon, and is not worth it for a full shop. Targets lowered: DM-to-booking 25-40%, new clients 1-4 a month (estimates). Open: TikTok giveaway and disclosure rules, Instagram promotion page.
- ALIGNMENT started: reviews-reputation.
- marketing-automation-crm DEEPENED (client-list-cleanup-afternoon, first-five-automations added). The $11,000-$43,000 a year was revenue before groomer pay and repeated gains modeled elsewhere; what belongs here is about -$700 to +$2,400 in year one, middle about $500. A spoken yes is not written consent for marketing texts. Open: Vagaro US prices, Make billing period, Gingr help pages; the cleanup formulas have not been tried on a real export.
- ALIGNMENT started: competitive-analysis.
- ALIGNED: reviews-reputation. A $95/month review tool needs about 8 extra kept clients a year (13 to repay inside 12 months), not 2-4. An assumed 15% lift returns 3.4 times its $940 cost, not "more than ten times"; if it only starts in July, year one does not cover the cost.
- ALIGNMENT started: local-listings-marketplaces-directories, consumer-psychology-buyer-behavior.
- ALIGNED: customer-experience (goodwill limit about $71 for a regular and $34 for a first-timer, on an assumed 30-point save lift; an $85 refund does not pay back in year one; money owed and injury care exempt), competitive-analysis (owner-groomer break-even on a 10% rise is 9.4% of grooms lost, not 16.7%; not matching a 15% cut keeps $12,400, not $15,600), partnerships (base case keeps $19,800 against $8,740 cost; low case loses about $1,900), ai-search ($366 revenue, $146 kept per client), content (keeps its owner-grooms model and says so; commission break-evens added), analytics comparison table.
- Supervisor item done: nick script no longer offers "he moved"; every nick page now says phone before pickup and links to 05's script. The offer to pay the vet needs the insurer's OK first. Same fix made in consumer-psychology (4 files) and client-communication. Recheck consumer-psychology after its alignment.
- pr-events DEEPENED (small-event-run-sheet added). Event returns were revenue with no owner time, groomer pay or would-have-come-anyway clients taken off. A lean nail clinic (hypothetical) costs $307, needs 3 added clients and nets about $104. Four unverifiable claims removed. Open: Cision figures come through BuzzStream.
- Grand-opening event now judged on contribution: 5 added clients, or 9 with owner time.
- READER TEST started: (1) solo mobile groomer with gaps in the week; (2) commission salon owner losing clients after a groomer left. To follow: home-based starter; two-location owner; fully booked solo owner.
- positioning-branding DEEPENED (positioning-workshop added; rename checklist in rebranding.md). Google treats most full renames as a new business, so the old "edit, never recreate" advice was unsafe. Untraceable premium, color and consistency statistics removed or rejected. All 44 types have now had round 1. Open: Florida fee, NDGAA terms, Fear Free logo rules.
- READER TEST: (3) fully booked solo owner started.
- ALIGNED: local-listings (free listings keep about $3,500, or $2,200 by December, not $15,600 of sales; "cost per kept client" there is now "cost per regular", ceiling $164 for the salon and $209 for mobile; a 20% fee on every booking costs $119 a year per regular, half of what a regular leaves).
- READER TEST: (4) home-based starter started.
- ALIGNED: consumer-psychology (half-lift about $18,000 revenue, 9.8% on $183,800, owner keeps $7,600; only inquiry conversion is counted there; break-even on a 10% rise 9.9%, was 16.7%).
- READER TEST finished, 5 of 5: Ohio mobile with empty weekdays; Pennsylvania salon after a groomer left; Ontario solo, full and underpriced; Texas bather starting at home; Colorado owner of two shops. All five built a plan, but had to open many files because nothing sorted pages by situation. Fixes:
  - New `_start-here.md`: situation table and plain-word glossary, linked from `_taxonomy.md`.
  - New pages: `offers-pricing-psychology/solo-full-and-underpriced.md`, `capacity-yield-management/mobile-empty-weekdays-30-days.md`, `launch-grand-opening-marketing/leaving-a-job-to-groom-at-home.md`, `franchise-multi-location-marketing/two-shops-one-full-one-half-empty.md`; new $500 section in `groomer-departure-client-retention.md`. These pages have not been reader-tested or independently reviewed.
  - One rule for price rises: the date of the VISIT decides the price, not the booking date. Six files said visits already booked keep the old price, whatever their date.
  - Texts that invite a new booking after a groomer leaves are marketing; two scripts treated them as service texts.
  - Pennsylvania row added to covenants. Texas covered in the leaving-a-job page. *Socko*, Texas 15.50/15.51 and the TWC personnel-file point come from search summaries (pages blocked or not opened); 12 Pa.C.S. 5302 was opened.
  - Smaller fixes: route-density "more than twice" is 1.8x; van limit $185 is $150; owner-van regular $936 is $308 after wage; chain contribution $34.51 assumes 48% commission ($32.58 at 50%); home pace gives about 36 regulars in a year, 60 needs three new clients every week.
- ORPHANS: the four 01 pages in `wiki-tools/reports/orphan-pages.txt` (06:21 build) now have links. A stricter count of my own finds about 90 standard angle pages (mistakes, fundamentals, examples) reached only from their overview; left as is, since adding links would not help a reader.
- `08-industry-data/_conflicts.md`, last three 01 lines: both 53% (APPA) lines now carry "survey of online volunteers; Census counted 38% in 2021" beside the figure (the comparison was already given just below each). `worked-models.md:19` was already right: it uses 76 cents a mile from July 1, 2026; 72.5 cents appears only in the note of what changed.
- INDEPENDENT CHECK of `_start-here.md`, the four situation pages, the departure plan and the Pennsylvania row started.
- INDEPENDENT CHECK finished: money tables recomputed correctly. Six must-fix defects corrected: unsafe "safe to serve" line and missing last-day step (leaving a job); agency notice timing (two shops); booth-renter warning and two texts lacking the consent caveat (departure plan); 240 hangers was unreachable, now 60 (mobile). Ten minor points also fixed. The fixes themselves were not re-reviewed.
- Sources: a reviewer opened Texas 15.50 and 15.51, the TWC personnel-file page, 12 Pa.C.S. 5302, and Ogletree and Littler on *Socko*, through a summarizing fetch tool. This replaces the "search summaries" note above. Still search-summary only: Texas courts applying the same test to client non-solicits; Pennsylvania's 2024 health-care act. The *Socko* opinion itself was blocked.
- RANDOM AUDIT started at the supervisor's request (03 found serious problems in 3 of 20). 25 of 877 pages drawn by script (seed 20261224), five read-only auditors, severity defined beforehand in `01-marketing-review-tools/random-audit-brief-01.md` (own version: the shared brief was not posted yet). Rule: more than 1 serious file in 25 means a whole-folder check for serious problems, then a fresh sample.
- RANDOM AUDIT, sample 1 (25 files): serious 3 (12%: core-automated-flows review gating; outbound-confirmation texts to opted-out clients, borderline; density-benchmarks "no ads" advice for a van with empty slots, borderline), moderate 7 (28%), minor 13 (52%), none 2 (8%). All serious and moderate findings fixed. Same faults found and fixed elsewhere: gating in retention playbook, trust-signals and staff-as-marketers; pixel on booking pages; session recording without a privacy warning (4 pages). Supervisor's patterns also fixed: a promise to pay the vet (service-recovery), refund before insurer agrees, puppy events without vaccine rules, unpaid working interviews. Over the 1-in-25 limit, so a whole-folder check for serious problems follows.
- WHOLE-FOLDER READ started (Part B of the shared `random-audit-brief.md`; own version `part-b-brief-01.md`). All 878 pages split into 13 packs, at most 5 readers at once: packs 1-5 running, 6-13 to follow. Readers propose exact replacements in JSON; this session checks and applies them. Then a fresh random 25 with a new seed.
- WHOLE-FOLDER READ: packs 5, 2 and 3 done (201 pages), 51 fixes applied on 39 pages: 23 clear, 28 borderline. Clear problems were on 16 of the 201 pages (8%). Main patterns: marketing texts with no consent or STOP line; review requests asking for specific content; offers of money after an injury before the insurer agrees; phone call placed before vet care. House rule set: waive a groom for a small nick only if the insurer has cleared it in advance.
- WHOLE-FOLDER READ: packs 1-9 done, 215 fixes applied (114 clear, 101 borderline). Clear problems were on 76 pages, any problem on 143 pages. Still being read: packs 10-13.
- DISCOUNT RULE changed (supervisor request, sums rechecked): regulars, members and prepaid packs get at most 5% off where groomers are on commission, 10% only for an owner who grooms and has empty slots. The example plan is now $63 a month (was $59) and every table built on it was recomputed. Vendor advice of 10-15% is kept as a citation and marked too deep.
- VET RULE tightened: no lunches, baskets, free grooms or staff discounts for vets or clinic staff, even if not tied to referrals (house rule, stricter than some state law).
- WHOLE-FOLDER READ FINISHED: all 13 packs, 878 pages. 338 fixes applied: 184 clear, 154 borderline. Clear serious problems were on 122 pages (14%); any clear or borderline problem on 219 pages (25%). By far the most common: marketing texts with no written-consent limit or STOP line. Others: money offered after an injury before the insurer agrees; owner phoned before vet care; gifts to vets or clinic staff; old prices kept on booked visits; public nail trims, puppies and shelter dogs with no vaccine check; price rises that ignore commission. New default: a missed prepaid or member visit costs the 50% fee, not the whole visit. Links after fixes: 17,308, 0 broken.
- RANDOM SAMPLE 2 drawn (25 of the 852 pages not in sample 1, seed 20261225), read by five agents that edited nothing.
- RANDOM SAMPLE 2 result (25 pages, after the whole-folder fixes): serious 0, moderate 16 (64%), minor only 7 (28%), none 2 (8%). Sample 1, before the fixes: serious 3 (12%, two of them borderline), moderate 7 (28%), minor 13 (52%), none 2 (8%). With 0 serious in 25, the true rate could still be as high as about 11% (95% limit). Moderate findings did not fall: they were mostly citations that did not support a figure, missing conditions and overstated precision, which the whole-folder read was not looking for. All 26 moderate findings and most minor ones fixed, and their patterns searched for in the whole folder.
- Seen outside 01, not edited: `03-pet-marketing/nextdoor-and-neighborhood-groups/nextdoor-business-page.md:103` says Nextdoor's Opportunity Alerts has no pet services, but its eligible list includes Pet Grooming; `03-pet-marketing/local-partnerships/revenue-impact.md:23` lists partner gifts (check the vet exception); `02-pet-grooming/staffing-compensation/tips-handling.md` says tips "cost the owner nothing in price", though the employer pays 7.65% payroll tax on them.

### 2026-12-24: safety pass under BEFORE-YOU-ACT.md
- **Pages matched to the project rules:** paid prepaid value never expires; no reward for speed; bite steps; written quotes held 30 days; safety questions before online booking; separate photo box for paid ads; nothing of value to vet clinics; first missed visit waived; `_start-here.md` links to the rules file.
- **Overviews and summaries:** 44 folders in 10 packs (each about 4 folders, read as summary extracts and compared with detail pages). 505 fixes: 39 A1, 405 A2, 61 B. Commonest A1s: marketing texts switched on without written consent; launch steps before permits and insurance; mail or ads with no stop point.
- **Independent audit, 25 random pages (seed 20261226, none sampled before), readers who edited nothing:** A1 on 1 page (punch card reward above the 5% cap, no injured or ill pet), A2 on 20 pages as worst grade, 1 clean. 75 findings, all fixed. Stop rule met on that scale. **Regraded later the same day** on the supervisor's stricter scale (a hurt, ill, old or matted pet that would not reach a vet, or a time given before the bite and health questions, is A1): these two pages also count as A1, making 3 of 25, so the audit would have failed. No full reread; two risks are being traced through the folder instead. The two: `sales-phone-scripts/mistakes.md` (offer times before health questions) and `churn-diagnosis.md` (48 hours for a complaint, injuries not split out).
- **Sizing note:** the earlier detail read used packs of about 60 to 80 pages, over the later 45-page limit. It was not repeated, because the audit seemed to meet the stop rule; on the later, stricter scale it did not (see below).
- **Money figures changed:** winter card $10 to $4, seasonal model now about $11,970; package cash held in full until each visit is done; stop-loss counts 3 x allowable cost for each client won.
- **Confirm later:** whether Florida still wants a newspaper notice before a business name is registered (the 2024 statute text says so; a search summary disagreed).

### 2026-12-24: two risks traced through the folder
- One agent per risk, all 44 folders, read-only; every fix checked before it went in. Backup of the pages before the edits is in the session scratchpad only.
- **Ill, hurt, old, distressed or matted pets:** 215 findings (50 A1, 165 A2) on 124 pages, A1 on 36. Includes hurt-pet messages in inbox and voicemail routines, no-show and cancellation replies, and symptom lists.
- **Booking and handling:** 298 findings (142 A1, 156 A2) on 154 pages, A1 on 90.
- **Together:** A1 on 108 pages of 877. 15 overlaps merged, 498 edits on 199 pages, then 10 more small gaps from a final word search. Links: 0 broken.
- **House wording:** new pet: bites, health, age, vaccines before a time. Regular: "Any change in health, or any bite, since last time?" before confirming. Greetings and auto-replies: "If your pet is hurt or unwell, call a vet now." Rebooking at pickup needs no extra question, because the next visit has its own.
- **Limit:** about 100 to 110 pages per risk were read whole; the rest by search. No new random audit was run afterwards, so the current error rate is not known.
- **Choice to confirm:** unheated air in a cage dryer only with a person watching; BEFORE-YOU-ACT rule 2 names only heated ones.

### 2026-12-24: safety block and final audit (closing entry)
- **Block:** the standard "Safety first" paragraph is on 598 of 877 pages, just before the first section. First pass 473; widened by 125 after the audit found that 6 of the 12 sampled pages without it needed it. The other 279 are law, data, sums, technical setup, or have little client contact.
- **Final audit:** 25 fresh pages (seed 20261227, none used before), three readers who edited nothing. **Rule not met.**
  - Final rule: A1 on **5 of 25** pages (7 findings), all five tagged as touching hurt or ill pets. 44 A2, 12 B, 2 C.
  - Earlier, wider rule: A1 on **16 of 25** pages.
  - A1 pages: `copywriting-persuasion/copy-formulas.md`, `copywriting-persuasion/metrics.md`, `email-sms-marketing/segmentation.md`, `lapsed-customer-reactivation/mistakes.md`, `route-density-neighborhood-marketing/territory-expansion.md`.
- **Fixed:** all 65 findings, then a sweep of the whole folder for the same patterns: 38 ready-made texts that named a time with no health or bite question, and 23 setup steps for text-backs, auto-replies and booking links with no vet line or questions.
- **Choice:** texts to regulars may name a time if the same text asks "Any change in health, or any bite, since last time?", and nothing is booked until it is answered. A strict reading of the block would ask first and offer the time in a second message.
- **Not measured:** no audit after these last fixes. Other pages probably still have gaps; the rates above are from before the fixes and the wider block.

## Handoff
**Copyable texts, 2026-12-24 (done by kg-ai-3 at the supervisor's request).** All 5,754 texts a script could list in 774 files were read one by one: 733 edits in 217 files, 286 A1 and 447 A2, matched to `../MASTER-SCRIPTS.md` and `../BEFORE-YOU-ACT.md`. This came after the final audit described below. No audit was done afterward, and unquoted instructions in plain paragraphs were not on the list. Log of every change: `copyable-text-read-04-and-01/` in the shared notes.

**Read first:** the final audit did not meet the finish rule (A1 on 5 of 25 pages). Its findings are fixed and swept, but the folder has not been measured since. Treat any script, text, form or automation as unsafe until it carries the vet line and the bite, health, age and vaccine questions itself. Block text: `safety-block-and-final-audit.md` in the shared notes; rules: `../BEFORE-YOU-ACT.md`.


UPDATED 2026-12-24. Planned work is finished: all 44 types reviewed once and aligned, five reader tests done and fixed, every page read whole for serious problems (338 fixes), two random samples audited. What remains is under "Round 2 checks" and "Needs a person". Last link check: 17,315 links, 0 broken. A source-by-source check of every page has not been done; the second sample suggests about 6 in 10 pages hold a moderate problem.

**Covered.** All 44 types have an overview and a full set of angle files. All 44 are marked `deepened` in `_taxonomy.md`.

**Thin.** Nothing is missing outright. The weakest points are listed under "Weak numbers" and "Round 2 checks".

**Tools.** The review brief and scripts are in the shared notes folder, `01-marketing-review-tools/`: `deepen.md` (binding brief for review agents), `verify.sh <type>`, `status.py <type> <status>`, `check_links.py`. Read `kg-marketing-notes.md` there too.

**How a review round works.** One background agent per type, at most 5 at once, no model override. When it reports: run `verify.sh`, set the status, log it here, check its revenue math yourself, then search every other 01 folder for the figures it corrected.

**Next steps, only if work resumes**
1. Work through "Round 2 checks".

**Decisions in force**
- Price rises: the visit date decides the price; 30 to 60 days' notice; anyone may move or cancel free.
- Standard example salon (assumptions, not benchmarks): $85 ticket, 55% of kept new clients become regulars, 7 first-year visits, $365.50 first-year revenue per kept new client, $33.89 contribution per visit at 50% commission. Other models align with it or say why not.
- Price rises in a 50% commission shop: the owner keeps about 43.5% of the increase.
- Mobile ticket $107 (2023 survey), not $130. Dog homes 38% (Census), 42.6% as the high case, never 53% in a calculation. About 4 professional grooms per dog per year.
- Marketing texts 10am-7pm, Monday-Saturday, no legal holidays. STOP to a marketing text ends all marketing texts and calls. Pennsylvania: a new inquiry needs the person's OK before follow-ups.
- Review requests never ask for specific content. Google descriptions carry no links, prices or offers.
- Membership price-change notice 15 to 20 days ahead in the US, at least 30 in British Columbia. Touch-up promise 7 days. Nothing of value to vets or clinic staff, referrals or not.
- Discounts for regulars, members and packs: at most 5% with commission groomers; 10% only for an owner who grooms and has empty slots. Example plan: $63 a month.
- A small nick: waive the groom only if the insurer has cleared it in advance. Injury order: care, vet if needed, client, insurer; no offer of money first.
- Missed prepaid or member visits: the 50% fee, not the whole visit.
- Holiday booking opens the last week of August to regulars and October 1 to all existing clients.
- Good recovery is modeled as loss avoided, not extra loyalty.

**Old client values.** All replaced. The old-to-new table is in the shared notes folder, `01-marketing-review-tools/clv-changes.md`.

**Models that differ from the standard salon on purpose (each says why)**
- retention: 5.5 visits averaged over all clients, 50% return. content: a solo owner at $75, with commission break-evens beside it. launch: a solo owner. booking-funnel and offers-pricing: 05's 42% margin.
- Pages describing a dog on a true 6-week schedule use 8.7 visits.
- Gains modeled in reviews, retention, analytics, website, content, email and booking all use the same open slots. Never add them together.

**`08-industry-data/_conflicts.md`, 01 rows.** Nothing left to correct: each listed line was fixed or checked. Two rows there need changing by the 08 session: `booking-funnel/revenue-impact.md` 53% is a call-answer rate, not dog ownership; Mailchimp's page is dated December 2026 but its data is from December 2023.

**Round 2 checks**
- Blocked or seen only in search summaries: Upwork, Fiverr, Collabstr, Vagaro US prices, Gingr help pages, SmallRig, Ulanzi and Neewer prices, TikTok giveaway rules.
- Try the client-list cleanup and win-back formulas on a real export.
- Franchise filings: read Items 6 and 11 directly.
- Offers: read the 2026 price-increase experiment in full; check Ohio's estimate rule.
- Website: run the schema example through Google's Rich Results Test. The 4-8% conversion target has no study behind it.
- Email: Constant Contact, Brevo, MoeGo and Mailchimp paid prices; carrier fees.
- Local SEO: exact category labels and chat options in a live groomer profile; CallRail prices.
- Legal: state cells marked "check locally"; Canada's CASL and CRTC detail; whether FL and TX vet-referral rules reach grooming.
- Library access needed: Keaveney; Nunes & Dreze; Burnham; East.

**Suggested next types or angles**
- Buying or selling an existing salon, including its client book; keeping clients when a groomer leaves; competing for groomers in the local labor market; website privacy and session-replay law; franchise ad-fund disclosures; breed mix by ZIP from dog-license data.
- Check 02, 03 and 05 first, since some may already be covered there.

**Weak numbers**
- Add-on attach rates, goodwill save rates, DM-to-booking rates and extra clients from photos, social or events: assumptions only.
- 15% review publish rate; clients per partner; booking lifts from website or content; first-visit return and churn; no-show rate: no reliable grooming source for any of them.
- Utilization thresholds and peak-pricing effects in grooming: working rules only.
- Many academic papers were read as abstracts only (listed in the log).

**Needs a person**
- Fear Free and NDGAA terms for using their names; an insurer or lawyer for injury wording; a lawyer for state rules marked "check locally"; Rover, Thumbtack, Angi and Bark prices that need an account; the Census website steps.

**Recheck dates.** YouTube ad thresholds after 2027-02-01; USPS after 2027-01-17; Fresha after 2027-01-01; Delaware privacy threshold and California SB 690 from 2027-01-01; ACS 2021-2025 when released (expected January 2027).
