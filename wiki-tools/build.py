#!/usr/bin/env python3
"""Static wiki generator for the pet-grooming growth knowledge base.

    python3 wiki-tools/build.py            # incremental build into wiki/
    python3 wiki-tools/build.py --clean    # ignore the render cache

Reads every .md under the NN-domain folders at the repo root (read-only) and
writes a self-contained site to wiki/ that works from file:// with no server.
Standard library only. See README.md in this folder.
"""
import functools
import hashlib
import html
import json
import multiprocessing
import os
import pickle
import posixpath
import re
import sys
import time
from collections import Counter, defaultdict
from urllib.parse import unquote

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, 'wiki')
REPORTS = os.path.join(HERE, 'reports')
CACHE = os.path.join(HERE, '.cache', 'render.pickle')
sys.path.insert(0, HERE)
import mdlite  # noqa: E402
import hubs as hubcfg  # noqa: E402
import rules as rulecfg  # noqa: E402
import scripts_detect  # noqa: E402

SITE = 'Pet Grooming Growth Wiki'
E = lambda s: html.escape(str(s), quote=True)

DOMAIN_META = {
    '01-marketing': ('Marketing', 'General marketing and growth: strategy, channels, pricing psychology, retention, analytics and local marketing, with grooming examples.'),
    '02-pet-grooming': ('Pet grooming business', 'The trade and the business itself: services, pricing, capacity, staffing, unit economics, regulation, equipment and clients.'),
    '03-pet-marketing': ('Pet marketing', 'Marketing applied to grooming: how pet owners choose, local channels, offers, rebooking, reviews, referrals and playbooks.'),
    '04-ai': ('AI for groomers', 'AI applied to marketing, grooming operations and pet marketing: tools, prompts, workflows, costs and risks.'),
    '05-lead-conversion': ('Lead conversion', 'From first inquiry to first kept appointment: speed to lead, phone and text handling, quotes, objections, follow-up and funnel metrics.'),
    '06-skills': ('AI agent skills', 'A catalog and comparison of packaged AI agent skills, plugins and MCP servers useful to a grooming business.'),
    '07-community-insights': ('Community insights', 'What groomers and pet owners say in their own words on Reddit and other forums: complaints, workarounds, prices and stories. First-hand anecdote, not verified data.'),
    '08-industry-data': ('Industry data', 'The numbers behind grooming in the US and Canada: market size, prices, wages, pet ownership, franchises and marketing benchmarks, with sources and a view on which figure to trust.'),
}
# Domains whose content is personal experience, not checked fact: labelled everywhere,
# never an auto-link target, never a glossary source.
ANECDOTE = {'07-community-insights'}
ANECDOTE_NOTE = ('<aside class="anecdote" role="note"><strong>First-hand anecdote.</strong> This page reports what individual groomers and pet owners '
                 'say on Reddit and other forums. It is personal experience: not verified, and not a representative sample. Use it for ideas and wording, '
                 'and check prices, rules, safety and health points against the other domains before acting.</aside>')
NUM = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve']
RULES_SRC = 'BEFORE-YOU-ACT.md'
MASTER_SRC = 'MASTER-SCRIPTS.md'
KEY_NUMBERS = '08-industry-data/_key-numbers.md'
LEVERS = {
    'acquisition': 'Win new clients: get found, get chosen, convert the inquiry.',
    'retention': 'Keep clients coming back: rebooking, reminders, win-back, experience.',
    'pricing': 'Charge what the work is worth: price setting, increases, surcharges.',
    'upsell': 'Raise the average ticket: add-ons, packages, retail, memberships.',
    'capacity': 'Fit more revenue into the same hours: scheduling, no-shows, staffing.',
    'cost': 'Spend less to earn the same: software, labor, supplies, ad waste.',
    'referral': 'Turn happy clients and partners into a steady source of new ones.',
    'other': 'Foundations, compliance and context that support the other levers.',
}
BUSINESS = {
    'salon': ('Independent salon', 'Storefront grooming salons with one location.'),
    'mobile': ('Mobile groomer', 'Van, trailer and house-call grooming.'),
    'home-based': ('Home-based solo groomer', 'One groomer working from a home or garage studio.'),
    'multi-location': ('Multi-location and franchise', 'Chains, franchises and owners with several salons or vans.'),
}
STD_KEYS = {'title', 'domain', 'type', 'angle', 'applies_to', 'revenue_lever', 'related',
            'sourcing', 'last_updated', 'builds_on', 'layer'}
REQUIRED_KEYS = ['title', 'domain', 'type', 'angle', 'applies_to', 'revenue_lever', 'related',
                 'sourcing', 'last_updated']
HIDDEN_FILES = {'_progress.md', '_agent-brief.md'}
ACR = {'ai': 'AI', 'seo': 'SEO', 'sms': 'SMS', 'crm': 'CRM', 'gbp': 'GBP', 'cro': 'CRO', 'dm': 'DM',
       'roi': 'ROI', 'aeo': 'AEO', 'sops': 'SOPs', 'sop': 'SOP', 'pnl': 'P&L', 'ltv': 'LTV',
       'clv': 'CLV', 'kpi': 'KPI', 'kpis': 'KPIs', 'faq': 'FAQ', 'faqs': 'FAQs', 'ppc': 'PPC',
       'lsa': 'LSA', 'us': 'US', 'tcpa': 'TCPA', 'ugc': 'UGC', 'nps': 'NPS', 'pos': 'POS',
       'mcp': 'MCP', 'gpt': 'GPT', 'llm': 'LLM', 'api': 'API', 'x': '×', 'ab': 'A/B', 'cpa': 'CPA',
       'cac': 'CAC', 'ga4': 'GA4', 'utm': 'UTM', 'qr': 'QR', 'hoa': 'HOA', 'sba': 'SBA',
       'bls': 'BLS', 'vs': 'vs', 'gpts': 'GPTs', 'llms': 'LLMs', 'dms': 'DMs', 'ivr': 'IVR'}
SMALL = {'and', 'or', 'of', 'the', 'to', 'for', 'in', 'on', 'a', 'an', 'as', 'at', 'by', 'with', 'vs'}
STOP = set('a an and are as at be by for from has have how in is it its of on or that the this to was what when where which who why will with you your not can do does if than then they their there these those we our us i my me so no yes but about into over per up out'.split())
WORD_RE = re.compile(r'[A-Za-z0-9]+')


def numword(n):
    return NUM[n] if n < len(NUM) else str(n)


def is_anecdote(domain):
    return domain in ANECDOTE


ANEC_CHIP = '<span class="chip sm anec">anecdote</span>'


def humanize(slug):
    words = [w for w in re.split(r'[-_]+', slug) if w]
    out = []
    for i, w in enumerate(words):
        lw = w.lower()
        if lw in ACR:
            out.append(ACR[lw])
        elif i == 0:
            out.append(w[:1].upper() + w[1:])
        else:
            out.append(w)
    return ' '.join(out) or slug


def clean_title(t):
    t = re.sub(r'\s*[—–:\-|]+\s*overview\s*$', '', t, flags=re.I)
    t = re.sub(r'\s*(?:\s[—–-]|[:|])\s*(?:type |domain )?overview\b.*$', '', t, flags=re.I) or t
    t = re.sub(r'\s*\(overview\)\s*$', '', t, flags=re.I)
    t = re.sub(r'^overview\s*[—–:\-|]+\s*', '', t, flags=re.I)
    t = re.sub(r'^overview of\s+', '', t, flags=re.I)
    t = t.strip()
    return t[:1].upper() + t[1:] if t else t


@functools.lru_cache(maxsize=None)
def stem(t):
    if len(t) > 3:
        if t.endswith('ies'):
            return t[:-3] + 'y'
        if t.endswith('sses'):
            return t[:-2]
        if t.endswith('s') and not t.endswith(('ss', 'us', 'is')):
            return t[:-1]
    return t


def rel(from_url, to_url):
    """Relative href from one output url to another (both relative to wiki root)."""
    frag = ''
    if '#' in to_url:
        to_url, frag = to_url.split('#', 1)
        frag = '#' + frag
    return _relpath(to_url, posixpath.dirname(from_url)) + frag


@functools.lru_cache(maxsize=1 << 18)
def _relpath(to_url, from_dir):
    """posixpath.relpath without its getcwd() calls; both paths are normalised and relative."""
    a = [x for x in from_dir.split('/') if x and x != '.']
    b = [x for x in to_url.split('/') if x and x != '.']
    i = 0
    while i < len(a) and i < len(b) and a[i] == b[i]:
        i += 1
    return '/'.join(['..'] * (len(a) - i) + b[i:]) or '.'


# ------------------------------------------------------------ frontmatter

def _unq(v):
    v = v.strip()
    if len(v) >= 2 and v[0] == v[-1] and v[0] in '"\'':
        v = v[1:-1]
    return v.strip()


def _split_commas(s):
    out, cur, q, depth = [], [], None, 0
    for c in s:
        if q:
            cur.append(c)
            if c == q:
                q = None
        elif c in '"\'':
            q = c
            cur.append(c)
        elif c in '([':
            depth += 1
            cur.append(c)
        elif c in ')]':
            depth = max(0, depth - 1)
            cur.append(c)
        elif c == ',' and depth == 0:
            out.append(''.join(cur))
            cur = []
        else:
            cur.append(c)
    out.append(''.join(cur))
    return [_unq(x) for x in out if x.strip()]


def _value(v):
    v = v.strip()
    if v.startswith('['):
        return _split_commas(v[1:-1] if v.endswith(']') else v[1:])
    if v in ('|', '>', '|-', '>-', '[]'):
        return ''
    return _unq(v)


def parse_frontmatter(text):
    issues = []
    text = text.lstrip('\ufeff')
    m = re.match(r'\s*---[ \t]*\n', text)
    if not m:
        return {}, text, ['no frontmatter block']
    rest = text[m.end():]
    m2 = re.search(r'^(?:---|\.\.\.)[ \t]*$', rest, re.M)
    if m2:
        block, body = rest[:m2.start()], rest[m2.end():]
    else:
        issues.append('frontmatter block is not closed with ---')
        lines = rest.split('\n')
        k = 0
        while k < len(lines) and (re.match(r'^[A-Za-z_][\w-]*\s*:', lines[k]) or re.match(r'^\s+-\s', lines[k])):
            k += 1
        block, body = '\n'.join(lines[:k]), '\n'.join(lines[k:])
    fm, key = {}, None
    for line in block.split('\n'):
        if not line.strip() or line.lstrip().startswith('#'):
            continue
        mk = re.match(r'^([A-Za-z_][\w-]*)\s*:(?:\s+(.*))?$', line)
        if mk and not line[0].isspace():
            key = mk.group(1).lower().replace('-', '_')
            fm[key] = _value(mk.group(2) or '')
        elif key and re.match(r'^\s*-\s+', line):
            v = fm.get(key)
            if not isinstance(v, list):
                v = [] if not v else [v]
            v.append(_unq(re.sub(r'^\s*-\s+', '', line)))
            fm[key] = v
        elif key and line[0].isspace() and isinstance(fm.get(key), str):
            fm[key] = (fm[key] + ' ' + line.strip()).strip()
        else:
            issues.append('unparsed frontmatter line: %s' % line.strip()[:60])
    return fm, body, issues


def as_list(v):
    if v is None or v == '':
        return []
    if isinstance(v, list):
        return [str(x).strip() for x in v if str(x).strip()]
    return [x.strip() for x in re.split(r'[,|;]', str(v)) if x.strip()]


# ------------------------------------------------------------------ model

class Node:
    def __init__(self, path, parent):
        self.path = path
        self.parent = parent
        self.domain = path.split('/')[0]
        self.slug = path.split('/')[-1]
        self.children = []
        self.entries = []
        self.overview = None
        self.docs = []          # non-entry visible pages (maps)
        self.scope = ''
        self.url = path + '/index.html'
        self.title = humanize(self.slug)
        self.is_domain = parent is None

    @property
    def depth(self):
        return self.path.count('/')

    def all_entries(self):
        out = list(self.entries)
        for c in self.children:
            out.extend(c.all_entries())
        return out

    def page_count(self):
        return len(self.entries) + (1 if self.overview else 0) + sum(c.page_count() for c in self.children)

    def leaf_types(self):
        out = []
        for c in self.children:
            if c.entries or (c.overview and not c.children):
                out.append(c)
            out.extend(c.leaf_types())
        return out


class Page:
    kind = 'entry'
    hidden = False

    def __init__(self):
        self.src = self.url = self.title = ''
        self.node = None
        self.fm = {}
        self.body = ''
        self.headings = []
        self.text = ''
        self.safety = ''
        self.summary = ''
        self.words = 0
        self.levers = []
        self.applies = []
        self.angle = ''
        self.sourcing = self.updated = ''
        self.issues = []
        self.related = []       # [(label, url or None, raw)]
        self.builds_on = []
        self.autolinks = 0

    @property
    def domain(self):
        return self.node.domain if self.node else ''


class Site:
    pass


# ------------------------------------------------------------------- scan

def load_cache():
    try:
        with open(CACHE, 'rb') as f:
            c = pickle.load(f)
        if c.get('v') == mdlite.VERSION:
            return c
    except Exception:
        pass
    return {'v': mdlite.VERSION, 'r': {}}


def render_md(cache, newcache, text):
    h = hashlib.sha1(text.encode('utf-8', 'replace')).hexdigest()
    r = cache['r'].get(h)
    if r is None:
        try:
            r = mdlite.render(text)
        except Exception as ex:  # never fail the build on one file
            r = {'html': '<pre>%s</pre>' % E(text), 'headings': [], 'error': repr(ex)}
    newcache['r'][h] = r
    return r


BOILER_RE = re.compile(r'unsourced|standard assumptions|figures? (?:here|below|in this)|\bhypothetical\b|checked on|accessed|last verified|copy, fill the brackets', re.I)


def trim(t, n):
    """Cut at a sentence end if one is near, else at a word."""
    if len(t) <= n:
        return t
    cut = t[:n]
    m = list(re.finditer(r'[.!?](?=\s)', cut))
    if m and m[-1].end() > n * .55:
        return cut[:m[-1].end()]
    return cut.rsplit(' ', 1)[0].rstrip(',;:( ') + '…'


