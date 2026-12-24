#!/usr/bin/env python3
"""Verify the generated site: every local href/src resolves, anchors exist and
no external asset is loaded. Exit code 1 on a dead link, missing anchor or
external asset.   python3 wiki-tools/check.py"""
import html
import os
import posixpath
import re
import sys
import time
from multiprocessing import Pool
from urllib.parse import unquote

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'wiki')
JSON_RE = re.compile(r'<script type="application/json".*?</script>', re.S)
ID_RE = re.compile(r'\sid="([^"]+)"')
REF_RE = re.compile(r'<(\w+)[^>]*?\s(?:href|src)="([^"]*)"')
SCHEME_RE = re.compile(r'[a-zA-Z][\w+.-]*:|//')


def scan(u):
    with open(os.path.join(OUT, u), encoding='utf-8') as f:
        t = JSON_RE.sub('', f.read())
    ids = {html.unescape(x) for x in ID_RE.findall(t)}
    n, targets, ext, base = 0, {}, [], posixpath.dirname(u)
    for tag, h in REF_RE.findall(t):
        h = html.unescape(h)
        if SCHEME_RE.match(h):
            if tag in ('script', 'link', 'img', 'iframe'):
                ext.append((u, h))
            continue
        n += 1
        if h not in targets:
            p, _, fr = h.partition('#')
            p = unquote(p.split('?')[0])
            targets[h] = (posixpath.normpath(posixpath.join(base, p)) if p else u, unquote(fr))
    return u, ids, n, targets, ext


def main():
    t0 = time.time()
    files = set()
    for r, _, fs in os.walk(OUT):
        for f in fs:
            files.add(os.path.relpath(os.path.join(r, f), OUT).replace(os.sep, '/'))
    pages = sorted(u for u in files if u.endswith('.html'))
    with Pool(min(4, os.cpu_count() or 1)) as pool:
        res = pool.map(scan, pages, chunksize=64)
    ids = {r[0]: r[1] for r in res}
    dead, frag, ext, n = [], [], [], 0
    for u, _, k, targets, ex in res:
        n += k
        ext += ex
        for h, (tgt, fr) in targets.items():
            if tgt not in files:
                dead.append((u, h))
            elif fr and tgt in ids and fr not in ids[tgt]:
                frag.append((u, h))
    print('%d html pages, %d local links: %d dead, %d missing anchors, %d external assets (%.1fs)' % (
        len(pages), n, len(dead), len(frag), len(ext), time.time() - t0))
    for label, lst in (('DEAD', dead), ('ANCHOR', frag), ('EXTERNAL', ext)):
        for x in lst[:15]:
            print(label, *x)
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import rules
    import scripts_detect
    wrong = rules.self_test() + scripts_detect.self_test()
    print('rule and script matching: %s' % ('ok' if not wrong else '; '.join(wrong)))
    sys.exit(1 if dead or frag or ext or wrong else 0)


if __name__ == '__main__':
    main()
