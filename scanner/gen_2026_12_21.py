#!/usr/bin/env python3
import datetime

BASE = "/root/.openclaw/workspace/mindset-podcasts"
NOW_UTC = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
hkt = datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=8)
NOW_HKT = hkt.strftime("%Y-%m-%d %H:%M HKT")

CSS = """
  :root{
    --paper:#fdfaf6; --ink:#2b2620; --muted:#7a6f63; --line:#e8ddcf;
    --accent:#b5651d; --accent-soft:#f6e9d8; --card:#fffdf9;
  }
  *{box-sizing:border-box;}
  body{margin:0;background:var(--paper);color:var(--ink);
    font-family:Georgia,"Noto Serif SC","Songti SC","Times New Roman",serif;
    line-height:1.85;font-size:17px;-webkit-font-smoothing:antialiased;}
  .wrap{max-width:880px;margin:0 auto;padding:54px 26px 80px;}
  header.top{border-bottom:1px solid var(--line);padding-bottom:28px;margin-bottom:34px;}
  .kicker{font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;font-size:12px;
    letter-spacing:.22em;text-transform:uppercase;color:var(--accent);margin-bottom:14px;}
  h1{font-size:37px;line-height:1.28;margin:0 0 14px;font-weight:700;letter-spacing:-.01em;}
  .meta{font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;font-size:13.5px;
    color:var(--muted);letter-spacing:.02em;}
  .summary{background:linear-gradient(180deg,#fbf3e7 0%,#fdfaf6 100%);
    border:1px solid var(--line);border-radius:14px;padding:22px 24px;margin:26px 0 30px;
    display:flex;gap:30px;flex-wrap:wrap;}
  .summary .stat{min-width:104px;}
  .summary .num{font-size:30px;font-weight:700;color:var(--accent);line-height:1.1;font-family:Georgia,serif;}
  .summary .lbl{font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;font-size:12px;
    letter-spacing:.08em;color:var(--muted);margin-top:4px;text-transform:uppercase;}
  .intro{font-size:16px;color:var(--muted);margin:0 0 22px;
    border-left:3px solid var(--accent-soft);padding:2px 0 2px 16px;}
  .intro a{color:var(--accent);}
  section.pod{background:var(--card);border:1px solid var(--line);border-radius:16px;
    padding:34px 34px 28px;margin-bottom:34px;
    box-shadow:0 1px 0 rgba(120,90,50,.03), 0 18px 40px -32px rgba(90,60,20,.25);}
  .pod-head{display:flex;justify-content:space-between;align-items:flex-start;gap:18px;
    border-bottom:1px solid var(--line);padding-bottom:18px;margin-bottom:24px;}
  .pod-name{font-size:13px;font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;
    letter-spacing:.14em;text-transform:uppercase;color:var(--accent);margin-bottom:6px;}
  .pod-host{font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;font-size:12.5px;color:var(--muted);}
  .badge{font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;font-size:11px;
    letter-spacing:.1em;text-transform:uppercase;padding:6px 12px;border-radius:999px;
    white-space:nowrap;border:1px solid var(--accent-soft);color:var(--accent);background:var(--accent-soft);}
  .badge.quiet{color:var(--muted);background:#f4efe7;border-color:#ece4d8;}
  .ep-title{font-size:26px;line-height:1.4;margin:0 0 6px;font-weight:700;}
  .ep-sub{font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;font-size:13px;
    color:var(--muted);margin-bottom:20px;}
  .ep-sub a{color:var(--accent);text-decoration:none;}
  .one-line{background:#fbf6ee;border-left:4px solid var(--accent);border-radius:0 10px 10px 0;
    padding:14px 18px;margin:0 0 20px;font-size:16.5px;line-height:1.75;}
  .quiet-note{font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;font-size:13px;
    color:var(--muted);background:#f7f2ea;border:1px solid var(--line);border-radius:10px;
    padding:12px 15px;margin:0 0 20px;line-height:1.65;}
  .status-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px;
    margin:0 0 4px;}
  .status-grid > div{background:#faf5ec;border:1px solid var(--line);border-radius:10px;padding:12px 14px;}
  .status-grid .k{display:block;font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;
    font-size:10.5px;letter-spacing:.13em;text-transform:uppercase;color:var(--muted);margin-bottom:5px;}
  .status-grid .v{display:block;font-size:14.5px;line-height:1.6;}
  .status-grid .v a{color:var(--accent);}
  h3{font-size:13px;font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;
    letter-spacing:.14em;text-transform:uppercase;color:var(--accent);margin:30px 0 12px;}
  p{margin:0 0 15px;}
  blockquote{margin:18px 0 22px;padding:14px 20px;background:#fbf6ee;
    border-left:4px solid var(--accent);border-radius:0 10px 10px 0;
    font-size:17.5px;font-style:italic;line-height:1.7;}
  blockquote cite{display:block;margin-top:8px;font-size:12.5px;font-style:normal;
    font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;color:var(--muted);}
  blockquote .zh{display:block;margin-top:8px;font-style:normal;font-size:15px;line-height:1.75;color:#4a4036;}
  table.tl{width:100%;border-collapse:collapse;margin:10px 0 18px;
    font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;font-size:13.5px;}
  table.tl th{text-align:left;font-weight:600;color:var(--muted);font-size:11px;
    letter-spacing:.08em;text-transform:uppercase;padding:8px 10px;border-bottom:1px solid var(--line);}
  table.tl td{padding:8px 10px;border-bottom:1px dashed var(--line);vertical-align:top;}
  table.tl tr:last-child td{border-bottom:none;}
  table.tl td.n{color:var(--accent);white-space:nowrap;font-variant-numeric:tabular-nums;}
  .theme{background:var(--card);border:1px solid var(--line);border-radius:16px;
    padding:28px 30px 18px;margin-bottom:22px;
    box-shadow:0 1px 0 rgba(120,90,50,.03), 0 18px 40px -32px rgba(90,60,20,.22);}
  .theme .num{font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;font-size:11px;
    letter-spacing:.16em;text-transform:uppercase;color:var(--accent);}
  .theme h2{font-size:24px;margin:6px 0 14px;line-height:1.4;}
  .theme ul{margin:0 0 10px;padding-left:20px;}
  .theme li{margin-bottom:9px;}
  .src{font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;font-size:12.5px;color:var(--muted);}
  .footer{margin-top:44px;padding-top:22px;border-top:1px solid var(--line);
    font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;font-size:12.5px;color:var(--muted);}
  .footer a{color:var(--accent);}
"""

def card(p):
    return f"""
  <section class="pod">
    <div class="pod-head">
      <div>
        <div class="pod-name">{p['name']}</div>
        <div class="pod-host">Host: {p['host']}</div>
      </div>
      <span class="badge quiet">最近無更新</span>
    </div>
    <h2 class="ep-title">{p['title']}</h2>
    <div class="ep-sub">{p['sub']}</div>
    <div class="quiet-note">{p['note']}</div>
    <div class="one-line">{p['line']}</div>
    <div class="status-grid">
      <div><span class="k">節奏觀察</span><span class="v">{p['cadence']}</span></div>
      <div><span class="k">掃描備註</span><span class="v">{p['remark']}</span></div>
    </div>
  </section>"""

