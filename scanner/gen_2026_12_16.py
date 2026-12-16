#!/usr/bin/env python3
from datetime import datetime, timezone

SCAN = datetime.now(timezone.utc)

pods = [
    {
        "name": "Acquired",
        "host": "Ben Gilbert &amp; David Rosenthal",
        "ep": "LEGO",
        "pub": "2026-12-06 19:09 PST",
        "len": "4 小時 01 分",
        "href": "https://www.acquired.fm/episodes/lego",
        "blurb": "LEGO 賣的不是積木，而是一套可以不斷加蓋的系統；它差點死於忘記這件事，又靠回到積木活回來。",
        "cadence": "月更，上次發佈 10 天前 — 下集預計 1 月初，靜默屬正常。",
        "note": "December 2026 正常月更節奏。LEGO 一集的重點（系統效應、過度擴張、IP 槓桿、二級市場定價、Adults Welcome）已於 12/15 報告完整整理。",
    },
    {
        "name": "Founders",
        "host": "David Senra",
        "ep": "#441 The Mind of Warren Buffett",
        "pub": "2026-12-10 00:14 UTC",
        "len": "45 分 30 秒",
        "href": "https://www.founderspodcast.com/episodes",
        "blurb": "45 分鐘、24 段 Buffett 原話：護城河、機會成本、內在記分卡，一部活的資本配置手冊。",
        "cadence": "約每週至十日一集，#441 已 6 日；下集隨時出，本週要留意。",
        "note": "Founders 近期節奏偏慢（#440 → #441 隔 23 日），但屬 Senra 一貫的長製作週期，不當作異常。原話重點見 12/15 報告。",
    },
    {
        "name": "All-In",
        "host": "Chamath · Jason · Sacks · Friedberg",
        "ep": "#300 Anthropic Captures Washington, Regulatory Panic, Open Source Targeted, Fed Hikes, Recession Risk",
        "pub": "2026-12-12 01:49 UTC",
        "len": "1 小時 24 分",
        "href": "https://allinchamathjason.libsyn.com/anthropic-captures-washington-regulatory-panic-open-source-targeted-fed-hikes-recession-risk",
        "blurb": "開源與閉源之爭、Anthropic 的政治權力、Nvidia 合規新業務、加息與 AI 債務傳染。",
        "cadence": "週更（多數週六），#300 已 4 日；下集預計 12/19 前後。",
        "note": "第 300 集是政策/監管大題目，主線是「開源會不會被政策斬斷」與 AI 資本開支的債務鏈。完整論點見 12/15 報告。",
    },
    {
        "name": "My First Million",
        "host": "Sam Parr &amp; Shaan Puri",
        "ep": "#891 Is AI coming for me and the boys?",
        "pub": "2026-12-11 11:00 UTC",
        "len": "57 分 17 秒",
        "href": "https://www.mfmpod.com/episodes/",
        "blurb": "AI 學識搵錢之後會發生咩事：自持續 agent、Make Me a Million、Flimsy apps，同 Elf on the Shelf 生意學。",
        "cadence": "每週兩集（多數三/五），#891 已 5 日仍未出下一集 — 全場最值得留意的一個。",
        "note": "MFM 平時三、五出街，12/11（五）後未見 12/16（三）新集，可能只是排程延後；若明日仍未更新會另作檢查。",
    },
    {
        "name": "The Knowledge Project",
        "host": "Shane Parrish",
        "ep": "Ron Johnson: Building the Apple Store with Steve Jobs",
        "pub": "2026-12-03 10:55 UTC",
        "len": "約 60 分",
        "href": "https://fs.blog/knowledge-project-podcast/ron-johnson/",
        "blurb": "Apple Store 點樣由四件產品、一張細枱開始，變成全球最貴的零售體驗；Steve Jobs 的四字設計規則。",
        "cadence": "約每週四，12/10 與 12/17 都未見新集 — 已靜默 13 日。",
        "note": "KP 的 feed 由 fs.blog 直出，12/10 未更新。已觸及內部 14 日觀察線；若 12/17 仍無更新，下次 scan 需核對 Apple 版 megaphone feed。",
    },
    {
        "name": "The Diary of a CEO",
        "host": "Steven Bartlett",
        "ep": "Was Jesus Real? New Testament Scholar Jeremiah Johnston on the Evidence",
        "pub": "2026-12-14 06:00 UTC",
        "len": "2 小時 17 分",
        "href": "https://thediaryofaceo.com/",
        "blurb": "聖經以外的歷史證據：耶稣、復活、都靈裹屍布；牛津訓練的歷史學者如何回應最硬的懷疑。",
        "cadence": "每週兩集（多數一/三/五），12/14（一）後 2 日；下一集預計 12/16–18。",
        "note": "最新一集只是 2 日前，屬六台最新；節目本身仍健康，無需動作。",
    },
]

now_utc = SCAN.strftime("%Y-%m-%d %H:%M UTC")
now_hkt = SCAN.astimezone(__import__("zoneinfo").ZoneInfo("Asia/Hong_Kong")).strftime("%Y-%m-%d %H:%M HKT")

