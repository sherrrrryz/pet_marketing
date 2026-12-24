"""Curated hub pages for the wiki.

Each hub is a dict:
  slug, title, short (card label), blurb (one line), intro (markdown),
  steps: [(heading, markdown text, [refs])]   refs are repo-root paths to a
         type folder ("03-pet-marketing/reviews-and-reputation") or a file
         ("02-pet-grooming/pricing/price-increase-playbook.md"). Refs that do
         not exist yet are skipped and listed in reports/hub-refs.txt.
  match: regex on type folder paths; matching types are listed automatically,
         with their playbooks, scripts, benchmarks and mistakes pages.
Links inside markdown use root-absolute paths: [text](/01-marketing/x/_overview.md)
"""

M, G, P, A, L, K = '01-marketing', '02-pet-grooming', '03-pet-marketing', '04-ai', '05-lead-conversion', '06-skills'
LG, LP = L + '/general', L + '/pet-industry-specifics'
AM, AG, AP = A + '/ai-x-marketing', A + '/ai-x-pet-grooming', A + '/ai-x-pet-marketing'

GOALS = [
    dict(
        slug='get-found', short='Get found', title='Get found by local pet owners',
        blurb='Show up when a nearby owner searches “dog groomer near me”: Google Business Profile, local SEO, listings and your website.',
        intro='''
Most new grooming clients start with a local search or a neighbour's recommendation, so being found is mostly a local-visibility job, not a content-marketing job. The order below is the order of payback for a typical salon or mobile groomer: claim and complete the free listings first, then make the website convert, then add proof (reviews, photos), and only then widen reach with social, neighbourhood groups and partners.

Work through the steps in order. Each links to the type that covers it in depth; start with that type's overview and its playbook.
''',
        steps=[
            ('1. Own your Google Business Profile', 'The map pack is where “near me” searches are decided. Categories, services, photos, hours and booking link come first.',
             [P + '/google-business-profile-local-seo', M + '/local-seo-google-business-profile', AM + '/ai-for-local-seo', K + '/seo-and-local-seo']),
            ('2. Get listed everywhere owners look', 'Directories, marketplaces and neighbourhood apps send small but steady volumes of high-intent leads.',
             [M + '/local-listings-marketplaces-directories', P + '/lead-marketplaces-and-directories', P + '/nextdoor-and-neighborhood-groups']),
            ('3. Make the website and booking page do their job', 'A visitor should see services, a price range, proof and a way to book within one screen.',
             [P + '/website-and-online-booking-conversion', M + '/website-conversion-optimization', LG + '/website-and-landing-page-conversion', LG + '/online-booking-flow']),
            ('4. Build proof: reviews and photos', 'Review count and recency drive both ranking and choice.',
             [P + '/reviews-and-reputation', M + '/reviews-reputation', P + '/social-media-content', P + '/pet-photo-and-video-production']),
            ('5. Position so the right owners pick you', 'A clear niche (doodles, cats, seniors, fear-free, mobile convenience) makes every channel work harder.',
             [M + '/positioning-branding', P + '/positioning-and-niches', P + '/how-owners-choose-and-switch-groomers', M + '/market-research-segmentation']),
            ('6. Be found by AI assistants too', 'Owners increasingly ask ChatGPT or Google AI for a groomer. The inputs are the same listings and reviews, structured well.',
             [AM + '/ai-search-and-aeo', K + '/ai-search-optimization']),
        ],
        match=r'local-seo|google-business|listings|directories|nextdoor|website|positioning|ai-search|seo-and|brand-identity|van-wraps|social-media-content',
    ),
    dict(
        slug='convert-leads', short='Convert leads', title='Convert new leads into bookings',
        blurb='Turn calls, texts, DMs and web inquiries into first appointments: speed, scripts, quotes, objections and follow-up.',
        intro='''
A grooming business usually loses more new clients between the inquiry and the booking than it could ever buy back with ads. The leak has a predictable shape: the call goes unanswered because hands are on a dog, the text reply comes four hours later, the quote is a bare number, and nobody follows up. Fixing those four things is the cheapest growth available.

This guide follows one lead from first contact to a kept first appointment and then to a standing rebook.
''',
        steps=[
            ('1. Answer fast, or capture the miss', 'Response time is the single largest controllable factor. Solo groomers need a system that works while their hands are busy.',
             [LG + '/speed-to-lead', LG + '/missed-calls-and-after-hours', LP + '/solo-groomer-hands-busy-problem', AG + '/ai-receptionist-and-phone', AM + '/ai-lead-capture-chat-and-dm']),
            ('2. Handle the conversation', 'Phone, text and DM each need a slightly different script; all of them end by offering two appointment times.',
             [LG + '/phone-call-handling', LG + '/text-and-sms-conversion', LG + '/chat-dm-and-gbp-messaging', P + '/inquiry-and-phone-conversion', M + '/sales-phone-scripts', LP + '/grooming-scripts-and-templates']),
            ('3. Quote so the price converts', 'Ask the intake questions first, give a range tied to coat and size, and anchor it to what is included.',
             [LG + '/pricing-disclosure-and-quotes', LP + '/grooming-intake-before-quoting', LP + '/grooming-price-ranges-that-convert', G + '/pricing/quoting-scripts-and-estimates.md']),
            ('4. Answer the objection behind the question', 'Price is asked first, but trust and safety decide the booking.',
             [LG + '/objection-handling', LG + '/trust-signals-at-decision-point', LP + '/pet-owner-trust-and-safety-questions', LP + '/meet-and-greets-and-salon-tours', LP + '/vaccination-requirements-as-barrier']),
            ('5. Remove booking friction', None,
             [LG + '/online-booking-flow', LP + '/grooming-booking-policies-at-first-contact', LG + '/first-time-offers-and-risk-reversal', LP + '/lead-times-and-next-opening-problem', LG + '/waitlists-and-full-book']),
            ('6. Follow up the ones who did not book', 'Most unbooked leads never hear from the groomer again. A three-touch cadence recovers a meaningful share.',
             [LG + '/follow-up-cadences', LG + '/lead-nurture-and-reactivation', LG + '/lead-tracking-crm-pipeline', LG + '/calling-texting-compliance']),
            ('7. Get them to show up, then rebook', None,
             [LG + '/booked-to-show-conversion', G + '/no-shows-deposits', LP + '/first-visit-to-standing-appointment', P + '/rebooking-and-retention']),
            ('8. Measure the funnel', None,
             [LG + '/funnel-metrics-and-benchmarks', LP + '/grooming-funnel-benchmarks', LG + '/funnel-leak-diagnosis', M + '/booking-funnel', LP + '/groomer-dollar-math']),
        ],
        match=r'05-lead-conversion/|booking-funnel|inquiry-and-phone|sales-phone|ai-receptionist|ai-lead-capture|lead-handling',
    ),
    dict(
        slug='fill-the-book', short='Fill the book', title='Fill the book',
        blurb='Go from empty slots to a full schedule: launch tactics, offers, local partners, route density and the first 100 clients.',
        intro='''
An empty slot is the most expensive thing in a grooming business: the rent, van payment and groomer are already paid for. Filling the book means stacking three sources of appointments in a deliberate order: clients you already have (rebooking and win-back), people already looking (search, listings, referrals), and people you have to interrupt (ads, mail, events).

Start at the top. Only spend money on step 4 once steps 1 to 3 are running.
''',
        steps=[
            ('1. Know your capacity and the gap', 'Count open slots per week and put a dollar value on them before choosing tactics.',
             [G + '/capacity-scheduling', G + '/unit-economics', M + '/customer-lifetime-value-unit-economics']),
            ('2. Rebook and reactivate before buying new clients', None,
             [P + '/rebooking-and-retention', M + '/lapsed-customer-reactivation', P + '/reminders-email-sms-winback', G + '/recurring-revenue-programs']),
            ('3. Capture the demand that already exists', None,
             ['hub:get-found', 'hub:convert-leads', P + '/referral-programs', P + '/local-partnerships']),
            ('4. Create demand with offers and outreach', 'Use first-visit offers that do not train clients to wait for discounts.',
             [P + '/grooming-offers', M + '/offers-pricing-psychology', P + '/seasonal-and-holiday-campaigns', P + '/paid-ads-for-groomers', P + '/direct-mail-and-print', P + '/community-events-and-rescues', M + '/partnerships-community-marketing']),
            ('5. Business-type specifics', None,
             [P + '/mobile-route-density-marketing', P + '/home-based-groomer-marketing', P + '/launch-and-grand-opening', P + '/multi-location-and-franchise-marketing']),
            ('6. Plan and budget the year', None,
             [P + '/twelve-month-marketing-plans', P + '/marketing-budget-and-channel-mix']),
        ],
        match=r'capacity|rebooking|reactivation|grooming-offers|offers-pricing|launch|route-density|partnership|waitlist|referral|twelve-month|budget',
    ),
    dict(
        slug='rebook-and-retain', short='Rebook and retain', title='Rebook and retain clients',
        blurb='Standing appointments, reminders, win-back, memberships and the client experience that keeps dogs coming back on cycle.',
        intro='''
Grooming is a repeat-purchase business with a natural cycle of four to eight weeks, so retention is worth more than acquisition: a client kept for three years is worth dozens of first visits. The highest-leverage habit is rebooking before the client leaves the building; everything else in this guide is a backstop for when that does not happen.
''',
        steps=[
            ('1. Rebook at checkout and build standing appointments', None,
             [P + '/rebooking-and-retention', G + '/recurring-revenue-programs', G + '/capacity-scheduling/rebooking-cadence-and-standing-appointments.md', LP + '/first-visit-to-standing-appointment']),
            ('2. Remind, confirm and stop no-shows', None,
             [P + '/reminders-email-sms-winback', G + '/no-shows-deposits', M + '/email-sms-marketing', AG + '/no-show-prediction-and-prevention']),
            ('3. Win back lapsed clients', None,
             [M + '/lapsed-customer-reactivation', AP + '/ai-rebooking-and-winback', AM + '/predictive-analytics-and-churn']),
            ('4. Lock in frequency with memberships and packages', None,
             [P + '/memberships-and-subscriptions', M + '/retention-loyalty-memberships', P + '/grooming-offers/bundles-and-packages.md']),
            ('5. Make the experience worth returning for', None,
             [P + '/client-experience-as-marketing', M + '/customer-experience-service-recovery', G + '/customer-service-experience', P + '/policies-and-client-communication']),
            ('6. Know what a client is worth', None,
             [M + '/customer-lifetime-value-unit-economics', P + '/customer-segments-and-high-value-clients', G + '/customer-types-expectations']),
        ],
        match=r'rebook|retention|reminder|winback|reactivation|membership|recurring|loyalty|client-experience|customer-experience|no-show|churn|lifetime-value|lifecycle',
    ),
    dict(
        slug='raise-prices-and-upsell', short='Raise prices and upsell', title='Raise prices without losing clients, and lift the average ticket',
        blurb='Price by time and coat, announce increases well, add surcharges, and sell add-ons, packages and retail.',
        intro='''
Price is the fastest profit lever a groomer has: a 10% increase on a full book drops almost entirely to the bottom line, while 10% more dogs means 10% more labour. Most groomers under-charge because they price by breed list rather than by time, and because they fear losing clients. The entries below cover the math (what a table hour must earn), the method (how to raise prices and who will actually leave), and the ticket-lifters that work even without a list-price change.
''',
        steps=[
            ('1. Work out what you need to charge', None,
             [G + '/pricing', G + '/unit-economics', G + '/pricing/price-per-hour-method.md', G + '/pricing/us-canada-price-benchmarks.md']),
            ('2. Raise prices and say it well', 'Expect a small share of price-sensitive clients to leave; the math almost always still favours the increase.',
             [G + '/pricing/price-increase-playbook.md', P + '/price-increases-and-communication', M + '/offers-pricing-psychology']),
            ('3. Charge for difficulty: surcharges and fees', None,
             [G + '/pricing/surcharges-and-fees.md', G + '/no-shows-deposits', G + '/client-policies-forms']),
            ('4. Add-ons and upgrades at check-in', None,
             [G + '/add-ons-upsells', P + '/add-ons-and-upsells', M + '/upsell-cross-sell-average-ticket', AP + '/ai-upsell-and-add-on-recommendations']),
            ('5. Packages, memberships and retail', None,
             [P + '/grooming-offers', P + '/memberships-and-subscriptions', G + '/recurring-revenue-programs', G + '/retail-and-product-sales', P + '/retail-and-product-sales']),
            ('6. Quote the new prices to new leads', None,
             [LP + '/grooming-price-ranges-that-convert', LG + '/pricing-disclosure-and-quotes', AG + '/ai-dynamic-pricing-and-quoting']),
        ],
        match=r'pricing|price-|add-ons|upsell|retail|membership|offers|average-ticket|service-menu',
    ),
    dict(
        slug='reviews-and-referrals', short='Reviews and referrals', title='Get more reviews and referrals',
        blurb='Ask at the right moment, respond well, recover from bad reviews, and build referral and partner programs that pay.',
        intro='''
Reviews and referrals are the two channels where a small groomer beats a chain: owners trust a neighbour's word and a wall of recent five-star reviews more than any ad. Both run on the same trigger, the pickup moment, when the dog looks its best and the owner is happiest. Build the ask into checkout and the rest is follow-through.
''',
        steps=[
            ('1. Ask for reviews systematically', None,
             [P + '/reviews-and-reputation', M + '/reviews-reputation', AM + '/ai-review-management', K + '/reviews-referrals-and-reputation']),
            ('2. Respond, and recover from the bad ones', None,
             [M + '/customer-experience-service-recovery', G + '/customer-service-experience', M + '/legal-compliance']),
            ('3. Run a referral program', None,
             [P + '/referral-programs', M + '/referrals-word-of-mouth', AP + '/ai-loyalty-referral-and-community']),
            ('4. Borrow other businesses’ clients', 'Vets, trainers, daycares, rescues and pet stores see your future clients first.',
             [P + '/local-partnerships', M + '/partnerships-community-marketing', P + '/community-events-and-rescues']),
            ('5. Turn proof into bookings', None,
             [LG + '/trust-signals-at-decision-point', P + '/client-experience-as-marketing', P + '/social-media-content']),
        ],
        match=r'review|reputation|referral|word-of-mouth|partnership|community|trust-signals',
    ),
    dict(
        slug='ads', short='Ads', title='Run ads that pay back',
        blurb='Google Search and Local Services Ads, Meta, Nextdoor, mail and print: what to run, budgets, tracking and when not to advertise.',
        intro='''
Ads are an accelerator, not a foundation. They pay back when three things are already true: the listing and reviews are strong, inquiries are answered quickly, and you know what a new client is worth. If any of those is missing, fix it first (see the guides on getting found and converting leads). When they are in place, a small search budget aimed at high-intent local queries is usually the first ad dollar worth spending.
''',
        steps=[
            ('1. Decide what a new client is worth and what you can pay', None,
             [M + '/customer-lifetime-value-unit-economics', P + '/marketing-budget-and-channel-mix', LP + '/groomer-dollar-math']),
            ('2. Search and Local Services Ads', None,
             [M + '/paid-search', P + '/paid-ads-for-groomers', P + '/paid-ads-for-groomers/google-search-ads.md', AM + '/ai-paid-ads', K + '/paid-ads']),
            ('3. Social, neighbourhood and offline', None,
             [M + '/paid-social', P + '/nextdoor-and-neighborhood-groups', P + '/direct-mail-and-print', P + '/van-wraps-signage-storefront', P + '/pet-influencers-and-creators']),
            ('4. Send the click somewhere that converts', None,
             [LG + '/website-and-landing-page-conversion', M + '/website-conversion-optimization', LG + '/lead-sources-and-intent', K + '/cro-and-landing-pages']),
            ('5. Track it', None,
             [M + '/marketing-analytics-attribution', LG + '/lead-tracking-crm-pipeline', LG + '/ab-testing-booking-funnel', AM + '/ai-marketing-analytics-and-reporting', K + '/analytics-and-reporting']),
        ],
        match=r'paid-|ads|direct-mail|landing-page|attribution|analytics|lead-sources|influencer|van-wraps',
    ),
    dict(
        slug='ai', short='AI', title='Use AI in a grooming business',
        blurb='Where AI earns its keep today: answering the phone, lead capture, reminders and win-back, reviews, content, and back-office work.',
        intro='''
For a grooming business, AI is useful in exactly the places where the owner's hands are busy or the task is repetitive text: answering missed calls, replying to messages, drafting review responses, writing rebooking and win-back messages, and producing social posts. It is not yet a substitute for judgment about a dog on the table. Start with one workflow that recovers lost revenue (missed calls is usually the largest), measure it for a month, then add the next.
''',
        steps=[
            ('1. Foundations: what it can and cannot do, and what it costs', None,
             [A + '/foundations', A + '/adoption-roadmap', A + '/cost-and-roi', A + '/build-vs-buy', A + '/risks-and-compliance']),
            ('2. Never miss a lead', None,
             [AG + '/ai-receptionist-and-phone', AM + '/ai-lead-capture-chat-and-dm', AG + '/ai-booking-and-scheduling', LG + '/conversion-automation-and-ai']),
            ('3. Keep the book full automatically', None,
             [AP + '/ai-rebooking-and-winback', AG + '/no-show-prediction-and-prevention', AP + '/personalized-pet-owner-messaging', AM + '/ai-crm-and-marketing-automation', AP + '/ai-pet-lifecycle-marketing']),
            ('4. Marketing output: reviews, content, local SEO, ads', None,
             [AM + '/ai-review-management', AM + '/generative-copywriting', AM + '/ai-social-media-management', AP + '/ai-pet-photo-and-video-content', AM + '/ai-for-local-seo', AM + '/ai-search-and-aeo', AM + '/ai-paid-ads']),
            ('5. Operations and back office', None,
             [AG + '/grooming-software-ai-features', AG + '/ai-client-communication-and-records', AG + '/mobile-route-optimization', AG + '/ai-bookkeeping-and-back-office', AG + '/ai-staff-training-and-sops', AG + '/ai-dynamic-pricing-and-quoting']),
            ('6. Tools, prompts and ready-made workflows', None,
             [A + '/tools-landscape', A + '/prompt-library', A + '/no-code-workflows', A + '/data-and-integrations', A + '/case-studies', 'hub:skills']),
        ],
        match=r'^04-ai/|conversion-automation-and-ai',
    ),
    dict(
        slug='skills', short='Skills', title='AI agent skills for groomers',
        blurb='Packaged skills, plugins and MCP servers you can install in an AI agent, compared by job: SEO, ads, reviews, email, CRM, bookkeeping.',
        intro='''
An agent skill is a packaged set of instructions and tools that makes an AI assistant (Claude, ChatGPT, Cursor and others) competent at one job, such as auditing a Google Business Profile or drafting an SMS win-back sequence. The skills domain catalogs the ones relevant to a local service business, says what each needs to run, and compares them per job. Use the comparison page in each category first; individual skill pages give the details.
''',
        steps=[
            ('1. Understand the ecosystem', None, [K + '/skill-ecosystems-and-collections', K + '/_comparison-matrix.md', K + '/_gaps-and-opportunities.md', K + '/pet-specific']),
            ('2. Skills for getting found', None, [K + '/seo-and-local-seo', K + '/ai-search-optimization', K + '/content-and-copy', K + '/social-and-video', K + '/design-and-brand']),
            ('3. Skills for converting and keeping clients', None, [K + '/lead-handling-and-sales', K + '/email-and-sms', K + '/crm-and-automation', K + '/reviews-referrals-and-reputation', K + '/cro-and-landing-pages']),
            ('4. Skills for ads, analysis and running the business', None, [K + '/paid-ads', K + '/analytics-and-reporting', K + '/research-and-competitive-intelligence', K + '/strategy-and-planning', K + '/ops-and-bookkeeping']),
            ('5. The knowledge behind the skills', None, [A + '/no-code-workflows', A + '/prompt-library', AM + '/agentic-marketing-workflows', A + '/ai-growth-agent-opportunity']),
        ],
        match=r'^06-skills/|agentic|no-code-workflows',
    ),
]