PODS = [
    {
        "id": "acquired",
        "name": "Acquired",
        "host": "Ben Gilbert &amp; David Rosenthal",
        "title": "LEGO",
        "sub": "最後一集發佈：2026-12-06 19:09 PST（12-07 03:09 UTC）· 長度 4 小時 01 分 · <a href=\"https://www.acquired.fm/episodes/lego\">節目頁</a>",
        "note": "今日 feed HTTP 200，25 條 entry，新 GUID 為 0。上面係最後已知劇集，已記錄於 state.json。",
        "line": "LEGO 賣的不是積木，而是一套可以不斷加蓋的系統；它差點死於忘記這件事，又靠回到積木活回來。",
        "cadence": "月更級別（上一集 Seinfeld 10/18，今集 12/06）。下一集預計 2027 年 1 月，靜默屬正常。",
        "remark": "LEGO 完整拆解（90 年歷史、系統效應、過度擴張、IP 槓桿、二級市場定價、Adults Welcome）見 <a href=\"daily-report-2026-12-07.html\">12/07 報告</a>。",
    },
    {
        "id": "founders",
        "name": "Founders",
        "host": "David Senra",
        "title": "#442 How Mike Tyson Was Brainwashed Into Greatness",
        "sub": "最後一集發佈：2026-12-18 15:12 UTC · 長度 43 分 24 秒 · 精讀《Iron Ambition: My Life with Cus D'Amato》",
        "note": "今日 feed HTTP 200，25 條 entry，新 GUID 為 0。12/18 已掃描，完整拆解見 12/19 報告。",
        "line": "Cus D'Amato 用五年把一個街頭少年重新編程成冠軍：先安裝身份，再安裝行為；「洗腦」係認真嘅描述，唔係比喻。",
        "cadence": "長週期（上一集 #441 12/10，今集 12/18）。下集若沿週五節奏，約 12/25。",
        "remark": "七條主線（傳記方法論、承諾、恐懼、自信、紀律、標準、代價）＋ 時間軸金句見 <a href=\"daily-report-2026-12-19.html\">12/19 報告</a>；#441 Buffett 見 <a href=\"daily-report-2026-12-14.html\">12/14 報告</a>。",
    },
    {
        "id": "all-in",
        "name": "All-In with Chamath, Jason, Sacks &amp; Friedberg",
        "host": "Chamath Palihapitiya · Jason Calacanis · David Sacks · David Friedberg",
        "title": "Lutnick Testifies, Market Rallies, RSI Potential, Buffett's Leaked Will",
        "sub": "最後一集發佈：2026-12-19 00:45 UTC · 長度 1 小時 17 分 42 秒 · <a href=\"https://allinchamathjason.libsyn.com/lutnick-testifies-market-rallies-rsi-potential-buffetts-leaked-will\">節目頁</a>",
        "note": "今日 feed HTTP 200，25 條 entry，新 GUID 為 0。12/19 已掃描，完整拆解見 12/19 報告。",
        "line": "四段議題其實係一條線：當政治開始直接介入企業嘅風險定價——舉證責任反轉、晶片流向、DSP 司機、1,600 億美元遺囑。",
        "cadence": "週更（週六凌晨 UTC）。下一集約 12/26；週中可能插播訪談。",
        "remark": "四段逐段拆解（含「guilty until innocent」與 RSI 歧義）見 <a href=\"daily-report-2026-12-19.html\">12/19 報告</a>；Jassy 專訪見 <a href=\"daily-report-2026-12-17.html\">12/17</a>；#300 Anthropic／監管見 <a href=\"daily-report-2026-12-14.html\">12/14</a>。",
    },
    {
        "id": "my-first-million",
        "name": "My First Million",
        "host": "Sam Parr &amp; Shaan Puri",
        "title": "I interviewed the most transparent founder ever (and he revealed his bank balance)",
        "sub": "Episode 893 · 最後一集發佈：2026-12-18 11:44 UTC · 長度 68 分 · 嘉賓：Guillaume Moubeche（lemlist）",
        "note": "今日 feed HTTP 200，25 條 entry，新 GUID 為 0。12/18 已掃描，完整拆解見 12/19 報告。",
        "line": "一個 bootstrapper 由零做到 2.5 億估值、賣盤袋 5,500 萬、保留 47% 股權——然後在節目逐項公開流動資產組合。",
        "cadence": "週三、五更新。下一集約 12/23。",
        "remark": "章節全拆（$55M／$250M／47% 算術、三個 business idea、請 CEO）見 <a href=\"daily-report-2026-12-19.html\">12/19 報告</a>；#892 網上賭場日賺 $2.7M 見 <a href=\"daily-report-2026-12-17.html\">12/17</a>。",
    },
    {
        "id": "knowledge-project",
        "name": "The Knowledge Project",
        "host": "Shane Parrish",
        "title": "Year In Review: The Knowledge Project",
        "sub": "最後一集發佈：2026-12-17 10:55 UTC · <a href=\"https://fs.blog/knowledge-project-podcast/2026-year-in-review/\">節目頁</a>",
        "note": "今日 feed HTTP 200，20 條 entry，新 GUID 為 0。12/17 已掃描，完整拆解見 12/18 報告。",
        "line": "四個嘉賓、四條規則——兩分鐘法則、速度文化、財富方程式、AI 議會；同一動作：把臨場判斷換成已設計嘅系統。",
        "cadence": "每週四（會員優先、公眾延後）。下一集約 12/24。",
        "remark": "四條規則逐條拆解見 <a href=\"daily-report-2026-12-18.html\">12/18 報告</a>；Ron Johnson／Apple Store 見 <a href=\"daily-report-2026-12-14.html\">12/14</a>。",
    },
    {
        "id": "diary-of-a-ceo",
        "name": "The Diary of a CEO",
        "host": "Steven Bartlett",
        "title": "Passive Income Experts: They're Making $1M With Zero Employees! | Daniel Priestley &amp; Chris Koerner",
        "sub": "最後一集發佈：2026-12-21 06:00 UTC · 長度 2 小時 45 分 34 秒 · 嘉賓：Daniel Priestley、Chris Koerner",
        "note": "今日 feed HTTP 200，25 條 entry，新 GUID 為 1；此集為今日唯一新內容，完整拆解見下方主卡片。",
        "line": "三個順風、五個動作、一條 $17 起嘅 lead 管道：2027 年最容易嘅唔係賺錢，係說服人買。",
        "cadence": "每週 2–3 集（多數一／四／五）。下一集最可能 12/24–12/25。",
        "remark": "主拆解見本頁上方；Rick Rubin 12/18 見 <a href=\"daily-report-2026-12-18.html\">12/18 報告</a>；Joe Hudson 12/17 見 <a href=\"daily-report-2026-12-17.html\">12/17</a>。",
    },
]

