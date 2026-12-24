# 04-ai — Taxonomy

AI as it applies to the other three domains: AI for marketing, AI for running a grooming business, AI for pet-industry marketing, plus cross-cutting knowledge (foundations, tools, prompts, workflows, economics, risk, outlook).

**Layout.** Three sub-area folders, each with one folder per knowledge type; cross-cutting types sit directly under `04-ai/`.

```
04-ai/
  _taxonomy.md  _progress.md
  ai-x-marketing/<type>/        AI applied to general marketing and growth (links to ../01-marketing)
  ai-x-pet-grooming/<type>/     AI applied to grooming operations (links to ../02-pet-grooming)
  ai-x-pet-marketing/<type>/    AI applied to pet-industry marketing (links to ../03-pet-marketing)
  <cross-cutting-type>/         foundations, tools, prompts, workflows, economics, risk, outlook
```

Every type folder has `_overview.md` plus one file per angle. Standard angles (used wherever they apply, in addition to the type-specific ones listed): `fundamentals`, `playbook` (step-by-step setup), `tools-and-vendors` (dated prices), `prompts-and-templates`, `by-business-type`, `numbers-and-benchmarks`, `mistakes-and-failure-modes`, `metrics`, `revenue-impact`.

**Status values:** `todo` → `in-progress` → `first-pass` → `deepened`. Priority P1 = most direct revenue impact for a grooming business, written first.

## A. `ai-x-marketing/` — AI for marketing

| # | Type slug | P | Scope | Type-specific angles | Status |
|---|---|---|---|---|---|
| A1 | `ai-search-and-aeo` | P1 | How ChatGPT, Gemini, Google AI Overviews / AI Mode, Perplexity, Copilot and voice assistants pick and recommend local businesses, and how to get recommended | how-each-engine-sources-local-answers; ranking-signals-and-citations; aeo-audit-checklist; content-and-schema-for-llms; llms-txt-and-crawler-access; tracking-ai-visibility; grooming-query-examples | deepened |
| A2 | `ai-review-management` | P1 | AI for getting more reviews, drafting responses, mining review text for insight | review-request-automation; response-prompts-by-scenario; negative-review-handling; review-mining-for-insights; platform-ai-features (Google, Yelp, Nextdoor); ftc-safe-practices | deepened |
| A3 | `ai-paid-ads` | P1 | AI-driven ad buying: Google Performance Max, AI Max for Search, Local Services Ads, Meta Advantage+, Nextdoor, AI creative generation | pmax-for-local-services; meta-advantage-plus; local-services-ads-and-ai; ai-ad-creative; budget-and-bidding-guardrails; conversion-tracking-for-ai-bidding; ad-account-audit-prompts | deepened |
| A4 | `ai-lead-capture-chat-and-dm` | P1 | AI chatbots and messaging agents on website, SMS, Instagram / Facebook DM, Google Business messaging substitutes, WhatsApp | website-chat; instagram-and-facebook-dm-automation; sms-text-back-agents; conversation-design-and-scripts; handoff-to-human; lead-qualification-for-grooming | deepened |
| A5 | `ai-crm-and-marketing-automation` | P1 | AI inside CRM, email and SMS platforms: send-time optimization, AI-written flows, lead scoring, journeys | email-ai-features; sms-ai-features; all-in-one-smb-crms (GoHighLevel, HubSpot, Keap, Podium, Birdeye); lifecycle-flows; deliverability-and-consent | first-pass |
| A6 | `generative-copywriting` | P1 | LLM-written marketing copy: website, GBP posts, ads, emails, texts, flyers, service menus | brand-voice-setup; copy-frameworks-with-ai; channel-by-channel-prompts; editing-ai-copy-to-sound-human; model-comparison-for-copy | first-pass |
| A7 | `ai-for-local-seo` | P1 | AI for Google Business Profile, local landing pages, keyword research, schema, citations, technical SEO for a small site | gbp-optimization-with-ai; service-and-location-pages; keyword-and-competitor-research; schema-markup-generation; scaled-content-risks; seo-tool-ai-features | first-pass |
| A8 | `generative-images-and-design` | P2 | AI image generation and design tools for flyers, social graphics, logos, signage, menus (Canva, Adobe Firefly / Express, ChatGPT images, Midjourney, Ideogram, Gemini) | tool-comparison; brand-kit-and-consistency; print-and-signage; photo-enhancement-and-background-removal; licensing-and-authenticity | first-pass |
| A9 | `ai-short-video` | P2 | AI for Reels / TikTok / Shorts: auto-editing, captions, hooks, repurposing, generative video (Veo, Sora, Runway, Kling), avatars and voiceover | editing-and-captioning-tools; hook-and-script-prompts; repurposing-pipeline; generative-video-models; platform-ai-labels | first-pass |
| A10 | `ai-social-media-management` | P2 | AI content calendars, caption writing, scheduling, comment / DM triage, social listening | content-calendar-system; scheduler-ai-features; community-management; batch-production-workflow; local-facebook-groups-and-nextdoor | first-pass |
| A11 | `ai-personalization-and-segmentation` | P2 | Using AI to segment a client list and tailor offers, timing and messages | rfm-and-behavioral-segments; llm-segmentation-from-a-csv; offer-matching; personalization-tokens-vs-generated-copy; small-list-limits | first-pass |
| A12 | `predictive-analytics-and-churn` | P2 | Predicting lapse, lifetime value, demand and best next action with small-business-sized data | churn-and-lapse-scoring; ltv-prediction; demand-forecasting; spreadsheet-and-llm-methods; when-data-is-too-small | first-pass |
| A13 | `ai-market-research` | P2 | AI for competitor scans, price benchmarking, customer research, survey analysis, local demand sizing, deep-research tools | competitor-and-price-scan; customer-interview-and-survey-analysis; deep-research-tools; location-and-demand-analysis; synthetic-personas-limits | first-pass |
| A14 | `agentic-marketing-workflows` | P2 | Autonomous / semi-autonomous agents that plan and run marketing tasks: growth agents, computer-use agents, multi-step automations | what-agents-can-do-today; agent-platforms; human-in-the-loop-design; example-agent-recipes; failure-modes-and-guardrails | first-pass |
| A15 | `ai-marketing-analytics-and-reporting` | P3 | AI for attribution, dashboards, weekly reports, asking questions of your own data | weekly-ai-report; ga4-and-gbp-insights-with-ai; call-tracking-and-conversation-intelligence; attribution-for-a-local-business; kpi-prompts | first-pass |
| A16 | `ai-website-and-conversion` | P3 | AI site builders, landing pages, booking-page conversion optimization, A/B copy testing | ai-site-builders; booking-page-conversion; landing-page-prompts; accessibility-and-speed; testing-with-low-traffic | first-pass |