def summarize(body_html):
    paras = []
    for m in re.finditer(r'<p>(.*?)</p>', body_html, re.S):
        t = re.sub(r'\s+', ' ', mdlite.strip_tags(m.group(1))).strip()
        if len(t) >= 40:
            paras.append(t)
        if len(paras) >= 8:
            break
    good = [t for t in paras if not BOILER_RE.search(t) and not t.endswith(':')]
    pick = (good or paras or [re.sub(r'\s+', ' ', mdlite.strip_tags(body_html)).strip()])[0]
    return trim(pick, 210)


SAFETY_RE = re.compile(r'<blockquote>\s*(<p><strong>Safety first, on every\b.*?)</blockquote>', re.S)
SAFETY_MARK = '<!--safety-->'


def take_safety(body):
    """Lift the standard "Safety first" blockquote out of a page, leaving a marker where it stood.

    With it gone from the body, it stays out of summaries, search, word counts, link counts
    and auto-links. render_content_page puts it back in the same place.
    """
    m = SAFETY_RE.search(body)
    if not m:
        return body, ''
    return body[:m.start()] + SAFETY_MARK + body[m.end():], m.group(1).strip()


def scan(S, cache, newcache):
    S.domains = sorted(d for d in os.listdir(ROOT)
                       if re.match(r'^\d\d-[a-z0-9-]+$', d) and os.path.isdir(os.path.join(ROOT, d)))
    S.nodes = {}
    S.pages = {}            # src -> Page
    S.by_url = {}           # url -> Page
    S.fm_issues = defaultdict(list)

    def node_for(path):
        if path in S.nodes:
            return S.nodes[path]
        parent = node_for(posixpath.dirname(path)) if '/' in path else None
        nd = Node(path, parent)
        S.nodes[path] = nd
        if parent:
            parent.children.append(nd)
        return nd

    for d in S.domains:
        node_for(d)
        for r, dirs, files in os.walk(os.path.join(ROOT, d)):
            dirs[:] = sorted(x for x in dirs if not x.startswith('.'))
            for f in sorted(files):
                if not f.endswith('.md') or f.startswith('.'):
                    continue
                full = os.path.join(r, f)
                src = os.path.relpath(full, ROOT).replace(os.sep, '/')
                try:
                    with open(full, encoding='utf-8', errors='replace') as fh:
                        raw = fh.read()
                except OSError:
                    continue
                p = make_page(S, src, raw, cache, newcache, node_for)
                S.pages[src] = p
                S.by_url[p.url] = p
    # root docs referenced from the knowledge base
    conv = os.path.join(ROOT, 'CONVENTIONS.md')
    if os.path.exists(conv):
        p = Page()
        p.src, p.url, p.kind, p.hidden = 'CONVENTIONS.md', 'about/conventions.html', 'about', False
        raw = open(conv, encoding='utf-8', errors='replace').read()
        r = render_md(cache, newcache, raw)
        p.body, p.headings = strip_h1(r['html'])[0], r['headings']
        p.title = 'Knowledge base conventions'
        p.text = mdlite.strip_tags(p.body)
        p.summary = summarize(p.body)
        p.words = len(p.text.split())
        S.pages[p.src] = p
        S.by_url[p.url] = p
    load_rules(S, cache, newcache)
    load_master(S, cache, newcache)
    for nd in S.nodes.values():
        nd.children.sort(key=lambda c: c.slug)
        if nd.overview:
            nd.title = clean_title(nd.overview.title) or nd.title
            nd.overview.title = nd.title
    for d in S.domains:
        S.nodes[d].title = DOMAIN_META.get(d, (humanize(d[3:]), ''))[0]


def load_rules(S, cache, newcache):
    """Read BEFORE-YOU-ACT.md: one page plus S.rules = [(number, html, text)]."""
    S.rules, S.rules_page, S.rule_misses = [], None, []
    path = os.path.join(ROOT, RULES_SRC)
    if not os.path.exists(path):
        return
    with open(path, encoding='utf-8', errors='replace') as f:
        r = render_md(cache, newcache, f.read())
    p = Page()
    p.src, p.url, p.kind = RULES_SRC, 'before-you-act.html', 'rules'
    p.title = 'Before you act'
    p.headings = [h for h in r['headings'] if h[0] > 1]

    def ol(m):
        n = int(m.group(1) or 1)
        out = []
        for li in re.findall(r'<li>(.*?)</li>', m.group(2), re.S):
            body = re.sub(r'</?p>', '', li).strip()
            S.rules.append((n, body, mdlite.strip_tags(body)))
            out.append('<li id="rule-%d">%s</li>' % (n, body))
            n += 1
        return '<ol%s>%s</ol>' % (' start="%s"' % m.group(1) if m.group(1) else '', ''.join(out))
    p.body = re.sub(r'<ol(?: start="(\d+)")?>(.*?)</ol>', ol, strip_h1(r['html'])[0], flags=re.S)
    p.text = re.sub(r'\s+', ' ', mdlite.strip_tags(p.body))
    p.summary = 'Rules on pets, money, messages, data and the law that override every other page in this wiki.'
    p.words = len(p.text.split())
    S.rules_page = p
    S.pages[p.src] = p
    S.by_url[p.url] = p


def fill_ins(h):
    """Mark {fill-ins}, nested ones included, so nobody sends one by mistake."""
    out, depth = [], 0
    for tok in re.split(r'(<[^>]+>|[{}])', h):
        if tok == '{':
            out.append('<span class="fill">{' if depth == 0 else '{')
            depth += 1
        elif tok == '}' and depth:
            depth -= 1
            out.append('}</span>' if depth == 0 else '}')
        else:
            out.append(tok)
    return ''.join(out) if depth == 0 else h


def load_master(S, cache, newcache):
    """Read MASTER-SCRIPTS.md: each script in a card, wording copyable, notes left beside it."""
    S.master_page, S.master_count = None, 0
    path = os.path.join(ROOT, MASTER_SRC)
    if not os.path.exists(path):
        return
    with open(path, encoding='utf-8', errors='replace') as f:
        r = render_md(cache, newcache, f.read())
    p = Page()
    p.src, p.url, p.kind, p.title = MASTER_SRC, 'master-scripts.html', 'master', 'Master scripts'
    p.headings = [h for h in r['headings'] if h[0] > 1]
    body = strip_h1(r['html'])[0]

    def line(m):
        # a line is: optional label ("If recorded:"), then the wording in quotes. Only the wording is copied.
        q = re.match(r'(.*?)(&quot;|"|“)(.*)(?:&quot;|"|”)\s*$', m.group(1), re.S)
        if not q:
            return '<p>%s</p>' % fill_ins(m.group(1))
        lab = '<span class="say-label">%s</span> ' % q.group(1).strip() if q.group(1).strip() else ''
        return '<div class="say">%s<span class="say-text">%s</span></div>' % (lab, fill_ins(q.group(3)))
    body = re.sub(r'<blockquote>(.*?)</blockquote>', lambda m: '<blockquote class="script">%s</blockquote>' % re.sub(r'<p>(.*?)</p>', line, m.group(1), flags=re.S), body, flags=re.S)
    body = body.replace('<p><strong>Before first use</strong></p>', '<p id="before-first-use"><strong>Before first use</strong></p>')
    # one card per numbered script: heading to the next heading
    parts = re.split(r'(?=<h[23]\b)', body)
    for i, part in enumerate(parts):
        if re.match(r'<h3[^>]*>\s*\d+\.', part):
            S.master_count += 1
            head, rest = part.split('</h3>', 1)
            mk = re.search(r'\s*<strong>\[MARKETING\]</strong>', head)
            tag = ''
            if mk:
                head = head.replace(mk.group(0), '')
                tag = '<p class="mk-tag"><strong>[MARKETING]</strong> Only for people who agreed in writing to marketing texts. <a href="#before-first-use">Sending rules</a></p>'
            parts[i] = '<section class="script-card">%s</h3>%s%s</section>' % (head, tag, rest)
    p.body = ''.join(parts)
    p.headings = [(h[0], re.sub(r'\s*\[MARKETING\]', '', h[1])) + tuple(h[2:]) if isinstance(h[1], str) else h for h in p.headings]
    p.text = re.sub(r'\s+', ' ', mdlite.strip_tags(p.body))
    p.summary = '%d scripts for real clients, a decision table and a booking form. They override scripts on other pages. No vet, lawyer or insurer has reviewed them.' % S.master_count
    p.words = len(p.text.split())
    S.master_page = p
    S.pages[p.src] = p
    S.by_url[p.url] = p


def assign_rules(S):
    """Pick the few rules that match each page's topic (see rules.py)."""
    topics = []
    for name, prx, rrx in rulecfg.TOPICS:
        found = []
        for rx in rrx:
            hit = [r for r in S.rules if re.search(rx, r[2])]
            if hit:
                found.append(hit[0])
            elif S.rules:
                S.rule_misses.append('%s: %s' % (name, rx))
        topics.append((re.compile(prx), found))
    S.rule_boxes = 0
    used = {r[0] for _, found in topics for r in found}
    S.rule_unused = [r for r in S.rules if r[0] not in used]
    for p in S.pages.values():
        p.rules = []
        if p.kind == 'hub':
            folder, name = 'hubs', p.cfg['slug']
        elif p.kind in ('entry', 'overview') and not re.search(rulecfg.NO_BOX, p.src):
            folder, name = posixpath.dirname(p.src) + '/', posixpath.basename(p.src)[:-3]
        else:
            continue
        limit = rulecfg.MAX_WITH_CALLOUT if p.safety else rulecfg.MAX_RULES
        said = mdlite.strip_tags(p.safety)
        covered = {r[0] for rule_rx, said_rx in rulecfg.CALLOUT_COVERS if said and re.search(said_rx, said, re.I)
                   for r in S.rules if re.search(rule_rx, r[2])}
        ranked = []
        for i, (rx, found) in enumerate(topics):
            sc = 2 if rx.search(name) else 1 if rx.search(folder) else 0
            if sc:
                ranked.append((-sc, i, found))
        for _, _, found in sorted(ranked, key=lambda x: x[:2]):
            for r in found:
                if r not in p.rules and r[0] not in covered and len(p.rules) < limit:
                    p.rules.append(r)
        p.rules.sort()
        S.rule_boxes += bool(p.rules)


def notice_html(S, url, rules=(), scripts=False):
    """One line under the title, plus a small box when rules match the page."""
    if not S.rules_page:
        return ''
    base = rel(url, S.rules_page.url)
    more = ''
    if scripts and S.master_page:
        more = ' <span class="act-scripts">Scripts on this page are reference only. Use the <a href="%s">master scripts</a> with real clients.</span>' % E(rel(url, S.master_page.url))
    h = ('<p class="act-line"><a href="%s">Before you act</a>: these rules override this page. '
         'No vet, lawyer or insurer has reviewed this content.%s</p>' % (E(base), more))
    if rules:
        h += ('<aside class="act-box" aria-label="Rules that apply to this page"><div class="act-h">Rules for this topic</div><ul>%s</ul></aside>' % ''.join(
            '<li><a class="act-n" href="%s#rule-%d" title="Rule %d">%d</a><span>%s</span></li>' % (E(base), n, n, n, rule_links(S, url, b)) for n, b, _ in rules))
    return h


def rule_links(S, url, body):
    """Rule text carries links relative to the project root; point them from this page."""
    def sub(m):
        u, status, _ = resolve(S, '', html.unescape(m.group(1)))
        if status == 'external':
            return m.group(0)
        return '<a href="%s">' % E(rel(url, u)) if u else '<a class="broken">'
    return A_RE.sub(sub, body)


def render_rules(S, p):
    main = ('<article class="doc"><header class="doc-head"><div class="kicker">%s</div><h1>%s</h1></header>'
            '<div class="prose %s">%s</div></article>' % ('Not yet reviewed by a vet, lawyer or insurer' if p.kind == 'master' else 'Read this first', E(p.title), p.kind + '-page', p.body))
    return chrome(S, p.url, p.title, main, toc_html(p), [(p.title, None)], cls='page-doc', desc=p.summary)


def strip_h1(body):
    m = re.match(r'\s*<h1[^>]*>(.*?)</h1>\s*', body, re.S)
    if m:
        return body[m.end():], mdlite.strip_tags(m.group(1)).strip()
    return body, ''


def make_page(S, src, raw, cache, newcache, node_for):
    p = Page()
    p.src = src
    fname = posixpath.basename(src)
    dpath = posixpath.dirname(src)
    nd = node_for(dpath)
    p.node = nd
    fm, body_md, issues = parse_frontmatter(raw)
    p.fm = fm
    r = render_md(cache, newcache, body_md)
    if r.get('error'):
        issues.append('markdown render error: ' + r['error'])
    body, h1 = strip_h1(r['html'])
    p.body = body
    p.headings = [h for h in r['headings'] if h[0] > 1]
    stem_name = fname[:-3]
    p.title = (str(fm.get('title') or '').strip() if not isinstance(fm.get('title'), list)
               else ', '.join(fm['title'])) or h1 or humanize(stem_name.lstrip('_'))
    p.angle = str(fm.get('angle') or '').strip() if not isinstance(fm.get('angle'), list) else ''
    if not p.angle:
        p.angle = stem_name.lstrip('_')
    # levers
    for v in as_list(fm.get('revenue_lever')):
        v = v.lower().strip()
        if v in LEVERS:
            if v not in p.levers:
                p.levers.append(v)
        elif v:
            issues.append('unknown revenue_lever "%s"' % v[:40])
    for v in as_list(fm.get('applies_to')):
        v = v.lower().strip().replace('_', '-').replace(' ', '-')
        v = {'home': 'home-based', 'homebased': 'home-based', 'multi': 'multi-location',
             'multilocation': 'multi-location', 'chain': 'multi-location', 'franchise': 'multi-location',
             'salons': 'salon', 'storefront': 'salon', 'house-call': 'mobile'}.get(v, v)
        if v == 'all':
            p.applies = list(BUSINESS)
        elif v in BUSINESS:
            if v not in p.applies:
                p.applies.append(v)
        elif v:
            issues.append('unknown applies_to "%s"' % v[:40])
    p.sourcing = str(fm.get('sourcing') or '') if not isinstance(fm.get('sourcing'), list) else ''
    p.updated = str(fm.get('last_updated') or '') if not isinstance(fm.get('last_updated'), list) else ''
    p.body, p.safety = take_safety(p.body)
    p.text = re.sub(r'\s+', ' ', mdlite.strip_tags(p.body))
    p.words = len(p.text.split())
    p.summary = summarize(p.body)
    is_root = nd.is_domain
    if fname in HIDDEN_FILES or (fname.startswith('_') and str(fm.get('type') or '').strip().lower() == 'internal'):
        p.kind, p.hidden = 'hidden', True
        p.url = dpath + '/' + stem_name.lstrip('_') + '.html'
        p.title = '%s — %s' % (DOMAIN_META.get(nd.domain, (nd.domain,))[0], humanize(stem_name.lstrip('_')))
    elif fname == '_taxonomy.md':
        p.kind = 'map'
        p.url = dpath + '/map.html'
        p.title = 'Map of %s' % DOMAIN_META.get(nd.domain, (humanize(nd.domain[3:]),))[0]
        nd.docs.append(p)
    elif fname == '_overview.md':
        p.kind = 'overview'
        p.url = dpath + '/index.html'
        nd.overview = p
    else:
        out_name = stem_name.lstrip('_') or stem_name
        if out_name in ('index', 'map'):
            out_name += '-page'
        p.url = dpath + '/' + out_name + '.html'
        nd.entries.append(p)
    # frontmatter checks (content pages only)
    if p.kind in ('entry', 'overview'):
        if fm:
            missing = [k for k in REQUIRED_KEYS if k not in fm]
            if missing:
                issues.append('missing keys: ' + ', '.join(missing))
            ft = str(fm.get('type') or '')
            if ft and not is_root and ft != nd.slug:
                issues.append('type "%s" does not match folder "%s"' % (ft[:50], nd.slug))
            if p.sourcing and re.split(r'[;,(]', p.sourcing)[0].strip() not in ('web-researched', 'model-knowledge', 'mixed') and not is_anecdote(nd.domain):
                issues.append('unknown sourcing "%s"' % p.sourcing[:40])
        if not re.search(r'<h2[^>]*>\s*How a groomer makes money with this', p.body, re.I):
            p.no_money_section = True
        if issues:
            S.fm_issues[src].extend(issues)
    p.issues = issues
    return p


