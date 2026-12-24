"""Which rules from BEFORE-YOU-ACT.md to show on which pages.

The rule text always comes from BEFORE-YOU-ACT.md at build time. Rules are found
by their wording, not their number, so the file can be reordered freely. If a
pattern stops matching, the build summary lists it under "rule patterns".

TOPICS: (name, regex on page path, [regex on the rule's text, ...]) in priority order.
"""
import re

W = r'(?:^|[-/_])'      # word start in a path
Z = r'(?:$|[-/_.])'     # word end

ALONE = r'^Never leave a pet alone'
HEAT = r'^Overheating'
MUZZLE = r'^Muzzles'
MEDS = r'^No medicines'
WORK = r'^Workplace'
INSURED = r'^Insurance in force'
CALLS = r'^Recorded calls'
ESCAPE = r'^Escaped pet'
HURT = r'^Hurt or seriously ill'
SLOT = r'^Before offering a slot'
PUPPY = r'^Puppies'
MAT = r'^Matted coats'
NICK = r'^Nicks and injuries'
SPEED = r'^Never reward speed'
INSURER = r'^After an injury'
NOSHOW = r'^No-show fees'
DISCOUNT = r'^Discounts'
RISE = r'^Price rises and new fees'
MEMBER = r'^Price rises on auto-renewing'
PREPAID = r'^Prepaid value'
STOP = r'^Set a stop point'
EMAIL = r'^Marketing email'
TRUE = r'^Say only what is true'
PHOTOS = r'^Photos'
VETS = r'^Vets'
HOME = r'^Working from home'
BITE = r'^Bite to a person'
JUDGE = r'^Judge every idea'
TRIAL = r'^Trials and helpers'
TEXTS = r'^Marketing texts'
REMIND = r'^Appointment reminders'
REVIEWS = r'^Reviews'
DATA = r'^Client data'
AUTO = r'^AI and automation'
RENT = r'^Table and booth renters'
LEAVE = r'^Leaving a job'
LEASE = r'^Leases'

TOPICS = [
    ('escapes', W + r'(?:escapes?|escaped|lost-pets?|lost-dogs?|runaway)' + Z, [ESCAPE, HURT, INSURER]),
    ('heat and drying', W + r'(?:dryers?|drying|heat|brachycephalic\w*|flat-faced)' + Z, [HEAT, ALONE, HURT]),
    ('safety', W + r'(?:safety|safely|(?:animal|pet|dog|cat)-handling|handling-and-restraint|handling-and-safety|low-stress\w*|restraint|escape)' + Z, [HURT, ALONE, HEAT, NICK, ESCAPE, SPEED]),
    ('incidents', W + r'(?:incidents?|(?<!burnout-)(?<!ergonomics-and-)injur\w*|first-aid|crisis|claims-(?:scenarios|and-denied\w*)|pet-loss|emergenc\w*|client-disputes|first-visit-disputes)' + Z, [HURT, NICK, INSURER]),
    ('bites', W + r'(?:bites?|aggress\w*|reactive|muzzle|workers-comp\w*)' + Z, [BITE, MUZZLE, SLOT]),
    ('health', r'(?<!groomer-)' + W + r'(?:pet-health|health-findings|skin|senior(?!-living)|seniors|sedation|parasites|common-findings|flea\w*|special-needs|special-case|specialty-pets)' + Z, [HURT, MEDS, SLOT]),
    ('puppies', W + r'(?:puppy|puppies)' + Z, [PUPPY, SLOT]),
    ('matting', W + r'(?:matt\w*|dematting|shave-down)' + Z, [MAT]),
    ('cats', W + r'cats?' + Z, [SLOT, HURT, MEDS, MAT]),
    ('no-shows', W + r'(?:no-shows?|deposits?|cancel\w*|card-on-file|late-pickup|chargebacks?)' + Z, [NOSHOW, REMIND]),
    ('texting', W + r'(?:sms|text|texts|texting|reminders?|winback|win-back|reactivation|lapsed|follow-up)' + Z, [TEXTS, REMIND]),
    ('email', W + r'(?:email|newsletter\w*|canada-casl|can-spam)' + Z, [EMAIL, TEXTS]),
    ('canada', W + r'(?:canada|canadian)' + Z, [EMAIL, NOSHOW]),
    ('price rises', W + r'(?:price-increases?|raising-prices|raise-prices|surcharges\w*|(?<!referral-)(?<!processing-)(?<!show-)(?<!cancellation-)fees)' + Z, [RISE, JUDGE]),
    ('memberships', W + r'(?:memberships?|subscriptions?|auto-renewal|recurring-revenue\w*)' + Z, [MEMBER, DISCOUNT, PREPAID]),
    ('prepaid', W + r'(?:prepaid|packages?|gift-cards?|bundles?)' + Z, [PREPAID, DISCOUNT]),
    ('discounts', W + r'(?:discounts?|discounting|offers?|loyalty)' + Z, [DISCOUNT, JUDGE]),
    ('pricing', W + r'(?:pricing|prices?|quoting|quotes?)' + Z, [RISE, JUDGE]),
    ('booth rental', W + r'(?:booth|renters?|going-independent|non-competes?|client-ownership|orphaned\w*)' + Z, [RENT, LEAVE]),
    ('hiring', W + r'(?:hiring|hire|staff|staffing|compensation|recruit\w*|working-test|apprenticeship|pay-plan|commission|incentives|employment|wages?)' + Z, [TRIAL, SPEED]),
    ('reviews', W + r'(?:(?<!contract-)(?<!marketing-)(?<!call-)reviews?(?!-and-coaching)|reputation)' + Z, [REVIEWS]),
    ('photos', W + r'(?:photos?|photography|video|ugc|influencers?|creators?|media-consent)' + Z, [PHOTOS]),
    ('vets', W + r'(?:vets?|veterinar\w*|partnerships?|partner)' + Z, [VETS]),
    ('claims', W + r'(?:trust|trust-signals|certification\w*|proof\w*|ad-copy|copywriting|copy-bank)' + Z, [TRUE]),
    ('home-based', W + r'(?:home-based\w*|home-occupation|zoning\w*|garage\w*)' + Z, [HOME]),
    ('insurance', W + r'(?:insurance|liability|insured|bailee)' + Z, [INSURED, INSURER]),
    ('workplace', W + r'(?:ergonomics\w*|groomer-health\w*|burnout|equipment\w*|plumbing\w*)' + Z, [WORK]),
    ('leases', W + r'(?:leases?|buildout|site-selection)' + Z, [LEASE, STOP]),
    ('ads and spending', W + r'(?:ads|paid-search|paid-social|direct-mail|budget|marketing-budget|expansion|scaling)' + Z, [STOP]),
    ('intake', W + r'(?:intake|qualification|first-groom|vaccination\w*)' + Z, [SLOT]),
    ('calls', W + r'(?:phone(?!-photo)|(?<!house-)(?<!demo-)calls?(?!-to-action|-waste)|calling|receptionist|voicemail|ivr|call-tracking|call-recording)' + Z, [CALLS]),
    ('AI and automation', r'^(?:04-ai|06-skills)/|' + W + r'(?:ai|automation)' + Z, [AUTO, DATA]),
]
MAX_RULES = 5
# Pages with the standard "Safety first" callout: a rule is left out of the box when the
# callout already says it (rule pattern, words to look for in the callout), and the box is shorter.
MAX_WITH_CALLOUT = 2
CALLOUT_COVERS = [
    (HURT, r'hurt or unwell pet'),
    (SLOT, r'bites, health, age and vaccines'),
    (MAT, r'mat circling'),
]
# Reference data, nothing to act on: these pages get the one-line notice only.
NO_BOX = r'^08-industry-data/'