## B. `ai-x-pet-grooming/` — AI for running a grooming business

| # | Type slug | P | Scope | Type-specific angles | Status |
|---|---|---|---|---|---|
| B1 | `ai-receptionist-and-phone` | P1 | AI voice agents that answer, book, reschedule and recover missed calls for groomers | missed-call-economics; vendor-comparison (grooming-native and general); call-flow-and-script-design; setup-playbook; grooming-edge-cases (matting, aggression, vaccines, quotes); voice-vs-text-back; measuring-recovered-revenue | deepened |
| B2 | `grooming-software-ai-features` | P1 | What AI actually ships inside grooming / pet-care software: MoeGo, Gingr, DaySmart Pet, Pawfinity, Groomer.io, PetLinx, 123Pet, Time To Pet, PetExec, Square, Vagaro and others | vendor-by-vendor-feature-matrix; moego-deep-dive; gingr-daysmart-pawfinity; general-booking-platforms (Square, Vagaro, Fresha, Acuity); pricing-and-ai-add-on-costs; selection-guide-by-business-type; switching-and-data-export | deepened |
| B3 | `ai-booking-and-scheduling` | P1 | AI and optimization for online booking, calendar fill, waitlists, appointment-length prediction, staff matching | smart-online-booking; appointment-duration-estimation; waitlist-and-gap-filling; groomer-dog-matching; overbooking-and-buffers; capacity-math | first-pass |
| B4 | `no-show-prediction-and-prevention` | P1 | Predicting and reducing no-shows and late cancels with reminders, deposits, risk scoring and backfill | no-show-economics; risk-scoring-methods; reminder-sequences; deposit-and-policy-automation; backfill-workflow | deepened |
| B5 | `mobile-route-optimization` | P1 | Route and territory optimization for mobile and house-call groomers | routing-fundamentals; tools (MoeGo smart scheduling, Route4Me, OptimoRoute, Routific, Google Maps limits); zone-day-scheduling; drive-time-economics; ai-assisted-territory-planning | first-pass |
| B6 | `ai-dynamic-pricing-and-quoting` | P1 | AI-assisted price setting, quoting by breed / coat / condition, peak pricing, annual price increases | pricing-analysis-prompts; instant-quote-tools; peak-and-off-peak-pricing; price-increase-modeling; fairness-and-customer-backlash | first-pass |
| B7 | `ai-client-communication-and-records` | P2 | AI for groom notes, voice-to-text records, report cards, pickup messages, client FAQs, complaint replies, translation | voice-notes-to-records; report-cards-and-post-groom-messages; difficult-conversation-scripts; multilingual-communication; client-faq-knowledge-base | first-pass |
| B8 | `computer-vision-coat-breed-style` | P2 | Computer vision for breed ID, coat condition and matting assessment, style previews, before / after capture, quality control | breed-and-size-identification; coat-and-matting-assessment; style-preview-and-consultation; before-after-automation; what-is-real-vs-hype | first-pass |
| B9 | `pet-health-and-skin-detection` | P2 | AI apps and devices that flag skin, ear, dental, weight and behavior issues; what a groomer may and may not say | consumer-ai-health-apps; groomer-scope-of-practice; wellness-check-upsell; vet-referral-workflow; liability | first-pass |
| B10 | `ai-staff-training-and-sops` | P2 | AI to write SOPs, train bathers and groomers, build quizzes, coach on breed standards, onboard front desk | sop-generation; custom-gpt-or-project-as-salon-brain; training-plans-and-quizzes; breed-standard-coaching-limits; safety-and-incident-procedures | first-pass |
| B11 | `ai-bookkeeping-and-back-office` | P2 | AI for bookkeeping, receipts, payroll and commission math, inventory, tax prep, vendor email, insurance paperwork | bookkeeping-tools; commission-and-payroll-math; inventory-and-retail-reordering; document-and-email-automation; monthly-close-with-ai | first-pass |
| B12 | `ai-hiring-and-staffing` | P3 | AI for writing job ads, screening, interview kits, scheduling staff, retention analysis in a groomer-shortage market | job-ad-and-sourcing; screening-and-interview-kits; staff-scheduling; compensation-modeling; legal-limits-on-ai-hiring | first-pass |
| B13 | `ai-multi-location-and-franchise-ops` | P3 | AI for chains: cross-location benchmarking, call-center agents, brand consistency, local marketing at scale | location-benchmarking; centralized-ai-contact-center; brand-governance; local-pages-at-scale; franchise-examples; weekly-table-for-2-to-5-shops; shared-calls-for-small-groups; central-person-cost | deepened |
| B14 | `ai-business-planning-and-finance` | P3 | Using AI as analyst: P&L review, break-even, expansion modeling, loan and lease analysis, pricing sheets | pnl-analysis-prompts; break-even-and-capacity-models; expansion-and-second-van-decision; lease-and-contract-review; kpi-dashboard-in-a-spreadsheet | first-pass |

