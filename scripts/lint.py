#!/usr/bin/env python3
"""Lint the content. Usage: python3 scripts/lint.py [id ...]   (no ids: every file under content/)

Errors (exit 1): module front matter missing or wrong, em or en dashes, emoji, source chips left
unrendered, footnote refs with no definition, unbalanced ::: blocks or code fences, links to a
module or card (a ## or ### heading) that does not exist, book pages outside the book
(build/citations.json).
Warnings: exclamation marks, banned words, footnotes never referenced, no research date.
Reads only content/ and build/, so CI can run it.
"""
import glob, json, os, re, sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
CIT = json.load(open(os.path.join(ROOT, 'build', 'citations.json'), encoding='utf-8'))
MODULE_SECTIONS = ('learn', 'look-up', 'industries', 'library')
KEYS = ('id', 'title', 'section', 'order', 'minutes', 'level', 'status', 'as_of', 'summary', 'prereqs', 'tags')
STATUS = ('researched-unchecked', 'spot-checked', 'checked')
BANNED = ['delve', 'crucial', 'pivotal', 'landscape', 'unlock', 'leverage', 'robust', 'seamless', 'holistic', 'game-changer',
          'game changer', 'it is important to note', "in today's", 'dive into', "let's explore", 'testament to', 'navigate ',
          'tapestry', 'realm of']
EMOJI = re.compile('[\U0001F300-\U0001FAFF☀-➿⭐✅❌]')


def slug(s, used, cut=48):
    s = re.sub(r'\s*\{(?:fold|ref)\}$', '', s)
    s = re.sub(r'[^a-z0-9]+', '-', re.sub(r'<[^>]+>', '', s).lower()).strip('-')[:cut] or 'sec'
    base, n = s, 2
    while s in used:
        s = '%s-%d' % (base, n)
        n += 1
    used.add(s)
    return s


def strip_code(t):
    """Blank out code fences (not diagrams) so their contents are not linted as prose."""
    out, fence = [], None
    for ln in t.split('\n'):
        if ln.startswith('```'):
            fence = None if fence else ln.strip()
            out.append(ln)
        else:
            out.append('' if fence and fence != '```diagram' else ln)
    return '\n'.join(out)


# book heads as the pages write them, for page checks: "IIMA ProdMan PrepBook 2025-26, p.37"
HEADS = []
for key, b in CIT['books'].items():
    if 'alias' in b:
        continue
    head = ('%s, %s' % (b['title'], b.get('author') or b['owner'])) if b['kind'] == 'book' or key == 'GPM' \
        else b['title'] + (' ' + b['edition'] if b['edition'] else '')
    HEADS.append((head, b))
HEADS.sort(key=lambda hb: -len(hb[0]))
PAGES = r'((?:pp?\.|chs?\.|q\.)\s*\d+(?:\s*(?:-|to)\s*\d+)?(?:\s*(?:,|and|to)\s*(?:pp?\.|chs?\.|q\.)?\s*\d+(?:\s*(?:-|to)\s*\d+)?)*)'
CITE = re.compile('(%s), %s' % ('|'.join(re.escape(h) for h, _ in HEADS), PAGES))
BOOK_OF = dict(HEADS)

files = sorted(glob.glob(os.path.join(ROOT, 'content', '**', '*.md'), recursive=True))
ids = {os.path.basename(f)[:-3]: f for f in files}
slugs = {}  # cards are ## and ### headings; links may use the anchor cut at 48 characters or the full heading
for mid, f in ids.items():
    t = strip_code(open(f, encoding='utf-8').read())
    slugs[mid] = set()
    for level in ('##', '###'):
        for cut in (48, 999):
            used = set()
            slugs[mid] |= {slug(m.group(1), used, cut) for m in re.finditer(r'^%s (.+)$' % level, t, re.M)}

want = sys.argv[1:] or sorted(ids)
errs = warns = 0


def e(mid, ln, msg):
    global errs
    errs += 1
    print('ERROR %s:%d %s' % (mid, ln, msg))


def w(mid, ln, msg):
    global warns
    warns += 1
    print('warn  %s:%d %s' % (mid, ln, msg))


