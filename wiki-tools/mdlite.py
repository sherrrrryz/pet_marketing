"""mdlite - a small, dependency-free Markdown to HTML converter.

Covers what the knowledge base uses: ATX headings, paragraphs, emphasis,
inline code, links, images, autolinks and bare URLs, fenced code, GFM tables,
blockquotes, nested ordered / unordered / task lists and horizontal rules.
Raw HTML in the source is escaped, never passed through.

render(text) -> {"html": str, "headings": [(level, id, text)]}
Link hrefs are emitted exactly as written; the wiki builder resolves them.
"""
import html
import re

VERSION = "5"

_esc = lambda s: html.escape(s, quote=False)
_esc_attr = lambda s: html.escape(s, quote=True)

HEADING_RE = re.compile(r'^ {0,3}(#{1,6})[ \t]+(.*?)(?:[ \t]+#+)?[ \t]*$')
FENCE_RE = re.compile(r'^( *)(`{3,}|~{3,})(.*)$')
HR_RE = re.compile(r'^ {0,3}([-*_])(?:[ \t]*\1){2,}[ \t]*$')
LIST_RE = re.compile(r'^( *)([-*+]|\d{1,9}[.)])( +|$)(.*)$')
BQ_RE = re.compile(r'^ {0,3}>')
TABLE_DELIM_RE = re.compile(r'^\s*\|?\s*:?-+:?\s*(\|\s*:?-+:?\s*)*\|?\s*$')
CODE_SPAN_RE = re.compile(r'(`+)(.+?)(?<!`)\1(?!`)', re.S)
BARE_URL_RE = re.compile(r'https?://[^\s<>\x00`]+')
ANGLE_URL_RE = re.compile(r'<((?:https?://|mailto:)[^\s<>]+)>')
PUNCT = set('\\`*_{}[]()#+-.!|<>~"\'$%&,/:;=?@^')
TAG_RE = re.compile(r'<[^>]+>')


def strip_tags(s):
    return html.unescape(TAG_RE.sub('', s))


def slugify(text, used):
    s = re.sub(r'[^\w\- ]', '', text.strip().lower(), flags=re.U).replace(' ', '-')
    s = s or 'section'
    base, k = s, 1
    while s in used:
        s = '%s-%d' % (base, k)
        k += 1
    used.add(s)
    return s


# ---------------------------------------------------------------- inline

def _find_close_bracket(s, i):
    """s[i] == '['; return index of the matching ']' or -1."""
    depth, j, n = 0, i, len(s)
    while j < n:
        c = s[j]
        if c == '\\':
            j += 2
            continue
        if c == '`':
            m = CODE_SPAN_RE.match(s, j)
            if m:
                j = m.end()
                continue
        if c == '[':
            depth += 1
        elif c == ']':
            depth -= 1
            if depth == 0:
                return j
        j += 1
    return -1


def _parse_dest(s, i):
    """s[i] == '('; return (url, title, end_index) or None."""
    n = len(s)
    j = i + 1
    while j < n and s[j] in ' \t\n':
        j += 1
    if j < n and s[j] == '<':
        k = s.find('>', j)
        if k == -1:
            return None
        url = s[j + 1:k]
        j = k + 1
    else:
        depth, k = 0, j
        while k < n:
            c = s[k]
            if c == '\\' and k + 1 < n:
                k += 2
                continue
            if c == '(':
                depth += 1
            elif c == ')':
                if depth == 0:
                    break
                depth -= 1
            elif c in ' \t\n' and depth == 0:
                break
            k += 1
        url = s[j:k]
        j = k
    title = ''
    m = re.compile(r'\s+(?:"([^"]*)"|\'([^\']*)\')\s*').match(s, j)
    if m:
        title = m.group(1) or m.group(2) or ''
        j = m.end()
    while j < n and s[j] in ' \t\n':
        j += 1
    if j < n and s[j] == ')':
        return url.strip(), title, j
    return None