## C. `ai-x-pet-marketing/` — AI for pet-industry marketing

| # | Type slug | P | Scope | Type-specific angles | Status |
|---|---|---|---|---|---|
| C1 | `ai-rebooking-and-winback` | P1 | AI-timed rebooking prompts, lapsed-client win-back, breed-specific cadence | rebooking-cadence-by-coat-type; winback-sequences; ai-timed-triggers; message-templates; revenue-model | deepened |
| C2 | `personalized-pet-owner-messaging` | P1 | Messages personalized by pet name, breed, coat, age, birthday, season and history | pet-profile-data-model; birthday-and-gotcha-day; seasonal-and-weather-triggers; breed-specific-content; tone-for-pet-parents | first-pass |
| C3 | `ai-pet-photo-and-video-content` | P1 | Before / after photos, AI enhancement, pet portraits, AI pet video trends, UGC, consent | before-after-capture-system; ai-enhancement-vs-authenticity; ai-pet-portraits-and-novelty-content; trend-formats; photo-consent-and-usage | first-pass |
| C4 | `ai-upsell-and-add-on-recommendations` | P2 | AI-suggested add-ons, packages, memberships and retail by breed, coat, season and history | recommendation-rules-by-breed-and-coat; membership-and-package-design; checkout-and-booking-upsells; retail-recommendations; scripts | first-pass |
| C5 | `ai-pet-lifecycle-marketing` | P2 | Marketing across the pet's life: new puppy, adolescent, adult, senior; new-mover and new-adopter acquisition | puppy-first-groom-funnel; senior-pet-care; new-adopter-and-new-mover-targeting; lifecycle-content-calendar; partner-referrals (vets, trainers, shelters, breeders) | first-pass |
| C6 | `ai-pet-owner-behavior-data` | P2 | What data says about how pet owners use AI and discover / choose services; data sources a groomer can use | pet-owner-ai-adoption-stats; how-owners-find-groomers; generational-differences; first-party-data-you-already-have; public-data-sources | first-pass |
| C7 | `pet-owner-trust-and-ai-acceptance` | P2 | How pet owners react to AI answering phones, AI images and AI advice; disclosure and tone that keep trust | consumer-attitudes; where-ai-helps-vs-hurts; disclosure-wording; humanizing-ai-touchpoints; complaint-recovery | first-pass |
| C8 | `big-players-ai` | P2 | What Chewy, PetSmart, Petco, Mars Petcare, Nestle Purina, Rover / Wag, Banfield / VCA, Petsense / Tractor Supply and franchise groomers do with AI, and what a small shop can copy | chewy; petsmart-and-petco; mars-and-purina; marketplaces-and-franchises; lessons-for-independents | first-pass |
| C9 | `pet-tech-ai-startups` | P2 | AI startups in pet care: grooming tech, vet AI scribes, pet health AI, smart collars, pet cameras, pet insurance AI, funding and trends | grooming-and-services-startups; vet-and-health-ai; wearables-and-devices; funding-and-market-map; partnership-opportunities | first-pass |
| C10 | `ai-loyalty-referral-and-community` | P3 | AI to run referral programs, loyalty tiers, local partnerships and community content | referral-program-automation; loyalty-and-membership-analytics; partner-outreach-with-ai; community-and-event-content | first-pass |

