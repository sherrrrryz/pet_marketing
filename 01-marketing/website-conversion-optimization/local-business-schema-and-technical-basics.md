---
title: Local Business Schema and Technical Basics
domain: marketing
type: website-conversion-optimization
angle: local-business-schema-and-technical-basics
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [mobile-and-speed.md, one-weekend-website-build.md, website-platforms.md, ../local-seo-google-business-profile/local-landing-pages.md, ../local-seo-google-business-profile/scripts-and-templates.md, ../local-seo-google-business-profile/service-area-business-rules.md, ../ai-search-visibility/content-and-schema-for-ai-answers.md, ../../03-pet-marketing/website-and-online-booking-conversion/seo-content-for-groomers.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Local Business Schema and Technical Basics

Schema is a short block of code that restates your name, address, phone and hours in a form Google can read. It is worth 20 minutes. It is not worth a monthly fee. City and service pages are covered in [local landing pages](../local-seo-google-business-profile/local-landing-pages.md).

**What it can do:** help Google match your site to your business and show details correctly. **What it cannot do:** guarantee a special result. Adding more recommended fields only makes an enhanced display "more likely" ([Google](https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data)). One study found little change in AI answers after schema was added ([details](../ai-search-visibility/content-and-schema-for-ai-answers.md)).

## What Google asks for

From [Google's local business documentation](https://developers.google.com/search/docs/appearance/structured-data/local-business), opened December 2026:

| Field | Status | Rule |
|---|---|---|
| `name` | Required | Your real business name |
| `address` | Required | As many parts as you can give |
| `telephone` | Recommended | Include country and area code |
| `url` | Recommended | A working link to this location's page |
| `openingHoursSpecification` | Recommended | Times as hh:mm:ss |
| `geo` | Recommended | At least 5 decimal places |
| `priceRange` | Recommended | Under 100 characters, or Google will not show it |
| `department` | Recommended | Only if part of the shop has its own name, hours or phone |
| `review`, `aggregateRating` | **Leave out** | Only for sites that collect reviews of *other* businesses |

**Which type?** Google wants the most specific type that fits. Schema.org's December 2026 list has no type for groomers, so use `LocalBusiness`. If you also run a real pet shop, use both: `["LocalBusiness", "PetStore"]`.

**Only mark up what visitors can see.** Google says not to add information that is hidden from the user, even if it is accurate ([Google](https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data)).

## Example 1: salon with a public address

Hypothetical business. Replace every value.

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "LocalBusiness",
  "@id": "https://www.example.com/#business",
  "name": "Juniper Street Grooming",
  "url": "https://www.example.com/",
  "telephone": "+1-970-555-0142",
  "image": "https://www.example.com/images/shop-front.jpg",
  "priceRange": "$45-$125",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "120 Juniper St, Suite 2",
    "addressLocality": "Fort Collins",
    "addressRegion": "CO",
    "postalCode": "80521",
    "addressCountry": "US"
  },
  "geo": {
    "@type": "GeoCoordinates",
    "latitude": 40.58526,
    "longitude": -105.08442
  },
  "openingHoursSpecification": [
    {
      "@type": "OpeningHoursSpecification",
      "dayOfWeek": ["Tuesday", "Wednesday", "Thursday", "Friday"],
      "opens": "08:00:00",
      "closes": "17:00:00"
    },
    {
      "@type": "OpeningHoursSpecification",
      "dayOfWeek": "Saturday",
      "opens": "09:00:00",
      "closes": "15:00:00"
    },
    {
      "@type": "OpeningHoursSpecification",
      "opens": "00:00:00",
      "closes": "00:00:00",
      "validFrom": "2027-07-04",
      "validThrough": "2027-07-05"
    }
  ],
  "sameAs": [
    "https://www.facebook.com/example",
    "https://www.instagram.com/example"
  ]
}
</script>
```

The last hours entry is a holiday closure: Google reads matching 00:00 open and close times as closed all day. `sameAs` comes from [Google's Organization guidance](https://developers.google.com/search/docs/appearance/structured-data/organization), which also covers local businesses. The code above is valid JSON and uses Google's documented fields. We did not run it through the Rich Results Test, so test your own version.

## Example 2: mobile or home-based, address hidden

Google's page does not say what to do when you hide your address. Two of its rules pull apart: `address` is required, yet you should not mark up what visitors cannot see. Our reading is to give only the parts you show publicly.

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "LocalBusiness",
  "@id": "https://www.example.com/#business",
  "name": "Curb and Collar Mobile Grooming",
  "url": "https://www.example.com/",
  "telephone": "+1-469-555-0118",
  "priceRange": "$95-$160",
  "address": {
    "@type": "PostalAddress",
    "addressLocality": "Plano",
    "addressRegion": "TX",
    "addressCountry": "US"
  },
  "areaServed": ["Plano, TX", "Frisco, TX", "Allen, TX"]
}
</script>
```