EXTRA_HUBS = [
    dict(
        slug='fill-a-new-groomers-book', short='New groomer', title="Fill a new groomer's book",
        blurb='You hired (or became) a new groomer with an empty column. A 90-day plan to get them to a full, rebooked schedule.',
        intro='''
A new groomer's empty column costs money every day, and how fast it fills decides whether the hire pays back. The plan has three phases. **Weeks 1 to 2:** route overflow and waitlist demand to the new column and reactivate lapsed clients, because those are free. **Weeks 3 to 8:** open the tap on new-client channels with a first-visit offer tied to the new groomer's slots only. **Weeks 6 to 12:** convert every first visit into a standing appointment so the column stays full without the offer.

Set a target before starting: dogs per day now, dogs per day at full, and the weekly new-client number that closes the gap given your rebook rate.
''',
        steps=[
            ('Before day one: capacity, pay and price', None,
             [G + '/capacity-scheduling', G + '/staffing-compensation', G + '/hiring-training-retention', G + '/unit-economics/revenue-per-groomer-per-day.md']),
            ('Weeks 1 to 2: use demand you already have', None,
             [LG + '/waitlists-and-full-book', LP + '/lead-times-and-next-opening-problem', M + '/lapsed-customer-reactivation', P + '/reminders-email-sms-winback', G + '/capacity-scheduling/waitlists-and-fill-the-gaps.md']),
            ('Weeks 3 to 8: bring in new clients for the open column', None,
             [P + '/grooming-offers', LG + '/first-time-offers-and-risk-reversal', P + '/google-business-profile-local-seo', P + '/referral-programs', P + '/local-partnerships', P + '/paid-ads-for-groomers', P + '/social-media-content']),
            ('Every inquiry: convert it', None,
             ['hub:convert-leads', LG + '/speed-to-lead', LP + '/grooming-scripts-and-templates']),
            ('Weeks 6 to 12: make them regulars', None,
             [LP + '/first-visit-to-standing-appointment', P + '/rebooking-and-retention', G + '/recurring-revenue-programs', P + '/reviews-and-reputation']),
            ('Track the ramp', None,
             [LG + '/funnel-metrics-and-benchmarks', G + '/unit-economics/kpi-dashboard.md', G + '/capacity-scheduling/metrics.md']),
        ],
    ),
    dict(
        slug='ai-for-a-solo-groomer', short='Solo + AI', title='AI for a solo groomer',
        blurb='One person, hands on a dog all day. The four AI set-ups that recover the most revenue for the least money and attention.',
        intro='''
A solo groomer cannot answer the phone during a groom, has no front desk, and does the marketing at 9pm. That is exactly the profile AI helps most, provided the set-up is cheap, needs no engineering, and fails safely. In order of payback:

1. **Missed-call text-back and an AI receptionist** so an inquiry gets an answer in under a minute.
2. **Automated reminders, rebooking nudges and win-back messages** from the grooming software you already pay for.
3. **Review requests and drafted replies.**
4. **A weekly batch of posts and a monthly Google Business Profile update**, drafted by a general assistant from your own photos.

Budget guide: most solo set-ups land well under the revenue of one recovered groom per month. Check the cost and ROI entries before buying anything.
''',
        steps=[
            ('The problem this solves', None, [LP + '/solo-groomer-hands-busy-problem', LG + '/missed-calls-and-after-hours', LG + '/speed-to-lead']),
            ('1. Answer every inquiry', None, [AG + '/ai-receptionist-and-phone', AM + '/ai-lead-capture-chat-and-dm', AG + '/ai-booking-and-scheduling', LG + '/conversion-automation-and-ai']),
            ('2. Rebook and win back on autopilot', None, [AP + '/ai-rebooking-and-winback', AG + '/grooming-software-ai-features', AG + '/no-show-prediction-and-prevention', G + '/software-booking-systems']),
            ('3. Reviews', None, [AM + '/ai-review-management', P + '/reviews-and-reputation']),
            ('4. Content in one hour a week', None, [AM + '/generative-copywriting', AM + '/ai-social-media-management', AP + '/ai-pet-photo-and-video-content', A + '/prompt-library']),
            ('Costs, risks and where to start', None, [A + '/cost-and-roi', A + '/adoption-roadmap', A + '/risks-and-compliance', A + '/build-vs-buy', AP + '/pet-owner-trust-and-ai-acceptance', G + '/home-based-grooming', P + '/home-based-groomer-marketing']),
        ],
    ),
    dict(
        slug='cut-no-shows', short='No-shows', title='Cut no-shows and protect the schedule',
        blurb='Deposits, card on file, reminder cadence, policies and scripts, plus the capacity math behind them.',
        intro='''
A no-show costs the full price of the groom plus the client who could have had the slot. The fix is a system, not a confrontation: a clear policy stated at first contact, a deposit or card on file, a reminder sequence that asks for confirmation, a waitlist to refill the slot, and a consistent rule for repeat offenders.
''',
        steps=[
            ('Policy and money', None, [G + '/no-shows-deposits', LP + '/grooming-booking-policies-at-first-contact', G + '/client-policies-forms', P + '/policies-and-client-communication']),
            ('Reminders and confirmation', None, [P + '/reminders-email-sms-winback', LG + '/booked-to-show-conversion', M + '/email-sms-marketing', LG + '/calling-texting-compliance']),
            ('Refill the slot', None, [LG + '/waitlists-and-full-book', G + '/capacity-scheduling']),
            ('Predict and prevent', None, [AG + '/no-show-prediction-and-prevention', AG + '/ai-booking-and-scheduling']),
        ],
        match=r'no-show|booked-to-show|waitlist',
    ),
    dict(
        slug='start-a-grooming-business', short='Launch', title='Launch a grooming business',
        blurb='Choosing a model, what it costs, licences and insurance, pricing from day one, and the opening marketing plan.',
        intro='''
The launch decisions that are hard to undo are the business model (storefront, mobile, home-based), the location or territory, and the opening price list. Get those right and the marketing is straightforward; get them wrong and no campaign fixes it. This guide orders the reading from irreversible decisions to opening-week tactics.
''',
        steps=[
            ('Choose the model and run the numbers', None, [G + '/business-models', G + '/unit-economics', G + '/startup-cost-financing', G + '/industry-market']),
            ('Legal, insurance and set-up', None, [G + '/licensing-regulation', G + '/insurance-liability', G + '/salon-buildout-layout', G + '/mobile-grooming-operations', G + '/home-based-grooming', G + '/equipment-tools-products', G + '/software-booking-systems']),
            ('Menu and prices', None, [G + '/service-menu', G + '/pricing', G + '/add-ons-upsells', G + '/client-policies-forms']),
            ('Position and brand', None, [M + '/positioning-branding', P + '/positioning-and-niches', P + '/brand-identity-and-naming', M + '/competitive-analysis', M + '/market-research-segmentation']),
            ('Opening marketing', None, [P + '/launch-and-grand-opening', 'hub:get-found', 'hub:fill-the-book', P + '/twelve-month-marketing-plans']),
        ],
    ),
]

