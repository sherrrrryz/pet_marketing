"""Mechanical check of 07-community-insights. Usage: python3 .check.py [type ...]"""
import re,sys,pathlib
R=pathlib.Path(__file__).resolve().parent
only=sys.argv[1:]
SEC=['What people say','How often it came up','Where they disagree','Phrases worth using','What a groomer should do','Related','How a groomer makes money with this']
KEYS='title domain type angle applies_to revenue_lever related sourcing last_updated'.split()
LEV='acquisition retention pricing upsell capacity cost referral other'.split()
ok=0
for d in sorted(p for p in R.iterdir() if p.is_dir() and not p.name.startswith('.') and (not only or p.name in only)):
    ov=d/'_overview.md'; led=ov.read_text() if ov.exists() else ''
    ledurls=set(re.findall(r'https?://[^\s)>\]|]+',led))
    rows=[l for l in led.splitlines() if re.match(r'\|\s*#?[A-Z]?\d+\s*\|',l)]
    full=sum('FULL' in l for l in rows); ex=sum('EXCERPT' in l for l in rows)
    fs=sorted(d.glob('*.md'))
    print(f'## {d.name}: files {len(fs)} words {sum(len(f.read_text().split()) for f in fs)} rows {len(rows)} FULL {full} EXCERPT {ex}','' if led else 'NO OVERVIEW')
    for f in fs:
        t=f.read_text(); e=[]
        m=re.match(r'---\n(.*?)\n---\n',t,re.S); fm=m.group(1) if m else ''
        for k in KEYS:
            if not re.search(rf'^{k}:',fm,re.M): e.append('no '+k)
        if 'domain: community-insights' not in fm: e.append('domain')
        l=re.search(r'^revenue_lever: *(.*)$',fm,re.M)
        if l and l.group(1).strip() not in LEV: e.append('lever '+l.group(1))
        body=t[m.end():] if m else t
        if f!=ov:
            for s in SEC:
                if not re.search(rf'^## {s}',body,re.M): e.append('missing '+s)
        elif '## How a groomer makes money' not in body: e.append('no money section')
        if re.search(r'https?://[^ /)]*(reddit\.com|quora\.com|yelp\.com|tollbit|yorkietalk|archive\.(org|ph)|webcache)|https?://(www\.)?petgroomer\.com',t): e.append('FORBIDDEN URL')
        links=re.findall(r'\]\(([^)\s]+)\)',body)
        r=re.search(r'^related: *\[(.*?)\]',fm,re.M|re.S)
        rel=[x.strip().strip('"\'') for x in r.group(1).split(',')] if r else []
        for x in [y for y in links if not re.match(r'https?:|#|mailto',y)]+[y for y in rel if y]:
            if not (d/x.split('#')[0]).exists(): e.append('broken '+x)
        if f!=ov:
            miss={u for u in re.findall(r'https?://[^\s)>\]|]+',body)}-ledurls
            miss={u for u in miss if not re.search(r'\.gov|cornell\.edu',u)}
            if miss: e.append('not in ledger: '+' '.join(sorted(miss)[:6]))
            q=re.findall(r'[“"]([^”"\n]{25,})[”"]',body.split('## Phrases')[0])
            if len(q)>1: e.append(f'{len(q)} quotes>=25ch: '+' / '.join(z[:50] for z in q[:4]))
        if e: print('  ',f.name,'|','; '.join(e))