- Leave out `streetAddress` and `geo`. Exact coordinates give away a home address.
- `areaServed` is a real schema.org field, but Google's local business page does not mention it. Also write your towns on the page itself.
- Your Google profile has its own rule: if you do not serve customers at your address, remove it ([Google](https://support.google.com/business/answer/9157481)). More: [service-area rules](../local-seo-google-business-profile/service-area-business-rules.md).

**Several locations:** one block on each location page, with that shop's own address, phone, hours and `url`.

## How to add and test it

1. **Check what your builder already adds.** Paste your home page address into Google's [Rich Results Test](https://search.google.com/test/rich-results). If a correct local business item appears, stop. Two conflicting blocks are worse than one.
2. Paste the block into the page's custom code area. Google accepts it in the head or the body.
3. Run the test again and fix every critical error.
4. Update it whenever your hours or phone change.

**Skip FAQ schema.** Google stopped showing FAQ rich results on May 7, 2026 ([Google's change log](https://developers.google.com/search/updates)). Keep the questions on your page for people.

## Titles and descriptions

| Page | Title | Description |
|---|---|---|
| Home | Dog Grooming in Fort Collins, CO \| Juniper Street Grooming | Full grooms from $70, three dogs at a time. Near Old Town, Tuesday to Saturday. Book online or text 970-555-0142. |
| Prices | Dog Grooming Prices in Fort Collins \| Juniper Street | Starting prices by size for baths, haircuts and nails, plus what can change the price. |
| Cats | Cat Grooming in Fort Collins \| Juniper Street | Cat baths, brushing and nail trims on dog-free Tuesdays. From $95, about 90 minutes. |
| First visit | Your Dog's First Visit \| Juniper Street Grooming | What to bring, what happens at drop-off, and when we call you. |

- Google sets **no character limit** on titles; it cuts them to fit the screen ([Google](https://developers.google.com/search/docs/appearance/title-link)). Put the service and town first.
- Give every page a different title. Avoid "Home".
- Descriptions have no limit either, and Google often writes its own from the page ([Google](https://developers.google.com/search/docs/appearance/snippet)).

## Is Google able to find you?

| Check | How | If it fails |
|---|---|---|
| Indexed at all | Search `site:yourdomain.com` | Do the next two checks |
| Not blocked | Builder settings: turn off "hide from search engines" and page passwords | Publish again |
| Page status | Search Console, URL Inspection | Read the reason, fix it, then choose Request indexing |
| All pages known | Submit your sitemap, often `/sitemap.xml` | Optional for a small site, but quick |

Expect days to weeks. Asking again does not speed it up ([Google](https://developers.google.com/search/docs/crawling-indexing/ask-google-to-recrawl)). Allow a few weeks before judging any change ([Google's starter guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide)).

## Speed: a 15-minute check

1. Run your home page and booking page through [PageSpeed Insights](https://pagespeed.web.dev/), mobile tab.
2. Write down three numbers. Good is LCP 2.5 s or less, INP 200 ms or less, CLS 0.1 or less ([web.dev](https://web.dev/articles/defining-core-web-vitals-thresholds)).
3. If LCP is over 4 s, shrink the top photo first. Then remove sliders, feeds and chat widgets one at a time.

Google's ranking systems do use these numbers, but good scores do not guarantee a high position ([Google](https://developers.google.com/search/docs/appearance/page-experience)). Fix speed for your visitors first. The full fix list is in [`mobile-and-speed.md`](mobile-and-speed.md).

## Ten-minute monthly check

- [ ] The site opens with a padlock and no warning
- [ ] The Book button asks the bite, health, age and vaccine questions, then reaches a live calendar
- [ ] Phone, hours and prices match your Google profile
- [ ] No page shows "not found" from the menu
- [ ] Search Console shows no new errors
- [ ] The domain renews automatically, with a current card, in your name

## How a groomer makes money with this

- Test your site before paying anyone for schema. Your builder may already add it.
- Search `site:yourdomain.com` today. A site hidden by one wrong setting earns nothing from search.
- Rewrite your home page title to say the service and the town.
- Never add star ratings about yourself to the code. It breaks Google's rules and will not earn stars.
- Say no to monthly "schema" or "indexing" packages. This page is the whole job for a small shop.