def parse_taxonomy_scopes(S):
    for d in S.domains:
        tx = S.pages.get(d + '/_taxonomy.md')
        if not tx:
            continue
        by_slug = defaultdict(list)
        for nd in S.nodes.values():
            if nd.domain == d and not nd.is_domain:
                by_slug[nd.slug].append(nd)
        for row in re.findall(r'<tr>(.*?)</tr>', tx.body, re.S):
            cells = [re.sub(r'\s+', ' ', mdlite.strip_tags(c)).strip() for c in re.findall(r'<td[^>]*>(.*?)</td>', row, re.S)]
            for i, c in enumerate(cells):
                key = c.strip('/ ').split('/')[-1]
                if key in by_slug and len(by_slug[key]) == 1:
                    for c2 in cells[i + 1:]:
                        if len(c2) > 20:
                            by_slug[key][0].scope = c2[:240]
                            break
                    break


# ---------------------------------------------------------------- linking

def build_targets(S):
    """Everything a link can resolve to: src path / dir path -> url."""
    S.target = {}
    for src, p in S.pages.items():
        S.target[src] = p.url
    for path, nd in S.nodes.items():
        S.target[path] = nd.url
    S.info = {}  # url -> (title, label, domain, summary)
    for p in S.pages.values():
        label = p.node.title if p.node and p.kind == 'entry' else ''
        S.info[p.url] = (p.title, label, p.domain, p.summary)
    for nd in S.nodes.values():
        if nd.url not in S.info:
            S.info[nd.url] = (nd.title, '', nd.domain, nd.scope)
    S.tail2 = defaultdict(list)
    for src in S.pages:
        parts = src.split('/')
        if len(parts) >= 2 and not is_anecdote(parts[0]):
            S.tail2['/'.join(parts[-2:])].append(src)


def resolve(S, src_dir, href):
    """-> (url or None, status, note). status: ok | repaired | broken | external | skip"""
    h = href.strip()
    if not h or h.startswith('#'):
        return None, 'skip', ''
    if re.match(r'^[a-zA-Z][a-zA-Z0-9+.-]*:', h) or h.startswith('//'):
        return None, 'external', ''
    path, _, frag = h.partition('#')
    path = unquote(path.split('?')[0])
    frag = '#' + frag if frag else ''
    if path.startswith('/'):
        tgt = posixpath.normpath(path.lstrip('/'))
    else:
        tgt = posixpath.normpath(posixpath.join(src_dir, path))
    tgt = tgt.rstrip('/')

    def hit(t):
        if t in S.generated:
            return t
        if t.startswith('wiki/') and (t[5:] in S.generated or t[5:] in S.by_url):
            return t[5:]
        for cand in (t, t + '.md', t + '/_overview.md'):
            if cand in S.pages:
                return S.pages[cand].url
        if t in S.nodes:
            return S.nodes[t].url
        if t.endswith('/_overview.md') and t[:-13] in S.nodes:
            return S.nodes[t[:-13]].url
        return None
    u = hit(tgt)
    if u:
        return u + frag, 'ok', ''
    # repair 1: wrong number of ../ - re-anchor at the domain folder named in the path
    parts = [x for x in path.split('/') if x not in ('', '.', '..')]
    for i, part in enumerate(parts):
        if part in S.nodes and S.nodes[part].is_domain:
            u = hit('/'.join(parts[i:]))
            if u:
                return u + frag, 'repaired', 'wrong relative depth'
            break
    # repair 2: same type/file tail exists exactly once
    if len(parts) >= 2:
        c = S.tail2.get('/'.join(parts[-2:]), [])
        if len(c) == 1:
            return S.pages[c[0]].url + frag, 'repaired', 'found at %s' % c[0]
    # repair 3: the folder exists but the file does not -> link the type page
    d = posixpath.dirname(tgt)
    if tgt.endswith('.md') and d in S.nodes and not S.nodes[d].is_domain:
        return S.nodes[d].url, 'repaired', 'file missing, linked to its type page'
    if len(parts) >= 2 and parts[-1].endswith('.md'):
        slug = parts[-2]
        c = [n for n in S.nodes.values() if n.slug == slug and not n.is_domain and not is_anecdote(n.domain)]
        if len(c) == 1:
            return c[0].url, 'repaired', 'file missing, linked to type %s' % c[0].path
    return None, 'broken', tgt


PATH_RE = re.compile(r'^[A-Za-z0-9_./-]+$')
RETITLE_RE = re.compile(r'(?P<pre><pre>.*?</pre>)|(?P<open><a href="(?P<href>[^"]*)"[^>]*>)(?P<txt>.*?)</a>|<code>(?P<code>[^<]+)</code>', re.S)
A_RE = re.compile(r'<a href="([^"]*)"((?: title="[^"]*")?)>')


def is_rules(S, url):
    return any(q and url == q.url for q in (S.rules_page, S.master_page))


def resolve_body_links(S, p):
    src_dir = posixpath.dirname(p.src) if p.kind not in ('hub', 'about') else ''
    out_links = S.links[p.url]

    def sub(m):
        href = html.unescape(m.group(1))
        url, status, note = resolve(S, src_dir, href)
        if status == 'external':
            return '<a href="%s"%s class="ext" target="_blank" rel="noopener noreferrer">' % (m.group(1), m.group(2))
        if status == 'skip':
            return m.group(0)
        if status == 'broken':
            S.broken.append((p.src, href, 'body', note))
            return '<a class="broken" title="Not written yet: %s">' % E(note)
        if status == 'repaired':
            S.repaired.append((p.src, href, 'body', note))
        base = url.split('#')[0]
        # every page points at the rules, so those links say nothing about how pages relate
        if base != p.url and count and not is_rules(S, base):
            out_links[base].add('body')
        return '<a href="%s"%s>' % (E(rel(p.url, url)), m.group(2))
    count = True
    p.body = A_RE.sub(sub, p.body)
    count = False
    p.safety = A_RE.sub(sub, p.safety)
    if p.kind not in ('entry', 'overview', 'map'):
        return

    def title_for(url):
        return S.info.get(url.split('#')[0], ('',))[0]

    def retitle(m):
        if m.group('pre'):
            return m.group(0)
        if m.group('code') is not None:      # bare `../path/file.md` in code
            raw = html.unescape(m.group('code'))
            if not PATH_RE.match(raw) or '/' not in raw and not raw.endswith('.md'):
                return m.group(0)
            url, status, _ = resolve(S, src_dir, raw)
            if status != 'ok' or url.split('#')[0] == p.url or not title_for(url):
                return m.group(0)
            out_links[url.split('#')[0]].add('body')
            return '<a href="%s">%s</a>' % (E(rel(p.url, url)), E(title_for(url)))
        txt = html.unescape(re.sub(r'</?code>', '', m.group('txt'))).strip()
        href = html.unescape(m.group('href'))
        if re.match(r'[a-z]+:', href) or href.startswith('#') or '<' in txt:
            return m.group(0)
        if not (PATH_RE.match(txt) and ('/' in txt or txt.endswith('.md') or '-' in txt and txt == txt.lower())):
            return m.group(0)
        url = posixpath.normpath(posixpath.join(posixpath.dirname(p.url), href.split('#')[0]))
        t = title_for(url)
        return '%s%s</a>' % (m.group('open'), E(t)) if t else m.group(0)
    p.body = RETITLE_RE.sub(retitle, p.body)


def resolve_related(S, p):
    src_dir = posixpath.dirname(p.src)
    for key, dest in (('related', p.related), ('builds_on', p.builds_on)):
        seen = set()
        for raw in as_list(p.fm.get(key)):
            raw = raw.strip().strip('<>')
            m = re.match(r'^\[[^\]]*\]\(([^)]+)\)$', raw)
            if m:
                raw = m.group(1)
            if not raw or re.match(r'^https?:', raw):
                continue
            url, status, note = resolve(S, src_dir, raw)
            if status == 'broken':
                S.broken.append((p.src, raw, key, note))
                continue
            if status == 'repaired':
                S.repaired.append((p.src, raw, key, note))
            if not url:
                continue
            url = url.split('#')[0]
            if url == p.url or url in seen or is_rules(S, url):
                continue
            seen.add(url)
            dest.append(url)
            S.links[p.url][url].add(key)


# ------------------------------------------------------------ auto-linking

GENERIC_PHRASES = {
    'case studies', 'case study', 'cost and roi', 'tools landscape', 'build vs buy', 'trends and outlook',
    'prompt library', 'adoption roadmap', 'data and integrations', 'risks and compliance',
    'service menu', 'paid ads', 'paid search', 'social media', 'email and sms', 'content and copy',
    'next steps', 'how it works', 'what it is', 'by business type', 'tools and vendors',
    'scripts and templates', 'metrics and benchmarks', 'revenue impact', 'worked example', 'worked examples',
    'google business profile', 'pet grooming', 'dog grooming', 'grooming business', 'small business',
    'frameworks and mental models', 'mistakes and failure modes', 'numbers and benchmarks',
}
SKIP_TAGS = {'a', 'code', 'pre', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'th', 'button', 'summary', 'script', 'style'}
MAX_AUTOLINKS = 10


def phrase_key(s):
    return tuple(stem(w.lower()) for w in WORD_RE.findall(s))


def build_phrases(S):
    cand = defaultdict(set)   # key -> set(urls)

    def add(text, url, min_tokens, min_chars):
        text = re.sub(r'\([^)]*\)', ' ', text)
        k = phrase_key(text)
        plain = ' '.join(w.lower() for w in WORD_RE.findall(text))
        if len(k) < min_tokens or len(plain) < min_chars or len(k) > 9:
            return
        if plain in GENERIC_PHRASES or all(t in STOP for t in k):
            return
        if k[0] in STOP or k[-1] in STOP:
            return
        cand[k].add(url)

    for nd in S.nodes.values():
        if nd.is_domain or is_anecdote(nd.domain) or not (nd.entries or nd.overview):
            continue
        if nd.domain != '06-skills':
            add(nd.slug.replace('-', ' '), nd.url, 2, 10)
        add(nd.title, nd.url, 2, 12)
    for p in S.pages.values():
        if p.kind == 'entry' and not p.hidden and not is_anecdote(p.domain):
            add(p.title, p.url, 3, 16)
    for term, url in getattr(S, 'glossary_terms', {}).items():
        add(term, url, 1, 3)
    S.phrases = defaultdict(list)
    for k, urls in cand.items():
        S.phrases[k[0]].append((k, sorted(urls)))
    for v in S.phrases.values():
        v.sort(key=lambda x: -len(x[0]))


GAP_RE = re.compile(r'^(?:[ \n]+|-)$')


def autolink(S, p):
    own = {p.url, p.node.url if p.node else ''}
    used = set(S.links[p.url]) | own
    parts = re.split(r'(<[^>]+>)', p.body)
    skip = 0
    count = 0
    dom = p.domain
    for idx, part in enumerate(parts):
        if part.startswith('<'):
            m = re.match(r'<(/?)(\w+)', part)
            if m and m.group(2).lower() in SKIP_TAGS:
                skip = max(0, skip + (-1 if m.group(1) else 1))
            continue
        if skip or count >= MAX_AUTOLINKS or len(part) < 10:
            continue
        toks = [(m.start(), m.end(), stem(m.group(0).lower())) for m in WORD_RE.finditer(part)]
        k, last, new = 0, 0, []
        nt = len(toks)
        while k < nt and count < MAX_AUTOLINKS:
            matched = False
            cands = S.phrases.get(toks[k][2])
            if cands:
                for key, urls in cands:
                    L = len(key)
                    if k + L > nt:
                        continue
                    ok = True
                    for q in range(1, L):
                        if toks[k + q][2] != key[q] or not GAP_RE.match(part[toks[k + q - 1][1]:toks[k + q][0]]):
                            ok = False
                            break
                    if not ok:
                        continue
                    if len(urls) == 1:
                        url = urls[0]
                    else:
                        same = [u for u in urls if u.split('/')[0] == dom]
                        url = same[0] if len(same) == 1 else None
                    s, e = toks[k][0], toks[k + L - 1][1]
                    if (not url or url in used
                            or (s > 0 and part[s - 1] in '-/&;#@.')
                            or (e < len(part) and part[e] in '-/&@')):
                        continue
                    new.append(part[last:s])
                    cls = 'auto gloss' if '#' in url else 'auto'
                    new.append('<a href="%s" class="%s" title="%s">%s</a>' % (
                        E(rel(p.url, url)), cls, E(S.info.get(url.split('#')[0], ('',))[0]), part[s:e]))
                    last = e
                    used.add(url)
                    if '#' not in url:
                        S.links[p.url][url].add('auto')
                    S.autolink_log[(' '.join(key), url)] += 1
                    count += 1
                    k += L
                    matched = True
                    break
            if not matched:
                k += 1
        if new:
            new.append(part[last:])
            parts[idx] = ''.join(new)
    p.autolinks = count
    if count:
        p.body = ''.join(parts)


