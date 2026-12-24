# 05-lead-conversion — Progress log

## Decisions made without asking (user asleep)

- Two sub-area folders: `general/` (Layer 1) and `pet-industry-specifics/` (Layer 2); type folders sit inside them.
- Frontmatter `domain: lead-conversion`; added an extra frontmatter key `layer: general | pet-industry-specifics`, and for Layer 2 a `builds_on:` list of Layer 1 paths.
- Angle file names are fixed in `_taxonomy.md` up front so both layers can be written in parallel and cross-link reliably.
- Added types beyond the brief: `booked-to-show-conversion`, `conversion-automation-and-ai` (Layer 1); `solo-groomer-hands-busy-problem`, `multi-location-grooming-lead-handling`, `grooming-lead-qualification-and-declines`, `grooming-booking-policies-at-first-contact` (Layer 2).

## Log

- 2026-12-24: Phase 1 done — `_taxonomy.md` written (24 Layer 1 types, 22 Layer 2 types).
- 2026-12-24: Phase 2 started — parallel subagents, 3–4 types each.
- 2026-12-24: 15 writer subagents launched in parallel (8 for Layer 1 in groups of 3 types, 7 for Layer 2). Shared writer brief: `_agent-brief.md`. All types set to `in-progress`.
- First pass done: `general/phone-call-handling`, `general/text-and-sms-conversion`, `general/chat-dm-and-gbp-messaging` (23 files, ~27,900 words). Phase 3 candidates from this writer: `whatsapp`, `marketplace-and-directory-messages`, `comments-to-dm` angles under chat/DM; `call-tracking-tools` angle. Unverified: Podium/Birdeye pricing (not published), SMS "45% response" stat (no primary source; flagged in file).
- First pass done: `general/first-time-offers-and-risk-reversal`, `general/trust-signals-at-decision-point`, `general/waitlists-and-full-book` (21 files, ~25,900 words). Phase 3 candidates: `second-visit-incentives` angle, `closing-to-new-clients` angle, tiered pricing by groomer seniority (Layer 2). Verify in Phase 3: Lewis 2006, Womply 2019, Hart 1988, FTC reviews-rule effective date (cited from search summaries only, flagged in files).
- First pass done: `pet-industry-specifics/vaccination-requirements-as-barrier`, `grooming-booking-policies-at-first-contact`, `grooming-lead-qualification-and-declines` (21 files, ~26,100 words). Phase 3 candidates: `by-business-type` angle for vaccines (mobile/home-based), `service-agreement-template` angle, new type `first-visit-disputes-and-recovery`. Unverified and flagged in files: NYC Health Code §161.15(e), Petco vaccine page (403; linked with caveat from search excerpt), Massachusetts rule.
- First pass done: `general/lead-sources-and-intent`, `general/speed-to-lead`, `general/missed-calls-and-after-hours` (23 files, ~27,200 words). Phase 3 candidates: `paid-lead-billing-rules` / LSA angle, `call-log-audit` angle, `speed-to-lead/mistakes`. Known inconsistency to reconcile in Phase 3: expected first-year value per new client is $410 here vs $625 in the phone/text files (both unsourced estimates). Unverified and flagged in files: HBR 2011 figures via secondary source (paywall), Velocify "391%", Drift 2017.
- First pass done: `general/online-booking-flow`, `general/website-and-landing-page-conversion`, `general/pricing-disclosure-and-quotes` (25 files, ~29,200 words). Phase 3 candidates: `abandoned-booking-recovery` angle, `google-business-profile-booking-and-call-buttons` angle, `price-change-and-requote-at-check-in` angle. No public data found on deposit effect on booking completion, request-vs-instant booking, or price-inquiry-to-booking rate (files give test methods and labelled estimates instead).
- First pass done: `general/funnel-leak-diagnosis`, `general/front-desk-training-and-accountability`, `general/ab-testing-booking-funnel` (22 files, ~26,800 words). Phase 3 candidates: `recorded-call-and-thread-audit` angle, `answering-service-and-va-management` angle, `seasonality-and-baselines` angle under funnel metrics, Layer 2 `grooming-test-backlog`. Sample-size tables in the testing files are the writer's own calculations (labelled). No independent study of coaching lift or receptionist bonus benchmarks found.
- First pass done: `general/objection-handling`, `general/follow-up-cadences`, `general/lead-nurture-and-reactivation` (23 files, ~31,200 words). Phase 3 candidates: `reason-codes-and-dispositions` angle (pipeline), `reply-handling-and-inbox-staffing` angle, `hold-a-slot-policy` angle, Layer 2 `pet-loss-and-sensitive-replies`. Third value-per-new-client assumption in use here ($574, vs $410 and $625 elsewhere) — reconcile in Phase 3. "80% need 5 follow-ups / 44% give up" stat documented as having no primary source.
- First pass done: `pet-industry-specifics/grooming-intake-before-quoting`, `grooming-price-ranges-that-convert`, `photo-based-quoting` (22 files, ~26,700 words). Phase 3 candidates: `groom-time-log` angle, `quoting-returning-and-lapsed-clients` angle, one owner file for matted-coat conversation and release wording (currently split across three types). Secondhand and flagged in files: Petco and Bark price figures (sites returned 403), Find My Kennel dataset. No published photo-quote benchmarks exist; all are labelled estimates.
- First pass done: `pet-industry-specifics/pet-owner-trust-and-safety-questions`, `first-groom-and-special-case-dogs`, `meet-and-greets-and-salon-tours` (22 files, ~27,300 words). Phase 3 candidates: `brachycephalic-and-medical-risk-dogs` angle, `video-tour-and-virtual-visits` angle, release-form wording owner (matted / senior / muzzle consent). Unverified and flagged in files: Bijou's Law status after 2019, California SB 969 final outcome, Fear Free groomer fee, NDGAA/IPG fees, AKC S.A.F.E. recertification cycle (sources conflict).
- First pass done: `pet-industry-specifics/grooming-software-lead-capture`, `grooming-funnel-benchmarks`, `groomer-dollar-math` (24 files, ~25,900 words). Phase 3 candidates: `request-to-book-approval-speed`, `reserve-with-google-for-groomers`, `capacity-constrained-conversion`, `new-vs-existing-call-mix`. Key gap: no independent grooming funnel study exists; all grooming funnel rates are labelled estimates. To confirm: MoeGo salon pricing (taken from llms.txt, not the pricing page). Dollar-math margins not yet reconciled with `02-pet-grooming/unit-economics`.
- First pass done: `general/lead-qualification-and-bad-fit`, `general/lead-tracking-crm-pipeline`, `general/funnel-metrics-and-benchmarks` (23 files, ~31,500 words). Phase 3 candidates: `feeding-booking-outcomes-back-to-ad-platforms` angle, `capacity-adjusted-funnel` angle, Layer 1 `lead-data-privacy-and-retention`. Unverified and flagged in files: CallRail missed-call rates by industry (403, not cited), Pipedrive/HighLevel/Podium prices, LocaliQ sample size. No published first-visit show rate or lead-to-booking rate for grooming.
- First pass done: `pet-industry-specifics/grooming-scripts-and-templates`, `solo-groomer-hands-busy-problem`, `multi-location-grooming-lead-handling` (21 files, ~33,200 words). Phase 3 candidates: new Layer 2 type `mobile-fleet-dispatch-and-booking`, `franchise-lead-ownership-and-consent` angle, `hiring-first-help` angle. Gap: no public detail on how any grooming chain routes calls (files say so); FetchDesk AI pricing unverified; no groomer-forum first-hand threads found.
- First pass done: `general/calling-texting-compliance`, `general/booked-to-show-conversion`, `general/conversion-automation-and-ai` (23 files, ~30,800 words). All 24 Layer 1 types now at first pass. Phase 3 candidates: `email-and-can-spam` angle, `rule-status-and-change-log` angle, `no-show-recovery-and-rebooking` angle, Layer 2 angle on cross-state texting exposure for chains. Compliance caveats (flagged in files): FCC/eCFR/CRTC primary pages blocked fetching, so several rules rest on law-firm alerts or the Cornell LII copy; state-law details for OK, VA, NJ, WA, GA and the Texas SB 140 exemption list are from summaries; TCPA damages figures and Facebook v. Duguid are from model knowledge.
- Mechanical audit after 13 of 15 writers: 342 files, ~435,000 words; no file under 600 words, none missing frontmatter or the closing section; only broken links are to `switcher-leads` files still being written.
- 2026-12-24: Phase 3 started — deepening agents launched for the candidate angles and new types listed above.
- First pass done: `pet-industry-specifics/breed-and-species-specific-leads`, `mobile-groomer-lead-conversion`, `lead-times-and-next-opening-problem` (23 files, ~29,500 words). Phase 3 candidates: Layer 2 `seasonal-and-holiday-demand-spikes`, `house-call-and-in-home-groomers` angle, `wait-time-vs-conversion-data` angle, cat-only positioning. Flagged in files: Rover doodle share (press release 403; from search excerpt), cat-groomer shortage (trade claim, no count), lead-time evidence is 2021–22 local news only, franchise operating figures not found.
- First pass done: `pet-industry-specifics/new-puppy-and-new-mover-triggers`, `first-visit-to-standing-appointment`, `price-shoppers-vs-quality-seekers`, `switcher-leads` (30 files, ~40,000 words). **All 46 types now at first pass.** Phase 3 candidates: `orphaned-client-leads`, `lapsed-home-groomer-leads`, `fearful-dog-step-up-plan` (one owner file), `first-visit-kpis`. Flagged in files: 2024 mover rate is secondhand (Census pages not reachable), no count of annual puppy acquisitions, no grooming rebook benchmark (hair-salon Zenoti data used as analogue), no quantified survey of why owners leave groomers.
- Phase 3 agents were stopped by a usage limit; an audit found no truncated files, two empty folders (removed) and links to never-written files (repointed). Surviving Phase 3 files added to their overviews.
- Added `lead-sources-and-intent/local-services-ads-leads`, `funnel-metrics-and-benchmarks/standard-assumptions`.
- **Correction:** the $625 first-year value in the phone, text and chat files counted the first visit twice. Corrected to $574 with every dependent figure recalculated (13 files). Two illustrative values remain ($410, $574) plus the canonical model ($365.50 kept / $322 booked), all explained in `standard-assumptions`.
- Added `grooming-software-lead-capture/request-to-book-approval-speed`, `waitlists-and-full-book/hold-a-slot-policy`, `booked-to-show-conversion/no-show-recovery-and-rebooking`. Flagged: athenahealth no-show attrition figure is from a search summary (403).
- Added types `matted-coat-conversation-and-release` and `first-visit-disputes-and-recovery`, and `first-groom-and-special-case-dogs/brachycephalic-and-medical-risk-dogs`; duplicate release wording in three older files trimmed to pointers. Differences from 02-pet-grooming to reconcile: brush-out cap (15 min here, 10 free / 30 stop there) and redo window (7 days for new clients here, 3 days there). Search-summary only: two UK heat-illness studies.
- Added 8 Layer 1 angles: `second-visit-incentives`, `closing-to-new-clients`, `call-tracking-tools`, `call-log-audit`, `speed-to-lead/mistakes`, `recorded-call-and-thread-audit`, `answering-service-and-va-management`, `reply-handling-and-inbox-staffing`. Cause codes C0-C9 now defined in the recorded-call audit. No controlled study of second-visit offers exists for salons or grooming.
- Added type `grooming-funnel-tests` and angles `groom-time-log`, `quoting-returning-and-lapsed-clients`, `reserve-with-google-for-groomers`, `capacity-constrained-conversion`, `new-vs-existing-call-mix`, `first-visit-show-rate-data`, `wait-time-vs-conversion-data`. Dollar-math margins reconciled with 02-pet-grooming (section in `groomer-dollar-math/fundamentals`).
- Review round started: source check of the Layer 2 folder.
- Compliance folder verified, mostly against primary text. Corrected: Georgia (2024 SB 73, voice calls only), Maryland damages, Washington consent rule, Virginia 10-year opt-out. Added `email-and-can-spam`, `lead-data-privacy-and-retention`, `by-business-type`, `rule-status-and-change-log`. Still unverified: Texas ch. 305 mobile-consent rule, Oklahoma later amendments, 10DLC blocking date, several state privacy thresholds.
- Texas ch. 302 and 305 read in the official statute text: ch. 305 claim resolved (covers only charged mobile calls, but § 305.053 allows state suits for federal TCPA violations), and the retail exemption tightened (goods must be on display and for sale continuously).
- Added types `mobile-fleet-dispatch-and-booking`, `seasonal-and-holiday-demand-spikes`, `cat-grooming-lead-conversion` and angles `franchise-lead-ownership-and-consent`, `hiring-first-help`, `tiered-groomer-pricing`, `house-call-and-in-home-groomers`. No public data found on holiday inquiry growth or holiday deposit practice.
- Added types `orphaned-client-leads`, `lapsed-home-groomer-leads`, `pet-loss-and-sensitive-replies` and angles `fearful-dog-step-up-plan`, `first-visit-kpis`, first-visit `by-business-type`, `by-source-of-dissatisfaction`, price-shopper `math`, `video-tour-and-virtual-visits`. Search-excerpt only: Gingr deceased-pet steps, Invidia v. DiFonzo.
- Source check of Layer 2 done (67 edits): e.g. MoeGo Ruff Life case (121 of 332 recovered), Find My Kennel shop count, state rabies count (38 + D.C.), Vagaro prices (were Canadian), Colorado covers mobile groomers. Removed several untraceable figures. Still unreachable: petco.com.
- Pennsylvania Act 47 of 2026 (read on the legislature's site; reported by kg-marketing) added. Domain-wide sending standard changed to: offers and follow-ups 10 a.m.-7 p.m. Mon-Sat, no legal holidays (same as 01-marketing); reminders 9 a.m.-8 p.m. New rule for cadences: ask permission to keep following up at first contact, because an inquiry alone does not cover later follow-up in Pennsylvania.
- Source check of the nine newest Layer 2 folders done (18 edits): remote-assistant pay raised to $24.34 an hour, Woofur senior policy, Gingr deceased-pet steps and brachycephalic trigger figures corrected; one dead class listing removed. Assistant cost then aligned across `solo-groomer-hands-busy-problem/`. Still unsourced: the $15-$17 dispatcher pay range.
- Added types `vet-clinic-and-sedation-referrals` and `partner-and-in-house-leads` (12 files). No state law found that is written specifically about groomers sedating pets; the files say do not sedate. No published conversion data for vet, boarding or groomer-swap leads, so those rates are marked estimates.
- Source check of Layer 1 done (42 files): confirmed most cited figures; removed Botphonic 23%-41%, Smith.ai "100% booking rate", the Hampton claim rate and the HBR company split; Velocify 391% now shown as the vendor's own chart. Still secondhand or unverified: HBR 2011 (paywalled), HubSpot form fields (404), Twilio $4.50/$15 fees, Thumbtack lead rules, Podium prices. Many pages were read as archived copies.
- Added angles `trainer-and-behaviour-referrals` and `second-pet-and-new-pet`; all search-excerpt labels in the vet and partner folders cleared by reading the pages (AVMA, New Jersey, Florida, RVC summary, Gallup, JAVMA abstract).
- Layer 2 edit pass done (89 files): worked examples recomputed on the canonical model (many old totals were 20-40% too high), conflicting house rules settled, cat/matting/decline overlaps cut. The settled rules now live in `grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md`. Not tightened line by line: question-bank-and-answers, review-risk, post-visit-follow-up.
- Fixed review gating: `post-visit-follow-up`, `first-visit-experience-checklist` and `review-risk` told owners to ask only happy clients for reviews, which Google bars. All now say ask every first-timer, in line with 01-marketing.
- Reader test: 30 owner questions, 17 answered well; the rest were conflicts, hard-to-find answers or thin spots, now being fixed. Quebec: Consumer Protection Act s. 13 read on LegisQuebec and a warning added wherever we give deposit or no-show wording. One rule each set for price rises, bite history, quote length and free fixes (see the house rules page). Added a section on a price rise after a quote.
- Tooling slip, fixed: an editor's one-time edit script overwrote the shared audit script and was rerun twice, repeating five insertions in `funnel-leak-diagnosis/` and `lead-tracking-crm-pipeline/`. All repeats removed and compared against backups; audit script rebuilt separately (455 files, 0 broken links).
- Aligned with `08-industry-data` key numbers: dog-owning homes 38% not 53% (mover-mail math recalculated: cost per client $82 to $120), no measured no-show rate exists, Bark prices labelled as having no method, bather and mobile prices cross-checked. Canonical model kept at $85 salon and $125 mobile after comparison; the check table is in `standard-assumptions.md`.
- Layer 1 edit pass, funnel half done (73 files): all examples now on the canonical model ($322 booked, $365.50 kept) or labelled; stage names, reason codes, show rate, follow-up days and the price-rise rule unified; solo setup cut to one hour; tracker opens with seven columns. Square, Jobber, Housecall Pro and Bigin prices re-read and correct. 23 of these files run over 1,500 words.
- Layer 1 edit pass, messaging half done (98 files): no old client values ($410, $509, $574) remain; follow-up, hours, reply targets, holds and deposits match the house rules; the lighter grooming follow-up track now comes first. Quebec pointer added to seven more template files and the no-show sequence. Longest files left whole because the content is unique.
- Second reader test (30 new questions, consistency check, 25 recomputed examples) and a last script pass on the pet layer started.
- Last script pass on the pet layer done (19 files): no client text or DM there is over 300 characters; promises an owner may not keep removed; permission and opt-out lines added. Four rule conflicts it found were settled (review link timing, mobile missed-visit charge, cat check-in day, same-groomer promise).
- Second reader test done: 10 of 30 new questions well answered, no arithmetic errors in 25 random examples. Weak area: the owner's own mistakes. Bite rule aligned in seven files (a bite that broke skin goes to a vet clinic). A writer is adding `our-mistake-scripts` and 14 short additions; an editor is aligning about 45 leftover lines with the house rules.
- Gaps from the second reader test filled: new `our-mistake-scripts` plus additions to 17 files. Service-dog vaccine answer checked on ADA.gov; both Zenoti links confirmed to carry the 72% first-rebook figure.
- Last rule alignment done: 125 lines in 77 files now match the house rules. Four rules on that page got practical exceptions (long dogs, late-day holds, same-day openings, the solo coat-due message). All 57 types moved to `deepened` (now 58).

## Final state (2026-12-24)

463 files, about 597,000 words, 58 types: 24 in `general/`, 34 in `pet-industry-specifics/`. No broken links. Every type has an overview and several angle files.

### What was covered

- **The whole path:** first inquiry, reply, quote, objection, booking, deposit, reminder, first visit, rebook. Scripts, templates and dollar examples throughout.
- **All four business types:** solo home-based, mobile, one salon, several locations.
- **One set of rules** on the [house rules page](pet-industry-specifics/grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md), and one dollar model in [standard assumptions](general/funnel-metrics-and-benchmarks/standard-assumptions.md).
- **Checks:** both layers edited, cited sources checked or labelled, two reader tests of 30 questions each, 25 random dollar examples recomputed with no errors. A third test and a retest followed; scores are under Handoff.

### What is thin

- **Grooming data.** Few public numbers exist for grooming show rates, booking rates or no-shows. Many figures come from salons, clinics or home services, or are marked as unsourced estimates. The $322 per booked client is a model, not a measurement.
- **Default rules.** Deposit size, hold length, follow-up count and price-error limits are judgment, not tested results.
- **Weak sources:** the 2011 HBR response-time study (read through secondary accounts), HubSpot form-field data (page gone), Twilio registration fees, Thumbtack lead rules, Podium prices, dispatcher pay.
- **Law:** Pennsylvania penalties and private lawsuits, New Jersey's official text, Oklahoma's amendments and two court opinions were not read. Quebec deposit advice rests on one law firm. A lawyer should check texting and deposit wording before use.
- **Service dogs:** whether a salon can insist on vaccines the law does not require is unanswered.
- **Length:** six files run over 2,000 words.

### Suggested next types

1. `real-grooming-funnel-data`: numbers collected from 10 to 20 groomers. It would replace the most estimates.
2. `groomer-interviews-and-call-recordings`: test the scripts on real calls, with consent.
3. `agency-and-vendor-management`: judging lead agencies and software on kept visits.
4. `canada-by-province`: deposit, texting and recording rules beyond Quebec and Ontario.
5. `printable-kits`: one page of rules, scripts and a tracker for each business type.

- After the final state above: the supervisor asked for a third reader test (20 failed questions plus 20 new). Also done: `revenue_lever` on the house rules page is now `capacity`; hairless row added to the coat interval table (AKC page read; 4 to 6 weeks, owned by the 02 maintenance schedule); eight orphan pages linked from sibling files.
- Third reader test (an agent that wrote none of it). The 20 questions that failed test 2: 0 well before the fixes, 16 after. Twenty new questions from less typical owners: 6 well, 11 thin, 3 missing. Four small conflicts and findability gaps fixed at once (vet-bill promise, home address, landlines, fleas). A writer is adding a type for renters, new buyers, clinics, franchisees, cat-only shops and owners returning from leave, plus sales tax wording. The failures get a retest after that.
- New type 34, `less-typical-grooming-businesses` (six files plus an overview), linked from six older overviews. Sales tax wording, the teenager-at-home rule and the 50-minute client added.
- Retest of the 18 questions not answered well in test 3: 13 well, 2 thin, 2 contradictory, 1 hard to find. All five fixed, along with smaller wording, tax and legal-source corrections.

## Handoff

### Reader test scores (questions answered well)

| Question set | Before fixes | After fixes |
|---|---|---|
| Test 2: 30 questions | 10 | not rerun as a set |
| The 20 that failed test 2, rerun in test 3 | 0 of 20 | 16 of 20 |
| 20 new questions from less typical owners (test 3) | 6 of 20 | see next row |
| The 18 not answered well in test 3, retested | 0 of 18 | 13 of 18 |
| **All 40 in test 3** | **22 of 40** | **35 of 40** |

- The readers were agents that did not write the files. No real groomer has tested any of this.
- The after score comes from questions we had already fixed for. The fairer guide to unseen questions is the first-try score on new ones: 10 of 30 in test 2 and 6 of 20 in test 3. Test 3 chose unusual owners on purpose.
- The last five (nicked ear, fleas, the 50-minute client, non-patients at a clinic, tax in Canada) were fixed after the retest and not tested again.

### Done in this round

- `revenue_lever` on the house rules page is `capacity`.
- Hairless breeds: 4 to 6 weeks with weekly home baths, linked to 02 as owner.
- Eight orphan pages linked from sibling files. The wiki needs a rebuild to show it.

### Added after the handoff

- Renter and referral-swap pages reworded so that no script has two separate businesses divide clients, areas or prices. The desk only passes on calls and messages for a renter asked for by name; the pet's owner always chooses. Files: `table-and-booth-renters`, `clinic-with-a-grooming-room`, `referral-network`, and three in `partner-and-in-house-leads`. The antitrust caution is general knowledge; a lawyer has not checked it.

### For other domains to fix

- **`02-pet-grooming/safety-animal-handling/incident-response-protocol.md`:** says to tell the owner about a minor nick at pickup, and that the salon pays the first vet visit. Here the rule is to call before pickup, and to use one payment line the insurer has approved.
- **`01-marketing/customer-experience-service-recovery/scripts-and-templates.md`:** its nick script blames the dog ("he moved") and promises to pay.
- **`02-pet-grooming/licensing-regulation/pesticide-flea-dip-and-drug-rules.md`:** flea-shampoo rules were researched for New York only. Many salons sell flea baths, so more states are worth checking.

### Needs a person

- A lawyer: texting consent, deposits, gift cards after a sale, renters' client lists, and the one-page referral agreement between groomers.
- A vet: the draft exam table in `clinic-with-a-grooming-room.md`.
- An insurer: the line about paying a vet bill.

### Best next step

Give the scripts to a few working groomers and collect their real booking and no-show numbers. More reader tests by agents will add less than that.
- Random audit started: 20 of 463 files drawn by script (seed 20261224), checked from scratch by four agents that edited none of them. Grades: A serious, B wrong but low harm, C cosmetic. The shared brief was not posted yet, so one was written to match the grades used in 03.
- 2026-12-24: **Random audit, sample 1 (20 files, seed 20261224), done.** Auditors graded 1 A, about 48 B, about 41 C. On review two B findings were regraded A (house-rules injury row; hard-panting dog treated as behavior), so **3 of 20 files had a serious problem**. All findings fixed or answered, and the same patterns searched for across the folder. Known serious patterns: flea bath with no legal check or owner OK; "call before pickup" for every injury; panting read as nerves. Because more than 1 in 20 failed, all other 443 files are now being read whole for serious problems, in eight batches of four agents at most (brief matches the shared `random-audit-brief.md`). A fresh random 20 follows.
- 2026-12-24, **handoff for the whole-folder pass (in progress).** Batches 1–5 of 8 are running (five agents, the supervisor's new limit); 6, 7 and 8 are still to launch. Lists, brief and a copy of the folder from before the pass: `/private/tmp/claude-501/s/821690224615/scratchpad/audit05/pass/` (`list1.txt`–`list8.txt`, `brief.md`, `before/`). After each batch: compare its files with `before/`, read a sample of the edits, and check from its log that every file was opened in full. Then draw a fresh 20 with a new seed, leaving out sample 1.
- Discounts for regulars checked across the folder (rule: 5% ceiling with commissioned groomers, 10% only for an owner who grooms and has empty slots). Two lines needed changing, both in `first-visit-to-standing-appointment/revenue-math.md`. First-time offers are a separate topic and were not changed.
- Batch 3 done and checked: 17 of 55 files had a serious problem, all fixed (31 files edited). Batch 6 launched.
- Batch 4 done and checked (every line in its log): 13 of 56 files had a serious problem, all fixed (39 files edited). Batch 7 launched; 8 still to launch.
- Batches 1 and 2 done and checked (every line in both logs): 15 of 56 and 19 of 54 files had a serious problem, all fixed (41 and 31 files edited). Batch 8 launched; 5, 6, 7 and 8 running.
- Batch 5 done and checked (97% of lines in its log): 12 of 54 files had a serious problem, all fixed (22 files edited). 6, 7 and 8 running.
- Batch 6 done and checked (every line in its log): 14 of 54 files had a serious problem, all fixed (29 files edited). 7 and 8 running.
- Batch 7 done and checked (every line in its log): 26 of 61 files had a serious problem, all fixed (53 files edited). 8 running; then the fresh random 20.
- 2026-12-24, new supervisor rules: grade serious as A1 (likely harm, broken law, or about $500+) or A2 (missing condition, milder). After batch 8: a summary pass (overviews, tables, closing steps against the detail files; brief `pass/brief2.md`, extracts by `pass/extract.py`), then a fresh random 20 by agents who did not edit. Stop if at most 1 file has an A1 and none concerns an injured or ill pet; otherwise one more full read in batches of 45 files or fewer. `BEFORE-YOU-ACT.md` overrides every page. House rules now cap a kept fee at half the visit price.
- Batch 8 done and checked (every line in its log): 22 of 53 files had a serious problem, all fixed (41 files edited). **Whole-folder pass complete: 443 files read, 138 (31%) had a serious problem (not split into A1/A2: the split came later).** By batch: 15/56, 19/54, 17/55, 13/56, 12/54, 14/54, 26/61, 22/53. Summary pass launched next.
- Summary pass: groups 1-5 of 10 running (extracts and a before copy in `pass/sum/`); 6-10 to launch as slots free up.
- `BEFORE-YOU-ACT.md` grew to 35 rules (06:49). No-show fee changed across this folder from $30 to: waive the first, then half the price, a person checks each charge. A deposit is moved to a new date once, then kept. Summary group 1 done: 2 files A1, 20 A2, fixed. Groups 2-6 running, 7-10 to launch.
- Summary groups 1, 3, 4, 5 done and sampled (A1 files: 2, 13, 11, 12; mostly first-contact scripts offering a time before the bite, health, age and vaccine questions). 2, 6, 7, 8, 9 running; 10 to launch.
- Summary group 2 done and sampled with group 3 (9 files A1). Group 10 launched; 6-10 running. When all are in: sample them, run `audit.py`, then draw the fresh 20.
- Summary group 6 done and sampled (4 files A1).
- Summary group 9 done and sampled (21 files A1, nearly all a time offered before the safety questions).
- Summary group 7 done (about 19 files A1). Now running: groups 8 and 10, plus one agent judging 157 script lines that offer a time with no safety question near by (`pass/offer.py`, `offer.txt`).
- Summary group 8 done (24 files A1).
- Summary group 10 done (about 27 files A1). **Summary pass complete, all 10 groups.** Left: the 157-line script check, then structure check, then the fresh random 20.
- Script check done: 157 lines judged, about 56 real, fixed in 30 files. Structure check clean. Fresh random 20 drawn (seed 20261225, `audit05/sample2.txt`), brief `audit05/brief-fresh.md`; four auditors, five files each.
- Fresh audit, 3 of 4 reports in: misses the stop rule (hurt-pet lines in voicemail greetings, matted clipping and stress signs in the fearful-dog plan; AI call recording). **Second full read started**: 11 lists of 39-45 files (`pass/two/l1..l11.txt`), brief `pass/brief-two.md`, audit findings `pass/two/findings.md` (batch owners fix them). Lists 1, 2, 5, 6 launched; 3, 4, 7, 8, 10 wait for the last audit report. Then a third fresh random 20.
- **Fresh sample 2 (seed 20261225), 20 files, auditors who edited nothing.** Auditors' own grades: A1 1 (borderline), A2 37, B 85, C 33. My stricter grades: **A1 in 3 files (15%)**, 2 of them about a hurt or ill pet (`voicemail-and-auto-replies` promises a callback with no vet line; `fearful-dog-step-up-plan` clips matted dogs on calmness alone and treats every stress sign as nerves; `conversion-automation-and-ai/fundamentals` leaves out the recording notice). Worst grade A1 3 files, A2 12, B 5. 50 sources opened: 44 matched, 6 stretched or misstated. Sums right, several logic errors. **Stop rule not met: second full read running.**
- Second read, batch 1 done: 1 file A1, 21 A2, fixed. Batches 2, 3, 5, 7, 8 running; 4, 6, 9, 10, 11 to launch (`bash pass/rev2.sh <n>` shows a batch's edits).
- Second read, batch 5 done: 3 files A1 (all hurt or ill pet), 17 A2, fixed. Batch 4 launched.
- Second read, batch 3 done: 3 files A1, about 15 A2, fixed. Batch 6 launched. After all batches: sweep 'check back with you by text' (one yes stretched to a series) and 'I'll text you first'.
- Second read, batch 8 done: 3 files A1 (all hurt or ill pet), about 45 A2 fixes in 37 files. Batch 9 launched.
- **New supervisor rules (2026-12-24, during the second read):** (1) A1 = also any hurt, ill, old or badly matted pet that would not reach a vet, or a time given before the bite and health questions. (2) After batch 11 and before the final sample: two focused agents, each following one risk through every script, form and closing step: (a) ill or hurt pets, (b) booking and handling safety. Then draw the 20. (3) `BEFORE-YOU-ACT.md` changed again, including telling callers about recording and AI.
- Second read, batch 2 done (150 edits, 42 of 45 files): 2 borderline A1 it counted as A2, about 68 A2. Batches 1, 2, 3, 5 and 8 were graded before the wider A1 rule, so their A1 counts (1, 0, 3, 3, 3) are too low by today's grade; all were fixed. Batch 10 launched; 4, 6, 7, 9 running; 11 to launch.
- Second read, batch 7 done: 2 files with borderline A1 (five points), about 30 A2, 33 files edited; house rules sheet gained matted-coat, bite-to-person and regular-client rows. Batch 11 launched (last); 4, 6, 9, 10 running.
- Focused passes prepared: brief `pass/focus.md`, extract `pass/focusx.py` (rerun it after batch 11; six parts in `pass/focus/`). Four agents: risk A parts 1-3 and 4-6, risk B parts 1-3 and 4-6.
- Second read, batch 4 done: 1 file A1 (pet-loss bot rule left the owner of a live injured pet in silence), about 40 A2 in 24 files, 37 edited. Left: 6, 9, 10, 11 running.
- Second read, batch 6 done: 5 files borderline A1, about 45 A2 in 28 files, 33 edited. Left: 9, 10, 11 running.
- Second read, batch 9 done: 3 files borderline A1 (matted clips mid-visit; automated texts), about 35 A2 in 22 files, 32 edited. Left: 10, 11 running.
- Second read, batch 10 done (first batch on the wider A1 rule): 21 of 42 files A1, 25 with A2, 39 edited. Only 11 running.
- Second read, batch 11 done: 29 of 39 files A1 by the wider rule, 36 edited. **Second full read complete (463 files).** Focused passes launching: risk A and B, two agents each (parts 1-3, 4-6); copy before them in `pass/focus_before/`.
- Focused passes running (four agents). Permission line 'check back with you by text' changed to 'text you a few times' in 23 files. Next: sample the four, `audit.py`, then `draw.py 20261226 20 sample1.txt sample2.txt` > `sample3.txt`, brief `audit05/brief-final.md` (wider A1 rule), four new auditors.
- Focused passes: 3 of 4 in. Risk A parts 1-3: 5 A1, 13 A2. Risk A parts 4-6: 5 A1 (2 borderline) in 6 files, 14 A2. Risk B parts 1-3: 1 A1, 10 files A2. All fixed. Risk B parts 4-6 running.
- All 4 focused passes done; risk B parts 4-6: 0 A1, 14 A2 in 10 files. Now adding seizure to emergency lists and 'hurt pet first' to newest-first routines, then audit.py and final sample.
- Seizure added to 36 emergency lines; hurt pet first in 6 reply-order pages. Final sample drawn (seed 20261226, `audit05/sample3.txt`, parts s3part_aa..ad), four auditors running. No edits to those 20 until all report. Stop if at most 1 file has an A1 and none is [PET].
- **Final sample 3 (seed 20261226, wider A1 rule): 11 of 20 files A1 (3 borderline), 10 of them about a hurt, ill or matted pet; 15 A1, 21 A2, 58 B, 29 C findings. Stop rule not met.** Not comparable with samples 1 and 2 (stricter grade). Cause: summary pages, targets and staff steps name a script or a booking without its safety condition. Next: auditors fix their own files; put one short safety rule at the top of every page that answers, books, prices or handles; sweep unattended messages one by one; fresh 20 by new agents.
- Safety rule box added before the first section (script `audit05/box.py`, copy before it in `audit05/snapshot3/`); law, data and sums pages and pet-loss skipped. Auditors now fixing their own 20 files.
- Unattended-message sweep (`audit05/unatt.py`): 69 lines judged, 8 fixed. Then fresh sample 4 (new seed, exclude samples 1-3), brief-final.md, four new auditors.
- Sample 3 files fixed (3 of 4 auditors in). Sample 4 drawn (seed 20261227, `audit05/sample4.txt`, parts s4part_aa..ad), same brief-final.md. No edits to those 20 until all report.
- All 20 files of sample 3 fixed (every A1, A2 and B). Four new auditors reading sample 4.
- Supervisor: sample 4 is the FINAL one. Report two rates (Final and Wide, `audit05/two-grades.md`; rule in the shared note `safety-block-and-final-audit.md`). Then fix findings, sweep for the pattern, update this handoff and stop, whatever the rate.
- Final sample, 3 of 4 reports in: Final grading 5 of 15 files A1, Wide 11 of 15. Finish line not met. Pattern: copy-ready scripts that offer a time with the safety questions only in a rule above. Sweep list built by `audit05/blocks.py` -> blocks.json.
- **FINAL SAMPLE 4 (seed 20261227, four auditors who edited nothing): Final grading 7 of 20 files A1 (35%), 4 about a hurt, ill or matted pet; Wide grading 15 of 20 (75%), 13 about a pet. Finish line NOT met.** Findings, Final: 14 A1, 38 A2, 53 B, 34 C; Wide: 45 A1, 7 A2. Sample 3 on Wide was 11 of 20. The auditors marked many calls unsure; on my stricter reading of "leaves the page" Final is 11 of 20 (adds photo-based-quoting/fundamentals, objection-handling/_overview, ranges-and-starting-at, ai-receptionist-evaluation).
- Now: the four auditors fix their files and sweep 304 copy-ready scripts (`audit05/sweep.md`, sweep_a..d.txt; copy before in `audit05/snapshot4/`). Then a sweep of cards and quick replies, structure check, stop.
- Fixers a, b, d done (40-48 of 76 scripts each changed). Table scripts, objections bank and print-this-card lines fixed by `audit05/tables.py`; pages it printed as BUSY wait for fixer c.

## Final handoff (2026-12-24): safety work finished, stopped on the supervisor's rule

**Finish line (at most 1 A1 file, none about a hurt or ill pet): NOT met.** Structure check clean: 463 files, 58 types.

| Fresh random 20, auditors who edited nothing | Grading | Files with an A1 | About a hurt, ill or matted pet |
|---|---|---|---|
| Sample 1, before | old "A" | 3 (15%) | not recorded |
| Sample 2, after the first full read | stricter A1 | 3 (15%) | 2 |
| Sample 3, after the second read and focused passes | Wide | 11 (55%) | 10 |
| Sample 4, final, with the safety rule on the pages | Wide | 15 (75%) | 13 |
| Sample 4, final | Final | **7 (35%)**; 11 (55%) on my stricter reading of "leaves the page" | 4; 7 on my reading |

Only the two Wide rows can be compared, and 11 v 15 of 20 is within chance. These rates describe the pages BEFORE the last fixes. Nothing was measured after them.

**Fixed after sample 4:** all its A1, A2 and B findings; 304 copy-ready scripts judged, 183 changed; objections bank text answers (24 rows); about 15 table scripts; 27 "print this card" lines now say to print the safety rule on the same sheet; decline messages and daily checks. Vendor facts corrected (MoeGo auto-accept, Vagaro pet profiles, Time To Pet grooming, SimpleTexting photo messages).

**Known leftovers:** some files over 2,000 words; most C items; some example weekdays do not match 2026; the scripts are longer than before and untested on real callers; no lawyer, vet or insurer has read any of this. AVMA quote in the vet-referred playbook and the HBR "within the hour" claim could not be opened.

**For folder 01:** `marketing-automation-crm/booking-software-as-crm.md` line 56 (says no pet record found for Vagaro) and `booking-funnel/tools-and-vendors.md` line 53.

**If more is wanted:** test scripts and automatic messages first, page by page, on the Final grading; do not do another general read.

## Every copyable text, 2026-12-24 (done by the kg-industry-data session, at the supervisor's request)

- A script listed every quoted, boxed, table, checklist and list text, plus plain paragraphs that tell the reader what to say, send, offer or book: 6,480 entries in 458 files. Eleven agents (five at a time) and the kg-industry-data session read every entry and asked what goes wrong if it goes out alone.

| | A1 | A2 |
|---|---|---|
| Readers, 12 batches | 330 | 453 |
| Second look and two folder-wide sweeps | 78 | 124 |
| **Total fixes** | **408** | **577** |

- 205 files changed, about 920 lines. Some lines were fixed twice, so the fix counts are higher than the line count.
- Commonest A1s: inquiry replies, call-backs and saved replies with no "call your vet now"; a time, hold or YES before a person reads the answers; "Then I'll send you two times" whatever the answers (74 places, now "If that's all clear"); mats priced or clipped before asking about sores; missed-visit texts that pushed a new date or money the same day.
- Rules changed, because they disagreed with `BEFORE-YOU-ACT.md` or `MASTER-SCRIPTS.md`: no slot is held while an owner asks a vet; a puppy gets a target date and is booked once her vet agrees; vaccines out of date or unsure means no time until a named person has seen the proof (an owner who says they are current can still book, with a photo two days before).
- In `objection-handling/scripts-bank.md`, phone answers now carry the question step in the answer itself, not only in the column header.
- This was a repair, not an audit. It does not change the final sample result above. The scripts are longer again and nobody has tested them on real callers. No lawyer, vet or insurer has read them.
- Not changed: public review replies with no vet line (the owner phones first), and `wiki/`, which may need rebuilding from these pages.
- Fix logs and tools: `copyable-text-read-05/` in the shared notes folder.

