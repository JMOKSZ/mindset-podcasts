#!/usr/bin/env python3
import json, re, html, sys, os
import urllib.request, socket
import feedparser

socket.setdefaulttimeout(60)
BASE = os.path.dirname(os.path.abspath(__file__))
podcasts = json.load(open(os.path.join(BASE, 'podcasts.json')))
state = json.load(open(os.path.join(BASE, 'state.json')))

UA = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36'}

def fetch(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()

def clean(s):
    if not s: return ''
    s = re.sub(r'<br\s*/?>', '\n', s)
    s = re.sub(r'</p>', '\n\n', s)
    s = re.sub(r'<[^>]+>', '', s)
    s = html.unescape(s)
    s = re.sub(r'\n{3,}', '\n\n', s)
    return s.strip()

out = []
for p in podcasts:
    pid = p['id']
    entry = {'id': pid, 'name': p['name'], 'host': p['host'], 'rss': p['rss'], 'ok': False, 'new': [], 'latest': [], 'error': None}
    try:
        raw = fetch(p['rss'])
        feed = feedparser.parse(raw)
        eps = []
        for e in feed.entries[:25]:
            guid = e.get('id') or e.get('guid') or e.get('link')
            desc = e.get('summary','') or ''
            content = ''
            if e.get('content'):
                try: content = e['content'][0].get('value','')
                except: content = ''
            body = clean(content) if len(clean(content)) > len(clean(desc)) else clean(desc)
            eps.append({
                'guid': guid,
                'title': clean(e.get('title','')),
                'published': e.get('published','') or e.get('updated',''),
                'link': e.get('link',''),
                'description': body,
                'duration': e.get('itunes_duration',''),
            })
        entry['ok'] = True
        entry['latest'] = eps[:6]
        known = set(state['scannedEpisodes'].get(pid, []))
        entry['new'] = [x for x in eps if x['guid'] not in known]
    except Exception as ex:
        entry['error'] = repr(ex)
    out.append(entry)

json.dump(out, open(os.path.join(BASE,'scan_scan_2026-12-09.json'),'w'), ensure_ascii=False, indent=1)

for e in out:
    print('='*70)
    print(e['name'], '| ok=', e['ok'], '| err=', e['error'])
    print('  new:', len(e['new']))
    for n in e['new'][:6]:
        print('   +', n['published'][:25], '|', n['title'][:90], '| desc', len(n['description']))
    if not e['new']:
        for n in e['latest'][:3]:
            print('   =', n['published'][:25], '|', n['title'][:90])