BUSINESS_HUBS = [
    dict(
        slug='for-salon', short='Salon', title='Guide for independent salons', kicker='Business type', business='salon',
        file_match=r'salon|storefront|front-desk',
        blurb='Storefront salons: fill several tables, run a front desk, manage staff pay and walk-in visibility.',
        intro='''
An independent salon has fixed rent and several tables to fill, so its economics turn on utilisation: dogs per groomer per day and revenue per table hour. It also has something mobile and home-based groomers lack, a front desk and a street presence, which make phone conversion, retail and walk-in visibility real levers.
''',
        steps=[
            ('Economics and capacity', None, [G + '/unit-economics/salon-pnl-model.md', G + '/capacity-scheduling', G + '/staffing-compensation', G + '/hiring-training-retention', G + '/salon-buildout-layout']),
            ('Front desk and conversion', None, [LG + '/front-desk-training-and-accountability', LG + '/phone-call-handling', LP + '/meet-and-greets-and-salon-tours', G + '/customer-service-experience']),
            ('Ticket and retail', None, [G + '/add-ons-upsells', G + '/retail-and-product-sales', P + '/memberships-and-subscriptions']),
            ('Local visibility', None, [P + '/google-business-profile-local-seo', P + '/van-wraps-signage-storefront', P + '/reviews-and-reputation', P + '/local-partnerships']),
        ],
    ),
    dict(
        slug='for-mobile', short='Mobile', title='Guide for mobile groomers', kicker='Business type', business='mobile',
        file_match=r'mobile|van|route|house-call',
        blurb='Vans and house calls: premium pricing, route density, the hands-busy phone problem and a waitlist instead of a lobby.',
        intro='''
A mobile groomer sells convenience and one-on-one attention at a premium, with a hard cap of roughly four to seven dogs a day per van. Growth comes from price, route density (less driving per dog) and rebooking on a fixed cycle, not from volume. Marketing is hyper-local: the best new client lives on a street the van already visits.
''',
        steps=[
            ('Economics and operations', None, [G + '/mobile-grooming-operations', G + '/unit-economics/mobile-van-pnl-model.md', G + '/pricing/mobile-and-house-call-pricing.md', G + '/capacity-scheduling/route-planning-for-mobile.md', AG + '/mobile-route-optimization']),
            ('Marketing for density', None, [P + '/mobile-route-density-marketing', P + '/van-wraps-signage-storefront', P + '/nextdoor-and-neighborhood-groups', P + '/referral-programs']),
            ('Leads while your hands are busy', None, [LP + '/mobile-groomer-lead-conversion', LP + '/solo-groomer-hands-busy-problem', LG + '/missed-calls-and-after-hours', AG + '/ai-receptionist-and-phone', LG + '/waitlists-and-full-book']),
        ],
    ),
    dict(
        slug='for-home-based', short='Home-based', title='Guide for home-based solo groomers', kicker='Business type', business='home-based',
        file_match=r'home-based|solo|garage',
        blurb='One groomer, low overhead, limited capacity: zoning, positioning, pricing with confidence and marketing that costs time, not money.',
        intro='''
A home-based groomer has the lowest overhead and the tightest capacity in the industry. With four or five dogs a day as the ceiling, the goal is not more clients but better ones on a fixed cycle at a confident price. Marketing should be nearly free: Google Business Profile (mind the address rules), reviews, referrals and neighbourhood groups.
''',
        steps=[
            ('Set-up, rules and economics', None, [G + '/home-based-grooming', G + '/unit-economics/home-based-solo-pnl-model.md', G + '/licensing-regulation', G + '/insurance-liability']),
            ('Marketing on a small budget', None, [P + '/home-based-groomer-marketing', P + '/google-business-profile-local-seo', P + '/referral-programs', P + '/nextdoor-and-neighborhood-groups', P + '/reviews-and-reputation']),
            ('Handle leads alone', None, [LP + '/solo-groomer-hands-busy-problem', LG + '/lead-qualification-and-bad-fit', LP + '/grooming-lead-qualification-and-declines', 'hub:ai-for-a-solo-groomer']),
            ('Price and fill a small book well', None, [G + '/pricing', P + '/price-increases-and-communication', LG + '/waitlists-and-full-book', P + '/customer-segments-and-high-value-clients']),
        ],
    ),
    dict(
        slug='for-multi-location', short='Multi-location', title='Guide for multi-location owners and franchises', kicker='Business type', business='multi-location',
        file_match=r'multi-location|franchise|chain|fleet',
        blurb='Several salons or vans: consistent lead handling, per-location local SEO, staffing at scale, reporting and brand control.',
        intro='''
With several locations the problems change from doing the work to making the work consistent: every location answering leads the same way, every profile and review stream managed, pay plans that scale, and numbers that can be compared across sites. The entries below are the ones written for that scale, followed by every “by business type” comparison.
''',
        steps=[
            ('Operations and people at scale', None, [G + '/staffing-compensation', G + '/hiring-training-retention', AG + '/ai-multi-location-and-franchise-ops', G + '/mobile-grooming-operations/scaling-a-fleet.md', G + '/business-models']),
            ('Marketing across locations', None, [P + '/multi-location-and-franchise-marketing', P + '/google-business-profile-local-seo', M + '/local-seo-google-business-profile', P + '/paid-ads-for-groomers', M + '/marketing-analytics-attribution']),
            ('Lead handling and reporting', None, [LP + '/multi-location-grooming-lead-handling', LG + '/front-desk-training-and-accountability', LG + '/lead-tracking-crm-pipeline', LG + '/funnel-metrics-and-benchmarks', AM + '/ai-marketing-analytics-and-reporting']),
        ],
    ),
]

