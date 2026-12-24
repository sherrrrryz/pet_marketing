---
title: Accessibility and Speed on AI-Built Grooming Sites
domain: ai
type: ai-website-and-conversion
angle: accessibility-and-speed
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, ai-site-builders.md, mistakes-and-failure-modes.md, ../../risks-and-compliance/_overview.md, ../../risks-and-compliance/cost-of-getting-it-wrong.md, ../../../01-marketing/website-conversion-optimization/accessibility-ada.md, ../../../01-marketing/website-conversion-optimization/mobile-and-speed.md, ../../../05-lead-conversion/general/website-and-landing-page-conversion/mobile-and-speed.md, ../../../06-skills/cro-and-landing-pages/cluster--core-web-vitals-and-pagespeed.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Accessibility and Speed on AI-Built Grooming Sites

General information, not legal advice. The legal background for website accessibility is in [01-marketing accessibility-ada](../../../01-marketing/website-conversion-optimization/accessibility-ada.md), and speed fundamentals are in [05-lead-conversion mobile-and-speed](../../../05-lead-conversion/general/website-and-landing-page-conversion/mobile-and-speed.md). This file covers what changes when AI builds or edits the site: the new ways it gets slow and inaccessible, and the AI tools that actually help fix it.

## Speed: the targets

Google's Core Web Vitals, measured at the 75th percentile of real visits, with the same thresholds for phone and desktop ([web.dev](https://web.dev/articles/defining-core-web-vitals-thresholds)):

| Metric | What it means to a pet owner | Good | Poor |
|---|---|---|---|
| LCP (Largest Contentful Paint) | How long until the main photo or headline shows | 2.5 s or less | Over 4.0 s |
| INP (Interaction to Next Paint) | How fast the page reacts to a tap on "Book" | 200 ms or less | Over 500 ms |
| CLS (Cumulative Layout Shift) | Whether the button jumps as you go to tap it | 0.1 or less | Over 0.25 |

Why a groomer should care: most local traffic is on a phone, often on mobile data in a car park, and slow pages lose visitors before they see a price. The conversion evidence is collected with sources in [05-lead-conversion benchmarks](../../../05-lead-conversion/general/website-and-landing-page-conversion/benchmarks.md).

## Why AI-built sites are often slow

| Cause | How AI makes it worse | Fix |
|---|---|---|
| Huge hero images | Generated or uploaded images at 3 to 8 MB; builders do not always compress | Export photos at 1,600 px wide or less, WebP or JPEG under 300 KB; one hero image, not a slider |
| Autoplay background video | Builders offer it as a "premium" touch | Remove it, or replace with a still and a play button |
| Animation and scroll effects | Prompt-to-code builders add motion libraries by default | Ask for "no animation libraries, no parallax" |
| Stacked widgets | Chat widget + review carousel + Instagram feed + booking embed + accessibility overlay + pop-up, each loading its own scripts | Keep booking and one other; link to Instagram instead of embedding the feed |
| Embedded booking widget on the home page | Loads the vendor's whole app on first paint | Put a button on the home page; open the widget on its own page |
| Heavy generated code | Kind-2 builders ship large JavaScript bundles for a five-page brochure | Prefer a classic builder for the main site ([ai-site-builders.md](ai-site-builders.md)) |
| Web fonts | Three font families, six weights | One family, two weights |

## The 15-minute speed check with AI

1. Run your home page and your booking page through PageSpeed Insights (free, pagespeed.web.dev), mobile tab.
2. Screenshot or copy the results and paste them into a chat assistant:

```
These are PageSpeed Insights mobile results for my grooming website, built on
[Wix / Squarespace / ...]. I am not a developer and can only use the builder's
editor and settings.
1. Translate the top 5 opportunities into plain actions I can take inside
   [builder], in order of expected impact. Skip anything that needs code access
   I do not have, and say that you skipped it.
2. Tell me which third-party scripts are costing the most and what I would lose
   by removing each.
3. Give me a realistic target score for this platform so I know when to stop.
```

3. Do the top three. Re-test. Stop when LCP is under 2.5 seconds on mobile; chasing a perfect score on a hosted builder is wasted time.

On a hosted builder much of the page weight is the platform's and you cannot change it. A mobile performance score in the 50s to 70s with a good LCP is a normal, acceptable result (unsourced estimate from experience with these platforms).

## Accessibility: why it is a revenue and risk item

The revenue side: pet owners with low vision, tremor, or who are simply older and on a small phone book grooming too. Readable text, big buttons and labelled form fields help everyone.

The risk side, summarized:

