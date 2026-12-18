#!/usr/bin/env python3
"""Render content/ into page fragments for eshanjain.com/pm-prep.

    python3 scripts/render.py            # writes dist/pages, dist/manifest.json, dist/search
    python3 scripts/render.py --report   # also rewrites the generated tables in reports/pages.md

Writes the body of
each page (no <html> shell; the portfolio wraps it), a manifest, search records, and the records the
site's filters and path tables read: paths.json, glossary.json and questions.json.

Standard library only, so it runs in CI and in the pre-commit hook with nothing installed. That
means a small Markdown reader of its own: it covers what content/ uses (headings, paragraphs,
nested lists, tables, block quotes, code fences, raw HTML blocks, links, bold, italics, inline code,
footnotes) plus the ::: blocks and diagrams. reports/pages.md documents the HTML it writes.

Exit 1 only on real errors: a page without front matter or a required field, two pages on one
route, or a manifest that fails its schema. Broken card links and odd blocks are warnings.
"""
import fnmatch, glob, gzip, html, json, os, re, shutil, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(ROOT, 'content')
DIST = os.path.join(ROOT, 'dist')
SCHEMA = os.path.join(ROOT, 'scripts', 'schemas', 'manifest.schema.json')
REPORT = os.path.join(ROOT, 'reports', 'pages.md')
SITE = '/pm-prep'
BIG = 300 * 1024  # pages over this get a split proposal in reports/pages.md

SECTIONS = ['start', 'learn', 'look-up', 'industries', 'practise', 'coach', 'about', 'library']
STATUS_LABEL = {'researched-unchecked': 'Researched, unchecked', 'spot-checked': 'Spot-checked',
                'checked': 'Checked', 'draft': 'Draft', 'reviewed': 'Reviewed'}

# The site map, plus the industry depth pages.
# Shell-style patterns: learn/b4-* matches learn/b4-prioritisation.
DEPTH = ['primer', 'companies', 'questions', 'voices']
EXPECTED = (['', 'start', 'industries', 'practise/questions', 'practise/cases/*', 'coach', 'about',
             'about/how-it-was-built', 'about/credits']
            + ['learn/%s-*' % m for m in ['a1', 'a2'] + ['b%d' % n for n in range(1, 16)]
               + ['t%d' % n for n in range(1, 7)] + ['r7']]
            + ['look-up/r%d-*' % n for n in (0, 1, 2, 3, 4, 5, 6, 8)]
            + ['industries/i00-*']
            + ['industries/i%02d-*' % n for n in range(1, 28)]
            + ['industries/i%02d-*/%s' % (n, d) for n in range(1, 28) for d in DEPTH])
LEARN_GROUPS = [('a', 'Foundations'), ('b', 'Question types'), ('t', 'Labs'), ('r7', 'Answer structures')]
PATHS_YAML = os.path.join(CONTENT, 'start', 'paths.yaml')
GLOSSARY_YAML = os.path.join(CONTENT, 'look-up', 'glossary.yaml')
QUESTIONS_YAML = os.path.join(CONTENT, 'practise', 'questions.yaml')
NUMBER_WORDS = {'one': 1, 'two': 2, 'three': 3, 'four': 4, 'six': 6, 'eight': 8, 'ten': 10, 'twelve': 12}
ANSWER_LABEL = {'draft': 'Draft. Written with AI, not yet reviewed.', 'reviewed': 'Reviewed'}

ERRORS, WARNINGS = [], []


def warn(where, msg):
    WARNINGS.append('%s: %s' % (where, msg))


def err(where, msg):
    ERRORS.append('%s: %s' % (where, msg))


def esc(s):
    return html.escape(str(s), quote=True)


# ---------- a small YAML reader: front matter and diagrams ----------
def scalar(v):
    v = v.strip()
    if v.startswith('[') and v.endswith(']'):
        return [scalar(x) for x in v[1:-1].split(',') if x.strip()]
    if len(v) > 1 and v[0] == v[-1] == '"':
        try:
            return json.loads(v)
        except ValueError:
            return v[1:-1]
    if len(v) > 1 and v[0] == v[-1] == "'":
        return v[1:-1].replace("''", "'")
    if v.startswith('{') and v.endswith('}'):
        return {str(scalar(a)): scalar(b) for a, _, b in (x.partition(':') for x in v[1:-1].split(',') if x.strip())}
    if re.fullmatch(r'-?\d+', v):
        return int(v)
    if re.fullmatch(r'-?\d+\.\d+', v):
        return float(v)
    if v in ('null', '~'):
        return None
    if v in ('true', 'false'):
        return v == 'true'
    return v


def mini_yaml(text):
    """Top-level keys only: `key: value`, `key: [a, b]`, `key: |` blocks and `key:` with `- item` lines.
    Raises ValueError on a line it cannot place."""
    out, key, block, lines = {}, None, None, text.split('\n')
    for ln in lines:
        if block is not None:
            if not ln.strip() or ln.startswith((' ', '\t')):
                block.append(ln)
                continue
            out[key] = dedent_block(block, folded)
            block = None
        if not ln.strip() or ln.lstrip().startswith('#'):
            continue
        m = re.match(r'^([A-Za-z_][\w-]*):(?:\s+(.*))?$', ln.rstrip())
        if m:
            key, v = m.group(1), (m.group(2) or '').strip()
            if v in ('|', '>', '|-', '>-'):
                block, folded = [], v.startswith('>')
            else:
                out[key] = scalar(v) if v else []
            continue
        m = re.match(r'^\s*-\s+(.*)$', ln)
        if m and key and isinstance(out.get(key), list):
            out[key].append(scalar(m.group(1)))
            continue
        raise ValueError('cannot read line: %s' % ln.strip()[:60])
    if block is not None:
        out[key] = dedent_block(block, folded)
    return out


def dedent_block(lines, folded):
    while lines and not lines[-1].strip():
        lines.pop()
    pad = min((len(l) - len(l.lstrip(' ')) for l in lines if l.strip()), default=0)
    lines = [l[pad:] for l in lines]
    return ' '.join(l.strip() for l in lines) if folded else '\n'.join(lines)


def strip_comment(v):
    q = None
    for k, ch in enumerate(v):
        if ch in '"\'' and q in (None, ch):
            q = None if q else ch
        elif ch == '#' and q is None and (k == 0 or v[k - 1] in ' \t'):
            return v[:k].rstrip()
    return v


def load_yaml(text):
    """Block YAML for the data files: nested mappings and lists, `- key: value` items, flow lists,
    quoted strings and | or > blocks. No anchors, tags or multi-line flow collections."""
    rows = text.split('\n')
    pos = [0]

    def peek():
        while pos[0] < len(rows) and (not rows[pos[0]].strip() or rows[pos[0]].lstrip().startswith('#') or rows[pos[0]].strip() == '---'):
            pos[0] += 1
        if pos[0] >= len(rows):
            return None, None
        ln = rows[pos[0]]
        return indent(ln), ln.strip()

    def key_of(t):
        m = re.match(r'^("[^"]*"|\'[^\']*\'|[^\s\-#"\'\[{][^:]*?|-[^\s][^:]*?)\s*:(?:\s+(.*))?$', t)
        return (scalar(m.group(1)), strip_comment(m.group(2) or '')) if m else None

    def node(ind):
        i, t = peek()
        if i is None or i < ind:
            return None
        return seq(i) if t == '-' or t.startswith('- ') else mapping(i)

    def block(ind, folded):
        out = []
        while pos[0] < len(rows) and (not rows[pos[0]].strip() or indent(rows[pos[0]]) > ind):
            out.append(rows[pos[0]])
            pos[0] += 1
        return dedent_block(out, folded)

    def value(v, ind):
        if v in ('|', '>', '|-', '>-', '|+', '>+'):
            return block(ind, v.startswith('>'))
        if v:
            return scalar(v)
        i, t = peek()
        if i is not None and (i > ind or (i == ind and (t == '-' or t.startswith('- ')))):
            return node(i)
        return None

    def seq(ind):
        out = []
        while True:
            i, t = peek()
            if i != ind or not (t == '-' or t.startswith('- ')):
                return out
            rest = t[1:].strip()
            if not rest:
                pos[0] += 1
                out.append(node(ind + 1))
            elif key_of(rest) and not rest.startswith(('"', "'", '[', '{')):
                col = ind + len(t) - len(rest)
                rows[pos[0]] = ' ' * col + rest  # read "- key: value" as a mapping that starts on this line
                out.append(mapping(col))
            else:
                pos[0] += 1
                out.append(scalar(strip_comment(rest)))

    def mapping(ind):
        out = {}
        while True:
            i, t = peek()
            if i != ind or t == '-' or t.startswith('- '):
                return out
            kv = key_of(t)
            if not kv:
                raise ValueError('line %d: cannot read "%s"' % (pos[0] + 1, t[:50]))
            pos[0] += 1
            out[str(kv[0])] = value(kv[1], ind)

    data = node(0)
    if peek()[0] is not None:
        raise ValueError('line %d: unexpected indentation' % (pos[0] + 1))
    return data