for mid in want:
    f = ids.get(mid) or next((p for i, p in ids.items() if i.split('-')[0] == mid), None)
    if not f:
        print('missing', mid)
        errs += 1
        continue
    mid = os.path.basename(f)[:-3]
    section = os.path.relpath(f, os.path.join(ROOT, 'content')).split(os.sep)[0]
    t = open(f, encoding='utf-8').read()
    fm = t.split('---', 2)[1] if t.startswith('---') else ''
    if section in MODULE_SECTIONS:
        if not fm:
            e(mid, 1, 'no front matter')
        meta = dict(re.findall(r'^(\w+):[ \t]*(.*)$', fm, re.M))
        for k in KEYS:
            if k not in meta:
                e(mid, 1, 'front matter missing ' + k)
        if meta.get('id') != mid:
            e(mid, 1, 'id does not match the file name')
        if meta.get('section') != section:
            e(mid, 1, 'section is %r, folder is %r' % (meta.get('section'), section))
        if meta.get('status') not in STATUS:
            e(mid, 1, 'status must be one of ' + ', '.join(STATUS))
        if not meta.get('summary', '').strip('" '):
            e(mid, 1, 'empty summary')
        if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', meta.get('as_of', '')):
            w(mid, 1, 'no research date (as_of)')
    body = strip_code(t)
    for i, ln in enumerate(body.split('\n'), 1):
        if '—' in ln or '–' in ln:
            e(mid, i, 'em or en dash: ' + ln.strip()[:70])
        if EMOJI.search(ln):
            e(mid, i, 'emoji')
        if re.search(r'\{\{\s*(?:src|verify)', ln) or '\x00' in ln or '\x01' in ln:
            e(mid, i, 'source chip or placeholder left unrendered')
        if '!' in ln and not re.search(r'!\[|https?://\S*!|!=|<!--', ln):
            w(mid, i, 'exclamation mark')
        low = re.sub(r'\]\([^)]*\)', ']', ln).lower()  # a web address is not the author's wording
        for b in BANNED:
            if b in low:
                w(mid, i, 'banned word "%s"' % b.strip())
        for m in CITE.finditer(ln):
            b = BOOK_OF[m.group(1)]
            for unit, num in re.findall(r'(pp?\.|chs?\.|q\.)?\s*(\d+)', m.group(2)):
                n = int(num)
                top = b.get('chapters') if unit and unit.startswith('ch') else b.get('questions') if unit == 'q.' else \
                    (b['pages'] - (b['offset'] or 0) if b.get('pages') else None)
                if top and not 1 <= n <= top:
                    e(mid, i, 'page or chapter outside the book: ' + m.group(0))
    # footnotes
    defs = {m.group(1): m.start() for m in re.finditer(r'^\[\^(\w+)\]:', body, re.M)}
    refs = set()
    for m in re.finditer(r'\[\^(\w+)\]', body):
        if m.start() in defs.values():
            continue  # the definition itself
        refs.add(m.group(1))
        if m.group(1) not in defs:
            e(mid, body[:m.start()].count('\n') + 1, 'footnote [^%s] has no definition' % m.group(1))
    for n in sorted(set(defs) - refs, key=lambda x: (len(x), x)):
        w(mid, body[:defs[n]].count('\n') + 1, 'footnote [^%s] is never referenced' % n)
    # blocks and fences
    stack, fence = [], False
    for i, ln in enumerate(t.split('\n'), 1):
        if ln.startswith('```'):
            fence = not fence
            continue
        if fence:
            continue
        if re.match(r'^:::[ \t]*\w', ln):
            stack.append(i)
        elif ln.strip() == ':::':
            if stack:
                stack.pop()
            else:
                e(mid, i, '::: closes a block that is not open')
    for i in stack:
        e(mid, i, '::: block never closed')
    if fence:
        e(mid, 0, 'code fence never closed')
    # card links: #module and #module~card
    for m in re.finditer(r'\]\(#([a-z0-9\-]+)(?:~([a-z0-9\-]+))?\)', body):
        tid, sec = m.group(1), m.group(2)
        ln = body[:m.start()].count('\n') + 1
        if tid not in ids and tid != 'home':
            e(mid, ln, 'link to unknown module #' + tid)
        elif sec and sec not in slugs.get(tid, set()):
            e(mid, ln, 'link to unknown card #%s~%s' % (tid, sec))
print('lint: %d errors, %d warnings, %d files' % (errs, warns, len(want)))
sys.exit(1 if errs else 0)