# --------------------------------------------------------------- templates

def domain_index(S, d):
    return S.domains.index(d) if d in S.domains else -1


def chrome(S, url, title, main, rail='', crumbs=None, cls='', scripts=(), desc=''):
    root = posixpath.relpath('.', posixpath.dirname(url) or '.')
    root = '' if root == '.' else root + '/'
    r = lambda u: E(root + u)
    bc = ''
    if crumbs:
        bc = '<nav class="crumbs" aria-label="Breadcrumb"><a href="%sindex.html">Home</a>' % E(root)
        for t, u in crumbs:
            bc += ' <span class="sep">›</span> ' + ('<a href="%s">%s</a>' % (E(rel(url, u)), E(t)) if u else '<span>%s</span>' % E(t))
        bc += '</nav>'
    side = ['<a href="%s">Home</a>' % r('index.html'),
            '<a href="%s">Start here</a>' % r('start-here.html'),
            '<a href="%s">Playbooks by goal</a>' % r('hubs/index.html'),
            '<a href="%s">Knowledge graph</a>' % r('graph.html'),
            '<a href="%s">A–Z index</a>' % r('a-z.html'),
            '<a href="%s">Tags</a>' % r('tags/index.html'),
            '<a href="%s">Glossary</a>' % r('glossary.html')]
    if S.master_page:
        side.insert(1, '<a href="%s">Master scripts</a>' % r(S.master_page.url))
    if S.rules_page:
        side.insert(1, '<a href="%s">Before you act</a>' % r(S.rules_page.url))
    if KEY_NUMBERS in S.pages:
        side.insert(3 + bool(S.rules_page) + bool(S.master_page), '<a href="%s">Key numbers</a>' % r(S.pages[KEY_NUMBERS].url))
    doms = ''.join('<li><a href="%s" data-dom="%d"><span class="dot d%d"></span>%s</a></li>' % (
        r(d + '/index.html'), i, i, E(S.nodes[d].title)) for i, d in enumerate(S.domains))
    sc = ''.join('<script src="%s"></script>' % r(s) for s in scripts)
    return ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            '<title>%s</title>\n%s'
            '<script>try{var t=localStorage.getItem("wiki-theme");if(t)document.documentElement.setAttribute("data-theme",t)}catch(e){}</script>\n'
            '<link rel="stylesheet" href="%s">\n</head>\n'
            '<body class="%s" data-root="%s" data-url="%s">\n'
            '<a class="skip" href="#main">Skip to content</a>\n'
            '<header class="topbar"><button id="menu-btn" class="icon-btn" aria-label="Menu">☰</button>'
            '<a class="brand" href="%s"><span class="paw">🐾</span><span>%s</span></a>'
            '<div class="search"><input id="q" type="search" placeholder="Search the wiki  ( / )" autocomplete="off" aria-label="Search">'
            '<div id="q-results" class="q-results" hidden></div></div>'
            '<a class="top-link" href="%s">Graph</a>'
            '<button id="theme-btn" class="icon-btn" aria-label="Toggle theme" title="Toggle light / dark">◐</button></header>\n'
            '<div class="layout">\n<nav id="sidebar" class="sidebar" aria-label="Site">'
            '<div class="side-links">%s</div><div class="side-h">Domains</div><ul class="side-doms">%s</ul>'
            '<div id="nav-tree"></div></nav>\n'
            '<main id="main">%s%s</main>\n%s</div>\n'
            '<footer class="foot">%s · built %s · <a href="%s">about the source format</a></footer>\n'
            '<script src="%s"></script><script src="%s"></script>%s\n</body>\n</html>\n') % (
        E(title + ' · ' + SITE if title != SITE else SITE),
        '<meta name="description" content="%s">\n' % E(desc[:200]) if desc else '',
        r('assets/style.css'), cls, E(root), E(url), r('index.html'), SITE, r('graph.html'),
        ''.join(side), doms, bc, main,
        '<aside class="rail">%s</aside>\n' % rail if rail else '',
        SITE, S.build_date, r('about/conventions.html'),
        r('assets/nav.js'), r('assets/app.js'), sc)


def link(S, from_url, url, text=None, cls=''):
    t = text if text is not None else S.info.get(url, (url,))[0]
    return '<a href="%s"%s>%s</a>' % (E(rel(from_url, url)), ' class="%s"' % cls if cls else '', E(t))


def chip(S, from_url, kind, value):
    if kind == 'lever':
        return '<a class="chip lever-%s" href="%s">%s</a>' % (value, E(rel(from_url, 'tags/lever-%s.html' % value)), E(value))
    if kind == 'biz':
        return '<a class="chip biz" href="%s">%s</a>' % (E(rel(from_url, 'tags/business-%s.html' % value)), E(value))
    return '<span class="chip">%s</span>' % E(value)


def card_list(S, from_url, urls, cls='cards'):
    out = ['<ul class="%s">' % cls]
    for u in urls:
        t, label, dom, summ = S.info.get(u, (u, '', '', ''))
        di = domain_index(S, dom)
        meta = ' · '.join(x for x in (S.nodes[dom].title if dom in S.nodes else '', label) if x)
        out.append('<li><a href="%s"><span class="c-title"><span class="dot d%d"></span>%s</span>'
                   '<span class="c-meta">%s%s</span><span class="c-sum">%s</span></a></li>' % (
                       E(rel(from_url, u)), di, E(t), ANEC_CHIP + ' ' if is_anecdote(dom) else '', E(meta), E(trim(summ, 150))))
    out.append('</ul>')
    return ''.join(out)


def entry_list(S, from_url, pages, show_type=True, current=None):
    out = ['<ul class="entry-list">']
    for p in pages:
        meta = []
        if show_type and p.node and p.kind == 'entry':
            meta.append(p.node.title)
        if p.levers:
            meta.append(p.levers[0])
        cur = ' class="current"' if current is not None and p is current else ''
        out.append('<li%s><a href="%s">%s</a>%s</li>' % (
            cur, E(rel(from_url, p.url)), E(p.title),
            ' <span class="muted">%s</span>' % E(' · '.join(meta)) if meta else ''))
    out.append('</ul>')
    return ''.join(out)


def node_crumbs(S, nd, include_self=True):
    chain = []
    n = nd
    while n:
        chain.append(n)
        n = n.parent
    chain.reverse()
    if not include_self:
        chain = chain[:-1]
    return [(n.title, n.url) for n in chain]


def toc_html(p):
    hs = [h for h in p.headings if h[0] in (2, 3)]
    if len(hs) < 3:
        return ''
    out = ['<div class="panel toc"><div class="panel-h">On this page</div><ul>']
    for lvl, hid, text in hs:
        out.append('<li class="l%d"><a href="#%s">%s</a></li>' % (lvl, E(hid), E(text)))
    out.append('</ul></div>')
    return ''.join(out)


def local_graph(S, p):
    out = S.links.get(p.url, {})
    inn = S.backlinks.get(p.url, {})
    score = Counter()
    for u, kinds in out.items():
        score[u] += 3 if ('related' in kinds or 'builds_on' in kinds) else (2 if 'body' in kinds else 1)
    for u, kinds in inn.items():
        score[u] += 2 if kinds - {'auto'} else 1
    neigh = [u for u, _ in sorted(score.items(), key=lambda x: (-x[1], x[0])) if u in S.info][:16]
    if not neigh:
        return ''
    idx = {u: i + 1 for i, u in enumerate(neigh)}
    nodes = [[p.title, '', domain_index(S, p.domain), 1]]
    for u in neigh:
        nodes.append([S.info[u][0], rel(p.url, u), domain_index(S, S.info[u][2]), 0])
    edges = [[0, idx[u]] for u in neigh]
    extra = 0
    for u in neigh:
        for v in S.links.get(u, {}):
            if v in idx and v != u and extra < 30:
                edges.append([idx[u], idx[v]])
                extra += 1
    data = json.dumps({'n': nodes, 'e': edges}, separators=(',', ':')).replace('</', '<\\/')
    return ('<div class="panel"><div class="panel-h">Neighbourhood <span class="muted">(%d links out, %d in)</span></div>'
            '<canvas id="local-graph" class="local-graph" height="230" aria-label="Graph of linked pages"></canvas>'
            '<script type="application/json" id="local-graph-data">%s</script></div>' % (
                len([1 for k in out.values() if k - {'auto'}]), len(inn), data))


def meta_panel(S, p):
    rows = []
    nd = p.node
    add = lambda k, v: rows.append('<dt>%s</dt><dd>%s</dd>' % (k, v))
    add('Domain', '<span class="dot d%d"></span>%s' % (domain_index(S, p.domain), link(S, p.url, S.nodes[p.domain].url)))
    if nd and not nd.is_domain:
        add('Type', link(S, p.url, nd.url, nd.title))
    if p.fm.get('layer'):
        add('Layer', E(str(p.fm['layer'])))
    if p.angle and p.kind == 'entry':
        a = p.angle
        add('Angle', link(S, p.url, 'tags/angle-%s.html' % a, a) if a in S.angle_tags else E(a))
    if p.applies:
        add('Applies to', ' '.join(chip(S, p.url, 'biz', b) for b in p.applies))
    if p.levers:
        add('Revenue lever', ' '.join(chip(S, p.url, 'lever', l) for l in p.levers))
    if p.sourcing:
        add('Sourcing', E(p.sourcing))
    if p.updated:
        add('Last updated', E(p.updated))
    for k, v in p.fm.items():
        if k in STD_KEYS or v in ('', [], None):
            continue
        vs = ', '.join(v) if isinstance(v, list) else str(v)
        if re.match(r'^https?://\S+$', vs):
            vv = '<a class="ext" target="_blank" rel="noopener noreferrer" href="%s">%s</a>' % (E(vs), E(re.sub(r'^https?://(www\.)?', '', vs)[:48]))
        else:
            vv = E(vs[:260])
        add(E(humanize(k)), vv)
    add('Length', '%d words · %d min read' % (p.words, max(1, round(p.words / 230))))
    return '<div class="panel meta"><div class="panel-h">About this entry</div><dl>%s</dl></div>' % ''.join(rows)


def same_lever(S, p, limit=8):
    if not p.levers:
        return []
    lev = p.levers[0]
    score = Counter()
    mine = set(S.neigh.get(p.url, ()))
    for u in mine:
        for v in S.neigh.get(u, ()):
            q = S.by_url.get(v)
            if q and q is not p and q.kind in ('entry', 'overview') and q.node is not p.node and lev in q.levers and v not in mine:
                score[v] += 1
    ranked = [u for u, _ in sorted(score.items(), key=lambda x: (-x[1], x[0]))]
    out, per_node = [], Counter()
    for u in ranked:
        nd = S.by_url[u].node
        if per_node[nd.path] >= 2:
            continue
        per_node[nd.path] += 1
        out.append(u)
        if len(out) >= limit:
            break
    if len(out) < limit:
        for q in S.by_lever.get(lev, ()):
            if q is not p and q.node is not p.node and q.angle == p.angle and q.url not in out and q.url not in mine:
                out.append(q.url)
                if len(out) >= limit:
                    break
    return out


def render_content_page(S, p):
    nd = p.node
    url = p.url
    parts = []
    kicker = '%s' % E(S.nodes[p.domain].title)
    if nd and not nd.is_domain and p.kind == 'entry':
        kicker += ' · ' + link(S, url, nd.url, nd.title)
    chips = ''.join(chip(S, url, 'lever', l) for l in p.levers) + ''.join(chip(S, url, 'biz', b) for b in p.applies)
    parts.append('<article class="doc"><header class="doc-head"><div class="kicker"><span class="dot d%d"></span>%s</div>'
                 '<h1>%s</h1><div class="chips">%s</div></header>' % (domain_index(S, p.domain), kicker, E(p.title), chips))
    if p.kind in ('entry', 'overview'):
        p.scripts = scripts_detect.why(p.src, p.body, is_anecdote(p.domain))
    parts.append(notice_html(S, url, p.rules, getattr(p, 'scripts', '')) if p.kind != 'hidden' else '')
    if is_anecdote(p.domain):
        parts.append(ANECDOTE_NOTE)
    callout = '<aside class="safety" aria-label="Safety first">%s</aside>' % p.safety if p.safety else ''
    parts.append('<div class="prose">%s</div></article>' % p.body.replace(SAFETY_MARK, callout, 1))
    if p.kind == 'overview':
        parts.append(node_listing(S, nd, url))
    if p.builds_on:
        parts.append('<section class="sec"><h2 id="builds-on">Builds on</h2>%s</section>' % card_list(S, url, p.builds_on))
    if p.related:
        parts.append('<section class="sec"><h2 id="related">Related</h2>%s</section>' % card_list(S, url, p.related))
    parts.append(backlinks_html(S, p))
    # prev / next within the type
    if p.kind == 'entry' and nd:
        seq = ([nd.overview] if nd.overview else []) + nd.entries
        i = seq.index(p)
        pn = '<nav class="prevnext">'
        pn += ('<a class="prev" href="%s"><span>← Previous in %s</span>%s</a>' % (E(rel(url, seq[i - 1].url)), E(nd.title), E(seq[i - 1].title))) if i > 0 else '<span></span>'
        pn += ('<a class="next" href="%s"><span>Next in %s →</span>%s</a>' % (E(rel(url, seq[i + 1].url)), E(nd.title), E(seq[i + 1].title))) if i + 1 < len(seq) else '<span></span>'
        parts.append(pn + '</nav>')
    rail = [meta_panel(S, p), local_graph(S, p), toc_html(p)]
    if nd and (nd.entries or nd.overview) and not nd.is_domain:
        sibs = nd.entries
        body = entry_list(S, url, sibs[:40], show_type=False, current=p)
        more = '<div class="more">%s</div>' % link(S, url, nd.url, 'All %d entries in this type →' % len(sibs)) if len(sibs) > 40 or p.kind == 'entry' else ''
        rail.append('<div class="panel"><div class="panel-h">More in this type</div>%s%s</div>' % (body, more))
    sl = same_lever(S, p)
    if sl:
        lev = p.levers[0]
        rail.append('<div class="panel"><div class="panel-h">Same revenue lever: %s</div>%s<div class="more">%s</div></div>' % (
            E(lev), entry_list(S, url, [S.by_url[u] for u in sl]), link(S, url, 'tags/lever-%s.html' % lev, 'All %s entries →' % lev)))
    crumbs = node_crumbs(S, nd, include_self=(p.kind != 'overview')) if nd else []
    crumbs.append((p.title, None))
    return chrome(S, url, p.title, ''.join(parts), ''.join(rail), crumbs, cls='page-doc', desc=p.summary)