## D. Cross-cutting (directly under `04-ai/`)

| # | Type slug | P | Scope | Type-specific angles | Status |
|---|---|---|---|---|---|
| D1 | `foundations` | P1 | What AI is in plain language for an owner: LLMs, agents, voice AI, vision, what it can and cannot do, privacy basics, how to prompt | ai-in-plain-english; model-families-and-assistants; prompting-basics; context-and-memory (projects, custom GPTs, gems); limits-and-hallucination; glossary | first-pass |
| D2 | `tools-landscape` | P1 | Vendor map with dated prices across every category, plus recommended stacks | general-assistants (ChatGPT, Claude, Gemini, Copilot, Perplexity); marketing-tools; voice-and-chat-agents; automation-platforms (Zapier, Make, n8n); grooming-software; recommended-stacks-by-budget; vendor-evaluation-checklist | first-pass |
| D3 | `prompt-library` | P1 | Copy-paste prompts for groomers, organized by job to be done | setup-prompts (business profile, brand voice); marketing-prompts; client-communication-prompts; operations-prompts; finance-and-pricing-prompts; hiring-and-training-prompts; image-and-video-prompts | first-pass |
| D4 | `no-code-workflows` | P1 | Step-by-step automations a non-technical owner can build | missed-call-text-back; review-request-and-reply; rebooking-reminder; lead-form-to-booking; social-content-pipeline; weekly-report; before-after-photo-to-post; troubleshooting | deepened |
| D5 | `cost-and-roi` | P1 | What AI costs and how to calculate payback for a grooming business | cost-inventory; roi-formulas; worked-examples-by-business-type; payback-ranking-of-use-cases; hidden-costs; measurement-plan | first-pass |
| D6 | `risks-and-compliance` | P1 | Legal and brand risk: TCPA and AI voice / text, FCC rulings, state mini-TCPAs, FTC fake-review rule and endorsement guides, AI disclosure laws, call recording consent, privacy (CCPA and state laws), copyright, hallucination, brand risk | tcpa-and-ai-calls-texts; ftc-reviews-and-endorsements; ai-disclosure-laws-by-state; call-recording-consent; privacy-and-client-data; copyright-and-ai-content; hallucination-and-brand-risk; compliance-checklist | deepened |
| D7 | `adoption-roadmap` | P1 | What to adopt in what order: 30 / 60 / 90 day plans by business type and stage | first-week-quick-wins; roadmap-by-business-type; roadmap-by-stage; team-change-management; ai-policy-template | first-pass |
| D8 | `build-vs-buy` | P2 | When to use built-in software AI, off-the-shelf tools, no-code builds, freelancers / agencies or custom development | decision-framework; option-comparison; hiring-an-ai-agency-or-freelancer; vendor-lock-in-and-data-portability; total-cost-comparison | first-pass |
| D9 | `data-and-integrations` | P2 | Client-data hygiene, exports, APIs and integrations of grooming software, connecting tools (Zapier, MCP, webhooks) | data-you-need-to-capture; export-and-cleanup; grooming-software-apis-and-integrations; connecting-tools; backups-and-security | first-pass |
| D10 | `case-studies` | P2 | Documented examples of groomers, pet businesses and comparable local service SMBs using AI, with results | groomer-and-pet-business-cases; comparable-local-service-cases; vendor-claimed-results-and-how-to-read-them; failure-stories; first-hand-accounts; pattern-summary | first-pass |
| D11 | `trends-and-outlook` | P2 | Where AI is heading through 2027-2028 and what it means for groomers | state-of-ai-end-2026; smb-adoption-data; agentic-commerce-and-ai-booking; search-shift; regulation-outlook; what-to-watch | first-pass |
| D12 | `ai-growth-agent-opportunity` | P2 | Product opportunity analysis for an AI growth agent serving groomers | problem-and-jobs-to-be-done; market-size-and-segments; competitive-landscape; product-concept-and-mvp; integrations-and-distribution; pricing-and-unit-economics; risks-and-moats; go-to-market | first-pass |