def split_front_matter(text):
    m = re.match(r'^---\n(.*?)\n---\n?(.*)$', text, re.S)
    if not m:
        raise ValueError('no front matter between --- lines')
    return mini_yaml(m.group(1)), m.group(2)


# ---------- headings, slugs and card anchors ----------
def slug(s):
    s = re.sub(r'<[^>]+>', '', s)
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-') or 'sec'


def dedupe(s, used):
    base, n = s, 2
    while s in used:
        s = '%s-%d' % (base, n)
        n += 1
    used.add(s)
    return s


TIER = re.compile(r'\s*\{(fold|ref)\}\s*$')
FN_DEF = re.compile(r'^\[\^([\w-]+)\]:[ \t]*(.*)$')


def body_lines_outside_code(body):
    """Yield (line, in_code) so heading scans skip code fences and diagram blocks."""
    fence = diagram = False
    for ln in body.split('\n'):
        s = ln.strip()
        if diagram:
            diagram = s != ':::'
            yield ln, True
        elif s.startswith('```'):
            fence = not fence
            yield ln, True
        elif fence:
            yield ln, True
        elif re.match(r'^:::\s*diagram\b', s):
            diagram = True
            yield ln, True
        else:
            yield ln, False


def scan_headings(body):
    """Pass 1: the ids every ##, ### and #### heading will get, plus the card aliases lint accepts
    (each level slugged on its own, cut at 48 characters or full) mapped to those ids."""
    heads, used = [], set()
    for ln, code in body_lines_outside_code(body):
        m = None if code else re.match(r'^(#{2,4})\s+(.+?)\s*$', ln)
        if m:
            text = TIER.sub('', m.group(2))
            heads.append((len(m.group(1)), text, dedupe(slug(text), used)))
    alias = {h[2]: h[2] for h in heads}
    for level in (2, 3):
        for cut in (48, 999):
            used = set()
            for lv, text, hid in heads:
                if lv == level:
                    alias.setdefault(dedupe(slug(text)[:cut].strip('-') or 'sec', used), hid)
    return heads, alias


# ---------- inline Markdown ----------
INLINE_TAGS = 'a|abbr|b|br|cite|code|del|em|i|kbd|mark|q|s|small|span|strong|sub|sup|time|u|wbr'
RAW_TAG = re.compile(r'</?(?:%s)(?:\s[^<>]*)?/?>' % INLINE_TAGS)
CODE_SPAN = re.compile(r'(`+)(.+?)\1', re.S)
LINK = re.compile(r'\[((?:[^\[\]]|\[[^\[\]]*\])*)\]\(\s*<?([^()\s<>]*(?:\([^()\s]*\)[^()\s<>]*)*)>?(?:\s+"([^"]*)")?\s*\)')
FN_REF = re.compile(r'\[\^([\w-]+)\]')
BARE_AMP = re.compile(r'&(?!#\d+;|#[xX][0-9a-fA-F]+;|[A-Za-z][A-Za-z0-9]*;)')
STRONG = re.compile(r'\*\*(?=[^\s*])(.+?)(?<=[^\s*])\*\*')
STRONG_U = re.compile(r'(?<![\w_])__(?=[^\s_])(.+?)(?<=[^\s_])__(?![\w_])')
EM = re.compile(r'(?<![*\w])\*(?=[^\s*])(.+?)(?<=[^\s*])\*(?![*\w])')
SLOT = re.compile('\x00(\\d+)\x00')
PLAIN = re.compile(r'^[^\[`<>&*_{]*$')
VERIFY = re.compile(r'\{\{\s*verify[^}]*\}\}')
CHIP = re.compile(r'\{\{.*?\}\}', re.S)


class Page:
    def __init__(self, path, meta, body, route):
        self.path, self.meta, self.body, self.route = path, meta, body, route
        self.id = meta['id']
        self.where = os.path.relpath(path, ROOT)
        self.heads, self.alias = scan_headings(body)
        n, recall = 0, False  # recall cards, so a link can name one: #b2-product-design~r3
        for ln, code in body_lines_outside_code(body):
            st = ln.strip()
            if not code and re.match(r'^:::\s*recall\b', st):
                recall = True
            elif recall and st == ':::':
                recall = False
            elif recall and re.match(r'^Q:', st):
                n += 1
                self.alias['r%d' % n] = '%s~r%d' % (meta['id'], n)
        self.notes, self.refs, self.order = {}, {}, []
        self.seen_heads, self.used_ids = [], set()
        self.cards, self.terms = [], []

    # links -------------------------------------------------------------
    def href(self, url):
        """Returns (href, extra attributes). Card links #module~card become real routes and ids."""
        if url.startswith('#'):
            target, _, card = url[1:].partition('~')
            page = PAGES.get(target)
            if page:
                anchor = ''
                if card:
                    anchor = page.alias.get(card)
                    if not anchor:
                        warn(self.where, 'link to unknown card #%s~%s' % (target, card))
                        anchor = card
                if page is self:
                    return '#' + (anchor or 'top'), ''
                return page.url + ('#' + anchor if anchor else ''), ''
            anchor = self.alias.get(target)
            if anchor:
                return '#' + anchor, ''
            warn(self.where, 'link to unknown page or anchor #%s' % url[1:])
            return url, ''
        if re.match(r'https?://', url):
            return url, ' class="ext" rel="noopener"'
        if url.startswith(('/', 'mailto:')):
            return url, ''
        warn(self.where, 'relative link %s' % url)
        return url, ''

    # footnotes ---------------------------------------------------------
    def fn_ref(self, n):
        if n not in self.notes:
            warn(self.where, 'footnote [^%s] has no text' % n)
            return '[^%s]' % esc(n)
        k = self.refs.get(n, 0) + 1
        self.refs[n] = k
        if k == 1:
            self.order.append(n)
        ref_id = 'fnref-%s' % n + ('-%d' % k if k > 1 else '')
        return '<sup class="fn-ref"><a href="#fn-%s" id="%s">%s</a></sup>' % (esc(n), ref_id, esc(n))

    def footnotes(self):
        for n in self.notes:
            if n not in self.refs:
                warn(self.where, 'footnote [^%s] is never cited' % n)
        if not self.order:
            return ''
        items = []
        for pos, n in enumerate(self.order, 1):
            backs = ''.join('<a class="fn-back" href="#fnref-%s%s" aria-label="Back to the text">&#8617;</a>'
                            % (esc(n), '-%d' % k if k > 1 else '') for k in range(1, self.refs[n] + 1))
            value = '' if str(pos) == n else ' value="%s"' % esc(n) if n.isdigit() else ''
            items.append('<li id="fn-%s"%s>%s %s</li>' % (esc(n), value, self.inline(self.notes[n]), backs))
        return '<section class="footnotes" aria-label="Sources cited on this page"><ol>%s</ol></section>' % ''.join(items)

    # inline ------------------------------------------------------------
    def inline(self, s):
        if PLAIN.match(s):
            return s
        store = []

        def keep(h):
            store.append(h)
            return '\x00%d\x00' % (len(store) - 1)

        s = CODE_SPAN.sub(lambda m: keep('<code>%s</code>' % esc(m.group(2).strip())), s)
        if '{{' in s:
            s = VERIFY.sub(lambda m: keep('<span class="badge unconfirmed">Unconfirmed</span>'), s)
            for m in CHIP.finditer(s):
                warn(self.where, 'source chip left in the text (run scripts/chips.py): %s' % m.group(0)[:60])
        s = FN_REF.sub(lambda m: keep(self.fn_ref(m.group(1))), s)

        def link(m):
            url, attrs = self.href(m.group(2))
            title = ' title="%s"' % esc(m.group(3)) if m.group(3) else ''
            return keep('<a href="%s"%s%s>%s</a>' % (esc(url), attrs, title, self.inline(m.group(1))))
        s = LINK.sub(link, s)
        s = RAW_TAG.sub(lambda m: keep(m.group(0)), s)
        s = BARE_AMP.sub('&amp;', s).replace('<', '&lt;').replace('>', '&gt;')
        s = STRONG.sub(r'<strong>\1</strong>', s)
        s = STRONG_U.sub(r'<strong>\1</strong>', s)
        s = EM.sub(r'<em>\1</em>', s)
        return SLOT.sub(lambda m: store[int(m.group(1))], s) if store else s

    def heading(self, level, text):
        tier = TIER.search(text)
        text = TIER.sub('', text)
        hid = dedupe(slug(text), self.used_ids)
        t = tier.group(1) if tier else ''
        self.seen_heads.append((level, text, hid, t))
        t = ' data-tier="%s"' % t if t else ''
        return '<h%d id="%s"%s>%s</h%d>' % (level, hid, t, self.inline(text), level)

    # blocks ------------------------------------------------------------
    def blocks(self, text):
        return ''.join(Blocks(self, text.split('\n')).run())