START_HERE = dict(
    slug='start-here', url='start-here.html', short='Start', title='Start here: a learning path', kicker='Learning path',
    blurb='New to the wiki? Read these in order. Seven stages, from knowing your numbers to automating with AI, about one evening each.',
    intro='''
The wiki has thousands of entries; you do not need most of them this month. This path picks the few that matter at each stage and puts them in the order a grooming owner should act on them. Each stage names what you should be able to do when you finish it. For every type linked below, read its overview first, then its playbook and its scripts.

**How the wiki is organised.** {DOMAINS}, each split into knowledge types, each type split into angle pages: fundamentals, playbook, benchmarks, scripts and templates, mistakes, by business type, metrics, revenue impact. Every page ends with a section called *How a groomer makes money with this*. If you are short on time, read only that section.
''',
    steps=[
        ('Stage 1. Know your numbers', '*You can state your revenue per groomer per day, what an empty slot costs and what a client is worth over two years.*',
         [G + '/unit-economics', G + '/capacity-scheduling', M + '/customer-lifetime-value-unit-economics', LP + '/groomer-dollar-math']),
        ('Stage 2. Stop the leaks', '*Inquiries get an answer in minutes, no-shows are rare, and most clients leave with their next appointment.*',
         ['hub:convert-leads', 'hub:cut-no-shows', 'hub:rebook-and-retain']),
        ('Stage 3. Price properly', '*Your prices are set from time and cost, you have a surcharge list, and you know how to announce an increase.*',
         ['hub:raise-prices-and-upsell', G + '/pricing', P + '/price-increases-and-communication']),
        ('Stage 4. Get found', '*Your Google Business Profile is complete, reviews arrive every week, and your website shows price ranges and a booking button.*',
         ['hub:get-found', 'hub:reviews-and-referrals']),
        ('Stage 5. Fill what is still empty', '*You have a first-visit offer, two local partners and a plan for the slow months.*',
         ['hub:fill-the-book', P + '/twelve-month-marketing-plans']),
        ('Stage 6. Pay for growth, carefully', '*You know your allowable cost per new client and run one tracked campaign.*',
         ['hub:ads', P + '/marketing-budget-and-channel-mix']),
        ('Stage 7. Automate', '*Missed calls, reminders, review requests and win-back run without you.*',
         ['hub:ai', 'hub:skills']),
        ('Pick your business type', None, ['hub:for-salon', 'hub:for-mobile', 'hub:for-home-based', 'hub:for-multi-location']),
    ],
    outro='''
## Other ways in

- [Knowledge graph](/graph.html): see how the types connect.
- [Tags](/tags/index.html): every entry by revenue lever, business type and angle.
- [Glossary](/glossary.html) and [A–Z index](/a-z.html).
''',
)

