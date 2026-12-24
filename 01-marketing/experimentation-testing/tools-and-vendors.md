---
title: Testing Tools — What You Need and What to Skip
domain: marketing
type: experimentation-testing
angle: tools-and-vendors
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [benchmarks.md, test-log-template.md, ../email-sms-marketing/metrics.md, ../paid-search/landing-pages.md, ../paid-social/budget-and-testing.md, ../marketing-automation-crm/booking-software-as-crm.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Testing Tools

## The honest answer

A grooming shop needs a tally sheet, a spreadsheet and its booking software. Split-testing software is built for volumes most shops lack.

## Built-in testing features and their volume needs

| Tool | What it says | Shop verdict |
|---|---|---|
| Mailchimp email A/B | Recommends 5,000 subscribers per variation; at least 10% of the list in the test ([Mailchimp](https://mailchimp.com/solutions/email-marketing-platform/email-ab-testing/)) | Skip for a 900-person list |
| Klaviyo campaign A/B | No result label unless each variation has more than 50 deliveries; "significant" above 90% win probability ([Klaviyo help](https://help.klaviyo.com/hc/en-us/articles/360052793012)) | A label at 50 deliveries does not make a small lift detectable |
| Google Ads experiments | No hard minimum in the FAQ; advises high-volume campaigns and at least 4 to 6 weeks ([Google Ads Help](https://support.google.com/google-ads/answer/13826584)) | Usually too little data at local budgets |
| Meta Ads A/B test | Requirements not checked for this file | See [paid-social budget and testing](../paid-social/budget-and-testing.md) |
| Website split-testing tools | Priced and designed for high traffic (unsourced) | Skip; use before/after with big changes |

## What to use instead

| Job | Tool | Cost |
|---|---|---|
| Tally and log | Paper plus Google Sheets or Excel | Free or already owned |
| Holdout | Random draw by household in a spreadsheet, then a tag in booking software or CRM ([steps](small-sample-testing.md#3-holdout-groups)) | Free |
| Checkout counts | Appointment and point-of-sale reports ([booking software as CRM](../marketing-automation-crm/booking-software-as-crm.md)) | Included |
| Source tracking | "How did you hear" field, offer codes, call tracking ([attribution](../marketing-analytics-attribution/call-and-booking-attribution.md)) | Free to modest |
| Sample size | [Evan Miller's calculators](https://www.evanmiller.org/ab-testing/sample-size.html) or [benchmarks.md](benchmarks.md) | Free |
| Price survey | A free form tool | Free |

## Check before relying on your software

Features differ by vendor and plan; confirm with yours (not verified here):

1. Can it tag or filter a fixed group of clients to exclude from an automation?
2. Can it report rebook-before-leaving by week?
3. Can it export appointments with client ID, date and price?
4. Can each offer have its own code or line item?

If the answer to 1 is no, export the list, remove anyone who opted out or has no written marketing consent, split it in a spreadsheet and upload only the treated group.

## How a groomer makes money with this

- Do not buy a testing tool. Spend the money on the test itself.
- Ask your software vendor the four questions above this week.
- Set up a "holdout" tag with an end date. Draw new households for each test so the same families are not left out every time, and make sure the tag never blocks appointment reminders.