HTML = r'''<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>思維播客日報 · 2026-12-21</title>
<style>__CSS__</style>
</head>
<body>
<div class="wrap">
  <header class="top">
    <div class="kicker">Mindset Podcast Daily Scan · 六個節目 · 為 James 而設</div>
    <h1>2027 創業窗口：AI 做 co-founder、$17 起一條 lead 管道、五條問題驗證需求</h1>
    <div class="meta">2026-12-21（星期一）· 報告產生 __NOW_UTC__ / __NOW_HKT__ · 6 個 feed 全部 HTTP 200 · 1 集新內容（2 小時 45 分）</div>
  </header>

  <div class="summary">
    <div class="stat"><div class="num">6/6</div><div class="lbl">Feed 成功</div></div>
    <div class="stat"><div class="num">1</div><div class="lbl">今日新集</div></div>
    <div class="stat"><div class="num">5</div><div class="lbl">台靜默</div></div>
    <div class="stat"><div class="num">0</div><div class="lbl">失敗來源</div></div>
    <div class="stat"><div class="num">2h45</div><div class="lbl">新內容長度</div></div>
  </div>

  <p class="intro">今日六個 feed 只有一個新 GUID：<strong>Diary of a CEO</strong> 今早 06:00 UTC 上架、長 2 小時 45 分嘅 Daniel Priestley × Chris Koerner。其餘五台全部 HTTP 200、零新集。今日只有一集，所以呢份唔係「摘要」，而係逐段拆：我用咗官方 RSS show notes、Apple Podcasts 描述，再加 Flightcast 字幕軌（1,656 段 VTT、約 41,000 字逐字稿）對讀。下面英文引文都係字幕原文（只清走字幕重複字詞），中文係我翻譯加分析；分析同嘉賓原話會分開標明。</p>

  <h3>今日掃描明細</h3>
  <table class="tl">
    <tr><th>節目</th><th>RSS entries</th><th>最後一集</th><th>發佈</th><th>狀態</th></tr>
    <tr><td>Acquired</td><td class="n">25</td><td>LEGO</td><td class="n">12/06</td><td>HTTP 200 · 無更新</td></tr>
    <tr><td>Founders</td><td class="n">25</td><td>#442 How Mike Tyson Was Brainwashed…</td><td class="n">12/18</td><td>HTTP 200 · 無更新</td></tr>
    <tr><td>All-In</td><td class="n">25</td><td>Lutnick Testifies, Market Rallies…</td><td class="n">12/19</td><td>HTTP 200 · 無更新</td></tr>
    <tr><td>My First Million</td><td class="n">25</td><td>#893 The most transparent founder ever</td><td class="n">12/18</td><td>HTTP 200 · 無更新</td></tr>
    <tr><td>Knowledge Project</td><td class="n">20</td><td>Year In Review: The Knowledge Project</td><td class="n">12/17</td><td>HTTP 200 · 無更新</td></tr>
    <tr><td>Diary of a CEO</td><td class="n">25</td><td>Passive Income Experts: They're Making $1M…</td><td class="n">12/21</td><td><strong>HTTP 200 · 1 集新內容</strong></td></tr>
  </table>

  <section class="pod">
    <div class="pod-head">
      <div>
        <div class="pod-name">The Diary of a CEO</div>
        <div class="pod-host">Host: Steven Bartlett · 嘉賓：Daniel Priestley × Chris Koerner</div>
      </div>
      <span class="badge">今日新集 · 深度拆解</span>
    </div>

    <h2 class="ep-title">Passive Income Experts: They're Making $1M With Zero Employees! | Daniel Priestley &amp; Chris Koerner</h2>
    <div class="ep-sub">2026-12-21 06:00 UTC · 2 小時 45 分 34 秒 · <a href="https://podcasts.apple.com/us/podcast/passive-income-experts-theyre-making-%241m-with-zero/id1291423644?i=1000808620479">Apple Podcasts</a> · Flightcast 字幕逐字稿</div>

    <div class="one-line">2027 年最平嘅創業窗口：AI 做 co-founder、五條問題做需求驗證、$17 建一條 lead 管道。真正稀缺嘅唔係「識做」，係願意做無聊嘢、做銷售、長期留在場上嘅人。</div>

    <div class="status-grid">
      <div><span class="k">主題</span><span class="v">2027 創業方法論：找 idea、驗證、AI 自動化、小團隊、boomer 接班</span></div>
      <div><span class="k">收聽建議</span><span class="v">如果只聽三段：00:31:25 waitlist／00:38:57 $17 lead machine／02:29:02 信封答案</span></div>
    </div>

    <h3>一句總結：呢集實際講咗乜</h3>
    <p>題目叫「Passive Income Experts」，但兩位嘉賓其實一直拆緊一個更準確嘅詞：<strong>asset income（資產收入）</strong>。Daniel Priestley 開場第一句就話：「This is the best time to be an entrepreneur」——理由唔係「AI 幫你自動賺錢」，而係三個結構性順風同時出現：AI 令 co-founder 幾乎免費；semantic social algorithm 令冇 follower 嘅人都可以精準觸達；baby boomer 退休潮留低大量市場空隙。但佢哋同時好清楚：需求驗證、銷售、專注、耐性，仍然要人手做。</p>
    <p>整集可以拆成六個動作：<strong>一，用 CHEST 找 founder–opportunity fit；二，用 apprenticeship 或小實驗拿經驗；三，用 waitlist／五條問題／30 個 sales meetings 驗證需求；四，用 $17 AI lead machine 或 AI consulting 開第一條現金流；五，用 barbell 避開被 AI 夾死嘅中間位；六，用 4–12 人小團隊加社區建 moat。</strong>最後 Chris 用一句總結：「You need food storage for your skills, for your brain.」——你嘅技能要有「儲糧」，唔好只靠一份工。</p>

    <h3>嘉賓：點解佢哋有資格講</h3>
    <p><strong>Daniel Priestley</strong>：企業家、7 本創業書作者，最出名係《Key Person of Influence》。官方介紹話佢建立過 7 間 startup，全部第一年做到 $1M；旗下有 ScoreApp、Vidonary、Flight Speakers、KPI Scorecard 等。節目中佢講自己而家有 7 間公司，其中 4 間係軟件公司，每間都有服務層。佢嘅框架係「一步一步、可以被傳授」嘅流程，而唔係靈感。</p>
    <p><strong>Chris Koerner</strong>：美國連續創業者，官方介紹話佢 launch 過 80+ 間公司，主持 The Koerner Office，做 Lazybooks，亦教人做 AI consultant。佢自己講：9 歲賣高爾夫球賺錢；教會 mission 去匈牙利敲過 50,000 道門；做過 iPhone 維修店、電商 fulfillment；80+ 次 launch 入面，佢估計 90% 都冇 product-market fit。呢個數字反而令佢嘅「驗證」章節更有說服力：佢唔係教你「一擊即中」，係教你點樣低成本試錯。</p>
    <p><strong>要打嘅折</strong>：兩個都係「賣方法論」嘅人（書、課程、軟件、consulting）。框架有價值，但唔係 controlled experiment；下面「批判性觀察」會再講。</p>

    <h3>核心論點 1：三個結構性順風</h3>
    <p>Daniel 開場列出三個 tailwinds，係整集嘅地基。佢嘅講法係：呢三個因素同時出現，令 2027 年成為「歷史上最容易開一間賺錢公司嘅窗口」；再加上「it's never been harder to get a decent job」，創業對好多人嚟講變成理性選擇。</p>
    <table class="tl">
      <tr><th>順風</th><th>實際意思</th><th>對 James 嘅啟示</th></tr>
      <tr><td><strong>AI co-founder</strong></td><td>法律研究、商業教練、內容、coding、客服，幾乎免費；「everyone has a co-founder called AI」。</td><td>你唔需要先請人；但你要識問問題、驗證答案、承擔判斷。</td></tr>
      <tr><td><strong>Semantic social algorithm</strong></td><td>演算法按內容語義配對受眾，唔再只靠 follower 數量；新 account 都可以被推薦畀精準客戶。</td><td>Followers 貶值；email／WhatsApp／lead form 升值。你嘅內容要「講清楚你係邊個、幫邊個」。</td></tr>
      <tr><td><strong>Baby boomers aging out</strong></td><td>大量老細退休、冇系統、冇接班人，留下市場空隙同待接手機械式業務。</td><td>2027 最大冷門機會：買入／接手舊業務，或幫佢哋變得 saleable。</td></tr>
    </table>
    <blockquote>“This is the best time to be an entrepreneur. We are about to enter the greatest era of abundance that we've ever had, because anything can make money.”<cite>Daniel Priestley · 00:00（字幕逐字稿）</cite><span class="zh">中譯：呢個係做企業家最好嘅時代；我哋即將進入歷史上最豐裕嘅年代，因為任何嘢都可以賺錢。</span></blockquote>
    <p>Chris 用一個例子證明「任何嘢都可以賺錢」：Steve 開場前訪問咗一個 19 歲女仔，喺 Dallas 郊區屋企前廊賣肉桂卷，一個月賺 $10,000。佢嘅比喻係：200 年前你要養家，要有 food storage，要喺冬天前殺一頭野牛；今日你嘅技能也要有 food storage。呢個比喻背後係一個好現實嘅判斷：一份工、一張學位，已經唔再等於安全感。</p>

    <h3>核心論點 2：先找 Founder–Opportunity Fit，唔好急住諗「生意」</h3>
    <p>Chris 嘅方法叫 <strong>Obsession Audit</strong>，用 <strong>CHEST</strong> 五個字母去做：</p>
    <table class="tl">
      <tr><th>字母</th><th>問題</th><th>具體做法</th></tr>
      <tr><td class="n">C</td><td>Childhood</td><td>細個你迷戀乜？父母要拉你走嘅係乜？（砌堡壘、打機、畫畫……）</td></tr>
      <tr><td class="n">H</td><td>Hijack</td><td>你最容易「騎劫」乜嘢對話？WhatsApp 問五個最熟嘅朋友：「我成日講唔停嘅係乜？」</td></tr>
      <tr><td class="n">E</td><td>Envy</td><td>你睇到邊啲人／邊啲 video 會嫉妒？嫉妒係一個好準嘅指示器。</td></tr>
      <tr><td class="n">S</td><td>Spend</td><td>你啲錢實際花喺邊？匯出 Amazon 交易紀錄畀 ChatGPT 分析。</td></tr>
      <tr><td class="n">T</td><td>Teach</td><td>你願意免費教乜？你願意為乜嘢「受苦」？</td></tr>
    </table>
    <p>但 CHEST 只係找「熱情」。Daniel 補上三個重疊條件：<strong>Passion（你願意捱苦）、Problem（你真正解決得到嘅問題）、Profit（有一條合理嘅賺錢路徑）</strong>。Chris 再加一個 P：<strong>Precedent（先例）</strong>——你見過有人用呢個方法賺錢未？佢老婆做過一個「每月寄食譜、七個女人上門煮飯」嘅訂閱生意，網上幾百萬 views，但完全賣唔出：唔係冇需求，係價格（$10/月）同實際摩擦（要約齊七個人）對唔上，而且冇先例。佢嘅結論係：冇先例嘅生意，95% 會失敗；有先例，你至少知道條路行得通。</p>
    <blockquote>“...ideas are like snowflakes. They're all unique. Every single snowflake is unique and they melt and they're gone the next day...”<cite>Chris Koerner · 約 00:13:30（字幕逐字稿）</cite><span class="zh">中譯：念頭好似雪花，每一片都獨一無二，但佢哋會融、第二日就冇咗。所以骨架係 founder–opportunity fit，唔係個 idea 本身。</span></blockquote>
    <p>Daniel 用 <strong>Origin–Mission–Vision</strong> 拆「熱情」：Origin 係你嘅過去（Batman 10 歲目睹父母被殺）；Vision 係你想見到嘅未來（Gotham 冇犯罪）；Mission 係「你獨特位置上做得最有價值嘅事」（用武器工廠同億萬身家去令罪犯恐懼）。三者對齊，說服力就出嚟。佢仲講：問題唔係「你見到一個問題」，係「你見到一個你獨特位置上解決到嘅問題」。</p>
    <p>Steve 加咗一個好重要嘅條件：<strong>Competence（能力）</strong>。佢用自己為例：20 幾歲做 social media 生意，學識起 audience、做 brand deal、起商業團隊；後來做 podcast，其實係同一套能力搬去另一個行業。佢提醒：「Take some of that experience and expertise and make sure that's part of the equation as well.」——唔好因為「人人都講 AI」就衝去同 ChatGPT 對打。</p>
    <p>「Pathway to profit」有三條簡單路：<strong>一，賣畀有可支配收入嘅人；二，賣畀已經有 budget、但唔滿意現有供應嘅人；三，賣畀有清楚 ROI 嘅人。</strong>Daniel 用 cupcake 做例子：如果 KPMG 每幾日已經花 $1,000 買 cupcake，而同事唔滿意，你就有「existing budget」；或者一間咖啡店賣 latte 有 85% 毛利，你嘅 cupcake 可以幫佢帶客，就有「ROI」。佢提醒：如果你賣畀「學生」或「冇錢嘅人」，唔係唔得，但會辛苦好多；賣畀高爾夫球會嘅百萬富翁，反而少人敢做，機會更大。</p>
    <p><strong>Mirage ideas</strong>：大家都衝去開嘅 ticketing 公司、social media agency，看完會覺得「點解冇人做過？」——正因為太容易，競爭會令回報變薄；「a kid in Mumbai or Manhattan can do it」。佢哋嘅建議係：呢類生意可以做，但當係 <strong>confidence-building business</strong>：90 日、budget 不超過 $1,000、目的係學「拉 business 嘅槓桿」（買賣、交付、收款），唔係賺大錢。</p>

    <h3>核心論點 3：Entrepreneur Apprenticeship——唔好辭職，先去「被付錢學習」</h3>
    <p>Daniel 嘅第一個建議好反直覺：唔好由 Microsoft 辭職、然後喺客房開公司。文化衝擊太大——你慣咗大公司嘅 momentum，突然要自己決定一切，會慌。佢建議：<strong>去搵一個 founder，直接 report 畀佢，做 1–2 年</strong>；最好公司少過 10 個 full-time 員工，因為你會被拉去見晒整個 business：點樣搵 lead、點樣賣、點樣令客開心、點樣做數。你會有 weekly contact，可以做 special projects，甚至可以「幫老細揸車去機場」——90 分鐘車程可以問問題、聽佢點諗。</p>
    <p>佢見過十幾個前員工，做咗兩年之後出去開 multi-million 公司；其中一個做 HVAC（冷氣）家庭生意，同 Daniel 嘅行業完全無關，但用同一套框架，兩年內由 $500k 做到 $5M。呢個就係「apprenticeship」嘅價值：你唔止學技術，你學「一個 business 點樣運作」。</p>
    <p>Chris 補咗一條「由零開始、冇錢」嘅路：打開手機通訊錄，假設入面 10% 係 business owner，你有 100 個；再假設 20% 有員工、負擔得起 consultant，即係 20 個潛在客。逐個約咖啡、錄音、問「你間公司最困擾你嘅係乜？」；將 transcript 上傳畀 Claude／ChatGPT，叫佢整理成診斷；第二次見面用 Claude 做嘅 deck，sell 一個 AI 方案。佢自己講價：<strong>$4,000 upfront + $750／月</strong>。呢條路嘅重點唔係「你識 AI」，而係「你識嗰個人、佢信你」。</p>

    <h3>核心論點 4：用「策略性摩擦」驗證需求，唔好先起產品</h3>
    <p>Daniel 同 Chris 都講同一個次序：<strong>先驗證，後建造</strong>。最便宜嘅工具係 <strong>waitlist + false door</strong>：用 Claude 幾分鐘起一個 landing page，寫「2027 年我們會用一個新方法解決 X」，唔講細節，只收 email；再開一個 checkout，做 A/B 價格測試。Daniel 話其中一個新項目，未起產品就測到用戶平均願意付 <strong>£25／月</strong>；另一個例子係 $30／月。佢之後才做產品——第一批貨成本高過售價，但佢照做，因為要先確認「有人肯買」，之後才慢慢壓成本。</p>
    <p>點解要加摩擦？Chris 稱之為 <strong>strategically introduced friction</strong>：大部分 entrepreneur 都想「減少摩擦」，但減少摩擦同時減少 intent。你叫人「comment yes」好容易，但佢之後會忘記；你叫佢答五條問題，佢會停下來想，轉化率反而更高，而且你拿到 segmentation data。五條問題（官方描述：five targeted questions）大致係：<strong>你而家嘅情況？你想要乜結果？你試過乜、乜嘢阻住你？你預算幾多？仲有冇嘢想我哋知？</strong></p>
    <p>佢哋用呢個方法 launch 過四個 idea，每個都有幾千人 join waitlist、填五條問題；整理成 slide deck 之後，<strong>每個 idea 都喺幾輪 Zoom 後向 angel 集資超過 $1M</strong>。佢哋仲喺第六條問題問「你係唔係 angel investor？想唔想睇 deck？」——因為填得 waitlist 嘅人本身就想買，對投資嘅說服力更高。Daniel 用 <strong>CAOS</strong> 總結要驗證乜：<strong>Concept（概念）、Audience（受眾）、Offer（報價／包裝）、Sales（銷售渠道）</strong>。</p>
    <p>另一個驗證方法係 <strong>電話普查</strong>。Chris 真係做過：想 launch 一個 stump grinding（樹頭打磨）生意，就打勻 Houston 所有 tree trimming 公司。結果：<strong>80% 唔聽電話</strong>；聽咗嘅，20–30% 願意將工作外判；再打 Dallas 做對照，得出 baseline：<strong>每 10,000 人有一間 tree trimming 公司、約 20% 願意外判</strong>。這樣你就有兩個數據來源：電話訪問係「供應意願」，Google search data 係「需求」；兩者一比，就知道第三個城市係唔係過度飽和。</p>
    <blockquote>“Criticism is free consulting and we want free consulting.”<cite>Daniel Priestley · 約 00:46:16（字幕逐字稿）</cite><span class="zh">中譯：批評係免費顧問，而我哋想要免費顧問。所以佢會做 30 個 sales meetings，一遇到抗拒就問：「點解你唔買？」</span></blockquote>
    <p>講到產品市場契合（PMF），Chris 好老實：佢 launch 過 80+ 間公司，估計 <strong>90% 都冇 PMF</strong>；「推石上山、停低就滾落嚟」才係常態。Daniel 認為 PMF 係「smash hit」：你忙到瞓唔着、廚房枱都係貨。但佢哋都同意：唔好因為未見到「爆」就放棄，可能只差一個 tweak。Chris 用自己一個生意做例子：曾經 90 日做到 <strong>$9.8M revenue、$1.2M profit</strong>；喺嗰段時間，佢完全冇「shiny object syndrome」——因為 PMF 會令你自然專注。</p>

    <h3>核心論點 5：$17 AI Lead Machine——由「掃市場」到「賣 lead」</h3>
    <p>呢段係全集最具體、亦最容易被誤讀嘅技術細節。Chris 用 GrokBot（xAI）做例子，步驟係：</p>
    <table class="tl">
      <tr><th>步驟</th><th>做乜</th><th>成本／工具</th></tr>
      <tr><td class="n">1</td><td>叫 agent 掃「城市 × 行業」：美國約 50,000 個 10,000 人以上嘅城市、約 3,000 個行業，找「搜尋需求 &gt; 供應」嘅組合。</td><td>GrokBot（節目贊助）</td></tr>
      <tr><td class="n">2</td><td>選中候選：crane rentals in Laredo, Texas（邊境城市、經濟暢旺、近 SpaceX）。</td><td>判斷＋本地知識</td></tr>
      <tr><td class="n">3</td><td>買 domain：LaredoCraneRental.com。</td><td>$11（Namecheap）</td></tr>
      <tr><td class="n">4</td><td>用 Cursor 起一個多頁、為 Google 同 ChatGPT／Claude 搜尋優化嘅網站，加入 lead form 同電話。</td><td>Cursor（AI coding）</td></tr>
      <tr><td class="n">5</td><td>接電話追蹤（CallRail）＋ lead form；一星期內收到查詢。</td><td>約 $6 AI credits（+ 持續工具費）</td></tr>
      <tr><td class="n">6</td><td>搵 Laredo 本地吊機公司，賣「獨家 lead」畀佢，收固定月費。</td><td>B2B 銷售</td></tr>
    </table>
    <p>佢講嘅數字：呢個網站每月賺 <strong>$500</strong>；佢全部同類網站加埋每月 <strong>$3,000–$4,000</strong>。設定成本係 domain $11 + AI credits $6，即係「$17 起一條 lead 管道」。佢唔識吊機、唔識 Laredo、唔識寫 HTML——全部由 agent 做，佢只做「揀市場 + 賣 lead」。</p>
    <p>背後嘅市場邏輯係 <strong>rank-and-rent</strong>：搵長尾關鍵字（例如「Princeton, Texas 邊度幫狗美容最好」，一個月可能得 17 個人搜），用 AI 起一個完全回答呢啲問題嘅網站，然後將 lead 賣畀本地服務商。佢話呢類機會「有幾百萬個」。同集亦提到 <strong>GEO／AEO</strong>（generative engine optimization / answer engine optimization）：「GEO is just good SEO」——你仍然要有 on-page 答案、off-page backlinks、權威；只係而家要同時畀 ChatGPT、Claude、Gemini 讀得明。</p>
    <p>節目引用嘅美國數據：<strong>每 200 間美國公司，就有一間係「七位數營業額、零員工」；呢個比例三年內升咗三倍。</strong>Chris 自己亦話，佢有零員工、只有 co-founder 嘅軟件生意；每加一個 agent（$100–$200／月），就等於請咗一個 PhD-level researcher。</p>
    <div class="quiet-note"><strong>我哋嘅技術註腳：</strong>呢個 model 嘅真正成本唔止 $17——domain 同 AI credits 係一次性，但電話／lead form／hosting／時間／銷售機會成本係持續。另外，佢依賴 Google 同 AI 搜尋嘅推薦；如果 AI 直接回答問題、減少 click-through，rank-and-rent 嘅經濟會變。呢點嘉賓冇展開，但係評估呢個機會時必須計入。</div>

    <h3>核心論點 6：Barbell——2027 唔好企中間</h3>
    <p>Daniel 用「barbell」形容 AI 時代嘅商業結構：你要麼企喺「極度人類」嘅一端（例如通渠、修水喉、上門服務——AI 幫你落廣告，但最後要有人上門），要麼企喺「極度 AI」嘅一端（AI implementation、custom software、自動化）。中間嘅白領工作——software engineer、會計師、CPA、非 AI consulting——最危險，因為 AI 可以取代大部分交付，但價格又未至於高到要人幫你重新設計。</p>
    <table class="tl">
      <tr><th>位置</th><th>例子</th><th>2027 判斷</th></tr>
      <tr><td><strong>左端：hyper-human local</strong></td><td>通渠、樹木、電工、美容、餐飲、上門維修</td><td>AI 係放大器（搵客、報價、排期），但交付要人；競爭對手係「唔識用 AI 嘅本地人」。</td></tr>
      <tr><td><strong>中間：white-collar 可被 AI 拆解</strong></td><td>一般 software engineering、會計、CPA、非 AI consulting</td><td>最危險：AI 做到 80%，價格被壓，客戶又覺得「我自己用 ChatGPT 都得」。</td></tr>
      <tr><td><strong>右端：AI-native</strong></td><td>AI consulting、custom software、agent 部署、automation studio</td><td>高增長但高變化；要不斷學新工具，moat 係 distribution 同信任，唔係知識。</td></tr>
    </table>
    <p>佢亦點名幾個「唔好掂」嘅生意：<strong>trading（股票、crypto、dropshipping）</strong>——你係同全世界最好嘅人玩零和遊戲；<strong>純 dropshipping</strong>——工廠可以直接賣畀客，壁壘一直跌；<strong>一般 e-commerce</strong>——未來 agent 會幫人揀「更平、更近」嘅店。呢啲係「聽落容易、實際殘酷」嘅典型。</p>
    <p>內容方面，Chris 講 <strong>semantic algorithm</strong>：演算法唔再主要睇你有幾多 follower，而係睇你嘅內容語義，再配對可能對呢個題目有興趣嘅人。佢用「dental clinic」例子：一個全新 account 講「點樣經營更好嘅牙科診所」，演算法會主動將佢推送畀牙醫——呢個對新人係巨大優勢，對大 account 係壓力。Steve 用 Gary Vaynerchuk 做例子：以前佢最差嘅片 1,000 views、最好 2,000；而家最差 10 views、最好 200 萬——「你只係租緊 Zuckerberg 嘅 audience」。所以要把社交平台當 top of funnel，真正 owned 嘅係 email／地址／lead form。</p>
    <p>但「AI slop」會貶值：平台陸續降低 AI 生成內容嘅觸及；Chris 話「people don't just love the products and services. They like discovering the real people who run those products and services」。願意露臉、講真實故事嘅人反而稀缺。呢點同「個個都用 AI 寫 script、做 faceless content」嘅 herd 相反——<strong>when everyone goes left, go right</strong>。</p>
    <p><strong>Ecosystem business</strong> 係佢哋認為最穩嘅形態：媒體（podcast／YouTube）＋社區（WhatsApp／Facebook group、meetup）＋培訓（課程、coaching）＋服務（done-for-you）＋軟件工具。單獨每一樣都易抄，五樣夾埋就變成一個「生態」，較難複製。Daniel 用自己嘅 Vidonary 做例子：幫小企業拍短片嘅平台，4–12 人團隊、每月有盈利；有成套社區元素——Zoom 集體拍片、accountability group、leaderboard、每月專家分享。佢估計 <strong>3,000–4,000 人付 $49／月</strong> 已經係一間好生意。</p>
    <p>小團隊係常態：<strong>4–12 人、$2–4M 營業額</strong>，可以全球做生意、創辦人可以有生活。Daniel 引用 <strong>Coase's Law</strong>（交易成本決定公司邊界）同 Jack Dorsey 嘅講法（org chart 嚟自軍隊、AI 可以做 company brain）：AI 降低協調成本，所以「最佳公司規模」會縮。佢又話：<strong>創業者成功嘅平均年齡係 42 歲；以七位數賣盤嘅平均年齡係 57 歲</strong>——唔好以為 20 幾歲就要搞掂。</p>
    <p>軟件方面，佢嘅結論係：<strong>「It's a very bad time to be a SaaS and a very amazing time to start one.」</strong> 大型 SaaS 收 $1,000／月以上，會被 custom build 攻擊；但 $30–50／月、有專門知識＋社區＋服務層嘅小工具反而有空間。Vibe-coding 嘅比喻係「free puppy」：第一日好開心，之後你要養佢（維護、安全、update）。所以「起 software」可以，但唔好起一間「只係一個 tool」嘅公司；要當自己係「solve 某個客群嘅問題」，software 只係其中一層。</p>

    <h3>核心論點 7：銷售係流程，唔係性格</h3>
    <p>Steve 問：sales 好似貫穿成個框架，有冇一個可以學嘅方法？Daniel 先講「wing walkers' code」：飛機翼上嘅人，未捉住下一條欄杆之前，唔會放開上一條——即係<strong>未見到收入路徑之前，唔好辭職</strong>。你唔需要已經賺到同份工一樣多，但你要見到一條路。</p>
    <blockquote>“Everyone has a boss. My customers are my boss. My inbox is my boss. I'm controlled by my to-do list. My wife is my boss. We all have bosses. They just wear different suits.”<cite>DOAC · 約 02:00:00（字幕逐字稿）</cite><span class="zh">中譯：人人都老細。客戶係我老細、inbox 係我老細、to-do list 控制我、我老婆係我老細。我哋全部都有老細，只係佢哋著唔同嘅西裝。</span></blockquote>
    <p>Chris 講創業嘅 <strong>power law</strong>：回報唔係平均分，係贏家通吃；你要入 top 5%。但佢補一句：大部分人連最基本嘅嘢都唔做——唔每天出 post、唔打 sales call；佢打勻 Houston 嘅 tree trimmer，80% 唔聽電話。所以「入 top 5%」冇想像中咁難，因為大部分人只係行緊。</p>
    <p>佢嘅 sales 框架有四個桶：<strong>Sales culture（當銷售係專業，唔係「得閒先做」）、Warm leads（暖 lead 永遠易賣）、Laps rhythm（Leads → Appointments → Presentations → Sales 嘅節奏）、Sales script（開場／rapport → discovery → presentation → objection handling／next steps）。</strong>佢強調：sales 係 formula，唔係外向者專利；你可以 script 每一段，賣唔成時知道喺邊一段斷。</p>
    <p>「由邊度開始賣？」佢哋嘅答案一致：<strong>由信任你嘅人開始</strong>。Chris 話好多人唔敢賣畀朋友，怕傷感情；但如果你真係解決到佢嘅問題，唔賣反而係對佢唔住。第一單永遠最難，之後就有 case study、有轉介。Daniel 補充：如果你想搵一個好忙嘅專家，寫兩句 email、問一個非常具體嘅問題；如果你話「我讀過你本書，有一條問題書入面冇答」，對方會回——因為你已經付出咗（買書），觸發 reciprocity。</p>

    <h3>核心論點 8：Focus、Shiny Object、同「幾時應該 quit」</h3>
    <p>Chris 講「focus 被高估」：佢 20 幾歲時 260 磅、肥胖咗十年；減肥之後開始跑 ultramarathon，贏過比賽、破過 course record。佢話如果當年只係「專注減肥」，唔會發現呢條路。佢嘅結論係：<strong>「Compounding doesn't care if you're focusing or not. It just cares that you're still going.」</strong>——你跳嚟跳去都係累積；最緊要係冇離場。</p>
    <p>但 Daniel 補上平衡：<strong>「Focus on something long enough until you find something that's worthy of holding that focus.」</strong> 佢哋唔係叫你永遠分心，而係叫你用低成本實驗去搵「值得專注」嘅嘢；搵到之後，就專注。Chris 用自己 $9.8M／90 日嘅生意做例子：有 PMF 嘅時候，你根本唔會有 shiny object；如果你開始「心散」，可能係市場畀訊號你，要留意，但唔一定即刻跳船。</p>
    <p>T 型人：20 幾歲建立一個深嘅 killer skill（Daniel：起 audience；Chris：marketing／attention），加上廣闊常識；30–40 歲先多元化。Steve 嘅 T：深嘅係「起 audience」，闊嘅係不同行業——所以可以將同一套能力搬去 podcast、投資、其他項目。</p>

    <h3>信封答案：2027 三大判斷</h3>
    <table class="tl">
      <tr><th>問題</th><th>Chris Koerner</th><th>Daniel Priestley</th></tr>
      <tr><td><strong>2027 最大錯誤</strong></td><td>「Outsource your brain to AI」——AI 應該係 business partner，唔係你個腦；你叫佢寫晒 scripts，出嚟就同所有人一樣。</td><td>「Supply-side thinking」——你以為有嘢賣就係生意；真正嘅係有人想買（demand-side）。</td></tr>
      <tr><td><strong>2027 唔好掂嘅生意</strong></td><td>Poor founder–opportunity fit：例如佢自己完全唔識足球，就唔會做足球生意；冇 origin／mission／vision。</td><td>「Middle of the barbell」：白領、可被 AI 拆解嘅 consulting／accounting／software engineering。</td></tr>
      <tr><td><strong>2027 最大冷門機會</strong></td><td>AI consulting（幫本地小企業用 AI 慳錢／賺錢）；rank-and-rent 本地 lead 網站。</td><td>Boring baby boomer businesses：接手 60 歲以上老細嘅傳統生意；AI consulting 亦係其一。</td></tr>
    </table>
    <p>Chris 嘅 AI consulting 數據：全球 <strong>4 億間小企業</strong>；調查話 <strong>85% 知道要用 AI，但只有 12–15% 實際用緊</strong>，而用緊嘅多數只係回 email。而家大概有 <strong>100 萬個 management consultant</strong>；佢估計未來十年會出現 <strong>1,000 萬個 AI consultant</strong>。佢嘅「18 歲、冇錢」playbook 就係由此而來：你唔需要係 AI 專家，你只需要係「幫老闆慳時間／賺錢嘅人」。</p>
    <p>Daniel 嘅 boomer 數據：美國有 <strong>600 萬間公司</strong>，董事或主要股東 <strong>60 歲以上</strong>；Goldman Sachs 估計只有 <strong>少於 100 萬間</strong> 係「準備好賣」。即係話，有 <strong>500 萬間</strong> 需要交棒，但冇系統、冇流程、冇準備。佢提出兩個生意：<strong>一，幫呢啲公司變得 saleable；二，自己買一間</strong>——用 seller financing，同老細講「我畀唔起現金，但我可以分幾年畀你，你願唔願意做我嘅銀行？」佢話呢啲公司可能曾經做 $2–4M，而家跌到 $500k–$1.5M，但仍然有 15–30 年嘅客戶同品牌；買入嘅失敗率只有 <strong>5–10%</strong>，因為「product-market fit 已經存在」。Chris 補充：美國每日有 <strong>10,000 個 business owner 退休</strong>；好多老細以為自己間公司冇價值，直接執笠。呢個就係「Lindy effect」：一間 35 年嘅通渠公司，統計上會再存在 35 年。</p>

    <h3>技術細節：$17 lead machine 嘅完整工作流</h3>
    <p>把 Chris 嘅做法拆到最細，係一個「需求套利」流程：</p>
    <ol>
      <li><strong>用 agent 做市場掃描。</strong>Prompt 大概係：「I want you to go find a geographical market and a service that has more demand than supply.」再用城市／行業矩陣（50,000 城市 × 3,000 行業）去掃。呢一步嘅產出唔係「idea」，係「邊個關鍵字有搜尋、但供應少」嘅名單。</li>
      <li><strong>買 domain。</strong>用 Namecheap API，例如 LaredoCraneRental.com，$11。呢個係「意圖明確」嘅 domain——人一睇就知你賣乜。</li>
      <li><strong>用 Cursor 起網站。</strong>叫 AI 寫一個多頁 SEO 網站，內容直接回答「Laredo crane rental」相關問題；加 lead form 同電話。佢話「I don't know HTML」。</li>
      <li><strong>接電話／lead form。</strong>CallRail 追蹤來電；lead form 收集查詢。呢個係「轉化」部分——唔止有流量，要有實際 contact。</li>
      <li><strong>賣 lead。</strong>搵本地吊機公司：「呢啲係好 lead，我唔識吊機，你識；我每月收固定費，畀你獨家。」呢個係 B2B sales，亦係整個 model 最難嘅一步。</li>
      <li><strong>複製。</strong>一個網站 $500／月；做 6–8 個就 $3,000–$4,000／月。佢話「thousands of those opportunities are available today」。</li>
    </ol>
    <p>同集亦提到 <strong>「every employee 5–6 agents」</strong> 嘅 AI consulting 機會：你入一間公司，兩日內幫每個員工 set 好 agents，就可以收費；呢個窗口大約 3–4 年。呢個同「rank-and-rent」一樣，都係「distribution／implementation」多過「發明新技術」。</p>

    <h3>重點引用（英文原文 + 中譯）</h3>
    <blockquote>“The real problem is not can we make something, it's can we get people to buy something.”<cite>Daniel Priestley · 約 01:00:00</cite><span class="zh">中譯：真正問題唔係「我哋整唔整到」，而係「我哋能唔能夠令人買」。一百年前起剪刀廠，做幾多賣幾多；今日 Amazon 有 1,500 款剪刀，你起幾大間廠都可能賣零把。</span></blockquote>
    <blockquote>“I think passive income is a juvenile description of what someone who's never run a business or owned assets looks at someone who's got a business... and describes it as passive income.”<cite>Daniel Priestley · 約 01:24:47</cite><span class="zh">中譯：被動收入係一個「細路仔嘅描述」——未做過生意、未擁有過資產嘅人，望住一個有 business 嘅人，就覺得人哋係「被動」。</span></blockquote>
    <blockquote>“People looking for a mentor is an advanced form of procrastination.”<cite>Chris Koerner · 約 01:04:30</cite><span class="zh">中譯：搵 mentor 係一種「高級拖延」。你以為搵到師傅就會識，但其實你只係未肯落手做。</span></blockquote>
    <blockquote>“What is the hard, the scarce, and the valuable thing that I can do? That maybe other people can't do.”<cite>Daniel Priestley · 約 01:56:00</cite><span class="zh">中譯：真正嘅護城河係「難、稀有、有價值」嘅事——社區、parasocial 關係、真實面孔、IRL 體驗、你嘅 lived experience。</span></blockquote>
    <blockquote>“Compounding doesn't care if you're focusing or not. It just cares that you're still going.”<cite>Daniel Priestley · 約 02:12:00</cite><span class="zh">中譯：複利唔理你係咪專注，佢只理你有冇繼續行。你跳嚟跳去都係累積，最緊要唔好離場。</span></blockquote>
    <blockquote>“Pessimists always sound smart. Optimists actually win the game.”<cite>Daniel Priestley · 約 02:36:00</cite><span class="zh">中譯：悲觀者永遠聽落好聰明；樂觀者才係真正贏嗰個。</span></blockquote>
    <blockquote>“Be impatient with action and patient with results.”<cite>Chris Koerner · 約 02:39:00</cite><span class="zh">中譯：對行動要急，對結果要耐。見到 food truck 就想「佢哋一定賺好多」，即刻去問、即刻寫低、即刻試。</span></blockquote>

    <h3>關鍵數據表</h3>
    <table class="tl">
      <tr><th>數字</th><th>意思</th><th>出處／時間</th></tr>
      <tr><td class="n">7</td><td>Daniel 建立過 7 間 startup，第一年做到 $1M；7 本創業書；節目中話自己有 7 間公司。</td><td>官方介紹／約 02:12</td></tr>
      <tr><td class="n">80+</td><td>Chris launch 過 80+ 間公司；估計 90% 都冇 PMF。</td><td>官方介紹／約 00:51</td></tr>
      <tr><td class="n">$10k/mo</td><td>19 歲女仔喺 Dallas 郊區屋企前廊賣肉桂卷嘅月收入。</td><td>開場 00:00</td></tr>
      <tr><td class="n">90 日 / $1,000</td><td>Daniel 嘅 confidence-building business：90 日、budget 不超過 $1,000，目的係學 business 機制。</td><td>約 00:23</td></tr>
      <tr><td class="n">5 條問題</td><td>Waitlist 嘅策略性摩擦；四個 idea 每個集資超過 $1M。</td><td>約 00:31–00:37</td></tr>
      <tr><td class="n">80% / 20–30%</td><td>Houston tree trimmers：80% 唔聽電話；聽咗嘅 20–30% 願意外判；約每 10,000 人一間。</td><td>約 00:33–00:35</td></tr>
      <tr><td class="n">$17</td><td>Laredo 吊機網站：$11 domain + $6 AI credits；單站 $500／月，全部站 $3–4k／月。</td><td>約 00:38–00:42</td></tr>
      <tr><td class="n">1/200</td><td>每 200 間美國公司有一間係七位數營業額、零員工；三年升三倍。</td><td>約 00:41</td></tr>
      <tr><td class="n">50,000 × 3,000</td><td>城市 × 行業矩陣（10,000 人以上城市）；用嚟掃 demand &gt; supply。</td><td>約 00:39</td></tr>
      <tr><td class="n">30</td><td>Daniel 建議做 30 個 sales meetings，聽到抗拒就問「點解」。</td><td>約 00:46</td></tr>
      <tr><td class="n">$1k / $2.5k / $5k</td><td>Gold／silver／bronze 報價菜單，用嚟測市場願意付幾多、想要乜 package。</td><td>約 00:53</td></tr>
      <tr><td class="n">$9.8M / $1.2M</td><td>Chris 一個生意 90 日 revenue／profit；有 PMF 時完全冇 shiny object。</td><td>約 02:12</td></tr>
      <tr><td class="n">4–12 人</td><td>Daniel 認為最佳小團隊規模；$2–4M 營業額可以好舒服；平均創業年齡 42、七位數賣盤年齡 57。</td><td>約 01:42–01:45</td></tr>
      <tr><td class="n">400M / 85% / 12–15%</td><td>全球 4 億小企業；85% 知道要用 AI；只有 12–15% 實際用。</td><td>約 01:28–01:29</td></tr>
      <tr><td class="n">6M / &lt;1M</td><td>美國 600 萬間公司由 60 歲以上人士持有；少於 100 萬間準備好賣；每日 10,000 老細退休。</td><td>約 02:32–02:34</td></tr>
      <tr><td class="n">$49 × 3–4k</td><td>Daniel 嘅 Vidonary：4–12 人、每月盈利；社區＋工具嘅訂閱模式。</td><td>約 01:44–01:48</td></tr>
    </table>

    <h3>行業 Insight：2027 年嘅「稀缺」轉移</h3>
    <p>呢集最深嘅一層，唔係「AI 幫你賺錢」，而係<strong>價值從「生產」轉移到「分發、信任、判斷」</strong>。當 AI 令 production 邊際成本趨近零，稀缺嘅係：</p>
    <ul>
      <li><strong>注意力與信任：</strong>semantic algorithm 令新人可以曝光，但同時令「內容」供應爆炸；願意露臉、長期出現、有真實故事嘅人，反而更值錢。</li>
      <li><strong>Owned audience：</strong>追蹤者係租返嚟；email／WhatsApp／地址／lead form 才係你真正擁有嘅資產。</li>
      <li><strong>Distribution：</strong>AI consulting、rank-and-rent、boomer 接班，全部都係「你識分發」多過「你識發明」。</li>
      <li><strong>Judgment：</strong>AI 可以寫 plan，但唔會幫你揀市場、判斷邊個客肯付錢、決定幾時 quit。Daniel 講「最緊要係知道你自己喺邊個 stage」。</li>
      <li><strong>社區：</strong>product 可以 copy，community 唔可以。4–12 人團隊 ＋ 3,000 個付費會員，可能比 100 人公司更難被取代。</li>
    </ul>
    <p>所以呢集其實係一份「2027 年個人策略」：唔好同 AI 爭做「生產者」，要做「揀問題、建分發、養社區、做判斷」嘅人。呢個亦解釋咗點解題目講「zero employees」：零員工唔代表零工作，而係將「可自動化嘅嘢」交畀 AI，「不可替代嘅嘢」留畀自己同小團隊。</p>

    <h3>批判性觀察：呢集要打幾多折</h3>
    <ul>
      <li><strong>Survivorship bias（生存者偏差）：</strong>兩個嘉賓都係成功者，亦賣書／課程／軟件。佢哋話「我哋可以教你」，但冇提供學員嘅 base rate；Chris 自己 80+ 間公司、90% 冇 PMF，正正說明「成功」嘅分母好大。框架可以學，但唔好當 guaranteed return。</li>
      <li><strong>Sponsor 同利益：</strong>GrokBot 係節目贊助，Daniel 話自己係 SpaceX 投資者；Chris 每日用 GrokBot 做 lead machine。案例有啟發，但工具選擇唔係中立。</li>
      <li><strong>「Passive income」標題 vs 內容：</strong>題目用「passive income」吸點擊，但嘉賓自己說這係 juvenile description；真正講嘅係 asset income，需要前期大量 active work。YouTuber／網站係資產，但要養。</li>
      <li><strong>Zero employees ≠ zero humans：</strong>Chris 嘅模型用 contractors、AI subscriptions、電話／lead form／sales；「零員工」係法律／薪酬結構，唔係零勞動。買 lead 嘅本地公司仍然要派人上班。</li>
      <li><strong>Rank-and-rent 平台風險：</strong>呢個 model 依賴 Google 排名同 AI 回答器推薦；如果 ChatGPT／Google AI Overviews 直接答「邊度有吊機租」，用戶唔需要 click 網站，lead 量會跌。本地服務亦受牌照、保險、投訴、lead quality 影響。嘉賓只講上行，冇講呢啲下行。</li>
      <li><strong>Boomer 接班風險：</strong>「500 萬間公司需要交棒」係大趨勢，但收購涉及 due diligence、關鍵人風險、行業衰退、賣方心理；5–10% failure rate 係好吸引，但可能係 specific sample。Lindy effect 係統計直覺，唔係保證。</li>
      <li><strong>「10M AI consultants」係預測：</strong>consulting 入門門檻低，競爭會令價格下降；真正 moat 係 distribution 同信任，唔係「識用 AI」。呢點嘉賓自己都講，但標題容易令人以為「考個證就可以」。 </li>
      <li><strong>「Optimism」有邊界：</strong>「樂觀者贏」係好嘅心理建議，但唔處理資本、健康、家庭責任、簽證／制度限制。對某些人嚟講，「唔好 quit」比「all in」更理性。</li>
    </ul>
    <p><strong>我的判斷：</strong>呢集嘅「可執行部分」很高分——CHEST、founder–opportunity fit、waitlist 五問、30 個 sales meetings、$17 lead machine、apprenticeship、4–12 人團隊——全部都係低成本、可驗證。至於「2027 就係最好時機」「AI consulting 會有 1,000 萬人」呢類大敘事，當係方向感，唔好當數據。最值得 James 拿走嘅，係「<strong>先賣後建、先驗證後投入、用 AI 做 distribution 唔係做腦</strong>」。</p>

    <h3>如果只得 30 分鐘：三個可以即刻做嘅測試</h3>
    <ol>
      <li><strong>CHEST 20 分鐘：</strong>寫低 C／H／E／S／T 各 3 個答案；WhatsApp 五個最熟嘅朋友問「我成日講唔停嘅係乜？」；把答案貼畀 Claude，叫佢幫你找 3 個「passion × problem × profit」重疊位。目標唔係即刻有生意，係有名單。</li>
      <li><strong>一個 $20 嘅 demand test：</strong>揀一個你識嘅本地服務（例如通渠／搬屋／清潔／補習），用 AI 掃 3 個城市 × 5 個服務，找「搜尋多、供應少」；買個 $10–20 domain，用 Claude 起一頁 landing page，加一個 lead form。唔好起產品，唔好買廣告，先睇有冇人留 email／打電話。</li>
      <li><strong>10 個 sales conversations：</strong>今個星期找 10 個你認識嘅小老闆，問「你間公司最浪費時間嘅三件事係乜？」；唔好即刻 sell，先記錄。第 11 個開始，帶住一個「我幫你慳 X 小時／賺 Y 元」嘅 offer 去見佢。目標：賺到第一 $100（Chris 嘅標準），唔係第一 $100k。</li>
    </ol>
    <p>如果只記一句：Daniel 嘅「<strong>explore founder–opportunity fit</strong>」＋ Chris 嘅「<strong>don't quit until you've made $100 online</strong>」。呢兩個動作，今日就可以開始。</p>

    <h3>如果只聽 20 分鐘：時間軸</h3>
    <table class="tl">
      <tr><th>時間</th><th>內容</th><th>為何值得聽</th></tr>
      <tr><td class="n">00:31:25</td><td>The Waitlist Trick That Raised Over $1 Million per Idea</td><td>四步驗證需求；五條問題；angel 點樣睇。</td></tr>
      <tr><td class="n">00:33:40</td><td>Calling Every Tree Trimmer in Houston and Dallas</td><td>電話普查 vs Google 數據；80% 唔聽電話嘅現實。</td></tr>
      <tr><td class="n">00:38:57</td><td>Chris Built a Business With AI for $17</td><td>由 domain 到賣 lead 嘅完整流程；最具體。</td></tr>
      <tr><td class="n">00:46:16</td><td>Why Criticism Is Free Consulting</td><td>30 個 sales meetings 同「點解你唔買」。</td></tr>
      <tr><td class="n">01:11:37</td><td>The Businesses AI Will Wipe Out in 2027</td><td>Barbell；middle of the barbell；trading／dropshipping。</td></tr>
      <tr><td class="n">01:24:00</td><td>Is Passive Income Real?</td><td>Asset income 嘅重新定義；plumber 故事。</td></tr>
      <tr><td class="n">01:31:32</td><td>What Would Daniel and Chris Do With $1,000 Each?</td><td>兩個具體 2027 藍圖：liquidated goods vs consulting report＋LinkedIn。</td></tr>
      <tr><td class="n">02:29:02</td><td>The Envelope Answers</td><td>2027 最大機會：AI consulting／boomer businesses。</td></tr>
      <tr><td class="n">02:36:55</td><td>Your First Step on January 1st</td><td>兩個人都係叫你「即刻做」，唔好等。</td></tr>
    </table>

    <h3>附：$1,000 挑戰嘅兩個答案</h3>
    <p>Steve 問：「如果畀你 $1,000，2027 年要賺最多錢，你會點做？」兩個答案都好具體，值得抄：</p>
    <p><strong>Chris：</strong>用 $800 買一板 Costco／Target 退回嘅 liquidated goods（例如 $1 買入、市值 $30 嘅 blender），喺 Facebook Marketplace 賣 $12；再用 $20／月訂 AI，逐個聯絡通訊錄入面嘅小老闆，幫佢哋用 AI 解決問題。邏輯係：「越多人追 AI，越少人做無聊嘅實體套利」。呢個係現金流＋信心嘅「baby steps」。</p>
    <p><strong>Daniel：</strong>揀一份大 consulting firm 嘅報告（例如 McKinsey 調查 10,000 個職場嘅 future of workplace），每日喺 LinkedIn 出 post 拆報告；再設計一個 27 條問題嘅 assessment（9 個建議 × 3 條問題），收集分數同 lead；當有 500–1,000 人 engage，就去搵 angel／consultant，成立 implementation studio（「agency 嘅好聽講法」），目標 6 個月內以 $5M valuation 集 $1M。呢個係「用別人嘅研究做 wedge，再用 distribution 同 sales 變現」。</p>

  </section>

  <h3>其他五台：最近無更新</h3>
  <p class="intro">以下五個 feed 今日都 HTTP 200，但新 GUID 為 0；列出最後已知劇集同掃描證據。完整逐集拆解在對應日期報告，連結已附在卡內。</p>

__QUIET_CARDS__

  <h3>下週節奏預告（按過往更新時間推算）</h3>
  <table class="tl">
    <tr><th>節目</th><th>過往節奏</th><th>下一集最可能</th><th>優先度</th></tr>
    <tr><td>Diary of a CEO</td><td>週一／四／五</td><td class="n">12/24–12/25</td><td>高——今集太長，下集可能係 short</td></tr>
    <tr><td>My First Million</td><td>週三／五</td><td class="n">12/23（週三）</td><td>最高——最先可能有新集</td></tr>
    <tr><td>Knowledge Project</td><td>每週四</td><td class="n">12/24（週四）</td><td>高</td></tr>
    <tr><td>Founders</td><td>長週期，近兩集 12/10、12/18</td><td class="n">12/25 前後</td><td>中</td></tr>
    <tr><td>All-In</td><td>週六</td><td class="n">12/26（週六）</td><td>中——週中可能插播訪談</td></tr>
    <tr><td>Acquired</td><td>月更</td><td class="n">2027 年 1 月</td><td>低——LEGO 4 小時已夠聽</td></tr>
  </table>

  <div class="footer">
    掃描器：scanner/scan_2026_12_21.py · 狀態檔：state.json · 前一日報告：<a href="daily-report-2026-12-20.html">2026-12-20</a> · 本週起點：<a href="daily-report-2026-12-14.html">2026-12-14</a><br>
    方法：RSS entries 與 state.json 的 GUID 名單逐條比對；今日 6 個 feed 共 145 條 entry，只有 DOAC 1 個新 GUID。Jev 前置過濾：1 條新項目，worth 0.8（keep）。<br>
    深度萃取：官方 RSS show notes ＋ Apple Podcasts 描述 ＋ Flightcast HLS 字幕軌（1,656 段 VTT，約 41,000 字）逐字稿；英文引文以字幕原文為準，已清走字幕重複字詞；中文翻譯與「批判性觀察」標明係分析。未杜撰任何引述或數字。
  </div>
</div>
</body>
</html>
'''

HTML = HTML.replace("__CSS__", CSS).replace("__NOW_UTC__", NOW_UTC).replace("__NOW_HKT__", NOW_HKT)
HTML = HTML.replace("__QUIET_CARDS__", "\n".join(card(p) for p in PODS[:5]))

open(f"{BASE}/daily-report-2026-12-21.html", "w").write(HTML)
print("wrote", len(HTML), "bytes")