EXTRA_HUBS += [
    dict(
        slug='know-your-client', short='Clients', title='Understand pet owners and pick your best clients',
        blurb='Who books grooming, what they fear, how they choose and switch, and which segments are worth building the business around.',
        intro="""
Good marketing for a groomer starts with one fact: the buyer is trusting you with a family member. This guide covers who those buyers are, what makes them book now, and how to decide which of them to build around. Read it before rewriting your website, your price list or your ads.
""",
        steps=[
            ('Who they are and what they spend', None, [P + '/pet-owner-demographics-and-spending', G + '/customer-types-expectations', P + '/pet-industry-market-trends', AP + '/ai-pet-owner-behavior-data']),
            ('How they think and decide', None, [P + '/pet-owner-psychology-and-humanization', M + '/consumer-psychology-buyer-behavior', P + '/how-owners-choose-and-switch-groomers', P + '/customer-journey-and-booking-triggers']),
            ('Moments when they are ready to book', None, [LP + '/new-puppy-and-new-mover-triggers', LP + '/switcher-leads', LP + '/price-shoppers-vs-quality-seekers']),
            ('Choose who to build around', None, [P + '/customer-segments-and-high-value-clients', P + '/positioning-and-niches', M + '/market-research-segmentation', AM + '/ai-personalization-and-segmentation']),
            ('Know the competition', None, [P + '/competitor-teardowns', M + '/competitive-analysis', AP + '/big-players-ai', P + '/adjacent-pet-verticals']),
        ],
    ),
    dict(
        slug='specialty-pets', short='Specialties', title='Earn more from cats, puppies, seniors and difficult coats',
        blurb='The dogs and cats other groomers turn away: skills, safety, pricing and how to handle the inquiry.',
        intro="""
Specialty work can support a higher price because fewer groomers offer it. It also carries more risk and takes more time, so the order matters: get the handling and safety right, price for the real time, then market it.
""",
        steps=[
            ('Know the coat and the animal', None, [G + '/breed-coat-knowledge', G + '/cat-grooming', G + '/health-findings-vet-referral', G + '/certification-education']),
            ('Handle it safely', None, [G + '/safety-animal-handling', G + '/insurance-liability', G + '/client-policies-forms']),
            ('Price and quote it', None, [G + '/pricing', LP + '/photo-based-quoting', AG + '/computer-vision-coat-breed-style']),
            ('Convert the inquiry', None, [LP + '/breed-and-species-specific-leads', LP + '/first-groom-and-special-case-dogs', LP + '/pet-owner-trust-and-safety-questions']),
        ],
    ),
    dict(
        slug='content-that-books', short='Content', title='Make social posts, photos and copy that lead to bookings',
        blurb='A repeatable content routine from the grooms you already do, with copy, photo, video and AI help.',
        intro="""
A grooming business produces a before-and-after story with every dog. The work is capturing it consistently, writing copy that points to a booking, and not spending evenings on it. Judge content by inquiries and bookings, not likes.
""",
        steps=[
            ('Plan', None, [M + '/content-marketing', P + '/social-media-content', M + '/organic-social-short-video', M + '/seasonal-promotional-calendar']),
            ('Capture', None, [P + '/pet-photo-and-video-production', M + '/creative-production-photo-video', AP + '/ai-pet-photo-and-video-content', AM + '/ai-short-video']),
            ('Write', None, [P + '/messaging-and-copy-bank', M + '/copywriting-persuasion', AM + '/generative-copywriting', AM + '/generative-images-and-design']),
            ('Borrow reach', None, [M + '/influencer-creator-ugc', P + '/pet-influencers-and-creators', M + '/pr-events']),
            ('See what works', None, [P + '/case-studies', P + '/marketing-metrics-and-benchmarks', M + '/experimentation-testing']),
        ],
    ),
    dict(
        slug='run-it-safely', short='Compliance', title='Stay legal, insured and financially sound',
        blurb='Licences, texting and review rules, insurance, taxes and safe operations. Reference material to check locally, not legal advice.',
        intro="""
Rules differ by state, province and city, and they change. Use these entries to learn which questions to ask, then confirm the answer with your local authority, insurer, accountant or lawyer.
""",
        steps=[
            ('Permission to operate', None, [G + '/licensing-regulation', G + '/insurance-liability', G + '/legal-structure-employment-law']),
            ('Marketing rules', None, [P + '/marketing-compliance-and-legal', M + '/legal-compliance', LG + '/calling-texting-compliance', A + '/risks-and-compliance']),
            ('Safe daily work', None, [G + '/safety-animal-handling', G + '/daily-operations-sops', G + '/health-findings-vet-referral', P + '/crisis-and-incident-communication']),
            ('Money and tax', None, [G + '/financial-management-taxes', AG + '/ai-business-planning-and-finance', AG + '/ai-bookkeeping-and-back-office']),
        ],
    ),
]

