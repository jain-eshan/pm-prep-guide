#!/usr/bin/env python3
"""Check the web and podcast cites in content/. Usage: python3 scripts/chipcheck.py [id ...]

Podcast cites ("Lenny's Podcast, Guest, hh:mm:ss"): the guest is in build/lenny_yt.json, the link
is one of that guest's episodes, and the timestamp falls inside the episode.
Web cites: an http(s) link with a real host, and nothing from private storage or a local machine.
Prints problems; exit 1 if any.
"""
import glob, json, os, re, sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
LYT = json.load(open(os.path.join(ROOT, 'build', 'lenny_yt.json'), encoding='utf8'))
PRIVATE = re.compile(r'docs\.google\.com|drive\.google\.com|onedrive|sharepoint\.com|dropbox\.com|notion\.so|localhost'
                     r'|127\.0\.0\.1|file:|/[U]sers/', re.I)  # [U] keeps the leak check off this line
# a rendered cite is a link, or a footnote line left without one; prose such as "Lenny's Podcast, 9 Aug 2025" is not a cite
POD = re.compile(r"\[Lenny's Podcast, (?P<guest>[^\]]+?)(?:, (?P<ts>\d{1,2}:\d{2}(?::\d{2})?))?\]\((?P<url>[^)\s]+)\)"
                 r"|^\[\^\d+\]: Lenny's Podcast, (?P<guest2>[^,\]]+?)(?:, (?P<ts2>\d{1,2}:\d{2}(?::\d{2})?))?$")
LINK = re.compile(r'\[([^\]\n]*)\]\((https?://[^)\s]+|[^)\s#][^)\s]*)\)')


def gnorm(s):
    return re.sub(r'[^a-z0-9]+', '', s.lower())


def secs(ts):
    return sum(int(x) * 60 ** i for i, x in enumerate(reversed(ts.split(':'))))


EPS = {gnorm(k): v for k, v in LYT.items() if not k.startswith('_')}
files = sorted(glob.glob(os.path.join(ROOT, 'content', '**', '*.md'), recursive=True))
want = sys.argv[1:]
bad = podcasts = links = 0
for f in files:
    mid = os.path.basename(f)[:-3]
    if want and mid not in want and mid.split('-')[0] not in want:
        continue
    fence = False
    for n, ln in enumerate(open(f, encoding='utf8').read().split('\n'), 1):
        if ln.startswith('```'):
            fence = not fence
        if fence:
            continue
        for m in POD.finditer(ln):
            podcasts += 1
            guest, ts, url = (m.group('guest') or m.group('guest2')).strip(), m.group('ts') or m.group('ts2'), m.group('url')
            eps = EPS.get(gnorm(guest))
            if not eps:
                print('%s:%d: podcast guest not in build/lenny_yt.json: %s' % (mid, n, guest))
                bad += 1
                continue
            if not url:
                print('%s:%d: podcast cite with no link: %s' % (mid, n, m.group(0)))
                bad += 1
                continue
            ep = next((e for e in eps if e['url'] and url.split('&t=')[0] == e['url']), None)
            if not ep:
                print('%s:%d: link is not one of %s\'s episodes: %s' % (mid, n, guest, url))
                bad += 1
            elif ts and ep['duration_seconds'] and secs(ts) > max(ep['duration_seconds'], ep.get('transcript_end', 0)) + 5:
                print('%s:%d: timestamp %s is past the end of the episode (%ds)' % (mid, n, ts, ep['duration_seconds']))
                bad += 1
        for m in LINK.finditer(ln):
            url = m.group(2)
            if not re.match(r'https?://', url):
                if not url.startswith('/'):  # site links such as /#contact are fine
                    print('%s:%d: link is not a web address: %s' % (mid, n, url))
                    bad += 1
                continue
            links += 1
            host = re.sub(r'^https?://', '', url).split('/')[0]
            if '.' not in host or PRIVATE.search(url):
                print('%s:%d: link to private storage or a bad host: %s' % (mid, n, url))
                bad += 1
print('chipcheck: %d problem(s); %d podcast cites and %d web links checked' % (bad, podcasts, links))
sys.exit(1 if bad else 0)