def backlinks_html(S, p):
    inn = S.backlinks.get(p.url, {})
    if not inn:
        return ''
    strong = sorted((u for u, k in inn.items() if k - {'auto'}), key=lambda u: (S.info[u][2] != p.domain, S.info[u][0].lower()))
    weak = sorted((u for u, k in inn.items() if not (k - {'auto'})), key=lambda u: S.info[u][0].lower())

    voices = [] if is_anecdote(p.domain) else [u for u in strong if is_anecdote(S.info[u][2])]
    strong = [u for u in strong if u not in voices]

    def lst(urls):
        out = ['<ul class="backlinks">']
        for u in urls:
            t, label, dom, _ = S.info[u]
            out.append('<li><span class="dot d%d"></span>%s%s</li>' % (
                domain_index(S, dom), link(S, p.url, u), ' <span class="muted">%s</span>' % E(label) if label else ''))
        out.append('</ul>')
        return ''.join(out)
    said = ''
    if voices:
        said = ('<section class="sec voices"><h2 id="voices">What groomers and owners say</h2>'
                '<p class="muted">Forum posts and comments on this topic. First-hand anecdote, not verified data.</p>%s</section>' % card_list(S, p.url, voices[:12]))
    if not strong and not weak:
        return said
    h = said + '<section class="sec"><h2 id="linked-from">Linked from <span class="count">%d</span></h2>' % (len(strong) + len(weak))
    if strong:
        h += lst(strong[:40])
        if len(strong) > 40:
            h += '<details><summary>%d more pages</summary>%s</details>' % (len(strong) - 40, lst(strong[40:]))
    if weak:
        h += '<details%s><summary>Mentioned in %d other entr%s</summary>%s</details>' % (
            '' if strong else ' open', len(weak), 'y' if len(weak) == 1 else 'ies', lst(weak))
    return h + '</section>'


def node_listing(S, nd, from_url):
    out = []
    if nd.children:
        out.append('<section class="sec"><h2 id="types">%s</h2><div class="type-grid">' % ('Knowledge types' if nd.is_domain else 'In this group'))
        for c in nd.children:
            n = c.page_count()
            if not n:
                continue
            sub = ''
            if c.children:
                sub = '<span class="t-sub">%d types</span>' % len([x for x in c.leaf_types()])
            out.append('<a class="type-card" href="%s"><span class="t-title">%s</span><span class="t-count">%d page%s%s</span>'
                       '<span class="t-sum">%s</span></a>' % (
                           E(rel(from_url, c.url)), E(c.title), n, '' if n == 1 else 's', ' · ' + sub if sub else '',
                           E(trim(c.scope or (c.overview.summary if c.overview else ''), 170))))
        out.append('</div></section>')
    if nd.entries:
        out.append('<section class="sec"><h2 id="entries">Entries in this type <span class="count">%d</span></h2><ul class="entry-cards">' % len(nd.entries))
        for p in nd.entries:
            out.append('<li><a href="%s">%s</a> %s<div class="c-sum">%s</div></li>' % (
                E(rel(from_url, p.url)), E(p.title),
                ''.join('<span class="chip sm lever-%s">%s</span>' % (l, l) for l in p.levers[:1]), E(trim(p.summary, 190))))
        out.append('</ul></section>')
    return ''.join(out)


def render_node_page(S, nd):
    """Generated index for a folder without _overview.md, and for domain roots."""
    url = nd.url
    parts = []
    if nd.is_domain:
        meta = DOMAIN_META.get(nd.path, (nd.title, ''))
        types = nd.leaf_types()
        mp = S.pages.get(nd.path + '/_taxonomy.md')
        parts.append('<header class="doc-head hero-sm"><div class="kicker"><span class="dot d%d"></span>Domain</div><h1>%s</h1>'
                     '<p class="lead">%s</p><p class="stats-line">%d knowledge types · %d pages · %s words%s</p></header>' % (
                         domain_index(S, nd.path), E(nd.title), E(meta[1]), len(types), nd.page_count(),
                         '{:,}'.format(sum(p.words for p in nd.all_entries())),
                         ' · ' + link(S, url, mp.url, 'Domain map (taxonomy) →') if mp else ''))
        parts.append(notice_html(S, url))
        if is_anecdote(nd.path):
            parts.append(ANECDOTE_NOTE)
        if nd.overview:
            parts.append('<div class="prose">%s</div>' % nd.overview.body)
        if nd.entries:
            parts.append('<section class="sec"><h2>Domain-wide documents</h2>%s</section>' % entry_list(S, url, nd.entries, show_type=False))
        groups = [c for c in nd.children if c.children]
        if groups:
            for g in nd.children:
                if g.children:
                    parts.append('<section class="sec"><h2 id="%s">%s <span class="count">%d types</span></h2>' % (E(g.slug), link(S, url, g.url, g.title), len(g.leaf_types())))
                    if g.scope or (g.overview and g.overview.summary):
                        parts.append('<p class="muted">%s</p>' % E(g.scope or g.overview.summary))
                    parts.append(node_listing(S, g, url).replace('<section class="sec"><h2 id="types">In this group</h2>', '<section>') + '</section>')
            rest = [c for c in nd.children if not c.children and c.page_count()]
            if rest:
                fake = Node(nd.path, None)
                fake.children = rest
                parts.append(node_listing(S, fake, url))
        else:
            parts.append(node_listing(S, nd, url))
        crumbs = [(nd.title, None)]
    else:
        parts.append('<header class="doc-head"><div class="kicker"><span class="dot d%d"></span>%s</div><h1>%s</h1>%s</header>' % (
            domain_index(S, nd.domain), E(S.nodes[nd.domain].title), E(nd.title),
            '<p class="lead">%s</p>' % E(nd.scope) if nd.scope else ''))
        parts.append(notice_html(S, url))
        if is_anecdote(nd.domain):
            parts.append(ANECDOTE_NOTE)
        parts.append(node_listing(S, nd, url))
        crumbs = node_crumbs(S, nd, include_self=False) + [(nd.title, None)]
    return chrome(S, url, nd.title, ''.join(parts), '', crumbs, cls='page-node', desc=nd.scope)


def grouped_listing(S, from_url, pages):
    """Pages grouped by domain then type."""
    by = defaultdict(lambda: defaultdict(list))
    for p in pages:
        by[p.domain][p.node.path if p.node else ''].append(p)
    out = []
    for d in S.domains:
        if d not in by:
            continue
        n = sum(len(v) for v in by[d].values())
        out.append('<details class="group" open><summary><span class="dot d%d"></span>%s <span class="count">%d</span></summary>' % (
            domain_index(S, d), E(S.nodes[d].title), n))
        for path in sorted(by[d], key=lambda x: S.nodes[x].title.lower() if x in S.nodes else ''):
            nd = S.nodes.get(path)
            out.append('<div class="g-type"><div class="g-type-h">%s</div><ul class="inline-list">' % (link(S, from_url, nd.url, nd.title) if nd else ''))
            for p in sorted(by[d][path], key=lambda x: x.title.lower()):
                t = p.title if p.kind != 'overview' else 'Overview'
                out.append('<li><a href="%s">%s</a></li>' % (E(rel(from_url, p.url)), E(t)))
            out.append('</ul></div>')
        out.append('</details>')
    return ''.join(out)


def render_tag_pages(S, emit):
    content = [p for p in S.pages.values() if p.kind in ('entry', 'overview')]
    idx = ['<header class="doc-head"><h1>Tags</h1><p class="lead">Every entry is tagged with the revenue lever it moves and the business types it applies to. Angles group the same kind of page (playbooks, scripts, benchmarks) across all types.</p></header>']
    idx.append('<section class="sec"><h2>By revenue lever</h2><div class="type-grid">')
    for lev, desc in LEVERS.items():
        pages = S.by_lever.get(lev, [])
        url = 'tags/lever-%s.html' % lev
        idx.append('<a class="type-card" href="%s"><span class="t-title"><span class="chip lever-%s">%s</span></span><span class="t-count">%d entries</span><span class="t-sum">%s</span></a>' % (
            E(rel('tags/index.html', url)), lev, lev, len(pages), E(desc)))
        main = ('<header class="doc-head"><div class="kicker">Revenue lever</div><h1>%s</h1><p class="lead">%s</p>'
                '<p class="stats-line">%d entries</p></header>%s' % (E(lev.capitalize()), E(desc), len(pages), grouped_listing(S, url, pages)))
        emit(url, chrome(S, url, 'Revenue lever: ' + lev, main, '', [('Tags', 'tags/index.html'), (lev, None)], cls='page-tag'))
    idx.append('</div></section><section class="sec"><h2>By business type</h2><div class="type-grid">')
    for b, (name, desc) in BUSINESS.items():
        pages = [p for p in content if b in p.applies]
        specific = [p for p in pages if len(p.applies) < len(BUSINESS)]
        url = 'tags/business-%s.html' % b
        idx.append('<a class="type-card" href="%s"><span class="t-title">%s</span><span class="t-count">%d entries · %d specific</span><span class="t-sum">%s</span></a>' % (
            E(rel('tags/index.html', url)), E(name), len(pages), len(specific), E(desc)))
        hub = 'hubs/for-%s.html' % b
        main = ('<header class="doc-head"><div class="kicker">Business type</div><h1>%s</h1><p class="lead">%s</p>'
                '<p class="stats-line">%d entries apply · %d are specific to a subset of business types%s</p></header>' % (
                    E(name), E(desc), len(pages), len(specific),
                    ' · ' + link(S, url, hub, 'Curated guide for this business type →') if hub in S.by_url else ''))
        if specific:
            main += '<section class="sec"><h2>Written specifically for this business type</h2>%s</section>' % grouped_listing(S, url, specific)
        main += '<section class="sec"><h2>Everything that applies</h2>%s</section>' % grouped_listing(S, url, pages).replace('<details class="group" open>', '<details class="group">')
        emit(url, chrome(S, url, name, main, '', [('Tags', 'tags/index.html'), (name, None)], cls='page-tag'))
    idx.append('</div></section><section class="sec"><h2>By angle</h2><p class="muted">The same kind of page across every knowledge type.</p><ul class="inline-list big">')
    for a in sorted(S.angle_tags, key=lambda a: (-len(S.angle_tags[a]), a)):
        pages = S.angle_tags[a]
        url = 'tags/angle-%s.html' % a
        idx.append('<li><a href="%s">%s</a> <span class="muted">%d</span></li>' % (E(rel('tags/index.html', url)), E(humanize(a)), len(pages)))
        main = ('<header class="doc-head"><div class="kicker">Angle</div><h1>%s</h1><p class="lead">All %d “%s” pages across the wiki, one per knowledge type.</p></header>%s' % (
            E(humanize(a)), len(pages), E(a), type_first_listing(S, url, pages)))
        emit(url, chrome(S, url, 'Angle: ' + humanize(a), main, '', [('Tags', 'tags/index.html'), (humanize(a), None)], cls='page-tag'))
    idx.append('</ul></section>')
    emit('tags/index.html', chrome(S, 'tags/index.html', 'Tags', ''.join(idx), '', [('Tags', None)], cls='page-tag'))


def type_first_listing(S, from_url, pages):
    by = defaultdict(list)
    for p in pages:
        by[p.domain].append(p)
    out = []
    for d in S.domains:
        if d not in by:
            continue
        out.append('<section class="sec"><h2><span class="dot d%d"></span>%s <span class="count">%d</span></h2><ul class="entry-list cols">' % (
            domain_index(S, d), E(S.nodes[d].title), len(by[d])))
        for p in sorted(by[d], key=lambda x: x.node.title.lower()):
            out.append('<li><a href="%s">%s</a> <span class="muted">%s</span></li>' % (E(rel(from_url, p.url)), E(p.node.title), E(p.title[:70])))
        out.append('</ul></section>')
    return ''.join(out)


def render_az(S, emit):
    items = []
    for p in S.pages.values():
        if p.kind == 'entry':
            items.append((p.title, p.url, p.node.title if p.node else '', p.domain))
        elif p.kind in ('hub', 'glossary', 'rules', 'master'):
            items.append((p.title, p.url, 'Guide', ''))
    for nd in S.nodes.values():
        if not nd.is_domain and nd.page_count():
            items.append((nd.title, nd.url, 'Knowledge type', nd.domain))
    letters = defaultdict(list)
    for it in items:
        t = re.sub(r'^[^A-Za-z0-9]+', '', it[0])
        c = t[:1].upper() if t else '#'
        letters[c if c.isalpha() else '0–9'].append(it)
    keys = sorted(letters, key=lambda k: (k != '0–9', k))
    url = 'a-z.html'
    out = ['<header class="doc-head"><h1>A–Z index</h1><p class="lead">%d entries and knowledge types in alphabetical order.</p></header><nav class="az-nav">' % len(items)]
    out += ['<a href="#az-%s">%s</a>' % (E(k[0]), E(k)) for k in keys]
    out.append('</nav>')
    for k in keys:
        out.append('<section class="sec"><h2 id="az-%s">%s <span class="count">%d</span></h2><ul class="entry-list cols">' % (E(k[0]), E(k), len(letters[k])))
        for t, u, label, dom in sorted(letters[k], key=lambda x: x[0].lower()):
            cls = ' class="is-type"' if label == 'Knowledge type' else ''
            out.append('<li%s><span class="dot d%d"></span><a href="%s">%s</a> <span class="muted">%s</span></li>' % (
                cls, domain_index(S, dom), E(rel(url, u)), E(t), E(label)))
        out.append('</ul></section>')
    emit(url, chrome(S, url, 'A–Z index', ''.join(out), '', [('A–Z index', None)], cls='page-az'))