def inline(s):
    store = []

    def put(h):
        store.append(h)
        return '\x00%d\x00' % (len(store) - 1)

    out = []
    i, n = 0, len(s)
    while i < n:
        c = s[i]
        if c == '\\' and i + 1 < n and s[i + 1] in PUNCT:
            out.append(put(_esc(s[i + 1])))
            i += 2
            continue
        if c == '`':
            m = CODE_SPAN_RE.match(s, i)
            if m:
                code = m.group(2)
                if code.startswith(' ') and code.endswith(' ') and code.strip():
                    code = code[1:-1]
                out.append(put('<code>%s</code>' % _esc(code.replace('\n', ' '))))
                i = m.end()
                continue
        if c == '!' and i + 1 < n and s[i + 1] == '[':
            j = _find_close_bracket(s, i + 1)
            if j != -1 and j + 1 < n and s[j + 1] == '(':
                d = _parse_dest(s, j + 1)
                if d:
                    url, title, end = d
                    out.append(put('<img src="%s" alt="%s" loading="lazy">' % (
                        _esc_attr(url), _esc_attr(s[i + 2:j]))))
                    i = end + 1
                    continue
        if c == '[':
            j = _find_close_bracket(s, i)
            if j != -1 and j + 1 < n and s[j + 1] == '(':
                d = _parse_dest(s, j + 1)
                if d and d[0]:
                    url, title, end = d
                    t = ' title="%s"' % _esc_attr(title) if title else ''
                    out.append(put('<a href="%s"%s>%s</a>' % (
                        _esc_attr(url), t, inline(s[i + 1:j]))))
                    i = end + 1
                    continue
        if c == '<':
            m = ANGLE_URL_RE.match(s, i)
            if m:
                u = m.group(1)
                out.append(put('<a href="%s">%s</a>' % (_esc_attr(u), _esc(u))))
                i = m.end()
                continue
        if c == 'h' and s.startswith('http', i) and (i == 0 or not s[i - 1].isalnum()):
            m = BARE_URL_RE.match(s, i)
            if m:
                u = m.group(0)
                while u and (u[-1] in '.,;:!?\'"*_' or
                             (u[-1] == ')' and u.count('(') < u.count(')')) or
                             (u[-1] == ']' and u.count('[') < u.count(']'))):
                    u = u[:-1]
                if len(u) > 10:
                    out.append(put('<a href="%s">%s</a>' % (_esc_attr(u), _esc(u))))
                    i += len(u)
                    continue
        out.append(c)
        i += 1
    t = _esc(''.join(out))
    t = re.sub(r'\*\*\*(?=\S)(.+?)(?<=\S)\*\*\*', r'<strong><em>\1</em></strong>', t, flags=re.S)
    t = re.sub(r'\*\*(?=\S)(.+?)(?<=\S)\*\*', r'<strong>\1</strong>', t, flags=re.S)
    t = re.sub(r'(?<![A-Za-z0-9_])__(?=\S)(.+?)(?<=\S)__(?![A-Za-z0-9_])', r'<strong>\1</strong>', t, flags=re.S)
    t = re.sub(r'(?<![\*\w])\*(?=[^\s\*])(.+?)(?<=[^\s\*])\*(?!\*)', r'<em>\1</em>', t, flags=re.S)
    t = re.sub(r'(?<![A-Za-z0-9_])_(?=[^\s_])(.+?)(?<=[^\s_])_(?![A-Za-z0-9_])', r'<em>\1</em>', t, flags=re.S)
    t = re.sub(r'~~(?=\S)(.+?)(?<=\S)~~', r'<del>\1</del>', t, flags=re.S)
    t = re.sub(r'(?: {2,}|\\)\n', '<br>\n', t)
    for _ in range(8):
        if '\x00' not in t:
            break
        t = re.sub(r'\x00(\d+)\x00', lambda m: store[int(m.group(1))], t)
    return t


# ---------------------------------------------------------------- blocks

def _indent(line):
    return len(line) - len(line.lstrip(' '))


