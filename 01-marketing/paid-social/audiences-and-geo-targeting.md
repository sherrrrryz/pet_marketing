---
title: Audiences and Geo-Targeting
domain: marketing
type: paid-social
angle: audiences-and-geo-targeting
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [meta-ads-local-setup.md, retargeting.md, nextdoor-and-tiktok-ads.md, by-business-type.md, ../market-research-segmentation/local-market-sizing.md, ../market-research-segmentation/site-and-territory-selection.md, ../legal-compliance/privacy-laws-by-state.md, ../local-seo-google-business-profile/service-area-business-rules.md, ../email-sms-marketing/segmentation.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Audiences and Geo-Targeting

For a local service, geography does most of the targeting. Everything else is a refinement.

## Step 1: find where clients actually come from

Export client ZIP codes from the booking system and count.

| ZIP | Clients | Share | Cumulative |
|---|---|---|---|
| 34202 | 212 | 38% | 38% |
| 34211 | 131 | 23% | 61% |
| 34240 | 98 | 18% | 79% |
| 34212 | 51 | 9% | 88% |
| 11 others | 66 | 12% | 100% |

(Hypothetical table.) Target the ZIPs that make up about 80% of clients, or the radius that contains them. Clients from farther away exist, but paying to find more of them yields people who churn when a closer groomer appears (unsourced).

## Step 2: choose radius or ZIP list

| Method | Use when | Caution |
|---|---|---|
| Radius around a pin | Salon in a fairly even suburb | A circle ignores rivers, highways and traffic. Check the map |
| ZIP list | Mobile routes; irregular trade areas; multi-location boundaries | ZIPs can be large; some include areas you do not serve |
| City | Small towns | Too coarse in metros |
| Several pins with small radii | Targeting specific neighborhoods or apartment complexes | Very small areas deliver poorly |

Starting sizes (unsourced rules of thumb): dense urban 2 to 3 miles; suburban 4 to 7 miles; rural 10 to 20 miles. A useful check is the audience size estimate in Ads Manager: for a $15 to $25 daily budget, something in the range of 20,000 to 150,000 people gives room to deliver without spilling far beyond your trade area (unsourced).

## What each platform allows

| | Meta | TikTok | Nextdoor |
|---|---|---|---|
| Radius | Yes | Not listed in its location help page | Yes |
| ZIP | Yes | Yes, 5-digit; up to 3,000 location selections per ad group | Yes, within your radius |
| Exclude locations | Yes (not in special ad categories) | No | Not documented |
| Residents only | No. "Living in or recently in" is the only option since 2023 | Not offered | Members are address-verified neighbors |
| Sources | [Jon Loomer](https://www.jonloomer.com/big-change-to-meta-ads-location-targeting/); [Meta developer docs](https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/special-ad-category) | [TikTok help](https://ads.tiktok.com/help/article/location-targeting) | [Nextdoor, 2022](https://business.nextdoor.com/en-us/small-business/resources/blog/zip-code-targeting-on-nextdoor) |

TikTok's documentation warns that small areas or ZIP sets can sharply reduce delivery and raise cost per result. The same trade-off applies everywhere: tight geography costs more per impression and wastes fewer of them.

Because Meta cannot limit to residents, expect some leads from commuters and visitors. Filter with a ZIP question in the form and copy that names the neighborhood.

## Step 3: demographics

- **Age**: 25 to 65+ is a sensible default. Facebook use is highest among 30-to-49-year-olds (80%), and Instagram skews young and female (80% of 18-to-29s; 55% of women versus 44% of men) per [Pew, 2025](https://www.pewresearch.org/internet/2025/11/20/americans-social-media-use-2025/). Do not cut older ages; retirees with small dogs are steady grooming clients (unsourced).
- **Gender**: leave open.
- **Income or home value targeting**: not something to rely on; proxy with ZIP selection instead.

## Step 4: interests and automation

Meta has steadily removed manual targeting. Trade coverage describes successive rounds of removals and consolidation since early 2024, including the removal of detailed-targeting exclusions, with ad sets using the latest batch of retired options set to stop delivering from January 15, 2026; Meta said its tests showed a 22.6% better median cost per conversion after removing exclusions ([Social Media Today](https://www.socialmediatoday.com/news/meta-removes-more-detailed-ad-targeting-options-facebook-instagram/757856/)). Many interest options have also been consolidated ([MediaPost](https://www.mediapost.com/publications/article/408262/meta-further-consolidates-ad-targeting-options.html)), and Advantage+ audience treats most inputs as suggestions while keeping location, minimum age and custom-audience exclusions as hard limits.

Practical stance for a local account:

- Your radius already narrows the audience to tens of thousands. Adding "dog owners" as a hard filter can make it too small to deliver.
- Add 2 or 3 interest suggestions if you like (dogs, pet grooming, a pet store chain). Expect little difference.
- Put the targeting in the creative: a dog in the first second and the neighborhood name in the first line select the right viewers ([creative.md](creative.md)).

## Step 5: custom audiences

| Audience | Source | Max window | Use |
|---|---|---|---|
| Customer list, all | Upload emails and phones | Until you replace it | Exclude from cold campaigns |
| Customer list, lapsed | Same, filtered | Refresh monthly | Win-back ads |
| Customer list, top clients | Same, filtered by spend or frequency | Refresh quarterly | Lookalike seed |
| Website visitors | Pixel | 180 days ([Meta developer docs](https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/guides/website-custom-audiences)) | Retargeting |
| Facebook / Instagram engagers | Platform | 365 days (Meta developer docs, per search summary) | Retargeting |
| Video viewers, lead-form openers | Platform | Up to 365 and 90 days respectively per third-party guides (not verified against Meta) | Retargeting |

### Client list rules

Uploading a client list is a use of personal data. Hashing it before the match does not remove your duties.

| Platform | What its terms ask | Smallest usable list |
|---|---|---|
| Meta | You must have the rights, permissions and a lawful basis to use the data. Leave out people who opted out, and remove anyone who opts out later ([Customer List Custom Audiences Terms](https://www.facebook.com/legal/terms/customaudience), effective December 3, 2025) | Not found on a Meta page |
| TikTok | Terms not checked | 1,000 matched users ([TikTok help](https://ads.tiktok.com/help/article/custom-audiences), updated November 2025), so too large for most single shops |
| Nextdoor (Ads Manager) | Get the required consents before sharing personal information ([Advertising Data Terms](https://help.nextdoor.com/s/article/Ad-Data-Terms?language=en_US), read as a search extract) | Not found |

**Is a ticked consent box legally required?** Meta's terms ask for a lawful basis, not a specific checkbox, and US rules vary by state. Texting consent does not cover ad matching, and ad matching does not need texting consent. The safe routine:

1. Say in your privacy policy that you share contact details with ad platforms to show or hide ads. If the policy does not say it, do not upload ([why](../legal-compliance/privacy-laws-by-state.md)).
2. Add a line to the intake form: "We may use your contact details to show you our ads, or keep you from seeing them, on services such as Facebook. Tell us any time to stop."
3. Upload name, email, phone and ZIP only. Never upload notes, gate codes or health details.
4. Before each upload, delete everyone who opted out of ads, texts or email. This is stricter than Meta's wording but easy to follow.
5. Refresh monthly, and remove opt-outs the same week they ask.
6. Never upload a bought, borrowed or partner's list.

State privacy laws may add opt-out rights; many exempt very small businesses, but check yours. Not legal advice.

Match rates vary; a list with both mobile number and email matches better than email alone (unsourced). Sequences and sizes: [retargeting.md](retargeting.md).

## Step 6: lookalikes

A lookalike asks the platform for people resembling a seed list, within a location. Constraints for a groomer:

- A seed needs enough matched people to be meaningful; a few hundred is thin and 1,000+ is better (unsourced rule of thumb).
- Inside a 5-mile radius, a 1% lookalike of the whole country intersects with very few locals. With Advantage+ audience on, the system already uses your conversions as a signal.
- Worth testing for multi-location operators and for mobile businesses entering a new area with a large combined client list. Not available for Employment-category hiring ads.

## Multi-location boundaries

Give each location a radius or ZIP list that does not overlap its neighbor, so two of your own ad sets do not bid for the same person and leads go to the right shop. Where trade areas overlap, run one ad set and ask "Which location is closer?" in the form.

## Worked example (hypothetical)

Salon in a suburb, 5-mile radius: Ads Manager estimates 62,000 people. Excluding 1,400 clients leaves about 61,000. At $20 a day and a CPM near $12, that is about 50,000 impressions a month, a monthly frequency under 1 if spread evenly, and in practice 15,000 to 25,000 people seeing the ad two or three times. Budget, not audience size, is the constraint; no need to widen.

Mobile groomer, two ZIPs: estimate 14,000 people. At $10 a day, frequency reaches 3 to 4 within a month. Rotate creative every two to three weeks or alternate weeks on and off.

## How a groomer makes money with this

- Pull the ZIP count from your booking system this week and set the ad area to the ZIPs covering 80% of clients.
- Once your privacy policy says you share contact details with ad platforms, and with every opt-out deleted, upload and exclude the current-client list; upload the lapsed list separately for win-back.
- Skip interest stacking; spend that effort on creative that names the place and shows the dog.
- Mobile: add the ZIP question to the form and decline out-of-zone leads kindly with a referral, which keeps drive time, your real cost, under control.