LIST_ITEM = re.compile(r'^( *)([-*+]|\d{1,9}[.)])(?: +(.*)|$)')
HEADING = re.compile(r'^(#{1,6})\s+(.*?)\s*#*\s*$')
TABLE_SEP = re.compile(r'^\s*\|?\s*:?-+:?\s*(\|\s*:?-+:?\s*)*\|?\s*$')  # one dash is enough: |-|-|
HTML_BLOCK = re.compile(r'^\s*</?(figure|div|svg|table|details|section|aside|ul|ol|p|blockquote|pre|hr|dl|iframe|video|audio|picture|img|nav|header|footer)\b', re.I)


def indent(ln):
    return len(ln) - len(ln.lstrip(' '))


def split_cells(row):
    row = row.strip()
    if row.startswith('|'):
        row = row[1:]
    if row.endswith('|') and not row.endswith('\\|'):
        row = row[:-1]
    cells, cur, tick = [], '', False
    for i, ch in enumerate(row):
        if ch == '`':
            tick = not tick
        if ch == '|' and not tick and (i == 0 or row[i - 1] != '\\'):
            cells.append(cur.strip())
            cur = ''
        else:
            cur += ch
    cells.append(cur.strip())
    return [c.replace('\\|', '|') for c in cells]


class Blocks:
    def __init__(self, page, lines):
        self.p, self.lines, self.i = page, lines, 0

    def starts_block(self, ln, nxt=''):
        s = ln.strip()
        return (not s or s.startswith(('```', '>')) or HEADING.match(ln) or LIST_ITEM.match(ln)
                or HTML_BLOCK.match(ln) or (s.startswith('|') and TABLE_SEP.match(nxt)))

    def run(self):
        L, out = self.lines, []
        while self.i < len(L):
            ln = L[self.i]
            nxt = L[self.i + 1] if self.i + 1 < len(L) else ''
            s = ln.strip()
            if not s:
                self.i += 1
            elif s.startswith('```'):
                out.append(self.fence())
            elif HEADING.match(ln):
                m = HEADING.match(ln)
                out.append(self.p.heading(len(m.group(1)), m.group(2)))
                self.i += 1
            elif s.startswith('|') and TABLE_SEP.match(nxt):
                out.append(self.table())
            elif s.startswith('>'):
                out.append(self.quote())
            elif LIST_ITEM.match(ln):
                out.append(self.list())
            elif HTML_BLOCK.match(ln):
                start, tag = self.i, HTML_BLOCK.match(ln).group(1).lower()
                depth = 0
                while self.i < len(L) and L[self.i].strip():  # to a blank line, or where the opening tag closes
                    depth += len(re.findall(r'<%s\b' % tag, L[self.i], re.I)) - len(re.findall(r'</%s>' % tag, L[self.i], re.I))
                    self.i += 1
                    if depth <= 0:
                        break
                out.append(FN_REF.sub(lambda m: self.p.fn_ref(m.group(1)), '\n'.join(L[start:self.i])))
            else:
                out.append(self.para())
        return out

    def fence(self):
        L = self.lines
        open_ = L[self.i].strip()
        lang = open_[3:].strip().split(' ')[0]
        self.i += 1
        start = self.i
        while self.i < len(L) and L[self.i].strip() != '```':
            self.i += 1
        code = '\n'.join(L[start:self.i])
        self.i += 1
        cls = ' class="language-%s"' % esc(lang) if lang else ''
        return '<pre class="code"><code%s>%s</code></pre>' % (cls, html.escape(code, quote=False))

    def para(self):
        L, start = self.lines, self.i
        self.i += 1
        while self.i < len(L) and not self.starts_block(L[self.i], L[self.i + 1] if self.i + 1 < len(L) else ''):
            self.i += 1
        text = '\n'.join(l.strip() for l in L[start:self.i])
        return '<p>%s</p>' % self.p.inline(text)

    def quote(self):
        L, buf = self.lines, []
        while self.i < len(L) and L[self.i].strip().startswith('>'):
            buf.append(re.sub(r'^\s*> ?', '', L[self.i]))
            self.i += 1
        return '<blockquote>%s</blockquote>' % self.p.blocks('\n'.join(buf))

    def table(self):
        L = self.lines
        head = split_cells(L[self.i])
        aligns = []
        for c in split_cells(L[self.i + 1]):
            aligns.append('al-c' if c.startswith(':') and c.endswith(':') else 'al-r' if c.endswith(':') else '')
        self.i += 2
        rows = []
        while self.i < len(L) and L[self.i].strip().startswith('|'):
            cells = split_cells(L[self.i])
            if len(cells) > len(head):  # a footnote after the last pipe: fold extras into the last column
                cells = cells[:len(head) - 1] + [' '.join(c for c in cells[len(head) - 1:] if c)]
            rows.append(cells + [''] * (len(head) - len(cells)))
            self.i += 1

        def cell(tag, c, k):
            a = aligns[k] if k < len(aligns) and aligns[k] else ''
            return '<%s%s>%s</%s>' % (tag, ' class="%s"' % a if a else '', self.p.inline(c), tag)
        th = ''.join(cell('th', c, k) for k, c in enumerate(head))
        body = ''.join('<tr>%s</tr>' % ''.join(cell('td', c, k) for k, c in enumerate(r)) for r in rows)
        return '<div class="table-wrap"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (th, body)

    def list(self):
        L = self.lines
        m = LIST_ITEM.match(L[self.i])
        base, ordered = len(m.group(1)), m.group(2)[0].isdigit()
        start = int(re.match(r'\d+', m.group(2)).group(0)) if ordered else 1
        items, loose = [], False
        while self.i < len(L):
            ln = L[self.i]
            m = LIST_ITEM.match(ln)
            if m and len(m.group(1)) == base:
                if m.group(2)[0].isdigit() != ordered:
                    break
                items.append({'lines': [m.group(3) or ''], 'ci': base + len(m.group(2)) + 1})
                self.i += 1
                continue
            if not ln.strip():
                j = self.i
                while j < len(L) and not L[j].strip():
                    j += 1
                if j < len(L) and indent(L[j]) > base:
                    items[-1]['lines'].append('')
                    items[-1]['gap'] = True
                    self.i += 1
                    continue
                mj = LIST_ITEM.match(L[j]) if j < len(L) else None
                if mj and len(mj.group(1)) == base and mj.group(2)[0].isdigit() == ordered:
                    loose = True
                    self.i = j
                    continue
                break
            if indent(ln) > base:
                items[-1]['lines'].append(ln[min(indent(ln), items[-1]['ci']):])
                self.i += 1
                continue
            break
        lis = []
        for it in items:
            h = self.p.blocks('\n'.join(it['lines']))
            if not loose and not it.get('gap'):
                h = re.sub(r'^<p>(.*?)</p>', r'\1', h, count=1, flags=re.S)
            lis.append('<li>%s</li>' % h)
        if ordered:
            return '<ol%s>%s</ol>' % (' start="%d"' % start if start != 1 else '', ''.join(lis))
        return '<ul>%s</ul>' % ''.join(lis)