- Federal website-accessibility lawsuits under ADA Title III totalled about 3,117 in 2025, up 27% on 2024, per a Seyfarth Shaw count reported by [Level Access](https://www.levelaccess.com/blog/web-accessibility-lawsuits); other trackers using different methods count more. Counting state courts, the same source puts the total above 5,000 a year. Filings concentrate in a few states (New York, Florida and California historically; model knowledge) and hit retail and e-commerce most. A local groomer is a low-probability target, not a zero one, and a demand letter typically settles for a few thousand dollars plus legal fees (unsourced estimate).
- There is no federal technical standard written into Title III for private businesses; WCAG 2.1 AA is the benchmark that courts and settlements usually point to (model knowledge). State law adds exposure, notably California's Unruh Act. Check locally and see [01-marketing accessibility-ada](../../../01-marketing/website-conversion-optimization/accessibility-ada.md).

## AI overlay widgets are not a shield

Several vendors sell a script that adds an accessibility toolbar and claims to use AI to make any site compliant. The evidence against relying on one:

- In April 2025 the FTC finalized an order requiring accessiBe to pay $1 million over claims that its AI product could make any website WCAG compliant, and barred it from making that claim without evidence ([FTC](https://ftc.gov/news-events/news/press-releases/2025/04/ftc-approves-final-order-requiring-accessibe-pay-1-million)).
- Sites with a widget installed keep getting sued. UsableNet's mid-2025 report counted widget-using defendants every month of the first half of 2025 ([UsableNet](https://blog.usablenet.com/2025-midyear-accessibility-lawsuit-report-key-legal-trends)), and AudioEye reports that 38.5% of web accessibility suits in that period targeted sites that already had some accessibility product in place ([AudioEye](https://www.audioeye.com/post/do-accessibility-overlays-prevent-lawsuits/); a vendor's figure).

An overlay also adds script weight. Spend the $40 to $50 a month (unsourced estimate of typical overlay pricing) on fixing the page instead.

## Where AI genuinely helps accessibility

| Task | How | Limit |
|---|---|---|
| Alt text for photos | Upload the image to an assistant: "Write alt text under 120 characters describing this photo for a blind dog owner. No 'image of'." | Check breed names; models misidentify mixes |
| Reading level | "Rewrite at a 6th grade level; keep all facts" | Proofread numbers |
| Colour contrast | Paste a screenshot: "List any text that looks low-contrast and suggest darker hex colours" | A guess from pixels. Confirm with a contrast checker (4.5:1 for body text under WCAG AA) |
| Link and button text | "List every link that says 'click here', 'learn more' or 'read more' and rewrite it to say where it goes" | None significant |
| Form labels and error messages | Screenshot the booking form: "Which fields lack a visible label or rely on placeholder text? Rewrite the error messages to say how to fix the problem" | Inside a vendor widget you can only report it |
| Heading structure | Paste the page text: "Mark up one H1 and logical H2s; flag skipped levels" | Builder must let you set heading levels |
| Captions for videos | Auto-captions in the video tool, then correct breed and product names | Always review |
| Explaining a scan | Run the free WAVE checker (wave.webaim.org) or the axe browser extension, paste the errors: "Explain each and how to fix it in [builder]" | Automated scanners catch only part of the problems (commonly cited as 30 to 40%; model knowledge) |

What AI and scanners cannot verify: that the whole booking flow works with a keyboard only and with a screen reader. Test it yourself in five minutes: put the mouse away, use Tab, Shift+Tab, Enter and Space, and try to book. On an iPhone, turn on VoiceOver and try the same. If you get stuck inside the booking widget, send the vendor a screenshot; it is their code, but you are the one a plaintiff names.

## Thirty-minute combined check

- [ ] PageSpeed Insights mobile: LCP under 2.5 s on home and booking pages
- [ ] Hero image under 300 KB; no autoplay video; no image slider
- [ ] At most two third-party widgets on the home page
- [ ] Every photo has alt text; before/after pairs say breed and what was done
- [ ] Body text at least 16 px; contrast passes a checker
- [ ] Buttons at least thumb-sized (about 44 px tall) with clear labels
- [ ] Prices are text, not an image or PDF
- [ ] Phone number is tap-to-call
- [ ] Keyboard-only booking attempt succeeds or the block is reported to the vendor
- [ ] No accessibility overlay sold as "compliance"
- [ ] An accessibility line in the footer: "Trouble using this site? Call or text [number] and we will ask the booking questions and book you directly"

That footer line is cheap goodwill and gives anyone who struggles a route to book. It is not a legal defence.

## How a groomer makes money with this

- Run PageSpeed Insights tonight and paste the result into an assistant with the prompt above. Compressing the hero image and removing one widget is usually the whole job.
- Move the embedded booking widget off the home page and onto its own page behind a button.
- Batch-write alt text for your 20 best before/after photos in one sitting; it also helps image search and AI assistants understand what you groom.
- Cancel any overlay subscription sold as lawsuit protection and put that money into one hour of real fixes.
- Do the keyboard-only booking test once a quarter and after any software update.
