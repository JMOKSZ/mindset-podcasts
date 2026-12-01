#!/usr/bin/env python3
import json, feedparser, re, sys, html
from datetime import datetime, timezone

BASE = "/root/.openclaw/workspace/mindset-podcasts/scanner/"
pods = json.load(open(BASE + "podcasts.json"))
state = json.load(open(BASE + "state.json"))
scanned = state.get("scannedEpisodes", {})

out = {}
for p in pods:
    pid = p["id"]
    d = feedparser.parse(p["rss"])
    eps = []
    for e in d.entries[:40]:
        guid = e.get("id") or e.get("guid") or e.get("link")
        desc = e.get("summary", "") or ""
        content = ""
        for c in e.get("content", []) or []:
            content += c.get("value", "")
        def clean(t):
            t = re.sub(r"<[^>]+>", " ", t)
            t = html.unescape(t)
            return re.sub(r"\s+", " ", t).strip()
        eps.append({
            "guid": guid,
            "title": e.get("title", ""),
            "published": e.get("published", ""),
            "link": e.get("link", ""),
            "desc": clean(desc)[:4000],
            "content": clean(content)[:6000],
        })
    known = set(scanned.get(pid, []))
    new = [x for x in eps if x["guid"] not in known]
    out[pid] = {
        "name": p["name"],
        "feed_ok": len(eps),
        "feed_title": d.feed.get("title", ""),
        "new": new[:8],
        "latest_known": eps[:3],
    }

json.dump(out, open(BASE + "scan_live.json", "w"), ensure_ascii=False, indent=1)

for pid, v in out.items():
    print(f"== {pid} | {v['name']} | entries={v['feed_ok']} | new={len(v['new'])}")
    for n in v["new"]:
        print("   NEW:", n["published"][:16], "|", n["title"][:110])
        print("        guid:", n["guid"])
    if not v["new"]:
        for n in v["latest_known"]:
            print("   last:", n["published"][:16], "|", n["title"][:110])