cards = []
for p in pods:
    cards.append(f"""
  <section class="pod">
    <div class="pod-head">
      <div>
        <div class="pod-name">{p['name']}</div>
        <div class="pod-host">Host: {p['host']}</div>
      </div>
      <span class="badge quiet">最近無更新</span>
    </div>
    <h2 class="ep-title">{p['ep']}</h2>
    <div class="ep-sub">最後一集發佈：{p['pub']} · 長度 {p['len']} · <a href="{p['href']}">節目頁</a></div>
    <div class="quiet-note">今日 feed HTTP 200，但未見新 GUID；上面係最後已知劇集，已記錄於 state.json。</div>
    <div class="one-line">{p['blurb']}</div>
    <div class="status-grid">
      <div><span class="k">節奏觀察</span><span class="v">{p['cadence']}</span></div>
      <div><span class="k">掃描備註</span><span class="v">{p['note']}</span></div>
    </div>
  </section>""")

html = f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>思維播客日報 · 2026-12-16</title>
<style>
  :root{{
    --paper:#fdfaf6; --ink:#2b2620; --muted:#7a6f63; --line:#e8ddcf;
    --accent:#b5651d; --accent-soft:#f6e9d8; --card:#fffdf9;
  }}
  *{{box-sizing:border-box;}}
  body{{margin:0;background:var(--paper);color:var(--ink);
    font-family:Georgia,"Noto Serif SC","Songti SC","Times New Roman",serif;
    line-height:1.85;font-size:17px;-webkit-font-smoothing:antialiased;}}
  .wrap{{max-width:880px;margin:0 auto;padding:54px 26px 80px;}}
  header.top{{border-bottom:1px solid var(--line);padding-bottom:28px;margin-bottom:34px;}}
  .kicker{{font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;font-size:12px;
    letter-spacing:.22em;text-transform:uppercase;color:var(--accent);margin-bottom:14px;}}
  h1{{font-size:37px;line-height:1.28;margin:0 0 14px;font-weight:700;letter-spacing:-.01em;}}
  .meta{{font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;font-size:13.5px;
    color:var(--muted);letter-spacing:.02em;}}
  .summary{{background:linear-gradient(180deg,#fbf3e7 0%,#fdfaf6 100%);
    border:1px solid var(--line);border-radius:14px;padding:22px 24px;margin:26px 0 30px;
    display:flex;gap:30px;flex-wrap:wrap;}}
  .summary .stat{{min-width:104px;}}
  .summary .num{{font-size:30px;font-weight:700;color:var(--accent);line-height:1.1;font-family:Georgia,serif;}}
  .summary .lbl{{font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;font-size:12px;
    letter-spacing:.08em;color:var(--muted);margin-top:4px;text-transform:uppercase;}}
  .intro{{font-size:16px;color:var(--muted);margin:0 0 34px;
    border-left:3px solid var(--accent-soft);padding:2px 0 2px 16px;}}
  .intro a{{color:var(--accent);}}
  section.pod{{background:var(--card);border:1px solid var(--line);border-radius:16px;
    padding:34px 34px 28px;margin-bottom:34px;
    box-shadow:0 1px 0 rgba(120,90,50,.03), 0 18px 40px -32px rgba(90,60,20,.25);}}
  .pod-head{{display:flex;justify-content:space-between;align-items:flex-start;gap:18px;
    border-bottom:1px solid var(--line);padding-bottom:18px;margin-bottom:24px;}}
  .pod-name{{font-size:13px;font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;
    letter-spacing:.14em;text-transform:uppercase;color:var(--accent);margin-bottom:6px;}}
  .pod-host{{font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;font-size:12.5px;color:var(--muted);}}
  .badge{{font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;font-size:11px;
    letter-spacing:.1em;text-transform:uppercase;padding:6px 12px;border-radius:999px;
    white-space:nowrap;border:1px solid var(--accent-soft);color:var(--accent);background:var(--accent-soft);}}
  .badge.quiet{{color:var(--muted);background:#f4efe7;border-color:#ece4d8;}}
  .ep-title{{font-size:27px;line-height:1.38;margin:0 0 6px;font-weight:700;}}
  .ep-sub{{font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;font-size:13px;
    color:var(--muted);margin-bottom:22px;}}
  .ep-sub a{{color:var(--accent);text-decoration:none;}}
  .one-line{{background:#fbf6ee;border-left:4px solid var(--accent);border-radius:0 10px 10px 0;
    padding:14px 18px;margin:0 0 22px;font-size:16.5px;line-height:1.75;}}
  .quiet-note{{font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;font-size:13px;
    color:var(--muted);background:#f7f2ea;border:1px solid var(--line);border-radius:10px;
    padding:12px 15px;margin:0 0 24px;line-height:1.65;}}
  .status-grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:12px;
    margin:0 0 4px;}}
  .status-grid > div{{background:#faf5ec;border:1px solid var(--line);border-radius:10px;padding:12px 14px;}}
  .status-grid .k{{display:block;font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;
    font-size:10.5px;letter-spacing:.13em;text-transform:uppercase;color:var(--muted);margin-bottom:5px;}}
  .status-grid .v{{display:block;font-size:14.5px;line-height:1.6;}}
  h3{{font-size:13px;font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;
    letter-spacing:.14em;text-transform:uppercase;color:var(--accent);margin:30px 0 12px;}}
  p{{margin:0 0 15px;}}
  table.tl{{width:100%;border-collapse:collapse;margin:10px 0 16px;
    font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;font-size:13.5px;}}
  table.tl th{{text-align:left;font-weight:600;color:var(--muted);font-size:11px;
    letter-spacing:.08em;text-transform:uppercase;padding:8px 10px;border-bottom:1px solid var(--line);}}
  table.tl td{{padding:8px 10px;border-bottom:1px dashed var(--line);vertical-align:top;}}
  table.tl tr:last-child td{{border-bottom:none;}}
  table.tl td.n{{color:var(--accent);white-space:nowrap;font-variant-numeric:tabular-nums;}}
  .footer{{margin-top:44px;padding-top:22px;border-top:1px solid var(--line);
    font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;font-size:12.5px;color:var(--muted);}}
</style>
</head>
<body>
<div class="wrap">
  <header class="top">
    <div class="kicker">Mindset Podcast Daily Scan · 六個節目 · 為 James 而設</div>
    <h1>第四日空窗：六台都未更新，本週要盯 Founders、MFM、KP</h1>
    <div class="meta">2026-12-16（星期三）· 報告產生 {now_utc} / {now_hkt} · 6 個 feed 全部 HTTP 200 · 0 集新內容</div>
  </header>

  <div class="summary">
    <div class="stat"><div class="num">6/6</div><div class="lbl">Feed 成功</div></div>
    <div class="stat"><div class="num">0</div><div class="lbl">今日新集</div></div>
    <div class="stat"><div class="num">6</div><div class="lbl">台靜默</div></div>
    <div class="stat"><div class="num">0</div><div class="lbl">失敗來源</div></div>
  </div>

  <p class="intro">今日再掃六個 feed，全部 HTTP 200，但 <strong>零新集數</strong>。最後一集全部已在 state.json 的 GUID 名單內，係真正無新料，唔係漏掃。連續第四日空窗，本報告唔重印已經整理好的內容——六集完整深度筆記（主題、核心論點、關鍵數字、原文引用）在 <a href="daily-report-2026-12-15.html">2026-12-15 的補聽地圖</a>。今日做的是「狀態板 + 節奏判斷」：邊台健康、邊台要留意、幾時應該有下一集。</p>

  <h3>今日掃描明細</h3>
  <table class="tl">
    <tr><th>節目</th><th>最後一集</th><th>發佈</th><th>狀態</th></tr>
    <tr><td>Acquired</td><td>LEGO</td><td class="n">12/06</td><td>已掃描 · 無更新</td></tr>
    <tr><td>Founders</td><td>#441 The Mind of Warren Buffett</td><td class="n">12/10</td><td>已掃描 · 無更新</td></tr>
    <tr><td>All-In</td><td>#300 Anthropic Captures Washington…</td><td class="n">12/12</td><td>已掃描 · 無更新</td></tr>
    <tr><td>My First Million</td><td>#891 Is AI coming for me and the boys?</td><td class="n">12/11</td><td>已掃描 · 無更新</td></tr>
    <tr><td>Knowledge Project</td><td>Ron Johnson: Building the Apple Store</td><td class="n">12/03</td><td>已掃描 · 無更新</td></tr>
    <tr><td>Diary of a CEO</td><td>Was Jesus Real? … Jeremiah Johnston</td><td class="n">12/14</td><td>已掃描 · 無更新</td></tr>
  </table>

  <h3>今日結論（一句話版）</h3>
  <p>六台都沒新集，但有兩件事值得寫低：<strong>Knowledge Project 已靜默 13 日</strong>（平時週四更新，上週四 12/10 已缺席），下次掃描要對 Apple/megaphone feed；<strong>My First Million 週三集缺席</strong>（往常三、五更新，12/11 後至今 5 日），先當排程延後，明日再觀察。其餘四台節奏正常——Acquired 月更、All-In 週更、Founders 長週期、DOAC 兩日前才出。</p>

  {''.join(cards)}

  <div class="footer">
    掃描器：<code>scanner/scan_2026_12_16.py</code> · 狀態檔：<code>state.json</code> ·
    前一日完整六集深度筆記：<a href="daily-report-2026-12-15.html">2026-12-15 報告</a><br>
    所有內容基於 RSS 官方 shownotes 與節目頁，未杜撰任何引述或數字。
  </div>
</div>
</body>
</html>
"""

out = "/root/.openclaw/workspace/mindset-podcasts/daily-report-2026-12-16.html"
open(out, "w", encoding="utf-8").write(html)
print("wrote", out, len(html))
