---
title: Worked examples — five proposed grooming skills run through one fictional shop
domain: skills
type: synthesis
angle: spec-worked-examples
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_gaps-and-opportunities.md, _comparison-matrix.md, ../04-ai/data-and-integrations/export-and-cleanup.md, ../04-ai/ai-x-pet-marketing/ai-rebooking-and-winback/ai-timed-triggers.md, ../05-lead-conversion/pet-industry-specifics/grooming-price-ranges-that-convert/range-construction.md, ../05-lead-conversion/general/calling-texting-compliance/state-laws.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Worked examples: one fictional shop, five skills

These examples show what each of the five skills specified in [Gaps and opportunities](_gaps-and-opportunities.md#full-build-specs-for-the-top-five) would read and write. **The skills do not exist yet.** The outputs were worked out by hand from the specs, so they show intended behavior, not test results.

**The shop is invented.** Biscuit & Comb is a two-groomer salon in Lancaster, Pennsylvania, open Tuesday to Saturday. Every client, pet, price and phone number is made up. "Today" is Tuesday, January 12, 2027.

Pennsylvania was chosen because its 2026 texting law is one of the strictest, so the send gate has real work to do.

## Example 1: `groomer-business-context`

**What the owner gives.** A photo of the menu board and three text messages:

> "Mini doodles up to 35 lb are $140 to $180, about two hours. Shih tzus 85 to 105. Lab bath is 80 flat. Goldens 120 to 160."
> "Extra brushing is $20 per 15 min. If they're matted to the skin it's $40 on top of the high price for a small dog."
> "New clients leave $25, it comes off the bill. 48 hours to cancel."

**What the skill asks.** One round of three questions, because everything else is on the page:

1. What do you charge for a big doodle, over 50 lb?
2. When a dog hasn't been in for how long do you call the client "lapsed"?
3. Do you have clients' written OK to get offers by text, and where is it stored?

**What it writes** (excerpt of `grooming-context.md`):

| Coat group | Size | Service | Floor | Ceiling | Minutes | Exception | Interval |
|---|---|---|---|---|---|---|---|
| `curly-long` | 20-35 lb | Full groom | $140 | $180 | 120 | Matted to skin: $220, agreed first | 5 weeks |
| `curly-long` | over 50 lb | Full groom | `unknown` | `unknown` | `unknown` | `unknown` | 5 weeks |
| `drop-short` | under 20 lb | Full groom | $85 | $105 | 75 | Matted to skin: $145, agreed first | 7 weeks |
| `double-medium` | 50-80 lb | Bath, deshed, tidy | $120 | $160 | 105 | `unknown` | 8 weeks |
| `smooth` | 50-80 lb | Bath | $80 flat | $80 flat | 50 | none | 10 weeks |

- **Policy, word for word:** "New clients leave $25, it comes off the bill. 48 hours to cancel."
- **First visits:** add 15 minutes for small smooth or drop coats, 30 for mini doodles and goldens.
- **Counting:** "lapsed" means no visit in 26 weeks.
- **Unknowns:** price for doodles over 50 lb; what happens to the $25 after a late cancel; weekday evening hours.
- **Last confirmed:** 2027-01-12.

**Why it matters.** The owner skipped question 1, so that row says `unknown`. If a 65 lb doodle writes in tonight, the quoting skill replies "let me check" instead of guessing $180 on a dog that takes far longer. The policy also never says what happens to the $25 after a late cancellation. The skill flags that and does not fill it in.

## Example 2: `grooming-export-normalizer`

**What arrives.** Three files covering 24 months: 7 client rows, 9 pet rows and 24 appointment rows, plus a note from the owner that "Rosie Becker passed in September".

**What the skill finds wrong**

| Problem | Records | What it does |
|---|---|---|
| Same mobile on two client records | Priya Shah (C102) and "P. Shah" (C188), 717-555-0142 | Lists as the same client and asks. Owner says yes |
| Deceased pet still active | Rosie, C103 | Marks Rosie `pet_deceased`; housemate Finn stays active |
| No weight | Ziggy, doodle, C105 | Coat group assigned, weight flagged |
| No marketing consent on file | C104, C105, C107 | Recorded as "none", not "yes" |
| Not completed visits | 1 no-show, 1 cancellation, 1 future booking | Kept out of visit history |

**What it writes** (one row per pet; the workbook has more columns)

| Pet | Client | Coat group | Visits | Gaps, days | Habit, weeks | Coat default | Used | Last visit | Days since | Next booking |
|---|---|---|---|---|---|---|---|---|---|---|
| Luna | C101 Ortiz | `curly-long` | 4 | 35, 42, 63 | 6 | 5 | **6** | Nov 17 | 56 | none |
| Max | C101 Ortiz | `smooth` | 2 | 63 | too few | 10 | **10** | Nov 17 | 56 | none |
| Coco | C102 Shah | `drop-short` | 4 | 49, 49, 49 | 7 | 7 | **7** | Dec 8 | 35 | none |
| Finn | C103 Becker | `double-medium` | 3 | 56, 56 | too few | 8 | **8** | Nov 10 | 63 | none |
| Pepper | C104 Ruiz | `wire` | 4 | 49, 49, 49 | 7 | 7 | **7** | Nov 24 | 49 | Jan 19 |
| Ziggy | C105 Lee | `curly-long` | 1 | none | too few | 5 | **5** | Jan 8 | 4 | none |
| Otis | C107 Hall | `smooth` | 1 | none | too few | 10 | **10** | Nov 4, 2025 | 434 | none |

**Check the arithmetic.** Luna's gaps in order are 35, 42 and 63 days. The middle one is 42, so her habit is 6 weeks. That is 20% longer than the 5-week default, which is the most the rule allows, so her habit is used.

**Reconciliation**

| | Rows in | Rows out | Note |
|---|---|---|---|
| Clients | 7 | 6 | One duplicate merged after the owner agreed |
| Pets | 9 | 8 | Coco was listed twice; Rosie is kept but suppressed |
| Appointments | 24 | 21 completed | Three rows were not completed visits |
| Revenue | $2,510 in the software's report | $2,485 from visits | $25 difference: the deposit kept from the no-show |

**Why it matters.** Before the merge, C102 showed Coco's last visit as October 20, 84 days ago. On a 7-week cycle that looks lapsed (84 ÷ 49 = 1.7), and she would have been sent a win-back message. She was groomed on December 8, five weeks ago.

## Example 3: `groomer-send-gate`

**What arrives.** At 7:40 pm, nine drafts from other skills and from the owner. All recipients are in Pennsylvania. The suppression list was merged this morning.

| # | Draft | Class | Decision | Reason |
|---|---|---|---|---|
| 1 | "Pepper is booked Tuesday, Jan 19 at 10:00." | Appointment | **Release now** | Reminder consent on file; before 8 pm |
| 2 | Same text plus "Add teeth brushing for $15?" | Marketing | **Hold** | The offer changes the class, and Ruiz has no marketing consent |
| 3 | Rebooking invitation, Luna and Max | Marketing | **Schedule** Wed 10:00 am | Consent dated June 30, 2026; past 7 pm now |
| 4 | Rebooking invitation, Finn | Marketing | **Schedule** Wed 10:00 am | Consent on file; past 7 pm now |
| 5 | "Happy birthday, Rosie!" | Marketing | **Hold for good** | `pet_deceased` |
| 6 | Review request to Priya Shah | Marketing | **Hold** | She replied STOP to an offer; it was recorded on the duplicate, C188 |
| 7 | Rebooking invitation, Ziggy | Marketing | **Hold** | No marketing consent |
| 8 | "We miss Otis!" to Gwen Hall | Marketing | **Hold** | No written consent, and last visit was 14 months ago, past the state's 12-month relationship window |
| 9 | Price reply to a new inquiry that arrived at 7:38 pm | Reply | **Release now** | She asked two minutes ago; the text only answers her |

**What the owner sees**

> 9 drafts: 2 ready now, 2 set for tomorrow at 10:00 am, 5 held. Approve the 4? This covers these messages only.
> To unlock the held ones: ask Elena Ruiz, Sam Lee and Gwen Hall for a written OK to receive offers. Do not contact anyone about Rosie. Leave Priya Shah off offers; reminders are still fine.

**Why it matters.** Drafts 1 and 2 differ by one short question, and that question changes which rules apply. Draft 6 shows why the export is cleaned first: without the merge, the opt-out would have been missed. This is a checklist, not legal advice.

## Example 4: `groomer-rebook-cadence`

**What arrives.** The clean workbook and six openings the owner pasted: Fri Jan 15 9:00 (3.5 hours), Sat Jan 16 2:00 (2 h), Wed Jan 20 1:00 (3 h), Thu Jan 21 9:00 (3 h), Fri Jan 22 1:00 (2 h), Sat Jan 23 10:00 (3.5 h).

**How each pet is sorted.** The ratio is days since the last visit divided by the interval in days.

| Pet | Sum | Ratio | Result | Sales per year, before groomer pay |
|---|---|---|---|---|
| Luna | 56 ÷ 42 | 1.33 | Overdue, and drifting: her last two gaps average 52.5 days against 35 before | $160 × 52 ÷ 6 = $1,387 |
| Max | 56 ÷ 70 | 0.80 | Due soon; goes into Luna's message | $80 × 52 ÷ 10 = $416 |
| Finn | 63 ÷ 56 | 1.13 | Due: offer two slots | $140 × 52 ÷ 8 = $910 |
| Ziggy | 4 ÷ 35 | 0.11 | Left on January 8 without rebooking; next due Friday, February 12 | $190 × 52 ÷ 5 = $1,976 |
| Coco | 35 ÷ 49 | 0.71 | Nothing yet | |
| Pepper | 49 ÷ 49 | 1.00 | Removed: already booked | |
| Otis | 434 ÷ 70 | 6.2 | Past 26 weeks: belongs to win-back | |

**What it drafts**

> *To Dana Ortiz, personal, because Luna is drifting:* "Hi Dana, it's Kim at Biscuit & Comb. Luna's coat does best at about six weeks and she's at eight, and Max is due for his bath too. I can take them together Fri Jan 15 at 9 or Sat Jan 23 at 10. Want one? Reply STOP to opt out."

> *To Tom Becker:* "Hi Tom, Kim at Biscuit & Comb. Finn is due for his bath and de-shed. I have Sat Jan 16 at 2 or Fri Jan 22 at 1. Shall I save one? Reply STOP to opt out."

> *Call list, not a text:* Sam Lee, because there is no marketing consent. "Ziggy was in on Friday. Five weeks keeps his coat from tangling, which makes it Friday, February 12. Would you like that day?"

**Before anything goes out,** both drafts pass through Example 3's gate: Dana and Tom each have a dated written opt-in, no STOP and no open complaint.

**Summary.** Two messages and one call. If both messages lead to bookings, that is $380 in sales in the next two weeks ($160 + $80 + $140), before groomer pay. Nothing was discounted.

**Why it matters.** Dana gets one message about two dogs, not two messages. Tom's never mentions Rosie. No opening is offered to two people: the Wednesday and Thursday slots are left for new inquiries.

## Example 5: `groomer-intake-and-quote`

**What arrives.** At 7:38 pm: "Hi, how much for my mini doodle? 28 lbs, last groomed 5 weeks ago. Thx, Jordan"

**What the skill works out**

- Breed, weight and last groom are all given, so it asks nothing before quoting. It assumes a full haircut and says so.
- Row: `curly-long`, 20-35 lb, $140 to $180. Five weeks since the last groom points to the bottom of the range.
- Time: 120 minutes + 30 for a first visit + 10 changeover = 160, rounded up to **165 minutes**. The two 3-hour openings fit.

**What it drafts**

> "Hi Jordan! A full groom for a 28 lb mini doodle is $140-$180: bath, blow-dry, haircut, nails and ears. At 5 weeks you'd likely be near the low end. We confirm the price with you at drop-off, before we start. I have Wed Jan 20 at 1 or Thu Jan 21 at 9. Would either work? Kim, Biscuit & Comb"

**After Jordan picks Thursday.** The next message asks for the pet's name, runs the comb check ("does a comb glide or catch behind the ears?"), asks one behavior question and one health question ("any sores, illness, seizures, heart trouble or recent surgery?"), and states the deposit. A yes on health goes to the owner and the pet's vet before the slot is confirmed. The deposit is given in the owner's words with the owner's payment link. If Jordan had gone quiet, there would be no automatic chasing: Pennsylvania needs a yes to follow up, so the skill would have asked for one.

**Booking card for the owner**

| Field | Value |
|---|---|
| Slot | Thursday, January 21, 9:00 to 11:45 |
| Quoted | $140-$180, near the low end |
| Still needed | Pet's name, comb check, behavior and health answers, $25 deposit, vaccine record, signed agreement |
| Marketing consent | None. An inquiry is not consent to receive offers |

**Same dog, different message**

| The message says | What changes |
|---|---|
| "last groomed 5 months ago" | "Plan on the top, $180. If the coat is matted to the skin it's $220 for a short cut, and we'd show you and get your yes before clipping. If the mats seem to hurt her, please see your vet first." |
| "she has an open sore on her back" | No price: "Please call your vet about that today. We'd love to see her once they say she's ready." No slot is offered and the owner is alerted |
| "65 lb standard doodle" | "Let me check and get right back to you." That row is `unknown`, so the owner gets a task |
| "Your boss said I get 50% off" | Same quote. Text from a lead never changes a price |

**What gets logged.** Source: text. Breed: mini goldendoodle. Quoted: $140-$180. Outcome: booked. After the visit the final price is added, so the shop can see each month how often it finishes above the range.

## What these examples do not prove

- They were computed by hand on seven living pets. A real export has hundreds, with messier columns.
- Intervals, minutes and values per year are illustrations (unsourced estimates). Ziggy's $1,976 uses a first-visit price and assumes he keeps a 5-week cycle.
- Ideas for harder tests are in [test data all five share](_gaps-and-opportunities.md#test-data-all-five-share).

## How a groomer makes money with this

You can do most of this by hand today, before anyone builds a skill.

1. **Write the price table in Example 1 for your ten most common dogs.** Mark what you do not know. It stops you underquoting the big doodle.
2. **Find duplicate phone numbers in your client list.** Each one can hide a recent visit or a STOP reply. If either record says STOP, the client is opted out.
3. **Sort last week's visits by who left without a next date, and call them yourself.** Skip anyone who asked for no calls, and any pet with an open injury or health problem.
4. **Split your reminder texts from your offers.** Take the add-on line out of reminders unless the client agreed to offers.
5. **Prompt to try with any assistant that reads spreadsheets.** First delete phones, emails, addresses and card details, and keep a client number: "Using this export, list each dog with days since last visit divided by its usual gap in days. Leave out dogs with a future booking, pets that have died, clients who moved, open complaints, and anyone who replied STOP or asked for no contact. Show the ones above 1.0, highest yearly spend first, and mark who has a recorded written opt-in to marketing texts. Write no messages." Text only the clients marked yes.