def _split_row(line):
    line = line.strip()
    if line.startswith('|'):
        line = line[1:]
    cells, cur, i, n, tick = [], [], 0, len(line), False
    while i < n:
        c = line[i]
        if c == '\\' and i + 1 < n and line[i + 1] == '|':
            cur.append('|')
            i += 2
            continue
        if c == '`':
            tick = not tick
        if c == '|' and not tick:
            cells.append(''.join(cur).strip())
            cur = []
        else:
            cur.append(c)
        i += 1
    last = ''.join(cur).strip()
    if last or not cells:
        cells.append(last)
    if tick and len(cells) == 1 and '|' in line:
        # unbalanced backtick swallowed the row: fall back to a plain split
        cells = [c.strip() for c in line.rstrip('|').split('|')]
    return cells


class _Ctx:
    def __init__(self):
        self.headings = []
        self.used = set()


def _is_block_start(line):
    return bool(HEADING_RE.match(line) or FENCE_RE.match(line) or HR_RE.match(line)
                or BQ_RE.match(line) or LIST_RE.match(line))


def _is_table_start(lines, i):
    return ('|' in lines[i] and i + 1 < len(lines) and '-' in lines[i + 1]
            and '|' in lines[i + 1] + lines[i]
            and TABLE_DELIM_RE.match(lines[i + 1]) is not None
            and ('|' in lines[i + 1] or lines[i].count('|') >= 1))


def _blocks(lines, ctx, tight=False):
    out = []
    i, n = 0, len(lines)
    while i < n:
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        m = FENCE_RE.match(line)
        if m:
            ind, fence, info = len(m.group(1)), m.group(2), m.group(3).strip()
            if not (fence[0] == '`' and '`' in info):
                close = re.compile(r'^ *%s{%d,}\s*$' % (re.escape(fence[0]), len(fence)))
                j = i + 1
                code = []
                while j < n and not close.match(lines[j]):
                    ln = lines[j]
                    code.append(ln[min(ind, _indent(ln)):])
                    j += 1
                lang = re.sub(r'[^\w+-]', '', info.split()[0]) if info else ''
                cls = ' class="language-%s"' % lang if lang else ''
                out.append('<pre><code%s>%s</code></pre>' % (cls, _esc('\n'.join(code))))
                i = j + 1
                continue
        m = HEADING_RE.match(line)
        if m:
            level = len(m.group(1))
            inner = inline(m.group(2).strip())
            text = strip_tags(inner).strip()
            hid = slugify(text, ctx.used)
            ctx.headings.append((level, hid, text))
            out.append('<h%d id="%s">%s</h%d>' % (level, hid, inner, level))
            i += 1
            continue
        if HR_RE.match(line):
            out.append('<hr>')
            i += 1
            continue
        if _is_table_start(lines, i):
            head = _split_row(line)
            aligns = []
            for c in _split_row(lines[i + 1]):
                c = c.strip()
                aligns.append('center' if c.startswith(':') and c.endswith(':') else
                              'right' if c.endswith(':') else 'left' if c.startswith(':') else '')
            j = i + 2
            rows = []
            while j < n and lines[j].strip() and '|' in lines[j]:
                rows.append(_split_row(lines[j]))
                j += 1
            ncol = len(head)

            def cell(tag, txt, k):
                a = aligns[k] if k < len(aligns) else ''
                st = ' style="text-align:%s"' % a if a else ''
                return '<%s%s>%s</%s>' % (tag, st, inline(txt), tag)
            h = ['<div class="table-wrap"><table><thead><tr>']
            h += [cell('th', c, k) for k, c in enumerate(head)]
            h.append('</tr></thead><tbody>')
            for r in rows:
                r = (r + [''] * ncol)[:max(ncol, 1)] if len(r) <= ncol else r[:ncol - 1] + [' | '.join(r[ncol - 1:])]
                h.append('<tr>' + ''.join(cell('td', c, k) for k, c in enumerate(r)) + '</tr>')
            h.append('</tbody></table></div>')
            out.append(''.join(h))
            i = j
            continue
        if BQ_RE.match(line):
            j = i
            inner = []
            while j < n and lines[j].strip() and (BQ_RE.match(lines[j]) or not _is_block_start(lines[j])):
                inner.append(re.sub(r'^ {0,3}> ?', '', lines[j]))
                j += 1
                # keep blank '>' lines and allow quote to continue after them
            out.append('<blockquote>%s</blockquote>' % _blocks(inner, ctx))
            i = j
            continue
        m = LIST_RE.match(line)
        if m:
            h, i = _list(lines, i, ctx)
            out.append(h)
            continue
        # paragraph
        j = i
        para = []
        while j < n and lines[j].strip():
            if j > i and (_is_block_start(lines[j]) or _is_table_start(lines, j)):
                break
            para.append(lines[j].strip() if not lines[j].endswith('  ') else lines[j].lstrip())
            j += 1
        body = inline('\n'.join(para))
        out.append(body if tight else '<p>%s</p>' % body)
        i = j
    return '\n'.join(out)


