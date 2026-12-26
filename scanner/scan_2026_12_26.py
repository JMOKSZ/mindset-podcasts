#!/usr/bin/env python3
import json, re, html
from datetime import datetime, timezone
from concurrent.futures import ThreadPoolExecutor
import requests, feedparser

BASE = "/root/.openclaw/workspace/mindset-podcasts/scanner"
pods = json.load(open(f"{BASE}/podcasts.json"))
state = json.load(open(f"{BASE}/state.json"))
scanned = state["scannedEpisodes"]
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"}

def clean(t):
    if not t: return ""
    t = re.sub(r"<script.*?</script>", " ", t, flags=re.S|re.I)
    t = re.sub(r"<style.*?</style>", " ", t, flags=re.S|re.I)
    t = re.sub(r"<br\s*/?>", "\n", t, flags=re.I)
    t = re.sub(r"</p>", "\n\n", t, flags=re.I)
    t = re.sub(r"<li>", "• ", t, flags=re.I)
    t = re.sub(r"<[^>]+>", "", t)
    t = html.unescape(t)
    t = re.sub(r"[ \t]+", " ", t)
    t = re.sub(r"\n{3,}", "\n\n", t)
    return t.strip()

def scan(p):
    pid = p["id"]
    urls = [p["rss"]] + ([p["rssAlt"]] if p.get("rssAlt") else [])
    errs = []
    for url in urls:
        try:
            r = requests.get(url, headers=UA, timeout=25)
            if r.status_code != 200:
                errs.append(f"{url}: HTTP {r.status_code}"); continue
            f = feedparser.parse(r.content)
            if not f.entries:
                errs.append(f"{url}: no entries"); continue
            items = []
            for e in f.entries[:30]:
                gid = e.get("id") or e.get("guid") or e.get("link")
                desc = ""
                for key in ("content","summary","description"):
                    v = e.get(key)
                    if isinstance(v, list) and v: desc = v[0].get("value",""); break
                    if isinstance(v, str) and v: desc = v; break
                items.append({"guid": gid, "title": clean(e.get("title","")), "link": e.get("link",""),
                              "published": e.get("published","") or e.get("updated",""),
                              "description": clean(desc), "new": gid not in scanned.get(pid, [])})
            return pid, {"feed_used": url, "items": items}
        except Exception as ex:
            errs.append(f"{url}: {ex}")
    return pid, {"feed_used": None, "items": [], "error": errs}

with ThreadPoolExecutor(max_workers=6) as ex:
    results = dict(ex.map(scan, pods))
json.dump({"scanned_at": datetime.now(timezone.utc).isoformat(), "data": results},
          open(f"{BASE}/scan_2026_12_26.json","w"), ensure_ascii=False, indent=1)
for pid, d in results.items():
    new = [i for i in d["items"] if i["new"]]
    print(f"=== {pid} | feed={d.get('feed_used')} | total={len(d['items'])} | NEW={len(new)}")
    for i in new[:8]:
        print(f"  * {i['published'][:31]} | {i['title'][:110]}")
    if not d["items"]: print("  ", d.get("error"))