LEGAL = 'legal-structure-employment-law'
D = '08-industry-data'
EXTRA_HUBS += [
    dict(slug='groom-in-canada', short='Canada', title='Run a grooming business in Canada',
        blurb='Canadian prices, wages, rules, taxes, data and tools in one place, because most grooming advice online assumes the US.',
        intro="""
Prices, wages, tax, employment law and messaging rules all differ from the US, and several vary by province. Start with the entries below, then use the rest of the wiki for tactics that work the same on both sides of the border.
""",
        steps=[
            ('Business basics', None, [G + '/canada-specifics', G + '/licensing-regulation', G + '/financial-management-taxes', G + '/' + LEGAL]),
            ('Numbers', None, [D + '/canada', D + '/_key-numbers.md']),
            ('Marketing and AI', None, [M + '/legal-compliance', P + '/marketing-compliance-and-legal', A + '/ai-in-canada']),
        ]),
    dict(slug='hire-and-keep-groomers', short='Team', title='Hire, pay and keep good groomers',
        blurb='Recruiting, pay plans, training, incentives and health, so growth is not capped by empty tables.',
        intro="""
An unstaffed table earns nothing, and replacing a groomer costs weeks of revenue. Set a pay plan the business can afford first, then recruit, then protect the people you have.
""",
        steps=[
            ('Pay that works for both sides', None, [G + '/staffing-compensation', D + '/wages-and-labor', G + '/unit-economics', G + '/' + LEGAL]),
            ('Recruit', None, [G + '/hiring-training-retention', P + '/employer-brand-and-groomer-recruiting', M + '/employer-brand-staff-marketing', AG + '/ai-hiring-and-staffing']),
            ('Train and motivate', None, [G + '/certification-education', AG + '/ai-staff-training-and-sops', P + '/staff-marketing-incentives', LG + '/front-desk-training-and-accountability']),
            ('Keep people healthy', None, [G + '/groomer-health-career', G + '/safety-animal-handling']),
        ],
        voices=r'hiring|pay-commission|burnout|lessons'),
    dict(slug='handle-slow-seasons', short='Seasons', title='Handle slow seasons, peaks and new competitors',
        blurb='Fill the January dip, make more from December, and respond when a chain or new salon opens nearby.',
        intro="""
Demand for grooming rises and falls through the year in ways you can plan for. Sell the peak at full price, book the quiet weeks before they arrive, and treat a new competitor as a reason to tighten rebooking, not to cut prices.
""",
        steps=[
            ('See it coming', None, [G + '/seasonality', M + '/seasonal-promotional-calendar', AG + '/ai-seasonal-peak-planning']),
            ('Earn more from the peak', None, [P + '/seasonal-and-holiday-campaigns', LP + '/seasonal-and-holiday-demand-spikes', M + '/capacity-yield-management', AG + '/ai-profit-from-a-full-book']),
            ('Fill the dip', None, [P + '/slump-and-new-competitor-recovery', M + '/lapsed-customer-reactivation', P + '/rebooking-and-retention', G + '/ancillary-revenue-lines']),
            ('Face new competition', None, [G + '/competitors-chains-franchises', P + '/competitor-teardowns', P + '/how-owners-choose-and-switch-groomers']),
        ],
        voices=r'slow-season|clients-lost|chains'),
    dict(slug='expand-buy-or-sell', short='Grow or exit', title='Expand, franchise, buy or sell a grooming business',
        blurb='Second locations, franchise ownership, what a grooming business is worth and how a sale works.',
        intro="""
These are the largest money decisions an owner makes. Get the numbers of the current business in order first: they decide whether a second location is sensible and what a buyer will pay. Use an accountant and a lawyer before signing anything.
""",
        steps=[
            ('Is the business ready?', None, [G + '/unit-economics', G + '/scaling-multi-location', D + '/small-business-benchmarks']),
            ('Buy a franchise', None, [G + '/franchise-ownership', D + '/franchises-and-chains', G + '/competitors-chains-franchises']),
            ('Buy or sell', None, [G + '/buying-selling-valuation', AG + '/ai-buying-or-selling-a-grooming-business', LP + '/orphaned-client-leads']),
            ('Run more than one', None, [P + '/multi-location-and-franchise-marketing', AG + '/ai-multi-location-and-franchise-ops', LP + '/multi-location-grooming-lead-handling']),
        ],
        voices=r'buying-a-shop|chains-and'),
]