## Types discovered later

(added during Phase 3)

| # | Type slug | P | Scope | Type-specific angles | Status |
|---|---|---|---|---|---|
| B15 | `ai-for-cat-grooming` (under `ai-x-pet-grooming/`) | P2 | AI for selling, booking and safely intaking cat grooms, a segment the dog-centred files skip | cat-intake-and-risk-screening; cat-booking-and-pricing; cat-owner-messaging-and-prompts; cat-marketing-and-search; revenue-impact; cat-call-and-chat-flow; cat-hour-versus-dog-hour; quiet-cat-block | deepened |
| D13 | `ai-in-canada` | P2 | What changes for a Canadian groomer: tools, CAD costs, consent law, French, data sources | tools-and-availability; casl-consent-workflows; quebec-and-french; canadian-market-data; cad-costs-and-roi; casl-records-and-list-cleanup | deepened |
| B16 | `ai-profit-from-a-full-book` (under `ai-x-pet-grooming/`) | P1 | Earning more when no slots are left: contribution per table hour, client mix, time, helpers, new-client intake | fundamentals; client-mix-scorecard; reprice-move-or-let-go; shorten-the-slot; helper-or-second-groomer; new-client-gate; by-business-type; mistakes-and-metrics | first-pass |
| B17 | `ai-seasonal-peak-planning` (under `ai-x-pet-grooming/`) | P1 | The AI jobs around the holiday rush, slow winter weeks, shedding season and weather | build-your-season-index; place-every-regular; holiday-phone-and-chat; fill-january-and-february; summer-and-weather; year-calendar; mistakes-and-metrics | first-pass |
| B18 | `ai-buying-or-selling-a-grooming-business` (under `ai-x-pet-grooming/`) | P2 | AI for sale preparation, due diligence, client-list handover and the first 180 days | prepare-to-sell; check-a-business-you-want-to-buy; take-over-a-client-list; first-180-days; mistakes-and-costs | first-pass |