# ---------- ::: blocks ----------
def parse_directives(lines):
    """Split a body into Markdown runs, ```diagram fences and ::: blocks (which nest)."""
    root = []
    stack = [('root', {}, root)]
    buf, fence, dg = [], False, None

    def flush():
        if ''.join(buf).strip():
            stack[-1][2].append(('md', '\n'.join(buf)))
        buf.clear()

    for ln in lines:
        s = ln.strip()
        if dg is not None:
            if s == dg[0]:
                stack[-1][2].append(('diagram', '\n'.join(dg[1])))
                dg = None
            else:
                dg[1].append(ln)
            continue
        if not fence and s == '```diagram':
            flush()
            dg = ('```', [])
            continue
        if not fence and re.match(r'^:::\s*diagram\s*$', s):
            flush()
            dg = (':::', [])
            continue
        if s.startswith('```'):
            fence = not fence
            buf.append(ln)
            continue
        if fence:
            buf.append(ln)
            continue
        m = re.match(r'^:::\s*(\w+)\s*(.*)$', s)
        if m:
            flush()
            stack.append((m.group(1), dict(re.findall(r'(\w+)="([^"]*)"', m.group(2))), []))
            continue
        if s == ':::':
            flush()
            if len(stack) > 1:
                name, attrs, ch = stack.pop()
                stack[-1][2].append(('dir', name, attrs, ch))
            continue
        buf.append(ln)
    flush()
    unclosed = len(stack) - 1
    while len(stack) > 1:
        name, attrs, ch = stack.pop()
        stack[-1][2].append(('dir', name, attrs, ch))
    return root, unclosed


def raw(nodes):
    return '\n'.join(n[1] for n in nodes if n[0] == 'md')


BOXES = {  # name: (element, label)
    'try': ('aside', 'Try first, before you read on'),
    'idea': ('aside', 'The core idea'),
    'trap': ('aside', 'Trap'),
    'india': ('aside', 'India context'),
    'why': ('aside', 'Why this move'),
}
VOICE_URLS = {}  # guest -> episode urls, from every ::: voice block that has one


def yt_link(url, t):
    if t and 'youtube' in url:
        try:
            sec = sum(int(v) * 60 ** k for k, v in enumerate(reversed(t.split(':'))))
            url += ('&' if '?' in url else '?') + 't=%ds' % sec
        except ValueError:
            pass
    return url


def recall(page, text):
    qa = []
    for ln in text.split('\n'):
        q = re.match(r'^\s*Q:\s*(.*)$', ln)
        a = re.match(r'^\s*A:\s*(.*)$', ln)
        if q:
            qa.append({'q': q.group(1), 'a': ''})
        elif a and qa:
            qa[-1]['a'] = a.group(1)
        elif qa and ln.strip():
            if qa[-1]['a']:
                qa[-1]['a'] += '\n' + ln
            else:
                qa[-1]['q'] += ' ' + ln.strip()
    if not qa:
        warn(page.where, 'recall block without Q: and A: lines')
    cards = ''
    for c in qa:  # <page-id>~r<n>, counted across the page's recall blocks; the coach uses the same ids
        cid = '%s~r%d' % (page.id, len(page.cards) + 1)
        page.cards.append(cid)
        cards += ('<details class="recall-card" id="%s"><summary>%s</summary><div class="recall-answer">%s</div></details>'
                  % (esc(cid), page.inline(c['q']), page.blocks(c['a'])))
    return ('<section class="block block-recall"><div class="recall-head"><p class="block-label">Check yourself</p>'
            '<button type="button" class="recall-reveal">Show all answers</button></div>'
            '<p class="recall-note">Answer out loud first. Then open the card.</p>%s</section>' % cards)


def sources_block(page, text):
    """Each plain line is its own paragraph (Built on, Cited, Unconfirmed, As of); the contact line is marked."""
    lines, out = text.split('\n'), []
    for k, ln in enumerate(lines):
        if k and ln.strip() and not LIST_ITEM.match(ln) and not ln.startswith(' ') and lines[k - 1].strip():
            out.append('')
        out.append(ln)
    inner = page.blocks('\n'.join(out))
    inner = re.sub(r'<p>(?=(?:(?!</p>).)*href="/#contact")', '<p class="on-request">', inner)
    return '<details class="block block-sources"><summary>Sources</summary>%s</details>' % inner


def kit_lists(page, h):
    """Mark the list after **Follow-up questions...** as li.push and the one after **Change one constraint.** as li.flip, so the site can
    reveal them one at a time. The older labels (Pushes, The flip) still work."""
    found = {}
    for label, cls in (('(?:Follow-up questions|Pushes)', 'push'), ('(?:Change one constraint|The flip)', 'flip')):
        rx = re.compile(r'(<p><strong>%s[^<]*</strong>[^<]*</p>\s*<(ol|ul)[^>]*>)(.*?)(</\2>)' % label, re.S)
        h, found[cls] = rx.subn(lambda m: m.group(1) + m.group(3).replace('<li>', '<li class="%s">' % cls) + m.group(4), h, count=1)
    for cls, n in found.items():
        if not n:
            warn(page.where, 'kit block has no %s list' % ('Follow-up questions' if cls == 'push' else 'Change one constraint'))
    return h


def drop_blocks(h, names):
    """Remove whole <details class="block block-NAME"> blocks (nested details included)."""
    for name in names:
        start = h.find('<details class="block block-%s"' % name)
        while start >= 0:
            depth, k = 0, start
            for m in re.finditer(r'<(/?)details\b', h[start:]):
                depth += -1 if m.group(1) else 1
                if depth == 0:
                    k = start + m.end() + len('>')
                    break
            h = h[:start] + h[k:]
            start = h.find('<details class="block block-%s"' % name)
    return h


def render_nodes(page, nodes):
    out = []
    for n in nodes:
        if n[0] == 'md':
            out.append(page.blocks(n[1]))
        elif n[0] == 'diagram':
            out.append(diagram(page, n[1]))
        else:
            _, name, a, ch = n
            if name == 'recall':
                out.append(recall(page, raw(ch)))
                continue
            if name == 'sources':
                out.append(sources_block(page, raw(ch)))
                continue
            if name == 'say':
                lines = [l.strip() for l in raw(ch).split('\n') if l.strip()]
                out.append('<aside class="block block-say"><p class="block-label">Say it out loud</p>%s</aside>'
                           % ''.join('<p>%s</p>' % page.inline(l) for l in lines))
                continue
            inner = render_nodes(page, ch)
            if name in BOXES:
                tag, label = BOXES[name]
                out.append('<%s class="block block-%s"><p class="block-label">%s</p>%s</%s>' % (tag, name, label, inner, tag))
            elif name == 'kit':
                out.append('<details class="block block-kit" data-view="interviewer"><summary>Interviewer kit</summary>%s</details>'
                           % kit_lists(page, inner))
            elif name == 'guide':
                out.append('<details class="block block-guide" data-after="attempt"><summary>Answer guide</summary>%s</details>' % inner)
            elif name == 'banner':
                out.append('<div class="block block-banner" role="note">%s</div>' % inner)
            elif name == 'example':
                out.append('<section class="block block-example"><p class="block-label">%s</p>%s</section>'
                           % (page.inline(a.get('title', 'Worked answer')), inner))
            elif name == 'depth':
                out.append('<details class="block block-depth"><summary>%s</summary>%s</details>'
                           % (page.inline(a.get('title', 'Go deeper')), inner))
            elif name == 'voice':
                guest, ep, t = a.get('guest', ''), a.get('ep', ''), a.get('t', '')
                url = a.get('url') or (next(iter(VOICE_URLS[guest])) if len(VOICE_URLS.get(guest, ())) == 1 else '')
                cap = '<span class="voice-guest">%s</span>' % esc(guest)
                if ep:
                    cap += ' <span class="voice-episode">%s</span>' % esc(ep)
                if t:
                    cap += ' <span class="voice-time">%s</span>' % esc(t)
                if url:
                    cap += ' <a class="voice-link ext" rel="noopener" href="%s">Open episode</a>' % esc(yt_link(url, t))
                out.append('<figure class="block block-voice"><figcaption>%s</figcaption><div class="voice-body">%s</div></figure>' % (cap, inner))
            else:
                warn(page.where, 'unknown block ::: %s (rendered as a plain box)' % name)
                out.append('<div class="block block-%s">%s</div>' % (esc(name), inner))
    return ''.join(out)


# ---------- diagrams ----------
KANO = ('<svg viewBox="0 0 420 260" role="img" aria-label="Kano model curves" class="kano-svg">'
        '<line x1="40" y1="130" x2="400" y2="130" class="ax"/><line x1="40" y1="10" x2="40" y2="250" class="ax"/>'
        '<path d="M40 232 C 130 225, 190 160, 400 150" class="c1" fill="none"/>'
        '<path d="M40 215 L 400 40" class="c2" fill="none"/>'
        '<path d="M40 130 C 200 120, 300 70, 400 20" class="c3" fill="none"/>'
        '<text x="404" y="152" class="t t1">Must-be</text><text x="404" y="42" class="t t2">Performance</text><text x="404" y="18" class="t t3">Delighter</text>'
        '<text x="220" y="256" class="ax-t" text-anchor="middle">How well the feature is done</text>'
        '<text x="12" y="130" class="ax-t" transform="rotate(-90 12 130)" text-anchor="middle">Satisfaction</text></svg>')


