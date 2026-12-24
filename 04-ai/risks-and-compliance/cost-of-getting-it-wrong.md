---
title: What compliance is worth - exposure math, common mistakes and priorities by business type
domain: ai
type: risks-and-compliance
angle: cost-of-getting-it-wrong
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [_overview.md, compliance-checklist.md, tcpa-and-ai-calls-texts.md, ftc-reviews-and-endorsements.md, call-recording-consent.md, hallucination-and-brand-risk.md, privacy-and-client-data.md, ../cost-and-roi/, ../adoption-roadmap/, ../ai-x-pet-grooming/ai-multi-location-and-franchise-ops/, ../../02-pet-grooming/no-shows-deposits/cost-of-no-shows-math.md, ../../01-marketing/email-sms-marketing/fundamentals.md]
sourcing: mixed
last_updated: 2026-12-24
---

# What compliance is worth

General information, not legal advice. This file merges three standard angles: revenue impact, mistakes and failure modes, and priorities by business type. Dollar figures are either statutory amounts with a source, or worked examples with the assumptions stated. Actual outcomes in any dispute depend on facts, and most small businesses are never sued; the point is to compare a small fixed cost with a large unlikely one.

## Statutory numbers to know

| Rule | Amount | Source |
|---|---|---|
| TCPA, per call or text | $500, up to $1,500 if willful | [47 U.S.C. § 227](https://www.law.cornell.edu/uscode/text/47/227) |
| Florida and Oklahoma telemarketing laws, per violation | $500 and up | [Manatt](https://www.manatt.com/insights/newsletters/tcpa-connect/what-you-need-to-know-about-washingtons-and-oklah) |
| Texas, per text (cited risk figure) | up to $5,000 | Katten commentary surfaced in research, [article](https://katten.com/insights/articles/texas-mini-tcpa-expands-to-include-text-messages) (not read in full) |
| FTC reviews rule, per violation | up to $53,088 | [Arnold & Porter](https://www.arnoldporter.com/en/perspectives/blogs/consumer-products-and-retail-navigator/2026/01/ftc-warning-letters-over-consumer-review-rule) |
| California recording law, per violation | $5,000 | Penal Code § 637.2 (model knowledge) |
| Colorado AI law from Jan 1, 2027, per violation | up to $20,000, Attorney General only; enforcement paused by court order | [Arnold & Porter](https://www.arnoldporter.com/en/perspectives/advisories/2026/07/colorado-narrows-its-ai-law-but-the-ftc-says-thats-not-enough); [status and sources](../ai-x-pet-grooming/ai-hiring-and-staffing/legal-limits-on-ai-hiring.md) |
| NYC Local Law 144 (AI hiring tools) | up to $500 for a first violation, then $500 to $1,500 each | [status and sources](../ai-x-pet-grooming/ai-hiring-and-staffing/legal-limits-on-ai-hiring.md) |
| New York synthetic-performer ad law (§ 396-b), per violation | $1,000 first, $5,000 each later one | [ai-disclosure-laws-by-state.md](ai-disclosure-laws-by-state.md) |
| Oregon companion-chatbot law, per violation | $1,000 (not aimed at booking bots) | [Orrick](https://www.orrick.com/en/Insights/2026/04/2026-State-Chatbot-Laws-Key-Provisions-and-Regulatory-Trends) |

## Worked examples

**1. The unconsented blast.** A salon uploads 600 past clients into a new AI texting tool and sends two "we miss you" offers.
- Texts sent: 600 x 2 = 1,200
- Statutory exposure at $500: 1,200 x $500 = $600,000
- What the campaign might produce: 600 clients x 5% rebook = 30 grooms, $2,400 in sales, about $1,020 kept at $34 a groom (response rate is an unsourced estimate)
- The same campaign to the 350 clients with opt-in on file: 17.5 grooms, $1,400 in sales, about $600 kept, with little exposure if opt-outs and hours are respected.
The compliant version gives up about $420 of one-time contribution to remove a six-figure tail risk, and the gap closes as the opt-in rate rises.

**2. The review bribe.** "5 stars = $10 off" produces 40 reviews in a month.
- Discount cost: 40 x $10 = $400
- Exposure: each incentivized review is a potential violation at up to $53,088; the practical risk for a small shop is a warning letter, a platform wiping the reviews, or a competitor's complaint.
- Compliant alternative: ask all 300 monthly clients with no reward. At a 10% response rate (assumption) that is 30 reviews for $0.

**3. The unannounced recording.** An AI receptionist handles 400 calls a month with no recording notice; 5% of callers are in California or another all-party state.
- Calls at issue per month: 400 x 5% = 20
- California statutory figure: 20 x $5,000 = $100,000 per month of theoretical exposure
- Fix: one sentence in the greeting. Cost: $0 and about 6 seconds of each call.

**4. The hallucinated quote.** The bot quotes a flat $65 for doodles. Ten matted doodles a month arrive expecting $65 when the right price averages $110.
- If you honor the quote: 10 x ($110 - $65) = $450 a month, $5,400 a year
- If you do not: some of those ten leave a review instead.
- Fix: ranges plus the check-in disclaimer.

**5. The lost regular.** A deceased-pet win-back text, or an argumentative bot, ends one relationship.
- Client value: 9 grooms a year x $90 = $810 a year in sales; over a 4-year remaining relationship, $3,240, of which a commission salon keeps about $1,400 (assumptions stated)
- Plus the referral that does not happen.

**6. What compliance costs.**

| Item | Cost |
|---|---|
| Owner time for the full checklist | About 4 to 6 hours once, 20 minutes a quarter (unsourced estimate) |
| 10DLC registration | Roughly $4.50 to $46 one-time plus $2 to $10 a month per campaign, varies by provider ([Telnyx fee page](https://support.telnyx.com/en/articles/5634625), Dec 2026) |
| Business-tier AI assistant instead of free personal accounts | Tens of dollars per user per month; see [../tools-landscape/](../tools-landscape/) |
| One-hour lawyer review of consent wording and greeting | $250 to $500 (unsourced estimate; varies by market) |
| Revenue given up by texting only opted-in clients | Shrinks as you collect consent at every booking |

Total first-year cost for a single-location shop is on the order of a few hundred dollars and a day of the owner's time (unsourced estimate). Any one of examples 1 to 5 costs more.

## The ten most common mistakes

1. Importing the full client list into a new SMS or AI tool and messaging everyone.
2. Treating "they gave me their number" as consent for promotions. It covers appointment messages only.
3. An automation that fires by server time and texts East Coast clients at 6 am, or texts on the edge of an 8 pm state cutoff.
4. Ignoring STOP sent to a different number, said aloud at the counter, or written in a reply like "please stop".
5. Buying an AI receptionist and leaving the vendor's default greeting, which often has no recording notice.
6. Naming the bot "Jessica" with no AI disclosure.
7. Turning on the reputation tool's "send unhappy clients to private feedback" switch.
8. Letting staff use personal free AI accounts with the client export.
9. Using AI to "improve" the groom in an after photo.
10. Launching a bot without the red-team test in [hallucination-and-brand-risk.md](hallucination-and-brand-risk.md), then not reading transcripts.

## Priorities by business type

| Type | Biggest exposure | Do first | Notes |
|---|---|---|---|
| **Home-based solo** | Texting from a personal phone and an app with no consent records; family and friends writing reviews | Consent box on the booking form; move texting into grooming software with opt-out handling; remove insider reviews | Sole-proprietor 10DLC registration is cheap. You are personally liable if you have no LLC, which is one more reason to be careful (model knowledge) |
| **Mobile / house-call** | Home-access data (gate codes, "key under mat") leaking through AI tools or text threads; clients across a state line; route-day texts sent early in the morning | Red-tier data rule; follow the stricter neighboring state's quiet hours; "on my way" texts are informational, keep offers out of them | Photos at the client's home need the release |
| **Independent salon** | Volume: hundreds of calls recorded and thousands of texts a month; staff access; review practices | Greeting with AI and recording notice; separate reminder and promo opt-outs; staff AI rule signed | This is where an afternoon on the checklist pays most |
| **Multi-location / franchise** | Different states under one script; crossing privacy-law thresholds as a group; inconsistent franchisee practices attributed to the brand; AI used in hiring | Run the strictest-state standard everywhere (marketing texts 10 am-7 pm Monday to Saturday, no legal holidays; all-party recording notice, AI disclosure first sentence); central consent database so a STOP at one location applies brand-wide for marketing; privacy review if group revenue nears $26.625M ($28,488,750 from Jan 1, 2027) or California client counts are large ([CPPA FAQ](https://cppa.ca.gov/faq.html)); if AI touches hiring, read [legal limits](../ai-x-pet-grooming/ai-hiring-and-staffing/legal-limits-on-ai-hiring.md) | Under the Nov 2026 FCC order a do-not-call request can extend to affiliates when the consumer would expect it ([Nelson Mullins](https://www.nelsonmullins.com/insights/alerts/fcc-download/all/fcc-adopts-overhaul-of-tcpa-consent-revocation-rules-revoke-all-narrowed-exclusive-opt-out-methods-permitted-and-fraud-alert-exemption-expanded)) |

## Metrics to track

| Metric | Target | Where to find it |
|---|---|---|
| SMS marketing opt-in rate among active clients | 60%+ within six months (unsourced estimate) | Grooming or SMS software |
| Clients with consent date and source recorded | 100% of those receiving promos | Client export |
| Opt-outs honored within 10 business days | 100% | SMS tool log |
| Marketing texts sent outside 10 am-7 pm client time | 0 | Send log |
| Calls that open with AI and recording notice | 100% (spot-check 10 a month) | Call recordings |
| Bot conversations reviewed | 10 a week in month one, then 10 a month | Transcripts |
| Bot errors found (wrong price, fake slot, health advice) | Trending to 0; log each | Your notes |
| Insider or incentivized reviews | 0 | Review profile audit |
| Staff AI accounts with training off and two-factor on | 100% | Account settings |
| Quarterly audit completed | 4 a year | Calendar |

## How a groomer makes money with this

- Treat consent as inventory. Raising opt-in from 40% to 70% of 800 active clients adds 240 reachable clients. If rebooking and gap-fill texts produce one extra groom per 20 reachable clients per month at $85 (assumptions stated), that is 12 grooms, about $1,020 a month in sales, of which a commission salon keeps about $440 a month or $5,300 a year, from a tick-box, if it has the open slots.
- Spend the one lawyer hour before the first campaign, not after the first complaint.
- For chains, make the checklist part of opening a location and of franchise audits. One location's shortcut becomes the brand's headline.
- Use your compliance posture in sales: "real reviews only, AI that tells you it's AI, and we never sell your data" is a differentiator in a market filling with automated noise.
