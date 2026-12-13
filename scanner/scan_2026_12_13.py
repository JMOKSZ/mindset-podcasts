#!/usr/bin/env python3
import json, re, sys, html, time
from datetime import datetime, timezone
import requests

BASE = "/root/.openclaw/workspace/mindset-podcasts/scanner"
pods = json.load(open(f"{BASE}/podcasts.json"))
state = json.load(open(f"{BASE}/state.json"))
scanned = state["scannedEpisodes"]

UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"}
out = {}
errs = {}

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

for p in pods:
    pid = p["id"]
    feeds = [p["rss"]]
    if p.get("rssAlt"): feeds.append(p["rssAlt"])
    got = False
    for url in feeds:
        try:
            r = requests.get(url, headers=UA, timeout=40)
            if r.status_code != 200:
                continue
            import feedparser
            f = feedparser.parse(r.content)
            if not f.entries:
                continue
            items = []
            for e in f.entries[:25]:
                gid = e.get("id") or e.get("guid") or e.get("link")
                desc = ""
                for key in ("content","summary","description"):
                    v = e.get(key)
                    if isinstance(v, list) and v:
                        desc = v[0].get("value","")
                        break
                    if isinstance(v, str) and v:
                        desc = v
                        break
                items.append({
                    "guid": gid,
                    "title": clean(e.get("title","")),
                    "link": e.get("link",""),
                    "published": e.get("published","") or e.get("updated",""),
                    "published_parsed": e.get("published_parsed") or e.get("updated_parsed"),
                    "description": clean(desc),
                    "new": gid not in scanned.get(pid, []),
                })
            out[pid] = {"feed_used": url, "items": items}
            got = True
            break
        except Exception as ex:
            errs.setdefault(pid, []).append(f"{url}: {ex}")
    if not got:
        out[pid] = {"feed_used": None, "items": [], "error": errs.get(pid)}

json.dump({"scanned_at": datetime.now(timezone.utc).isoformat(), "data": out}, open(f"{BASE}/scan_2026_12_13.json","w"), ensure_ascii=False, indent=1)

for pid, d in out.items():
    new = [i for i in d["items"] if i["new"]]
    print(f"=== {pid} | feed={d.get('feed_used')} | total={len(d['items'])} | NEW={len(new)}")
    for i in new[:6]:
        print(f"  * {i['published'][:31]} | {i['title'][:95]}")
    if not d["items"]:
        print("  (no items)", d.get("error"))