def render_home(S, emit):
    content = [p for p in S.pages.values() if p.kind in ('entry', 'overview')]
    types = [n for n in S.nodes.values() if not n.is_domain and (n.entries or (n.overview and not n.children))]
    words = sum(p.words for p in content)
    nlinks = sum(len([1 for k in v.values() if k - {'auto'}]) for v in S.links.values())
    url = 'index.html'
    o = []
    o.append('<section class="hero"><div class="hero-in"><p class="eyebrow">For US and Canadian grooming salons, mobile groomers, home-based groomers and multi-location owners</p>'
             '<h1>The pet grooming growth wiki</h1>'
             '<p class="lead">%s linked entries on how a grooming business makes more money: getting found, converting inquiries, filling the book, rebooking, pricing, upsells, reviews, ads and AI. Every entry ends with concrete actions.</p>'
             '<form class="hero-search" action="search.html" method="get"><input name="q" type="search" placeholder="Try “price increase letter”, “missed calls”, “doodle matting”…" aria-label="Search"><button>Search</button></form>'
             '<div class="hero-stats"><span><b>%s</b> pages</span><span><b>%d</b> knowledge types</span><span><b>%d</b> domains</span><span><b>%s</b> words</span><span><b>%s</b> cross-links</span></div>'
             '<p class="hero-cta"><a class="btn primary" href="start-here.html">Start here: the learning path</a> <a class="btn" href="graph.html">Explore the knowledge graph</a></p>'
             '</div></section>' % ('{:,}'.format(len(content)), '{:,}'.format(len(content)), len(types), len(S.domains), '{:,}'.format(words), '{:,}'.format(nlinks)))
    if S.rules_page:
        o.append('<p class="act-home"><a href="%s"><strong>Before you act</strong></a> %d rules on pets, money, messages and the law. They override every page here. No vet, lawyer or insurer has reviewed this content.</p>' % (E(S.rules_page.url), len(S.rules)))
    if S.master_page:
        o.append('<p class="act-home"><a href="%s"><strong>Master scripts</strong></a> %d scripts to use with real clients, with a decision table and a booking form. Use them instead of the scripts on other pages. No vet, lawyer or insurer has reviewed them yet.</p>' % (E(S.master_page.url), S.master_count))
    kn = S.pages.get(KEY_NUMBERS)
    if kn:
        m = re.search(r'<ol[^>]*>(.*?)</ol>', kn.body, re.S)
        items = re.findall(r'<li>(.*?)</li>', m.group(1), re.S)[:10] if m else []
        items = [re.sub(r'<(?!/?strong>)[^>]+>', '', x) for x in items]
        extra = [link(S, url, S.pages[k].url, t) for k, t in (
            ('08-industry-data/_how-to-size-your-local-market.md', 'Size your local market'),
            ('08-industry-data/_conflicts.md', 'Why published figures disagree')) if k in S.pages]
        o.append('<section class="keynums"><div class="kn-head"><h2>Key numbers</h2><p>One recommended figure per question, with its source, year and confidence.</p></div>%s'
                 '<p class="kn-links"><a class="btn primary" href="%s">See all key numbers</a> %s</p></section>' % (
                     '<ul>%s</ul>' % ''.join('<li>%s</li>' % x for x in items) if items else '', E(kn.url), ' '.join(extra)))
    o.append('<section class="sec"><h2>What do you want to do?</h2><div class="goal-grid">')
    for h in hubcfg.GOALS:
        hu = 'hubs/%s.html' % h['slug']
        if hu in S.by_url:
            o.append('<a class="goal-card" href="%s"><span class="g-short">%s</span><span class="g-title">%s</span><span class="g-sum">%s</span></a>' % (
                E(hu), E(h['short']), E(h['title']), E(h['blurb'])))
    o.append('</div></section>')
    o.append('<section class="sec"><h2>By business type</h2><div class="type-grid four">')
    for b, (name, desc) in BUSINESS.items():
        hu = 'hubs/for-%s.html' % b
        tgt = hu if hu in S.by_url else 'tags/business-%s.html' % b
        o.append('<a class="type-card" href="%s"><span class="t-title">%s</span><span class="t-sum">%s</span></a>' % (E(tgt), E(name), E(desc)))
    o.append('</div></section>')
    extra = [h for h in hubcfg.EXTRA_HUBS if 'hubs/%s.html' % h['slug'] in S.by_url]
    if extra:
        o.append('<section class="sec"><h2>Cross-domain guides</h2><div class="type-grid">')
        for h in extra:
            o.append('<a class="type-card" href="hubs/%s.html"><span class="t-title">%s</span><span class="t-sum">%s</span></a>' % (E(h['slug']), E(h['title']), E(h['blurb'])))
        o.append('</div></section>')
    o.append('<section class="sec"><h2>The %s domains</h2><div class="domain-grid">' % numword(len(S.domains)))
    for i, d in enumerate(S.domains):
        nd = S.nodes[d]
        tps = sorted(nd.leaf_types(), key=lambda t: -t.page_count())
        top = ''.join('<li><a href="%s">%s</a></li>' % (E(t.url), E(t.title)) for t in tps[:6])
        o.append('<div class="domain-card"><a class="d-head" href="%s"><span class="dot d%d"></span><span class="d-title">%s</span></a>'
                 '<p class="d-sum">%s</p><p class="d-count">%d types · %d pages</p><ul class="d-top">%s</ul>'
                 '<a class="d-more" href="%s">All %d types →</a></div>' % (
                     E(nd.url), i, E(nd.title), E(DOMAIN_META.get(d, ('', ''))[1]), len(tps), nd.page_count(), top, E(nd.url), len(tps)))
    o.append('</div></section>')
    o.append('<section class="sec"><h2>By revenue lever</h2><div class="lever-row">')
    for lev, desc in LEVERS.items():
        o.append('<a class="lever-card" href="tags/lever-%s.html"><span class="chip lever-%s">%s</span><b>%d</b><span>%s</span></a>' % (
            lev, lev, lev, len(S.by_lever.get(lev, [])), E(desc)))
    o.append('</div></section>')
    lib = [a for a in ('playbook', 'scripts-and-templates', 'benchmarks', 'mistakes', 'by-business-type', 'revenue-impact', 'tools-and-vendors', 'examples', 'metrics') if a in S.angle_tags]
    if lib:
        o.append('<section class="sec"><h2>Libraries</h2><p class="muted">The same kind of page pulled together across every type.</p><ul class="inline-list big">')
        for a in lib:
            o.append('<li><a href="tags/angle-%s.html">%s</a> <span class="muted">%d</span></li>' % (a, E(humanize(a)), len(S.angle_tags[a])))
        o.append('<li><a href="glossary.html">Glossary</a></li><li><a href="a-z.html">A–Z index</a></li></ul></section>')
    emit(url, chrome(S, url, SITE, ''.join(o), '', None, cls='page-home',
                     desc='A linked wiki that teaches pet grooming business owners how to make more money.'))


def render_graph_page(S, emit):
    url = 'graph.html'
    legend = ''.join('<label class="lg-item"><input type="checkbox" checked data-dom="%d"><span class="dot d%d"></span>%s</label>' % (i, i, E(S.nodes[d].title)) for i, d in enumerate(S.domains))
    main = ('<header class="doc-head"><h1>Knowledge graph</h1><p class="lead">Each dot is a knowledge type; its size is the number of pages. '
            'A line means entries in the two types link to each other, thicker for more links. Drag to move, scroll to zoom, click a dot for details, double-click to open it.</p></header>'
            '<div class="graph-wrap"><div class="graph-controls"><div class="lg">%s</div>'
            '<label class="gc">Minimum links between types <input id="g-min" type="range" min="1" max="12" value="3"> <output id="g-min-out">3</output></label>'
            '<label class="gc"><input id="g-labels" type="checkbox" checked> Labels</label>'
            '<label class="gc"><input id="g-cross" type="checkbox"> Cross-domain links only</label>'
            '<input id="g-find" type="search" placeholder="Find a type…" aria-label="Find a type">'
            '</div><div class="graph-stage"><canvas id="global-graph" aria-label="Knowledge graph of types"></canvas>'
            '<div id="g-info" class="g-info" hidden></div></div></div>'
            '<noscript><p>The graph needs JavaScript. Use the <a href="a-z.html">A–Z index</a> instead.</p></noscript>' % legend)
    emit(url, chrome(S, url, 'Knowledge graph', main, '', [('Knowledge graph', None)], cls='page-graph wide',
                     scripts=('assets/graph-data.js', 'assets/graph.js')))


def render_search_page(S, emit):
    url = 'search.html'
    main = ('<header class="doc-head"><h1>Search</h1></header>'
            '<input id="q-full" class="q-full" type="search" placeholder="Search all entries…" autocomplete="off" aria-label="Search">'
            '<div id="q-filters" class="q-filters"></div><div id="q-status" class="muted"></div><ol id="q-full-results" class="q-full-results"></ol>'
            '<noscript><p>Search needs JavaScript. Use the <a href="a-z.html">A–Z index</a>.</p></noscript>')
    emit(url, chrome(S, url, 'Search', main, '', [('Search', None)], cls='page-search'))


# ------------------------------------------------------------------- hubs

def build_hubs(S, cache, newcache):
    """Hub pages are written as markdown (hubs.py) plus generated listings, then
    go through the same link resolver so they produce backlinks."""
    S.hub_report = []
    hub_by_slug = {h['slug']: h for h in hubcfg.ALL_HUBS}

    def ref_line(ref):
        ref = ref.strip('/')
        if ref.startswith('hub:'):
            hh = hub_by_slug.get(ref[4:])
            if not hh:
                return None
            return '- [%s](/%s) — %s' % (hh['title'], hh.get('url') or 'hubs/%s.html' % hh['slug'], hh['blurb'])
        url, status, _ = resolve(S, '', '/' + ref)
        if not url:
            S.hub_report.append('unresolved ref: %s' % ref)
            return None
        t, label, dom, summ = S.info.get(url.split('#')[0], (ref, '', '', ''))
        return '- [%s](/%s)%s' % (t.replace('[', '(').replace(']', ')'), ref,
                                  ' — %s' % trim(summ, 150).replace('\n', ' ') if summ else '')

    def auto_sections(h):
        md = []
        rx = h.get('match')
        nodes = []
        if rx:
            r = re.compile(rx)
            nodes = [n for n in S.nodes.values() if not n.is_domain and (n.entries or n.overview) and r.search(n.path)]
        if nodes:
            md.append('\n## All matching knowledge types\n')
            for d in S.domains:
                ns = sorted([n for n in nodes if n.domain == d], key=lambda n: n.title.lower())
                if ns:
                    md.append('\n**%s**\n' % S.nodes[d].title)
                    for n in ns:
                        md.append('- [%s](/%s/) — %d pages%s' % (n.title, n.path, n.page_count(), ('. ' + n.scope[:120]) if n.scope else ''))
            quick = [('Playbooks', r'playbook'), ('Scripts and templates', r'script|template'),
                     ('Numbers and benchmarks', r'benchmark|metrics|math|revenue-impact'), ('Mistakes to avoid', r'mistake|failure')]
            for label, arx in quick:
                ps = [p for n in nodes for p in n.entries if re.search(arx, posixpath.basename(p.src))]
                if ps:
                    md.append('\n## %s\n' % label)
                    for p in sorted(ps, key=lambda p: (S.domains.index(p.domain), p.node.title.lower()))[:40]:
                        md.append('- [%s](/%s) — %s' % (p.title.replace('[', '(').replace(']', ')'), p.src, p.node.title))
        biz = h.get('business')
        if biz:
            content = [p for p in S.pages.values() if p.kind == 'entry']
            spec = [p for p in content if biz in p.applies and len(p.applies) <= 2]
            brx = re.compile(h['file_match'])
            named = [p for p in content if brx.search(p.src) and p not in spec]
            bbt = [p for p in content if 'by-business-type' in posixpath.basename(p.src) or 'business-type' in p.angle]
            for label, ps in (('Entries written for this business type', spec + named), ('“By business type” comparisons', bbt)):
                if ps:
                    md.append('\n## %s\n' % label)
                    for p in sorted(ps, key=lambda p: (S.domains.index(p.domain), p.node.title.lower(), p.title.lower()))[:120]:
                        md.append('- [%s](/%s) — %s' % (p.title.replace('[', '(').replace(']', ')'), p.src, p.node.title))
        return '\n'.join(md)

    def voices_md(h):
        """Community entries for a guide: those linking to its types, or matching its topic."""
        if h['slug'] == 'start-here':
            return ''
        dirs = set()
        for _, _, refs in h.get('steps', []):
            for ref in refs:
                if not ref.startswith('hub:'):
                    dirs.add(posixpath.dirname(ref) if ref.endswith('.md') else ref)
        rx = [re.compile(h[k]) for k in ('match', 'voices', 'file_match') if h.get(k)]
        scored = []
        for p in S.pages.values():
            if p.kind != 'entry' or not is_anecdote(p.domain):
                continue
            hits = {posixpath.dirname(u) for u in S.links.get(p.url, {})} & dirs
            sc = min(len(hits), 4) + (3 if any(r.search(p.src) for r in rx) else 0)
            biz = h.get('business')
            if biz and biz in p.applies and len(p.applies) <= 2:
                sc += 3
            if sc:
                scored.append((-sc, p.title.lower(), p))
        out, per = [], Counter()
        for _, _, p in sorted(scored, key=lambda x: x[:2]):
            if per[p.node.path] < 3 and len(out) < 10:
                per[p.node.path] += 1
                out.append('- [%s](/%s)%s' % (p.title.replace('[', '(').replace(']', ')'), p.src, ' — ' + trim(p.summary, 150) if p.summary else ''))
        if not out:
            return ''
        return '\n## What groomers and owners say\n\n*First-hand anecdote from Reddit and other forums, not verified data.*\n\n' + '\n'.join(out) + '\n'

    S.hubs = []
    for h in hubcfg.ALL_HUBS:
        md = [h.get('intro', '').strip().replace('{DOMAINS}', '%s domains (%s)' % (
            numword(len(S.domains)).capitalize(), ', '.join(S.nodes[d].title for d in S.domains))), '']
        for step in h.get('steps', []):
            head, text, refs = step
            md.append('\n## %s\n' % head)
            if text:
                md.append(text.strip() + '\n')
            for ref in refs:
                ln = ref_line(ref)
                if ln:
                    md.append(ln)
        md.append(voices_md(h))
        md.append(auto_sections(h))
        if h.get('outro'):
            md.append('\n' + h['outro'].strip())
        r = render_md(cache, newcache, '\n'.join(md))
        p = Page()
        p.kind = 'hub'
        p.src = 'hub:' + h['slug']
        p.url = h.get('url') or 'hubs/%s.html' % h['slug']
        p.title = h['title']
        p.body = r['html']
        p.headings = [x for x in r['headings'] if x[0] > 1]
        p.summary = h['blurb']
        p.text = re.sub(r'\s+', ' ', mdlite.strip_tags(p.body))
        p.words = len(p.text.split())
        p.cfg = h
        S.pages[p.src] = p
        S.by_url[p.url] = p
        S.hubs.append(p)


