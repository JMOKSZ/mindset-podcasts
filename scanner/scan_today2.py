import json, re, urllib.request, urllib.error, sys
import xml.etree.ElementTree as ET
from datetime import datetime, timezone

pods = json.load(open('podcasts.json'))
state = json.load(open('state.json'))
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/rss+xml,application/xml,text/xml,*/*"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()

def strip_tags(h):
    h = re.sub(r'<br\s*/?>', '\n', h or '')
    h = re.sub(r'</p>', '\n\n', h)
    h = re.sub(r'<[^>]+>', '', h)
    return re.sub(r'\n{3,}','\n\n', h).strip()

out = {}
for p in pods:
    pid = p['id']
    got = []
    for attempt in range(2):
        try:
            raw = fetch(p['rss'])
            break
        except Exception as e:
            raw = None
            err = str(e)
    if not raw:
        out[pid] = {"error": err}
        continue
    try:
        root = ET.fromstring(raw)
    except Exception as e:
        out[pid] = {"error": f"parse: {e}"}
        continue
    ns = {'itunes':'http://www.itunes.com/dtds/podcast-1.0.dtd','content':'http://purl.org/rss/1.0/modules/content/','media':'http://search.yahoo.com/mrss/'}
    ch = root.find('channel')
    items = ch.findall('item') if ch is not None else []
    scanned = set(state['scannedEpisodes'].get(pid, []))
    for it in items[:40]:
        guid = (it.findtext('guid') or it.findtext('link') or it.findtext('title') or '').strip()
        title = strip_tags(it.findtext('title') or '')
        pub = it.findtext('pubDate') or ''
        desc = it.findtext('description') or ''
        content = ''
        ce = it.find('content:encoded', ns)
        if ce is not None and ce.text: content = ce.text
        dur = it.findtext('itunes:duration', namespaces=ns) or ''
        link = it.findtext('link') or ''
        rec = {"guid":guid,"title":title,"pub":pub,"link":link,"duration":dur,
               "desc":strip_tags(desc),"content":strip_tags(content)}
        if guid not in scanned:
            got.append(rec)
    out[pid] = {"feedTitle": ch.findtext('title') if ch is not None else '', "total": len(items), "new": got}

json.dump(out, open('scan_today.json','w'), ensure_ascii=False, indent=1)
for pid,v in out.items():
    if 'error' in v: print(pid, 'ERROR', v['error'])
    else: print(pid, 'items', v['total'], 'NEW', len(v['new']), [x['title'][:70] for x in v['new']][:5])