def parts(s, n=2):
    p = [x.strip() for x in str(s).split('|')]
    if len(p) > n:
        p = p[:n - 1] + [' | '.join(p[n - 1:])]
    return p + [''] * (n - len(p))


def step5(v):
    return int(round(max(0.0, min(100.0, v)) / 5.0) * 5)


def tree_html(page, txt):
    rows = [((len(l) - len(l.lstrip(' '))) // 2, l.strip()) for l in str(txt).split('\n') if l.strip()]
    out, depth = [], -1
    for lvl, t in rows:
        if lvl > depth:
            while depth < lvl:
                out.append('<ul>')
                depth += 1
        else:
            out.append('</li>')
            while depth > lvl:
                out.append('</ul></li>')
                depth -= 1
        out.append('<li><span>%s</span>' % page.inline(t))
    out.append('</li>')
    while depth > 0:
        out.append('</ul></li>')
        depth -= 1
    out.append('</ul>')
    return ''.join(out)


def diagram(page, txt):
    try:
        y = mini_yaml(txt)
    except ValueError as e:
        warn(page.where, 'diagram not read (%s)' % e)
        return '<pre class="diagram-raw">%s</pre>' % esc(txt)
    t = y.get('type', 'flow')
    title = y.get('title', '')
    cap = '<figcaption>%s</figcaption>' % page.inline(str(title)) if title else ''
    if t in ('flow', 'loop'):
        items = ''.join('<li><b>%s</b><span>%s</span></li>' % tuple(page.inline(x) for x in parts(s)) for s in y.get('steps') or [])
        end = '<p class="diagram-loop-back">then back to the first step</p>' if t == 'loop' else ''
        return '<figure class="diagram diagram-%s">%s<ol class="diagram-steps">%s</ol>%s</figure>' % (t, cap, items, end)
    if t == 'compare':
        rows = ''.join('<tr><td>%s</td><td>%s</td></tr>' % tuple(page.inline(x) for x in parts(r)) for r in y.get('rows') or [])
        return ('<figure class="diagram diagram-compare">%s<div class="table-wrap"><table><thead><tr><th>%s</th><th>%s</th></tr></thead>'
                '<tbody>%s</tbody></table></div></figure>' % (cap, page.inline(str(y.get('left', ''))), page.inline(str(y.get('right', ''))), rows))
    if t == 'tree':
        return '<figure class="diagram diagram-tree">%s<div class="diagram-scroll">%s</div></figure>' % (cap, tree_html(page, y.get('tree', '')))
    if t == 'funnel':
        st = []
        for s in y.get('stages') or []:
            name, v, note = parts(s, 3)
            m = re.search(r'[\d.]+', v)
            try:
                num = float(m.group(0)) if m else 0.0
            except ValueError:
                num = 0.0
            st.append((name, v, note, num))
        mx = max([s[3] for s in st] + [1])
        body = ''.join('<li data-w="%d"><b class="funnel-bar">%s</b><span class="funnel-text"><strong>%s</strong><span>%s</span></span></li>'
                       % (step5(max(15, num / mx * 100)) if num else 40, esc(v), page.inline(name), page.inline(note))
                       for name, v, note, num in st)
        return '<figure class="diagram diagram-funnel">%s<ol class="funnel">%s</ol></figure>' % (cap, body)
    if t == 'matrix':
        q = [str(x) for x in (y.get('quadrants') or [])] + [''] * 4
        pts = ''
        for s in y.get('items') or []:
            name, xs, ys = parts(s, 3)
            try:
                x, yv = float(xs), float(ys)
            except ValueError:
                warn(page.where, 'matrix point without numbers: %s' % name)
                continue
            pts += '<li data-x="%d" data-y="%d"%s>%s</li>' % (step5(x * 100), step5(yv * 100), ' class="flip"' if x > 0.72 else '', page.inline(name))
        return ('<figure class="diagram diagram-matrix">%s<div class="matrix"><p class="matrix-y">%s</p><div class="matrix-plot">'
                '<ol class="matrix-quadrants"><li>%s</li><li>%s</li><li>%s</li><li>%s</li></ol><ul class="matrix-points">%s</ul></div>'
                '<p class="matrix-x">%s</p></div></figure>'
                % (cap, page.inline(str(y.get('y', ''))), page.inline(q[0]), page.inline(q[1]), page.inline(q[2]), page.inline(q[3]), pts, page.inline(str(y.get('x', '')))))
    if t == 'kano':
        return '<figure class="diagram diagram-kano">%s%s</figure>' % (cap, KANO)
    warn(page.where, 'unknown diagram type %s' % t)
    return '<pre class="diagram-raw">%s</pre>' % esc(txt)


# ---------- pages ----------
PAGES = {}  # id -> Page


def route_for(path, meta):
    if 'route' in meta:
        return str(meta['route'] or '').strip('/')
    rel = os.path.relpath(path, CONTENT)[:-3].split(os.sep)
    rel = [p for p in rel[:-1] if p != 'tools'] + [rel[-1]]  # practise/tools/x is served at practise/x
    if rel[-1] == 'index':
        return '/'.join(rel[:-1])
    last = str(meta['id'])
    if len(rel) > 1 and last.startswith(rel[-2] + '-'):  # industries/i01-x/i01-x-primer is served at industries/i01-x/primer
        last = last[len(rel[-2]) + 1:]
    return '/'.join(rel[:-1] + [last])


def page_type(page):
    """From `page_type` in the front matter, or from where the page sits."""
    m, r = page.meta, page.route
    if m.get('page_type'):
        return str(m['page_type'])
    sec = m['section']
    if sec == 'industries':
        return 'industry-depth' if r.count('/') >= 2 else 'industry-brief' if '/' in r else 'industries'
    if sec == 'practise':
        return 'case' if r.startswith('practise/cases/') else 'practise'
    return {'look-up': 'reference'}.get(sec, sec)


def load():
    for path in sorted(glob.glob(os.path.join(CONTENT, '**', '*.md'), recursive=True)):
        where = os.path.relpath(path, ROOT)
        if os.path.basename(path).lower() in ('readme.md',):
            continue
        try:
            meta, body = split_front_matter(open(path, encoding='utf-8').read())
        except (ValueError, UnicodeDecodeError) as e:
            err(where, str(e))
            continue
        missing = [k for k in ('id', 'title', 'section', 'status') if not meta.get(k)]
        if missing:
            err(where, 'front matter lacks %s' % ', '.join(missing))
            continue
        meta['id'] = str(meta['id'])
        if os.path.basename(path)[:-3] not in (meta['id'], 'index'):
            warn(where, 'file name differs from id %s' % meta['id'])
        if meta['id'] in PAGES:
            err(where, 'id %s is also used by %s' % (meta['id'], PAGES[meta['id']].where))
            continue
        page = Page(path, meta, body, route_for(path, meta))
        page.url = SITE + ('/' + page.route if page.route else '')
        PAGES[page.id] = page
        for m in re.finditer(r'^:::\s*voice\s+(.*)$', body, flags=re.M):
            va = dict(re.findall(r'(\w+)="([^"]*)"', m.group(1)))
            if va.get('guest') and va.get('url'):
                VOICE_URLS.setdefault(va['guest'], set()).add(va['url'])
    routes = {}
    for p in PAGES.values():
        if p.route in routes:
            err(p.where, 'route "%s" is also used by %s' % (p.route, routes[p.route].where))
        routes[p.route] = p


def text_of(h):
    h = re.sub(r'<svg\b.*?</svg>|<sup class="fn-ref">.*?</sup>|<button\b.*?</button>', ' ', h, flags=re.S)
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h))).strip()


def fmt_date(d):
    m = re.fullmatch(r'(\d{4})-(\d{2})-(\d{2})', str(d))
    if not m:
        return str(d)
    months = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()
    return '%d %s %s' % (int(m.group(3)), months[int(m.group(2)) - 1], m.group(1))