def render_hub(S, p):
    h = p.cfg
    kick = h.get('kicker', 'Guide')
    main = ('<article class="doc"><header class="doc-head"><div class="kicker">%s</div><h1>%s</h1><p class="lead">%s</p></header>'
            '%s<div class="prose hub">%s</div></article>%s' % (E(kick), E(p.title), E(h['blurb']), notice_html(S, p.url, p.rules), p.body, backlinks_html(S, p)))
    others = [q for q in S.hubs if q is not p]
    rail = toc_html(p) + '<div class="panel"><div class="panel-h">Other guides</div>%s</div>' % entry_list(S, p.url, others, show_type=False)
    crumbs = [('Playbooks by goal', 'hubs/index.html'), (p.title, None)] if p.url.startswith('hubs/') else [(p.title, None)]
    return chrome(S, p.url, p.title, main, rail, crumbs, cls='page-doc page-hub', desc=h['blurb'])


def render_hub_index(S, emit):
    url = 'hubs/index.html'
    o = ['<header class="doc-head"><h1>Playbooks by goal</h1><p class="lead">Curated routes through the wiki. Each guide pulls the relevant entries from across the domains into one sequence.</p></header>']
    groups = [('By owner goal', hubcfg.GOALS), ('Cross-domain guides', hubcfg.EXTRA_HUBS), ('By business type', hubcfg.BUSINESS_HUBS)]
    for label, hs in groups:
        o.append('<section class="sec"><h2>%s</h2><div class="goal-grid">' % label)
        for h in hs:
            hu = h.get('url') or 'hubs/%s.html' % h['slug']
            o.append('<a class="goal-card" href="%s"><span class="g-short">%s</span><span class="g-title">%s</span><span class="g-sum">%s</span></a>' % (
                E(rel(url, hu)), E(h.get('short', '')), E(h['title']), E(h['blurb'])))
        o.append('</div></section>')
    emit(url, chrome(S, url, 'Playbooks by goal', ''.join(o), '', [('Playbooks by goal', None)], cls='page-node'))


# --------------------------------------------------------------- glossary

GLOSS_SKIP = re.compile(r'^(note|example|tip|warning|source|sources|why|how|what|when|where|who|result|cost|price|time|step \d+|option \d+|pros|cons|goal|rule|action|do|don.t|script|subject|body|offer|caveat|risk|fix|best for|use when|use it|formula|math|bottom line|takeaway|takeaways|important|week \d+|day \d+|month \d+|q\d|yes|no|before|after|scope|definition|summary|input|output|trigger|channel|audience|message|timing|metric|target|benchmark|effect|impact|problem|solution|cause|sign|signs|example script|verdict)$', re.I)


GLOSS_LEAD = set("""a an the your you our their this that these those if when no not never always do don don't be use
ask give get make keep put set send start stop add avoid check choose offer pick run say show tell track try write build
answer call confirm collect count create decide define fix follow list log measure name new offer one two three four five
only photograph post price publish raise read record remove reply require review schedule sell test train treat turn update
watch why how what who which where first second third next every each all any with without for from in on at by to as and or
it its they we is are can will most some more less""".split())


def build_glossary(S):
    """Collect '**Term:** definition' / '**Term** — definition' patterns and
    'Long Name (ACRONYM)' expansions that recur across the knowledge base."""
    defs = defaultdict(list)     # key -> [(term, definition, page)]
    acr = defaultdict(Counter)   # ACR -> Counter(expansion)
    acr_pages = defaultdict(set)
    li_re = re.compile(r'<(?:li|p)>(?:<p>)?<strong>([^<]{2,60}?)[:.]?</strong>\s*(?:[:—–-]|is |are |means |=)\s*(.{30,400}?)(?:</p>|</li>|\n<ul|\n<ol)', re.S)
    acr_re = re.compile(r'\b((?:[A-Za-z][A-Za-z\'’-]+[ -]){1,6}[A-Za-z][A-Za-z\'’-]+) \(([A-Z][A-Za-z&]{1,7})\)')
    for p in S.pages.values():
        if p.kind not in ('entry', 'overview') or is_anecdote(p.domain):
            continue
        fundamental = bool(re.search(r'fundamental|definition|glossary|overview|foundation|basics', p.src))
        for m in li_re.finditer(p.body):
            term = mdlite.strip_tags(m.group(1)).strip(' :.')
            d = re.sub(r'\s+', ' ', mdlite.strip_tags(m.group(2))).strip()
            words = term.split()
            if not (1 <= len(words) <= 5) or GLOSS_SKIP.match(term) or re.search(r'[$%\d?!"“”\[\]]', term) or len(d) < 30:
                continue
            if words[0].lower() in GLOSS_LEAD or len(words) > 4 or term.endswith((',', ';')):
                continue
            d = re.sub(r'\s*\((?:see )?[\w./-]+\.md\)', '', d)
            if term.lower() in STOP or term[0].islower() and len(words) == 1 and len(term) < 5:
                continue
            defs[' '.join(phrase_key(term))].append((term, d, p, fundamental))
        for m in acr_re.finditer(p.text):
            long, short = m.group(1), m.group(2)
            if sum(1 for c in short if c.isupper()) < 2 or len(short) < 2:
                continue
            ws = re.split(r'[ -]', long)
            letters = [c.lower() for c in short if c.isalpha()]
            # the expansion must end with words whose initials spell the acronym
            k = len(letters)
            cand = [w for w in ws if w.lower() not in ('and', 'of', 'the', 'for', 'to', 'in', 'per', 'on', 'a')]
            if len(cand) >= k and [w[0].lower() for w in cand[-k:]] == letters:
                start = ws.index(cand[-k]) if cand[-k] in ws else 0
                exp = ' '.join(ws[len(ws) - 1 - ws[::-1].index(cand[-k]):]) if cand[-k] in ws else ' '.join(cand[-k:])
                acr[short][exp.lower()] += 1
                acr_pages[short].add(p.url)
    entries = {}
    for key, lst in defs.items():
        pages = {x[2].url for x in lst}
        best = sorted(lst, key=lambda x: (not x[3], abs(len(x[1]) - 160)))[0]
        # keep terms defined in 2+ pages, or once in a fundamentals-style page
        if len(pages) >= 2 or (best[3] and len(best[0].split()) >= 2):
            term = Counter(x[0] for x in lst).most_common(1)[0][0]
            entries[key] = {'term': term, 'def': best[1], 'src': best[2].url,
                            'pages': sorted(pages)[:8], 'n': len(pages)}
    for short, c in acr.items():
        if len(acr_pages[short]) < 2:
            continue
        exp = c.most_common(1)[0][0]
        key = short.lower()
        e = entries.get(key)
        if e:
            e['exp'] = exp
        else:
            entries[key] = {'term': short, 'def': '', 'exp': exp, 'src': sorted(acr_pages[short])[0],
                            'pages': sorted(acr_pages[short])[:8], 'n': len(acr_pages[short])}
    # cap to recurring / fundamental terms, most-referenced first
    S.glossary = sorted(entries.values(), key=lambda e: e['term'].lower())
    S.glossary_terms = {}
    used = set()
    for e in S.glossary:
        e['id'] = mdlite.slugify(e['term'], used)
        if e['n'] >= 3 and (e.get('exp') or len(e['term']) >= 6):
            if e.get('exp') and e['term'].isupper() and len(e['term']) >= 3:
                S.glossary_terms[e['term']] = 'glossary.html#' + e['id']
    p = Page()
    p.kind = 'glossary'
    p.src = 'gen:glossary'
    p.url = 'glossary.html'
    p.title = 'Glossary'
    p.summary = 'Terms and acronyms that recur across the wiki, with the entries that define them.'
    p.text = ' '.join('%s %s %s' % (e['term'], e.get('exp', ''), e['def']) for e in S.glossary)
    p.words = len(p.text.split())
    S.pages[p.src] = p
    S.by_url[p.url] = p
    for e in S.glossary:
        S.links[p.url][e['src']].add('body')


def render_glossary(S, emit):
    url = 'glossary.html'
    letters = defaultdict(list)
    for e in S.glossary:
        c = e['term'][:1].upper()
        letters[c if c.isalpha() else '#'].append(e)
    keys = sorted(letters)
    o = ['<header class="doc-head"><h1>Glossary</h1><p class="lead">%d terms and acronyms collected automatically from definitions that recur across the wiki. Each links to the entry that defines it.</p></header><nav class="az-nav">' % len(S.glossary)]
    o += ['<a href="#gl-%s">%s</a>' % (E(k), E(k)) for k in keys]
    o.append('</nav>')
    for k in keys:
        o.append('<section class="sec"><h2 id="gl-%s">%s</h2><dl class="glossary">' % (E(k), E(k)))
        for e in letters[k]:
            exp = ' <span class="g-exp">%s</span>' % E(e['exp']) if e.get('exp') else ''
            more = ''
            others = [u for u in e['pages'] if u != e['src'] and u in S.info][:4]
            if others:
                more = ' <span class="muted">Also: %s</span>' % ', '.join(link(S, url, u) for u in others)
            o.append('<dt id="%s">%s%s</dt><dd>%s <span class="g-src">%s %s</span>%s</dd>' % (
                E(e['id']), E(e['term']), exp, E(e['def']), 'Defined in' if e['def'] else 'Used in', link(S, url, e['src']), more))
        o.append('</dl></section>')
    emit(url, chrome(S, url, 'Glossary', ''.join(o), '', [('Glossary', None)], cls='page-az'))


# ------------------------------------------------------------ data outputs

def build_search(S, emit):
    docs = []
    post = defaultdict(dict)
    for p in sorted(S.pages.values(), key=lambda p: p.url):
        if p.hidden or p.kind == 'about':
            continue
        i = len(docs)
        label = p.node.title if (p.node and p.kind == 'entry') else {'overview': 'Knowledge type', 'hub': 'Guide', 'map': 'Domain map', 'glossary': 'Glossary', 'rules': 'Read this first', 'master': 'Client scripts, not yet reviewed'}.get(p.kind, '')
        docs.append([p.title, p.url, domain_index(S, p.domain), label, trim(p.summary, 170)])
        w = Counter()
        for t in WORD_RE.findall(p.text.lower()):
            if len(t) >= 2 and t not in STOP:
                w[stem(t)] += 1
        for t in w:
            w[t] = min(w[t], 6)
        for t in WORD_RE.findall(' '.join(h[2] for h in p.headings).lower()):
            if len(t) >= 2 and t not in STOP:
                w[stem(t)] += 3
        extra = p.title + ' ' + (p.node.title if p.node else '') + ' ' + p.angle
        for t in WORD_RE.findall(extra.lower()):
            if len(t) >= 2 and t not in STOP:
                w[stem(t)] += 10
        for t, c in w.items():
            if len(t) <= 24:
                post[t][i] = min(c, 60)
    shards = defaultdict(dict)
    for t, d in post.items():
        flat = []
        for i in sorted(d):
            flat.append(i)
            flat.append(d[i])
        shards[t[:2]][t] = flat
    for k, obj in shards.items():
        emit('assets/search/%s.js' % k, '__wikiShard(%s,%s);' % (json.dumps(k), json.dumps(obj, separators=(',', ':'), sort_keys=True)))
    emit('assets/search/docs.js', '__wikiDocs(%s);' % json.dumps(
        {'docs': docs, 'shards': sorted(shards), 'domains': [S.nodes[d].title for d in S.domains],
         'anecdote': [i for i, d in enumerate(S.domains) if is_anecdote(d)]}, separators=(',', ':'), ensure_ascii=False))
    S.search_stats = (len(docs), len(post), len(shards))


def build_nav(S, emit):
    def nd_json(nd):
        o = {'t': nd.title, 'u': nd.url, 'c': nd.page_count()}
        ch = [nd_json(c) for c in nd.children if c.page_count()]
        if ch:
            o['ch'] = ch
        return o
    data = {'domains': [nd_json(S.nodes[d]) for d in S.domains]}
    emit('assets/nav.js', 'window.__wikiNav=%s;' % json.dumps(data, separators=(',', ':'), ensure_ascii=False))


def build_graph(S, emit):
    gnodes = [n for n in S.nodes.values() if not n.is_domain and (n.entries or n.overview)]
    gnodes.sort(key=lambda n: n.path)
    idx = {n.path: i for i, n in enumerate(gnodes)}
    w = Counter()
    for src, outs in S.links.items():
        a = S.by_url.get(src)
        if not a or not a.node or a.node.path not in idx:
            continue
        for tgt, kinds in outs.items():
            b = S.by_url.get(tgt)
            bn = b.node if b else None
            if not bn:
                # generated node index
                bn = S.nodes.get(posixpath.dirname(tgt))
            if not bn or bn.path not in idx or bn is a.node:
                continue
            i, j = idx[a.node.path], idx[bn.path]
            w[(min(i, j), max(i, j))] += 1.0 if kinds - {'auto'} else 0.34
    edges = [[i, j, int(round(v))] for (i, j), v in sorted(w.items()) if v >= 1]
    deg = Counter()
    for i, j, v in edges:
        deg[i] += 1
        deg[j] += 1
    nodes = [[n.title, n.url, domain_index(S, n.domain), n.page_count(), deg[idx[n.path]]] for n in gnodes]
    S.type_edges = len(edges)
    emit('assets/graph-data.js', 'window.__wikiGraph=%s;' % json.dumps(
        {'domains': [S.nodes[d].title for d in S.domains], 'nodes': nodes, 'edges': edges}, separators=(',', ':'), ensure_ascii=False))


# ---------------------------------------------------------------- reports

