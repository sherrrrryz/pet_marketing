---
title: Testing the booking funnel — mistakes
domain: lead-conversion
layer: general
type: ab-testing-booking-funnel
angle: mistakes
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [fundamentals.md, small-sample-methods.md, what-to-test-first.md, test-log-template.md, ../funnel-leak-diagnosis/fundamentals.md, ../front-desk-training-and-accountability/incentives-and-scorecards.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Testing the booking funnel — mistakes

Thirteen ways small-volume tests go wrong, grouped by when they happen. Each has the fix and a pointer to the file that covers the method.

## Before the test

**1. Testing something too small to see.**
Greeting wording, button colors, a $1 price difference. At 30–40 leads per version, anything under about 15 points is invisible ([lookup table](small-sample-methods.md)). The test ends "inconclusive" and the owner concludes testing does not work.
*Fix:* the squint test and the four questions in [what-to-test-first.md](what-to-test-first.md).

**2. Testing on a trickle.**
A web form with 10 submissions a month, an email sent to 25 people. Reaching 30 to 40 per version would take six to eight months, too slow to be useful.
*Fix:* test at points where 30 or more leads pass each month; elsewhere, copy established practice.

**3. Testing what is simply broken.**
Running "old voicemail versus new voicemail" when the old box was full. Fix broken things immediately; they are not hypotheses.

**4. No baseline.**
Starting B without knowing A's rate. Three months later nobody can say whether 55% is good.
*Fix:* at least 30 leads on A, counted the same way, before B starts. Alternating weeks builds this in.

**5. Starting because last month was awful.**
Extreme months are usually followed by more normal ones regardless of what you do. Any change made right after a bad month will appear to work.
*Fix:* baseline on two or three months pooled, not the month that panicked you.

## During the test

**6. Peeking and stopping at the first good week.**
The best-documented error in testing. Checking continuously and stopping at the first significant reading produced a false winner 26.1% of the time in Evan Miller's example of a change with no real effect, five times the intended 5% ([Evan Miller, 2010](https://www.evanmiller.org/how-not-to-run-an-ab-test.html)).
*Fix:* fix the sample in advance; allow one planned early look with a much stricter bar ([sequential plan](small-sample-methods.md)).

**7. Changing two things at once.**
New script and new first-visit discount in the same month. Bookings rise; nobody knows which did it, and the discount, which costs money, gets the credit.
*Fix:* one change per stage at a time. Write "things we will not change" in the [log](test-log-template.md).

**8. Version B never actually happened.**
The owner announces the new script; staff use it for two days and drift back. The "test" compares A with A.
*Fix:* spot-check three contacts a week for delivery. If you use call recordings, callers must be told they are recorded ([recording laws](../calling-texting-compliance/call-recording-laws.md)). A card on the phone for B weeks. Record delivery in the log.

**9. Letting staff choose who gets which version.**
The receptionist uses the new offer on callers who "seem keen". B then wins because it was given to better leads.
*Fix:* assign by week or by odd and even lead number, never by judgment.

**10. Staff perform for the test.**
People try harder when they know something is being measured, and a new method gets extra energy for a few weeks. Both inflate early results.
*Fix:* alternate versions so the extra attention is spread across both; do the 90-day check after adoption.

## Reading the result

**11. Declaring a winner from a handful.**
"B booked 5 of 8 and A booked 3 of 8." With 8 each, that gap or a larger one appears by chance more than one time in five when the versions are identical (author's calculation at a 40% true rate).
*Fix:* nothing is calculated under 20 per version. Describe, do not conclude.

**12. Watching only the metric you hoped to move.**
A deposit raises the show rate and quietly lowers bookings. A harder close raises bookings and no-shows. A discount raises bookings and attracts clients who never rebook.
*Fix:* one guardrail per test, and judge deposits and offers on kept appointments (or rebooked clients) per 100 leads, not on a single stage rate. The same logic applies to staff bonuses; see [incentives-and-scorecards.md](../front-desk-training-and-accountability/incentives-and-scorecards.md).

**13. Believing the size of the win.**
A test picked as a winner because it showed +20 points will, on average, deliver less than that afterward. Selection favors results that were partly lucky.
*Fix:* plan on half the observed lift, and re-check the rate at 90 days.

## After the test

**No log.** A year later the same idea is tested again, or a new manager undoes a proven change. *Fix:* [test-log-template.md](test-log-template.md).

**Never ending a test.** "Let's give it another month" repeated until the numbers look right is peeking in slow motion. *Fix:* a hard maximum sample written in advance; at the maximum, inconclusive means keep the cheaper version.

**Copying someone else's winning test.** A published case study about a national brand's booking page describes its audience and its traffic. Treat outside results as ideas for your backlog, not as findings about your leads. Vendor-published lifts deserve extra caution: they are selected successes.

## Quick pre-flight check

Before starting any test, all six should be yes.

- [ ] The change is at or next to my biggest leak
- [ ] A lead would notice the difference between A and B
- [ ] At least 30 leads a month pass this point
- [ ] I have A's rate from at least 30 leads
- [ ] Primary metric, guardrail, planned sample and threshold are written down
- [ ] Nothing else at this stage will change during the test

## How a groomer makes money with this

- Run the pre-flight check on whatever you were about to change this month. If it fails the first three lines, make the change by judgment and save your testing slot for something readable.
- Write a planned sample and a maximum for every test already running. Close each one when it reaches them, not before.
- Re-check at 90 days every change you have adopted in the past year. Reverting changes that faded, especially ones that cost money each month, is a direct saving. Never remove a safety, consent or legal step because bookings dipped.