def _list(lines, i, ctx):
    n = len(lines)
    m = LIST_RE.match(lines[i])
    base = len(m.group(1))
    ordered = m.group(2)[0].isdigit()
    start = int(m.group(2)[:-1]) if ordered else 1
    items, loose = [], False
    while i < n:
        m = LIST_RE.match(lines[i])
        if (not m or abs(len(m.group(1)) - base) > 1 or m.group(2)[0].isdigit() != ordered
                or HR_RE.match(lines[i])):
            break
        cind = base + len(m.group(2)) + min(len(m.group(3)), 4)
        item = [m.group(4)]
        i += 1
        while i < n:
            ln = lines[i]
            if not ln.strip():
                j = i
                while j < n and not lines[j].strip():
                    j += 1
                if j < n and _indent(lines[j]) >= base + 2:
                    item.extend([''] * (j - i))
                    i = j
                    continue
                break
            ind = _indent(ln)
            if ind >= base + 2:
                item.append(ln)
                i += 1
                continue
            if _is_block_start(ln) or _is_table_start(lines, i):
                break
            item.append(' ' * cind + ln.strip())
            i += 1
        items.append((cind, item))
        j = i
        while j < n and not lines[j].strip():
            j += 1
        if j == i:
            continue
        if j < n:
            m2 = LIST_RE.match(lines[j])
            if (m2 and abs(len(m2.group(1)) - base) <= 1 and m2.group(2)[0].isdigit() == ordered
                    and not HR_RE.match(lines[j])):
                loose = True
                i = j
                continue
        break
    tag = 'ol' if ordered else 'ul'
    attrs = ' start="%d"' % start if ordered and start != 1 else ''
    parts = []
    task_list = False
    for cind, item in items:
        ded = [item[0]]
        for ln in item[1:]:
            k = min(cind, _indent(ln))
            ded.append(ln[k:])
        while ded and not ded[-1].strip():
            ded.pop()
        cls = ''
        tm = re.match(r'^\[([ xX])\][ \t]+', ded[0]) if ded else None
        box = ''
        if tm:
            task_list = True
            ded[0] = ded[0][tm.end():]
            box = '<input type="checkbox" disabled%s> ' % (' checked' if tm.group(1) != ' ' else '')
            cls = ' class="task"'
        item_tight = not loose and not any(not l.strip() for l in ded)
        inner = _blocks(ded, ctx, tight=item_tight)
        if box and inner.startswith('<p>'):
            inner = '<p>' + box + inner[3:]
        else:
            inner = box + inner
        parts.append('<li%s>%s</li>' % (cls, inner))
    if task_list:
        attrs += ' class="task-list"'
    return '<%s%s>\n%s\n</%s>' % (tag, attrs, '\n'.join(parts), tag), i


def render(text):
    text = text.replace('\r\n', '\n').replace('\r', '\n').replace('\t', '    ').replace('\x00', '')
    ctx = _Ctx()
    out = _blocks(text.split('\n'), ctx)
    return {'html': out, 'headings': ctx.headings}


if __name__ == '__main__':
    import sys
    print(render(open(sys.argv[1], encoding='utf-8').read())['html'])