# ---------- records: glossary, paths, questions ----------
GLOSSARY = {'terms': [], 'by_word': {}, 'href': ''}
SKIP_TAGS = {'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'a', 'code', 'pre', 'svg', 'summary', 'button', 'sup', 'figcaption', 'kbd'}
VOID = {'br', 'hr', 'img', 'wbr', 'line', 'circle', 'rect', 'path', 'polyline', 'input', 'source', 'col'}


def read_yaml_file(path):
    """None if the file is absent; a warning (not an error) if it cannot be read, so other phases keep committing."""
    if not os.path.exists(path):
        return None
    try:
        return load_yaml(open(path, encoding='utf-8').read())
    except ValueError as e:
        warn(os.path.relpath(path, ROOT), 'not read, so its JSON was not written (%s)' % e)
        return None


def entry_list(data, key):
    if isinstance(data, dict) and isinstance(data.get(key), list):
        return data[key]
    if isinstance(data, list):
        return data
    if isinstance(data, dict):  # term: definition
        return [{'term': k, 'definition': v} for k, v in data.items()]
    return []


def load_glossary():
    data = read_yaml_file(GLOSSARY_YAML)
    if data is None:
        return
    seen = set()
    for e in entry_list(data, 'terms'):
        if not isinstance(e, dict):
            continue
        name = str(e.get('term') or e.get('name') or e.get('title') or '').strip()
        if not name:
            warn('content/look-up/glossary.yaml', 'a term without a name')
            continue
        tid = str(e.get('id') or slug(name))
        if tid in seen:
            warn('content/look-up/glossary.yaml', 'term id %s repeats' % tid)
            continue
        seen.add(tid)
        words = [name] + [str(a) for a in (e.get('aliases') or e.get('also') or []) if str(a).strip()]
        rec = dict(e, id=tid, term=name, used_on=[])
        GLOSSARY['terms'].append(rec)
        for w in words:
            GLOSSARY['by_word'].setdefault(w if w != w.lower() else w.lower(), rec)
    exact = sorted((w for w in GLOSSARY['by_word'] if w != w.lower()), key=len, reverse=True)
    loose = sorted((w for w in GLOSSARY['by_word'] if w == w.lower()), key=len, reverse=True)
    GLOSSARY['exact'] = re.compile(r'(?<![\w-])(%s)(?![\w-])' % '|'.join(map(re.escape, exact))) if exact else None
    GLOSSARY['loose'] = re.compile(r'(?<![\w-])(%s)(?![\w-])' % '|'.join(map(re.escape, loose)), re.I) if loose else None
    home = next((p for p in PAGES.values() if p.id.startswith('r5-')), None)
    GLOSSARY['home'] = home


def link_terms(page, body):
    """Link each glossary term the first time this page uses it, outside headings, links, code,
    summaries, chart captions and footnotes. Acronyms match case; plain words match any case."""
    if not GLOSSARY['terms'] or page is GLOSSARY.get('home'):
        return body
    done, skip, out = set(), [], []
    home = GLOSSARY.get('home')
    for piece in re.split(r'(<[^>]+>)', body):
        if piece.startswith('<'):
            m = re.match(r'<(/?)([a-zA-Z0-9]+)', piece)
            if m:
                tag = m.group(2).lower()
                if m.group(1):
                    if skip and skip[-1] == tag:
                        skip.pop()
                elif skip and tag not in VOID and not piece.endswith('/>'):
                    skip.append(tag)
                elif tag in SKIP_TAGS or 'class="block-label"' in piece or 'class="chart"' in piece:
                    skip.append(tag)
            out.append(piece)
            continue
        if skip or not piece.strip():
            out.append(piece)
            continue

        def sub(m):
            w = m.group(1)
            rec = GLOSSARY['by_word'].get(w) or GLOSSARY['by_word'].get(w.lower())
            if not rec or rec['id'] in done:
                return w
            done.add(rec['id'])
            href = ''
            if home:
                href = ' href="%s"' % esc(home.url + ('#' + rec['id'] if rec['id'] in home.alias else ''))
            return '<a class="term" data-term="%s"%s>%s</a>' % (esc(rec['id']), href, w)
        for rx in (GLOSSARY.get('exact'), GLOSSARY.get('loose')):
            if rx:
                piece = rx.sub(sub, piece)
        out.append(piece)
    for tid in done:
        page.terms.append(tid)
    return ''.join(out)


def plain(md):
    return re.sub(r'\s+', ' ', re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', re.sub(r'[*_`]', '', md))).strip()


def link_ids(text):
    """Page ids named in a string: markdown links (#id or #id~card) or a bare id."""
    ids = [m.group(1) for m in re.finditer(r'\(#([a-z0-9-]+)(?:~[a-z0-9-]+)?\)', text) if m.group(1) in PAGES]
    return ids or ([text.strip()] if text.strip() in PAGES else [])


def week_range(label):
    nums = [int(x) for x in re.findall(r'\d+', str(label))]
    return (nums[0], nums[-1]) if nums else (None, None)


def paths_from_yaml(data):
    out = []
    for k, p in enumerate(entry_list(data, 'paths')):
        if not isinstance(p, dict):
            continue
        pid = str(p.get('id') or slug(str(p.get('title') or p.get('name') or 'path-%d' % (k + 1))))
        weeks = []
        for n, w in enumerate(p.get('weeks') or [], 1):
            ids = []

            def walk(o):
                if isinstance(o, str):
                    ids.extend(x for x in link_ids(o) if x not in ids)
                elif isinstance(o, dict):
                    for v in o.values():
                        walk(v)
                elif isinstance(o, list):
                    for v in o:
                        walk(v)
            walk(w)
            first, last = week_range(w.get('week', n) if isinstance(w, dict) else n)
            weeks.append(dict(w if isinstance(w, dict) else {'items': w}, week=first, to=last, ids=ids))
        out.append(dict(p, id=pid, weeks=weeks))
    return out


def paths_from_start(page):
    """Fallback until content/start/paths.yaml lands: the score table and the week tables on the Start page."""
    body = page.body
    bands = {}
    for m in re.finditer(r'^\|\s*([^|]*\d[^|]*)\|\s*([A-Z][a-z]+ weeks?)\s*\|\s*([^|]*)\|\s*$', body, re.M):
        lo, hi = week_range(m.group(1))
        if m.group(1).strip().lower().startswith('under'):
            lo, hi = 0, (lo or 1) - 1
        bands[m.group(2).strip().lower()] = {'score': {'min': lo, 'max': hi, 'text': m.group(1).strip()}, 'suits': plain(m.group(3))}
    out = []
    parts = re.split(r'^\*\*([A-Z][a-z]+ weeks?)\.\*\*', body, flags=re.M)
    for k in range(1, len(parts), 2):
        title, rest = parts[k], parts[k + 1].split('\n## ', 1)[0]
        weeks = []
        rows = re.findall(r'^\|\s*(\d+(?:\s*(?:to|and|-)\s*\d+)?)\s*\|([^|]*)\|([^|]*)\|\s*$', rest, re.M)
        if rows:
            for wk, learn, practise in rows:
                first, last = week_range(wk)
                weeks.append({'week': first, 'to': last, 'learn': plain(learn), 'practise': plain(practise), 'ids': link_ids(learn)})
        else:
            prose = rest.strip().split('\n\n', 1)[0]
            segs = re.split(r'(Weeks?\s+\d+(?:\s*(?:to|and|-)\s*\d+)?):', prose)
            for j in range(1, len(segs), 2):
                first, last = week_range(segs[j])
                weeks.append({'week': first, 'to': last, 'learn': plain(segs[j + 1]), 'practise': '', 'ids': link_ids(segs[j + 1])})
        word = title.split()[0].lower()
        rec = {'id': slug(title), 'title': title, 'weeks_total': NUMBER_WORDS.get(word), 'weeks': weeks}
        rec.update(bands.get(title.lower(), {}))
        out.append(rec)
    return out


def load_paths():
    data = read_yaml_file(PATHS_YAML)
    if data is not None:
        return paths_from_yaml(data), 'content/start/paths.yaml'
    start = next((p for p in PAGES.values() if p.route == 'start'), None)
    if not start:
        return [], ''
    return paths_from_start(start), start.where + ' (tables, until content/start/paths.yaml lands)'


def in_paths(paths):
    """page id -> [{path, week, to}]: the week of each path that links the page (first mention per path)."""
    out = {}
    for p in paths:
        for w in p['weeks']:
            for i in w['ids']:
                if not any(x['path'] == p['id'] for x in out.get(i, [])):
                    out.setdefault(i, []).append({'path': p['id'], 'week': w.get('week'), 'to': w.get('to')})
    return out


def neighbours(pages):
    """page id -> (prev, next) among pages in the same section with the same parent, in manifest order."""
    out, groups = {}, {}
    for p in pages:
        groups.setdefault((p.meta['section'], p.route.rsplit('/', 1)[0] if '/' in p.route else ''), []).append(p.id)
    for ids in groups.values():
        for k, i in enumerate(ids):
            out[i] = (ids[k - 1] if k else None, ids[k + 1] if k + 1 < len(ids) else None)
    return out


def load_questions():
    data = read_yaml_file(QUESTIONS_YAML)
    if data is None:
        return None
    qs, seen = [], set()
    for q in entry_list(data, 'questions'):
        if isinstance(q, dict) and q.get('id') is not None:
            if q['id'] in seen:
                warn('content/practise/questions.yaml', 'question id %s repeats' % q['id'])
            seen.add(q['id'])
        qs.append(q)
    return qs


def group_of(page):
    if page.meta.get('group'):
        return str(page.meta['group']), 'front matter'
    if page.meta['section'] == 'learn':
        for prefix, name in LEARN_GROUPS[::-1]:
            if page.id.startswith(prefix):
                return name, 'id prefix'
    return '', ''


def industry_of(page):
    if page.meta.get('industry'):
        return str(page.meta['industry'])
    if page.meta['section'] == 'industries' and page.route.count('/') >= 1:
        return page.route.split('/')[1]
    return ''


def render_page(page):
    body = page.body
    # footnote texts sit at the foot of the body; an indented line continues the one above
    keep, last = [], None
    for ln, code in body_lines_outside_code(body):
        m = None if code else FN_DEF.match(ln)
        if m:
            if m.group(1) in page.notes:
                warn(page.where, 'footnote [^%s] defined twice' % m.group(1))
            page.notes[m.group(1)] = m.group(2)
            last = m.group(1)
            continue
        if last and not code and ln.startswith('    ') and ln.strip():
            page.notes[last] += ' ' + ln.strip()
            continue
        last = None
        keep.append(ln)
    body = '\n'.join(keep)
    body = re.sub(r'^\s*# .*\n', '', body, count=1)  # the title line; the header below carries it
    nodes, unclosed = parse_directives(body.split('\n'))
    if unclosed:
        warn(page.where, '%d ::: block(s) not closed' % unclosed)
    inner = link_terms(page, render_nodes(page, nodes))
    if [h[2] for h in page.seen_heads] != [h[2] for h in page.heads]:
        warn(page.where, 'headings inside lists or quotes shifted the heading ids; check card links')
    m = page.meta
    meta = ['<li class="page-status status-%s">%s</li>' % (esc(m['status']), esc(STATUS_LABEL.get(m['status'], m['status'])))]
    if m.get('as_of'):
        meta.append('<li class="page-as-of">As of <time datetime="%s">%s</time></li>' % (esc(m['as_of']), esc(fmt_date(m['as_of']))))
    if m.get('answer_status') in ANSWER_LABEL:
        meta.append('<li class="page-answer answer-%s">%s</li>' % (esc(m['answer_status']), ANSWER_LABEL[m['answer_status']]))
    if m.get('minutes'):
        meta.append('<li class="page-minutes">%s min</li>' % esc(m['minutes']))
    head = '<header class="page-head"><h1 class="page-title" id="top">%s</h1><ul class="page-meta">%s</ul></header>' % (
        page.inline(str(m['title'])), ''.join(meta))
    out = ('<article class="pmg-page" data-page="%s" data-section="%s" data-type="%s">%s<div class="page-body">%s</div>%s</article>\n'
           % (esc(page.id), esc(m['section']), esc(page_type(page)), head, inner, page.footnotes()))
    return out


def search_records(page, h):
    recs = []
    body = h.split('<div class="page-body">', 1)[-1].split('<section class="footnotes"', 1)[0]
    body = drop_blocks(body, ('kit', 'guide'))  # search never shows the facts or the answer before the reader tries
    for piece in re.split(r'(?=<h[23] id=")', body):
        hm = re.match(r'<h[23] id="([^"]+)"[^>]*>(.*?)</h[23]>', piece, re.S)
        txt = text_of(piece[hm.end():] if hm else piece)
        if not txt and not hm:
            continue
        recs.append({'route': page.route, 'url': page.url + ('#' + hm.group(1) if hm else ''), 'page': text_of(page.inline(str(page.meta['title']))),
                     'section': page.meta['section'], 'heading': text_of(hm.group(2)) if hm else '', 'text': txt[:2000]})
    return recs


def group_missing(missing):
    """industries/i01-*/primer ... industries/i27-*/primer read as one line."""
    groups = {}
    for m in missing:
        n = re.search(r'i(\d\d)-\*', m)
        groups.setdefault(re.sub(r'i\d\d-\*', 'iNN-*', m) if n and '/' in m.split('-*', 1)[1] else m, []).append(n.group(1) if n else '')
    return ['%s (%s)' % (g, ', '.join('i' + x for x in v)) if len(v) > 1 else (g or '(landing)') for g, v in groups.items()]


def missing_routes(routes):
    return [e for e in EXPECTED if not any(fnmatch.fnmatchcase(r, e) for r in routes)]


# ---------- schema check, stdlib only ----------
def check(value, schema, path='manifest'):
    problems = []
    t = schema.get('type')
    kinds = {'object': dict, 'array': list, 'string': str, 'integer': int, 'boolean': bool, 'null': type(None), 'number': (int, float)}
    if t:
        ts = t if isinstance(t, list) else [t]
        ok = any(isinstance(value, kinds[k]) and not (k in ('integer', 'number') and isinstance(value, bool)) for k in ts)
        if not ok:
            return ['%s: expected %s' % (path, '/'.join(ts))]
    if 'enum' in schema and value not in schema['enum']:
        problems.append('%s: %r is not one of %s' % (path, value, schema['enum']))
    if isinstance(value, str):
        if 'pattern' in schema and not re.search(schema['pattern'], value):
            problems.append('%s: %r does not match %s' % (path, value, schema['pattern']))
        if len(value) < schema.get('minLength', 0):
            problems.append('%s: too short' % path)
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        if value < schema.get('minimum', value) or value > schema.get('maximum', value):
            problems.append('%s: %s is out of range' % (path, value))
    if isinstance(value, dict):
        for k in schema.get('required', []):
            if k not in value:
                problems.append('%s: missing %s' % (path, k))
        props = schema.get('properties', {})
        for k, v in value.items():
            if k in props:
                problems += check(v, props[k], '%s.%s' % (path, k))
            elif schema.get('additionalProperties') is False:
                problems.append('%s: unexpected key %s' % (path, k))
            elif isinstance(schema.get('additionalProperties'), dict):
                problems += check(v, schema['additionalProperties'], '%s.%s' % (path, k))
    if isinstance(value, list):
        for k, v in enumerate(value):
            problems += check(v, schema.get('items', {}), '%s[%d]' % (path, k))
        if schema.get('uniqueItems') and len(set(json.dumps(v, sort_keys=True) for v in value)) != len(value):
            problems.append('%s: items repeat' % path)
    return problems


# ---------- report ----------
def write_report(rows, missing, gaps, paths_source):
    def kb(b):
        return '%.0f KB' % (b / 1024)
    lines = ['Rendered %d pages, %s of HTML in all. Pages over 300 KB are marked **over**.' % (len(rows), kb(sum(r['bytes'] for r in rows))), '',
             '| Route | HTML | Gzipped | Words | Over 300 KB |', '|---|---:|---:|---:|---|']
    for r in sorted(rows, key=lambda r: -r['bytes']):
        lines.append('| %s | %s | %s | %s | %s |' % (r['route'], kb(r['bytes']), kb(r['gzip']), format(r['words'], ','), '**over**' if r['bytes'] > BIG else ''))
    lines += ['', 'Routes expected by the site map and STYLE.md, not yet written:', '']
    lines += ['- `%s`%s' % (g.split(' (')[0], ' (' + g.split(' (')[1] if ' (' in g else '') for g in group_missing(missing)]
    if not missing:
        lines.append('- none')
    lines += ['', 'Fields from PRODUCT.md, counted only on pages where the field matters:', '',
              '| Field | Pages it applies to | Derived, not from front matter | Missing |', '|---|---:|---:|---|']
    for name, pool, derived, lacking in gaps:
        shown = ', '.join(lacking[:8]) + (' and %d more' % (len(lacking) - 8) if len(lacking) > 8 else '')
        lines.append('| `%s` | %d | %d | %s |' % (name, pool, derived, ('%d: %s' % (len(lacking), shown)) if lacking else 'none'))
    lines += ['', 'Paths read from: %s.' % (paths_source or 'nowhere yet'),
              'Glossary: %s.' % ('%d terms from content/look-up/glossary.yaml' % len(GLOSSARY['terms']) if GLOSSARY['terms'] else 'content/look-up/glossary.yaml not written yet, so no term links and no glossary.json'),
              'Questions: %s.' % ('content/practise/questions.yaml' if os.path.exists(QUESTIONS_YAML) else 'content/practise/questions.yaml not written yet, so no questions.json')]
    text = open(REPORT, encoding='utf-8').read()
    new = re.sub(r'(<!-- sizes:start -->\n).*?(<!-- sizes:end -->)', lambda m: m.group(1) + '\n'.join(lines) + '\n' + m.group(2), text, flags=re.S)
    open(REPORT, 'w', encoding='utf-8').write(new)


def write_json(name, data):
    json.dump(data, open(os.path.join(DIST, name), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


def write_records(paths, paths_source, questions):
    if paths:
        for pth in paths:
            for w in pth['weeks']:
                w['pages'] = [{'id': i, 'url': PAGES[i].url, 'title': text_of(PAGES[i].inline(str(PAGES[i].meta['title'])))} for i in w.pop('ids')]
        write_json('paths.json', {'version': 1, 'source': paths_source, 'paths': paths})
    if GLOSSARY['terms']:
        home = GLOSSARY.get('home')
        for t in GLOSSARY['terms']:
            t['url'] = home.url + ('#' + t['id'] if t['id'] in home.alias else '') if home else ''
            t['used_on'] = [p.id for p in PAGES.values() if t['id'] in p.terms]
        write_json('glossary.json', {'version': 1, 'source': 'content/look-up/glossary.yaml', 'terms': GLOSSARY['terms']})
    if questions is not None:
        write_json('questions.json', {'version': 1, 'source': 'content/practise/questions.yaml', 'questions': questions})


def field_gaps(entries):
    """For reports/pages.md: which pages lack the PRODUCT.md fields, where the field matters."""
    rules = [
        ('group', lambda e: e['section'] in ('learn', 'industries') and e['page_type'] != 'industry-depth', lambda e: e['group']),
        ('question_type', lambda e: e['group'] == 'Question types' or e['page_type'] == 'case', lambda e: e['question_type']),
        ('industry', lambda e: e['section'] == 'industries' and not e['id'].startswith('i00') or e['page_type'] == 'case', lambda e: e['industry']),
        ('related', lambda e: e['page_type'] in ('learn', 'industry-brief', 'case', 'reference'), lambda e: e['related']),
    ]
    gaps = []
    for name, applies, has in rules:
        pool = [e for e in entries if applies(e)]
        lacking = [e['id'] for e in pool if not has(e)]
        derived = sum(1 for e in pool if name == 'group' and e['_group_from'] == 'id prefix') + \
            sum(1 for e in pool if name == 'industry' and e['industry'] and 'industry' not in PAGES[e['id']].meta)
        gaps.append((name, len(pool), derived, lacking))
    return gaps


# ---------- main ----------
def main():
    t0 = time.time()
    load()
    load_glossary()
    paths, paths_source = load_paths()
    weeks_of = in_paths(paths)
    questions = load_questions()
    for d in ('pages', 'search'):
        shutil.rmtree(os.path.join(DIST, d), ignore_errors=True)
    for f in ('paths.json', 'glossary.json', 'questions.json'):
        if os.path.exists(os.path.join(DIST, f)):
            os.remove(os.path.join(DIST, f))
    os.makedirs(os.path.join(DIST, 'downloads'), exist_ok=True)
    order = {s: k for k, s in enumerate(SECTIONS)}
    depth = {d: k for k, d in enumerate(DEPTH)}  # industry depth pages read primer, companies, questions, voices
    pages = sorted(PAGES.values(), key=lambda p: (order.get(p.meta['section'], 99), p.route.count('/'), p.meta.get('order', 999),
                                                  depth.get(p.route.rsplit('/', 1)[-1], 99), p.id))
    entries, search, rows = [], {}, []
    near = neighbours(pages)
    for p in pages:
        h = render_page(p)
        f = os.path.join(DIST, 'pages', (p.route or 'index') + '.html')
        os.makedirs(os.path.dirname(f), exist_ok=True)
        data = h.encode('utf-8')
        open(f, 'wb').write(data)
        recs = search_records(p, h)
        search.setdefault(p.meta['section'], []).extend(recs)
        words = len(re.findall(r'\w+', text_of(h.split('<section class="footnotes"', 1)[0])))
        m = p.meta
        group, group_from = group_of(p)
        related = [str(x) for x in (m.get('related') or [])]
        for k, ids in (('prereqs', m.get('prereqs') or []), ('related', related)):
            for i in ids:
                if str(i) not in PAGES:
                    warn(p.where, '%s names unknown page %s' % (k, i))
        entries.append({
            'id': p.id, 'route': p.route, 'url': p.url, 'file': 'pages/%s.html' % (p.route or 'index'),
            'title': text_of(p.inline(str(m['title']))), 'description': str(m.get('summary') or ''),
            'section': m['section'], 'page_type': page_type(p), 'parent': (p.route.rsplit('/', 1)[0] if '/' in p.route else '') if p.route else None,
            'order': m.get('order') if isinstance(m.get('order'), int) else 0, 'status': m['status'],
            'as_of': str(m.get('as_of') or ''), 'level': str(m.get('level') or ''),
            'minutes': m.get('minutes') if isinstance(m.get('minutes'), int) else 0,
            'group': group, 'question_type': str(m.get('question_type') or (m.get('type') if page_type(p) == 'case' else '') or ''),
            'industry': industry_of(p),
            'prereqs': [str(x) for x in (m.get('prereqs') or [])], 'related': related,
            'tags': [str(x) for x in (m.get('tags') or [])],
            'prev': near[p.id][0], 'next': near[p.id][1], 'in_paths': weeks_of.get(p.id, []),
            'cards': p.cards, 'terms': sorted(p.terms),
            'words': words, 'bytes': len(data),
            'headings': [{'level': lv, 'id': hid, 'text': text_of(p.inline(tx)), 'tier': tier}
                         for lv, tx, hid, tier in p.seen_heads if lv in (2, 3)],
            'anchors': sorted(set(re.findall(r'\sid="([^"]+)"', h)) - set(re.findall(r'\sid="(fn(?:ref)?-[^"]+)"', h))),
        })
        entries[-1]['_group_from'] = group_from
        for k in ('difficulty', 'answer_status'):  # case pages
            if k in m:
                entries[-1][k] = m[k]
        rows.append({'route': p.route or '(landing)', 'bytes': len(data), 'words': words,
                     'gzip': len(gzip.compress(data, 6)) if '--report' in sys.argv else 0})
    missing = missing_routes({p.route for p in pages})
    gaps = field_gaps(entries)
    for e in entries:
        del e['_group_from']
    manifest = {'version': 1, 'site': SITE, 'pages': entries, 'missing': missing}
    for problem in check(manifest, json.load(open(SCHEMA, encoding='utf-8'))):
        err('dist/manifest.json', problem)
    json.dump(manifest, open(os.path.join(DIST, 'manifest.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    os.makedirs(os.path.join(DIST, 'search'), exist_ok=True)
    for sec, recs in search.items():
        json.dump(recs, open(os.path.join(DIST, 'search', sec + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    write_records(paths, paths_source, questions)
    if '--report' in sys.argv:
        write_report(rows, missing, gaps, paths_source)

    big = [r for r in rows if r['bytes'] > BIG]
    print('render: %d pages, %.1f MB, %d over 300 KB, %d search records, %d warnings, %d errors (%.1fs)'
          % (len(pages), sum(r['bytes'] for r in rows) / 1048576, len(big), sum(len(v) for v in search.values()),
             len(WARNINGS), len(ERRORS), time.time() - t0))
    if missing:
        print('render: no page yet for', '; '.join(group_missing(missing)))
    show = WARNINGS if '-v' in sys.argv else WARNINGS[:15]
    for w in show:
        print('warn ', w)
    if len(show) < len(WARNINGS):
        print('warn  ... %d more (run with -v to see all)' % (len(WARNINGS) - len(show)))
    for e in ERRORS:
        print('ERROR', e)
    return 1 if ERRORS else 0


if __name__ == '__main__':
    sys.exit(main())