def write_reports(S):
    os.makedirs(REPORTS, exist_ok=True)
    stamp = 'Generated by wiki-tools/build.py on %s. Regenerated on every build; do not edit.\n' % S.build_time

    def w(path, text):
        with open(path, 'w', encoding='utf-8') as f:
            f.write(text)

    def by_domain(items, keyfn):
        g = defaultdict(list)
        for it in items:
            g[keyfn(it).split('/')[0]].append(it)
        return g
    # broken links
    L = ['# Broken links', stamp,
         'BROKEN = no target found; shown in the wiki as struck-through text.',
         'REPAIRED = the wiki guessed the target; please fix the source path.',
         'Format: source file -> link as written  [where]  note', '']
    g = by_domain(S.broken, lambda x: x[0])
    L.append('## BROKEN (%d)' % len(S.broken))
    for d in sorted(g):
        L.append('\n### %s (%d)' % (d, len(g[d])))
        for src, href, where, note in sorted(g[d]):
            L.append('%s -> %s  [%s]  resolves to missing %s' % (src, href, where, note))
    g = by_domain(S.repaired, lambda x: x[0])
    L.append('\n## REPAIRED (%d)' % len(S.repaired))
    for d in sorted(g):
        L.append('\n### %s (%d)' % (d, len(g[d])))
        for src, href, where, note in sorted(g[d]):
            L.append('%s -> %s  [%s]  %s' % (src, href, where, note))
    w(os.path.join(HERE, 'broken-links.txt'), '\n'.join(L) + '\n')
    content = [p for p in S.pages.values() if p.kind in ('entry', 'overview')]
    # thin pages
    thin = sorted([p for p in content if p.words < 300], key=lambda p: (p.src.split('/')[0], p.words))
    L = ['# Thin pages (under 300 words of body text)', stamp, 'words  file', '']
    cur = None
    for p in thin:
        if p.domain != cur:
            cur = p.domain
            L.append('\n## %s' % cur)
        L.append('%5d  %s' % (p.words, p.src))
    w(os.path.join(REPORTS, 'thin-pages.txt'), '\n'.join(L) + '\n')
    # orphans: no inbound link except from own type overview / hubs / glossary
    L = ['# Orphan pages', stamp,
         'Entries no other entry links to (links from the type overview, hubs and the glossary are not counted).',
         'Fix by adding them to `related:` in sibling or cross-domain files.', '']
    orphans = []
    for p in content:
        if p.kind != 'entry':
            continue
        inn = S.backlinks.get(p.url, {})
        real = [u for u, k in inn.items() if (k - {'auto'}) and S.by_url.get(u) is not None
                and S.by_url[u].kind in ('entry', 'overview') and S.by_url[u] is not p.node.overview]
        if not real:
            orphans.append(p)
    cur = None
    for p in sorted(orphans, key=lambda p: p.src):
        if p.domain != cur:
            cur = p.domain
            L.append('\n## %s' % cur)
        L.append(p.src)
    L.insert(4, 'Total: %d' % len(orphans))
    w(os.path.join(REPORTS, 'orphan-pages.txt'), '\n'.join(L) + '\n')
    # wanted pages: missing link targets, most requested first
    want = defaultdict(set)
    for src, href, where, note in S.broken:
        want[note].add(src)
    L = ['# Wanted pages', stamp, 'Pages other entries already link to but that do not exist yet, most requested first.',
         'Create the file, or correct the links listed in broken-links.txt if it exists under another name.', '']
    for note, srcs in sorted(want.items(), key=lambda x: (-len(x[1]), x[0])):
        L.append('%4d  %s' % (len(srcs), note))
    w(os.path.join(REPORTS, 'wanted-pages.txt'), '\n'.join(L) + '\n')
    # frontmatter
    L = ['# Frontmatter problems', stamp, 'The wiki tolerates all of these, but tags and panels are wrong or missing for the file.', '']
    g = by_domain(sorted(S.fm_issues.items()), lambda x: x[0])
    L.append('Total files: %d' % len(S.fm_issues))
    for d in sorted(g):
        L.append('\n## %s (%d)' % (d, len(g[d])))
        for src, issues in g[d]:
            L.append('%s: %s' % (src, '; '.join(dict.fromkeys(issues))))
    w(os.path.join(REPORTS, 'frontmatter-issues.txt'), '\n'.join(L) + '\n')
    # missing closing section
    miss = sorted(p.src for p in content if getattr(p, 'no_money_section', False) and p.kind == 'entry')
    L = ['# Entries without a "## How a groomer makes money with this" section', stamp, 'Total: %d' % len(miss), '']
    w(os.path.join(REPORTS, 'missing-money-section.txt'), '\n'.join(L + miss) + '\n')
    # types without overview
    L = ['# Structure gaps', stamp, '## Type folders with entries but no _overview.md', '']
    L += sorted(n.path for n in S.nodes.values() if not n.is_domain and n.entries and not n.overview)
    L += ['', '## Type folders with only an overview (no angle files yet)', '']
    L += sorted(n.path for n in S.nodes.values() if not n.is_domain and n.overview and not n.entries and not n.children)
    w(os.path.join(REPORTS, 'structure-gaps.txt'), '\n'.join(L) + '\n')
    # autolinks
    L = ['# Auto-links created (phrase -> target : pages)', stamp]
    for (ph, u), c in sorted(S.autolink_log.items(), key=lambda x: (-x[1], x[0])):
        L.append('%4d  %s -> %s' % (c, ph, u))
    w(os.path.join(REPORTS, 'autolinks.txt'), '\n'.join(L) + '\n')
    # always rewritten, so a fixed problem does not linger
    w(os.path.join(REPORTS, 'hub-refs.txt'), '# Hub references that did not resolve (edit wiki-tools/hubs.py)\n' + stamp + '\n'.join(sorted(set(S.hub_report))) + '\n')
    # summary
    doms = []
    for d in S.domains:
        nd = S.nodes[d]
        ps = [p for p in content if p.domain == d]
        doms.append('%-20s %5d pages  %4d types  %8d words' % (d, len(ps), len(nd.leaf_types()), sum(p.words for p in ps)))
    L = ['# Wiki build summary', stamp, *doms, '',
         'content pages: %d' % len(content),
         'explicit links: %d' % sum(len([1 for k in v.values() if k - {'auto'}]) for v in S.links.values()),
         'auto-links: %d' % sum(S.autolink_log.values()),
         'broken links: %d   repaired links: %d' % (len(S.broken), len(S.repaired)),
         'thin pages: %d   orphans: %d   frontmatter issues: %d   missing money section: %d' % (len(thin), len(orphans), len(S.fm_issues), len(miss)),
         'glossary terms: %d' % len(getattr(S, 'glossary', [])),
         'rules: %d parsed from %s, boxes on %d pages; rule patterns without a match: %s' % (len(S.rules), RULES_SRC, S.rule_boxes, '; '.join(S.rule_misses) or 'none'),
         'master scripts: %d; pages with scripts of their own: %d' % (S.master_count, sum(1 for q in content if scripts_detect.why(q.src, q.body, is_anecdote(q.domain)))),
         'safety callouts: %d pages' % sum(1 for q in content if q.safety),
         'rules not mapped to any topic (add them in rules.py if they need a box): %s' % ('; '.join('%d %s' % (r[0], r[2][:60]) for r in S.rule_unused) or 'none'),
         'type-level graph: %d edges' % S.type_edges,
         'search: %d docs, %d terms, %d shards' % S.search_stats,
         'build seconds: %.1f' % (time.time() - S.t0)]
    w(os.path.join(REPORTS, 'summary.txt'), '\n'.join(L) + '\n')
    return '\n'.join(L)


# ------------------------------------------------------------------- main

def main():
    S = Site()
    S.t0 = time.time()
    S.build_time = time.strftime('%Y-%m-%d %H:%M')
    S.build_date = time.strftime('%Y-%m-%d')
    cache = {'v': mdlite.VERSION, 'r': {}} if '--clean' in sys.argv else load_cache()
    newcache = {'v': mdlite.VERSION, 'r': {}}
    S.links = defaultdict(lambda: defaultdict(set))
    S.broken, S.repaired = [], []
    S.autolink_log = Counter()

    S.generated = {'index.html', 'graph.html', 'a-z.html', 'glossary.html', 'search.html', 'tags/index.html', 'hubs/index.html'}
    S.generated |= {h.get('url') or 'hubs/%s.html' % h['slug'] for h in hubcfg.ALL_HUBS}
    scan(S, cache, newcache)
    parse_taxonomy_scopes(S)
    build_targets(S)
    # order entries inside each type: as listed in its overview, then by title
    for nd in S.nodes.values():
        order = {}
        if nd.overview:
            for i, m in enumerate(A_RE.finditer(nd.overview.body)):
                u, st, _ = resolve(S, nd.path, html.unescape(m.group(1)))
                if u and u not in order:
                    order[u] = i
        nd.entries.sort(key=lambda p: (order.get(p.url, 10 ** 6), p.title.lower()))
    def do_links(pages):
        for p in pages:
            resolve_body_links(S, p)
            if p.kind in ('entry', 'overview'):
                resolve_related(S, p)
    base_pages = list(S.pages.values())
    do_links(base_pages)
    for p in base_pages:
        if p.kind in ('entry', 'overview'):
            p.text = re.sub(r'\s+', ' ', mdlite.strip_tags(p.body))
            p.summary = summarize(p.body)
    build_targets(S)
    S.generated = {'index.html', 'graph.html', 'a-z.html', 'glossary.html', 'search.html', 'tags/index.html', 'hubs/index.html'}
    S.generated |= {h.get('url') or 'hubs/%s.html' % h['slug'] for h in hubcfg.ALL_HUBS}
    build_hubs(S, cache, newcache)
    build_targets(S)
    content = [p for p in S.pages.values() if p.kind in ('entry', 'overview')]
    # explicit links
    do_links(S.hubs)
    build_glossary(S)
    build_targets(S)
    # domain maps: link type slugs written as code
    for d in S.domains:
        mp = S.pages.get(d + '/_taxonomy.md')
        if not mp:
            continue
        by_slug = defaultdict(list)
        for nd in S.nodes.values():
            if nd.domain == d and not nd.is_domain and nd.page_count():
                by_slug[nd.slug].append(nd)

        def sub(m, mp=mp, by_slug=by_slug):
            key = m.group(1).strip('/').split('/')[-1]
            c = by_slug.get(key)
            if c and len(c) == 1:
                S.links[mp.url][c[0].url].add('body')
                return '<a href="%s"><code>%s</code></a>' % (E(rel(mp.url, c[0].url)), m.group(1))
            return m.group(0)
        mp.body = re.sub(r'(?<!">)<code>([a-z0-9/-]+)</code>', sub, mp.body)
    # auto links
    build_phrases(S)
    for p in content:
        autolink(S, p)
    # backlinks (hidden pages do not count as sources)
    S.backlinks = defaultdict(dict)
    for src, outs in S.links.items():
        sp = S.by_url.get(src)
        if sp is None or sp.hidden:
            continue
        for tgt, kinds in outs.items():
            if tgt != src and tgt in S.info:
                S.backlinks[tgt][src] = set(kinds)
    S.neigh = defaultdict(set)
    for src, outs in S.links.items():
        for tgt, kinds in outs.items():
            if kinds - {'auto'}:
                S.neigh[src].add(tgt)
                S.neigh[tgt].add(src)
    S.by_lever = defaultdict(list)
    for p in sorted(content, key=lambda p: p.title.lower()):
        for l in p.levers:
            S.by_lever[l].append(p)
    ang = defaultdict(list)
    for p in content:
        if p.kind == 'entry' and re.match(r'^[a-z0-9-]+$', p.angle or ''):
            ang[p.angle].append(p)
    S.angle_tags = {a: ps for a, ps in ang.items() if len(ps) >= 6}

    assign_rules(S)
    # ---- write
    written = set()
    changed = [0]

    def emit(url, text):
        path = os.path.join(OUT, url)
        written.add(url)
        data = text.encode('utf-8')
        try:
            with open(path, 'rb') as f:
                if f.read() == data:
                    return
        except OSError:
            pass
        os.makedirs(os.path.dirname(path), exist_ok=True)
        tmp = path + '.tmp'
        with open(tmp, 'wb') as f:
            f.write(data)
        os.replace(tmp, path)
        changed[0] += 1

    os.makedirs(OUT, exist_ok=True)

    def render_one(p):
        if p.kind in ('entry', 'overview', 'map', 'hidden', 'about'):
            if p.kind == 'overview' and p.node.is_domain:
                return
            emit(p.url, render_content_page(S, p) if p.node else render_about(S, p))
        elif p.kind in ('rules', 'master'):
            emit(p.url, render_rules(S, p))
        elif p.kind == 'hub':
            emit(p.url, render_hub(S, p))
    jobs = list(S.pages.values())
    nproc = 1 if '--serial' in sys.argv else min(4, os.cpu_count() or 1)
    if nproc > 1:
        # forked workers inherit the finished model and write their own share of pages
        global _render_share

        def _render_share(k):
            written.clear()
            changed[0] = 0
            for p in jobs[k::nproc]:
                render_one(p)
            return set(written), changed[0]
        with multiprocessing.get_context('fork').Pool(nproc) as pool:
            results = pool.map(_share_entry, range(nproc), chunksize=1)
        for w_, c_ in results:
            written |= w_
            changed[0] += c_
    else:
        for p in jobs:
            render_one(p)
    for nd in S.nodes.values():
        if nd.is_domain or (not nd.overview and nd.page_count()):
            emit(nd.url, render_node_page(S, nd))
    render_home(S, emit)
    render_hub_index(S, emit)
    render_tag_pages(S, emit)
    render_az(S, emit)
    render_glossary(S, emit)
    render_graph_page(S, emit)
    render_search_page(S, emit)
    build_search(S, emit)
    build_nav(S, emit)
    build_graph(S, emit)
    for f in sorted(os.listdir(os.path.join(HERE, 'assets'))):
        with open(os.path.join(HERE, 'assets', f), encoding='utf-8') as fh:
            emit('assets/' + f, fh.read())
    emit('.wiki-build', 'Generated by wiki-tools/build.py. Everything in this folder is overwritten on rebuild.\n')
    # remove stale outputs
    removed = 0
    for r, dirs, files in os.walk(OUT, topdown=False):
        for f in files:
            u = os.path.relpath(os.path.join(r, f), OUT).replace(os.sep, '/')
            if u not in written:
                os.remove(os.path.join(r, f))
                removed += 1
        if r != OUT and not os.listdir(r):
            os.rmdir(r)
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    with open(CACHE + '.tmp', 'wb') as f:
        pickle.dump(newcache, f, protocol=4)
    os.replace(CACHE + '.tmp', CACHE)
    summary = write_reports(S)
    print(summary)
    print('files written/changed: %d of %d, stale removed: %d' % (changed[0], len(written), removed))


def _share_entry(k):
    return _render_share(k)


def render_about(S, p):
    main = '<article class="doc"><header class="doc-head"><div class="kicker">About</div><h1>%s</h1></header><div class="prose">%s</div></article>' % (E(p.title), p.body)
    return chrome(S, p.url, p.title, main, toc_html(p), [(p.title, None)], cls='page-doc')


if __name__ == '__main__':
    main()
