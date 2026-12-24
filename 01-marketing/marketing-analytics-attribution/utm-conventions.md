---
title: UTM Conventions and a Ready-Made Link Table
domain: marketing
type: marketing-analytics-attribution
angle: utm-conventions
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [ga4-basics.md, tracking-stack-setup.md, call-and-booking-attribution.md, kpi-dashboard.md, ../local-seo-google-business-profile/gbp-setup-checklist.md, ../paid-search/conversion-tracking.md, ../paid-social/meta-ads-local-setup.md, ../email-sms-marketing/core-automated-flows.md, ../direct-mail-offline/offline-tracking.md, ../franchise-multi-location-marketing/marketing-ops-and-governance.md]
sourcing: mixed
last_updated: 2026-12-24
---

# UTM Conventions

A UTM is a label added to the end of a link. When someone clicks, your analytics records the label. Without labels, a click from your Google Business Profile, your Instagram bio and a text message all blur into "organic" or "direct".

## Anatomy

```
https://yoursalon.com/book?utm_source=google&utm_medium=organic&utm_campaign=gbp-listing
```

| Parameter | Answers | Required | Example values |
|---|---|---|---|
| `utm_source` | Which site or sender | Yes | `google`, `facebook`, `instagram`, `nextdoor`, `yelp`, `newsletter`, `postcard` |
| `utm_medium` | What kind of traffic | Yes | `organic`, `cpc`, `paid-social`, `social`, `email`, `sms`, `referral`, `offline` |
| `utm_campaign` | Which effort | Yes | `gbp-listing`, `spring-deshed-2027`, `winback-90day` |
| `utm_content` | Which link or location | Optional | `bio-link`, `store-02`, `postcard-qr` |
| `utm_term` | Keyword | Rarely | Leave to ad platforms |

## Seven rules

1. **Lowercase only.** `Facebook` and `facebook` become two rows.
2. **Hyphens, no spaces.** `spring-deshed-2027`.
3. **Source is the platform name**, spelled one way forever.
4. **Medium comes from a fixed list** that GA4 recognizes (below). Invented mediums land in "Unassigned".
5. **Campaign says what and when**: `<topic>-<period>`; evergreen links get a stable name such as `gbp-listing`.
6. **Never tag links between your own pages.** Internal UTMs overwrite the visitor's real source.
7. **No personal data** in any parameter: no names, phone numbers, emails or pet names.

Keep every link you create in one "Links" tab of your spreadsheet. If it is not on the tab, it does not get used.

## The medium list and how GA4 treats it

GA4's default channel rules ([Google Analytics Help](https://support.google.com/analytics/answer/9756891?hl=en)) decide where each medium lands:

| Use this medium | For | GA4 channel |
|---|---|---|
| `organic` | Google Business Profile and other unpaid search-listing links | Organic Search |
| `cpc` | Paid search you tag by hand (Microsoft Ads, Yelp ads) | Paid Search when the source is a recognized search site; otherwise check where it lands |
| `paid-social` | Meta, TikTok, Nextdoor ads | Paid Social (medium begins with `paid`, source is a social site) |
| `social` | Unpaid social posts and bios | Organic Social |
| `email` | Newsletters and automated emails | Email |
| `sms` | Text messages | SMS |
| `referral` | Partner websites, vet or shelter links | Referral |
| `offline` | QR codes on print, van, signage | Unassigned (accepted; filter by source instead) |

Google Ads: leave auto-tagging on and do not hand-tag; details in [paid-search/conversion-tracking.md](../paid-search/conversion-tracking.md).

## Ready-made link table

Replace `yoursalon.com/book` with the page you want people to land on. Send tagged links to your own website first when possible; a tagged link straight to a third-party booking page is only recorded if that vendor runs your analytics tag ([tracking-stack-setup.md](tracking-stack-setup.md)).

| Placement | source | medium | campaign | content |
|---|---|---|---|---|
| GBP website button | `google` | `organic` | `gbp-listing` | store code if multi-location |
| GBP booking link (Edit profile → Booking → Add link) | `google` | `organic` | `gbp-appt` | store code |
| GBP posts / offers | `google` | `organic` | `gbp-post` | post topic |
| Instagram bio | `instagram` | `social` | `profile` | `bio-link` |
| Facebook page button | `facebook` | `social` | `profile` | `book-button` |
| Facebook local group post | `facebook` | `social` | `local-groups` | group name |
| Nextdoor business page | `nextdoor` | `social` | `profile` | |
| Yelp business page link | `yelp` | `referral` | `profile` | |
| Meta ad | `facebook` | `paid-social` | campaign name | ad name |
| Monthly newsletter | `newsletter` | `email` | `news-2027-03` | `button` / `footer` |
| Rebooking reminder text | `reminder` | `sms` | `rebook` | |
| Win-back text | `winback` | `sms` | `winback-90day` | |
| Review-request email | `review-request` | `email` | `post-visit` | |
| Postcard QR code | `postcard` | `offline` | `eddm-2027-04` | route or version |
| Van QR code | `van` | `offline` | `van-wrap` | |
| Business card QR | `card` | `offline` | `business-card` | |
| Vet partner website link | clinic name, e.g. `oakvet` | `referral` | `partners` | |

The GBP values follow BrightLocal's published scheme of `google` / `organic` with campaign names `gbp-listing` and `gbp-appt` and the store code in the content field; the article notes that untagged GBP clicks otherwise appear as plain organic or direct and that tagged links also let you isolate GBP clicks in Search Console ([BrightLocal](https://www.brightlocal.com/learn/google-business-profile/optimization/google-business-profile-utm-tracking/)).

Trade-off to know: `organic` keeps GBP inside GA4's Organic Search channel, so you separate it by campaign name, not by channel. Some practitioners use a distinct medium to split it at channel level; either works if you never change it.

## QR codes and short links

- A QR code is just a link. Encode the full tagged URL; test with two phones before printing.
- Use a "dynamic" QR or a redirect you control (for example `yoursalon.com/van` → tagged URL) for anything long-lived, so you can fix the destination without reprinting. Confirm the redirect preserves the UTM parameters.
- Printed vanity URLs (`yoursalon.com/neighbor`) work the same way and are easier to type than a QR is to scan for some audiences.

## Testing a link

1. Open it in a private browser window.
2. The page loads normally, with the parameters still visible in the address bar.
3. GA4 Realtime shows a visit with your source and campaign.
4. Click through to booking; the booking still works.

## Multi-location

- One naming sheet for the whole brand; locations may not invent values.
- Store code goes in `utm_content` on evergreen links and in the campaign name for local campaigns (`store-02-grand-opening`).
- Lock the sheet; one person approves new sources and mediums.

## Common breakages

| Symptom | Cause |
|---|---|
| GBP traffic vanished from reports | Someone edited the profile and pasted the bare URL |
| Two rows for the same source | Capital letters or a trailing space |
| Big jump in Direct | Tagged link replaced, or a redirect is stripping parameters |
| Campaign shows under Unassigned | Medium not on the list |
| Email clicks show as Direct | Links in the email tool were not tagged, or the tool's auto-tagging is off |

## How a groomer makes money with this

- Tag the GBP website and appointment links today: it is the highest-traffic link most groomers own, and it shows how many website bookings come from the listing versus regular search.
- Tag reminder, win-back and newsletter links so you can see which messages produce bookings. Send more only to people who gave written marketing consent, and keep offers out of reminders ([email-sms-marketing](../email-sms-marketing/core-automated-flows.md)).
- Put a tagged QR on the next print piece and the van so offline spend gets at least a partial count.
- Keep the Links tab as the single source so reports stay clean enough to compare month to month.