# (path, rule pattern that must show, or None) and (path, pattern that must not show).
# Run by check.py, so a careless edit to TOPICS is caught.
MUST = [
    ('03-pet-marketing/crisis-and-incident-communication/escape-communication', ESCAPE),
    ('02-pet-grooming/safety-animal-handling/_overview', HURT), ('02-pet-grooming/safety-animal-handling/dryer-and-heat-safety', HEAT),
    ('05-lead-conversion/general/phone-call-handling/_overview', CALLS), ('02-pet-grooming/no-shows-deposits/policy-design', NOSHOW),
    ('02-pet-grooming/pricing/price-increase-playbook', RISE), ('02-pet-grooming/cat-grooming/_overview', MEDS),
    ('03-pet-marketing/reviews-and-reputation/_overview', REVIEWS), ('04-ai/prompt-library/_overview', AUTO),
    ('02-pet-grooming/service-menu/puppy-intro-program', PUPPY), ('02-pet-grooming/hiring-training-retention/_overview', TRIAL),
]
MUST_NOT = [
    ('05-lead-conversion/general/phone-call-handling/_overview', HURT), ('05-lead-conversion/general/objection-handling/_overview', HURT),
    ('02-pet-grooming/business-models/house-call', CALLS), ('01-marketing/website-conversion-optimization/calls-to-action', CALLS),
    ('01-marketing/legal-compliance/lease-and-contract-review', REVIEWS), ('01-marketing/legal-compliance/claims-you-can-and-cannot-make', HURT),
]


def rules_for(path):
    """Rule patterns for a page path without .md, best match first (same scoring as build.py)."""
    folder, _, name = path.rpartition('/')
    ranked = []
    for i, (_, prx, rrx) in enumerate(TOPICS):
        sc = 2 if re.search(prx, name) else 1 if re.search(prx, folder + '/') else 0
        if sc:
            ranked.append((-sc, i, rrx))
    out = []
    for _, _, rrx in sorted(ranked, key=lambda x: x[:2]):
        out += [r for r in rrx if r not in out]
    return out[:MAX_RULES]


def self_test():
    bad = ['%s should show %s' % (p, r) for p, r in MUST if r not in rules_for(p)]
    return bad + ['%s should not show %s' % (p, r) for p, r in MUST_NOT if r in rules_for(p)]