# Types added to existing guides after they were first written: (hub, step index, refs)
D = '08-industry-data'
ADDITIONS = [
    ('get-found', 5, [M + '/ai-search-visibility', P + '/ai-search-and-answer-engine-visibility']),
    ('get-found', 2, [AM + '/ai-website-and-conversion']),
    ('convert-leads', 2, [LP + '/photo-based-quoting']),
    ('convert-leads', 4, [LP + '/grooming-software-lead-capture']),
    ('fill-the-book', 0, [M + '/capacity-yield-management']),
    ('fill-the-book', 4, [M + '/route-density-neighborhood-marketing', M + '/launch-grand-opening-marketing', M + '/franchise-multi-location-marketing']),
    ('fill-the-book', 5, [M + '/marketing-budgeting-planning', M + '/seasonal-promotional-calendar', M + '/growth-strategy-frameworks']),
    ('rebook-and-retain', 1, [M + '/marketing-automation-crm']),
    ('rebook-and-retain', 4, [M + '/client-communication-report-cards']),
    ('raise-prices-and-upsell', 3, [P + '/staff-marketing-incentives']),
    ('ads', 2, [M + '/direct-mail-offline']),
    ('ads', 4, [P + '/marketing-metrics-and-benchmarks', P + '/grooming-marketing-software-stack', M + '/marketing-team-outsourcing-agencies']),
    ('ai', 4, [AG + '/ai-hiring-and-staffing', AG + '/pet-health-and-skin-detection']),
    ('ai', 5, [A + '/trends-and-outlook', AP + '/pet-tech-ai-startups', AM + '/ai-market-research']),
    ('for-multi-location', 1, [M + '/franchise-multi-location-marketing']),
    ('for-mobile', 1, [M + '/route-density-neighborhood-marketing']),
    ('know-your-client', 0, [D + '/pet-owner-demographics', D + '/pet-population-and-breeds', D + '/consumer-spending']),
    ('raise-prices-and-upsell', 0, [D + '/prices-and-inflation', D + '/_key-numbers.md']),
    ('ads', 0, [D + '/marketing-benchmarks']),
    ('convert-leads', 7, [D + '/marketing-benchmarks']),
    ('start-a-grooming-business', 0, [D + '/_how-to-size-your-local-market.md', D + '/market-size-and-growth', D + '/small-business-benchmarks', D + '/regional-and-state-data']),
    ('fill-a-new-groomers-book', 0, [D + '/wages-and-labor']),
    ('for-salon', 0, [D + '/small-business-benchmarks', D + '/wages-and-labor']),
    ('for-multi-location', 0, [D + '/franchises-and-chains', D + '/company-filings']),
    ('raise-prices-and-upsell', 4, [M + '/payments-checkout-tipping', G + '/ancillary-revenue-lines']),
    ('reviews-and-referrals', 3, [P + '/local-press-awards-and-pr', LP + '/partner-and-in-house-leads', LP + '/vet-clinic-and-sedation-referrals']),
    ('fill-the-book', 4, [P + '/small-town-and-rural-marketing']),
    ('fill-the-book', 2, [LP + '/orphaned-client-leads', LP + '/lapsed-home-groomer-leads', P + '/bilingual-and-multicultural-marketing']),
    ('specialty-pets', 3, [LP + '/cat-grooming-lead-conversion', LP + '/matted-coat-conversation-and-release', AG + '/ai-for-cat-grooming', LP + '/vet-clinic-and-sedation-referrals']),
    ('convert-leads', 7, [LP + '/grooming-funnel-tests']),
    ('rebook-and-retain', 4, [LP + '/first-visit-disputes-and-recovery', LP + '/pet-loss-and-sensitive-replies']),
    ('for-multi-location', 2, [LP + '/mobile-fleet-dispatch-and-booking']),
    ('for-multi-location', 0, [G + '/scaling-multi-location', G + '/franchise-ownership']),
    ('for-mobile', 2, [LP + '/mobile-fleet-dispatch-and-booking']),
    ('start-a-grooming-business', 0, [LP + '/less-typical-grooming-businesses', D + '/business-counts-and-employment', D + '/trade-surveys']),
    ('know-your-client', 4, [G + '/competitors-chains-franchises']),
    ('ai', 4, [D + '/technology-and-software-benchmarks']),
    ('start-here', 0, [D + '/_key-numbers.md']),
]
for _slug, _i, _refs in ADDITIONS:
    _st = next(h for h in GOALS + EXTRA_HUBS + BUSINESS_HUBS + [START_HERE] if h['slug'] == _slug)['steps'][_i][2]
    _st.extend(r for r in _refs if r not in _st)

ALL_HUBS = GOALS + EXTRA_HUBS + BUSINESS_HUBS + [START_HERE]
