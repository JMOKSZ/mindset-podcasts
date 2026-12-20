#!/usr/bin/env python3
import json, datetime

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

PODS = [
    {
        "id": "acquired",
        "name": "Acquired",
        "host": "Ben Gilbert &amp; David Rosenthal",
        "title": "LEGO",
        "sub": "最後一集發佈：2026-12-06 19:09 PST（12-07 03:09 UTC）· 長度 4 小時 01 分 · <a href=\"https://www.acquired.fm/episodes/lego\">節目頁</a>",
        "note": "今日 feed HTTP 200，25 條 entry，新 GUID 為 0；上面係最後已知劇集，已記錄於 state.json。",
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
        "title": "Most Replayed Moment: Rick Rubin — Why You Doubt Yourself And How To Stop",
        "sub": "最後一集發佈：2026-12-18 06:00 UTC · 12 月 9 月原訪問「最多人重播」片段獨立抽出",
        "note": "今日 feed HTTP 200，25 條 entry，新 GUID 為 0。12/18 已掃描，完整拆解見 12/18 報告。",
        "line": "自我懷疑嘅源頭通常唔係「你唔夠好」，而係你將一句「我唔喜歡」誤讀成一句客觀判決。",
        "cadence": "每週 2–3 集（多數一／四／五）。下一集最可能 12/21（週一）。",
        "remark": "Rick Rubin 段引文見 <a href=\"daily-report-2026-12-18.html\">12/18 報告</a>；Joe Hudson「新年目標為何失敗」見 <a href=\"daily-report-2026-12-17.html\">12/17</a>。",
    },
]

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

WEEK = [
 ("12/14", "Diary of a CEO", "Was Jesus Real?（Jeremiah Johnston）", "歷史證據盤點：耶穌、復活、都靈裹屍布；牛津訓練的歷史學者如何回應最硬的懷疑。"),
 ("12/16", "All-In", "Andy Jassy: Amazon's AI Buildout", "$220B／年、電力與土地做瓶頸、開放 vs 封閉的選擇權——一個十年基建賭注。"),
 ("12/16", "My First Million", "#892 The marketing strategy of the business that makes $2.7M per day", "一間網上賭場點樣日賺 $2.7M；順路拆「怪發現賺 $100M」與四個傳記教訓。"),
 ("12/17", "Knowledge Project", "Year In Review 2026", "兩分鐘法則、速度文化、財富方程式、AI 議會：四條規則同一個動作。"),
 ("12/17", "Diary of a CEO", "Joe Hudson：新年目標為何失敗", "用羞恥、自責、憤怒做燃料，短期有效、長期燒毀引擎；用「15 次實驗」換引擎。"),
 ("12/18", "Founders", "#442 How Mike Tyson Was Brainwashed Into Greatness", "Cus D'Amato 先裝身份、再裝行為；紀律與標準都係系統產物。"),
 ("12/18", "My First Million", "#893 The most transparent founder ever", "bootstrap 到 $250M、袋 $55M、留 47%、公開流動組合。"),
 ("12/18", "Diary of a CEO", "Rick Rubin：Why You Doubt Yourself", "把「我唔喜歡」還原成一張口味清單，而不是一份判決書。"),
 ("12/19", "All-In", "Lutnick Testifies, Market Rallies…", "舉證責任反轉、晶片流向、DSP 司機、巴菲特遺囑：政治改寫風險定價。"),
]

week_rows = "\n".join(
    f'    <tr><td class="n">{d}</td><td>{s}</td><td>{t}</td><td>{o}</td></tr>' for d, s, t, o in WEEK
)

HTML = f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>思維播客日報 · 2026-12-20</title>
<style>{CSS}</style>
</head>
<body>
<div class="wrap">
  <header class="top">
    <div class="kicker">Mindset Podcast Daily Scan · 六個節目 · 為 James 而設</div>
    <h1>週日六台全靜：零新集，但本週九集的主線已經浮現</h1>
    <div class="meta">2026-12-20（星期日）· 報告產生 {NOW_UTC} / {NOW_HKT} · 6 個 feed 全部 HTTP 200 · 0 集新內容</div>
  </header>

  <div class="summary">
    <div class="stat"><div class="num">6/6</div><div class="lbl">Feed 成功</div></div>
    <div class="stat"><div class="num">0</div><div class="lbl">今日新集</div></div>
    <div class="stat"><div class="num">6</div><div class="lbl">台靜默</div></div>
    <div class="stat"><div class="num">0</div><div class="lbl">失敗來源</div></div>
  </div>

  <p class="intro">今日再掃六個 feed，全部 HTTP 200，<strong>零新集數</strong>。最新一批（Founders #442 12/18、MFM #893 12/18、DOAC Rick Rubin 12/18、KP 年度精選 12/17、All-In 12/19、Acquired LEGO 12/06）全部已在 state.json 的 GUID 名單內——係真正無新料，唔係漏掃。週日靜日，本報告唔重印六集全文，改為做三件事：<strong>狀態板</strong>、<strong>本週九集主線回顧</strong>、<strong>下週節奏預告</strong>。想睇逐集深拆，每張卡下面有對應報告的連結。</p>

  <h3>今日掃描明細</h3>
  <table class="tl">
    <tr><th>節目</th><th>RSS entries</th><th>最後一集</th><th>發佈</th><th>狀態</th></tr>
    <tr><td>Acquired</td><td class="n">25</td><td>LEGO</td><td class="n">12/06</td><td>HTTP 200 · 無更新</td></tr>
    <tr><td>Founders</td><td class="n">25</td><td>#442 How Mike Tyson Was Brainwashed…</td><td class="n">12/18</td><td>HTTP 200 · 無更新</td></tr>
    <tr><td>All-In</td><td class="n">25</td><td>Lutnick Testifies, Market Rallies…</td><td class="n">12/19</td><td>HTTP 200 · 無更新</td></tr>
    <tr><td>My First Million</td><td class="n">25</td><td>#893 The most transparent founder ever</td><td class="n">12/18</td><td>HTTP 200 · 無更新</td></tr>
    <tr><td>Knowledge Project</td><td class="n">20</td><td>Year In Review: The Knowledge Project</td><td class="n">12/17</td><td>HTTP 200 · 無更新</td></tr>
    <tr><td>Diary of a CEO</td><td class="n">25</td><td>Most Replayed Moment: Rick Rubin</td><td class="n">12/18</td><td>HTTP 200 · 無更新</td></tr>
  </table>

  <h3>本週（12/14–12/20）九集一覽</h3>
  <table class="tl">
    <tr><th>日期</th><th>節目</th><th>集數</th><th>一句話</th></tr>
{week_rows}
  </table>

  <h3>本週三條主線（把九集串起嚟睇）</h3>

  <div class="theme">
    <div class="num">主線 01</div>
    <h2>把「靠意志」換成「靠系統」</h2>
    <p>KP 年度精選講四人四條規則：James Clear 嘅兩分鐘法則（先降低啟動成本，令行為變成默認）、Jon McNeill 講 Elon 嘅速度文化（速度係競爭優勢，但落在地日常工作係另一回事）、Morgan Housel 講「守住財富嘅技能同賺錢完全唔同」、以及 Tobi Lütke 嘅 AI 議會。四條看似唔同，動作只有一個：<strong>唔好靠當下判斷，事先設計好系統。</strong></p>
    <p>同一個動作在心理層出現兩次。Joe Hudson 講新年目標為何年年失敗：你用羞恥、自責、憤怒做燃料，短期衝得起來，長期燒毀引擎：</p>
    <blockquote>“Using shame, self criticism, and anger to motivate yourself will drive short term success but ultimately destroy your psychological engine and lead to severe burnout.”<cite>Diary of a CEO · Joe Hudson（12/17，官方 shownotes）</cite></blockquote>
    <p>Rick Rubin 則把自我懷疑拆到最底：唔係你唔夠好，係你把一個主觀判斷誤讀成客觀判決。</p>
    <blockquote>“I’m asked, ‘How do I have the confidence?’ … I have the confidence that I don’t like the pizza. It doesn’t mean more than that.”<cite>Diary of a CEO · Rick Rubin（12/18，官方 shownotes）</cite></blockquote>
    <p>而 Founders #442 把「系統」推到最極端：Cus D'Amato 唔係教 Tyson 出拳，他先換掉 Tyson 對自己的定義，再用紀律鎖住行為。同一週 MFM #893 講 Guillaume 嘅「OS」——連創辦人自己都用一套系統嚟 run，包括公開 bank balance 呢種極端透明度。三集合起來係一句：<strong>你會變成你預先設計好嘅流程，唔係你臨場想成為嘅人。</strong></p>
  </div>

  <div class="theme">
    <div class="num">主線 02</div>
    <h2>政治開始直接改寫商業嘅風險定價</h2>
    <p>All-In 本週兩集加 KP 嘅 AI 相關章節，全部指向同一件事：規則本身變成最大變數。Andy Jassy 講 Amazon 用 $220B／年做 AI 基建，瓶頸係電力同土地，戰略選擇係「開放 vs 封閉」——呢啲都係十年尺度的賭注；而同期 Lutnick 聽證講「guilty until innocent」：出口管制時代，企業被要求為產品最終流向自證清白，舉證責任反轉，合規成本由「按規則做」變成「按最壞情況做」。</p>
    <p>Nvidia 晶片流向中國衛星、再被伊朗革命衛隊用於軍事目標嘅調查，正係呢種「非線性風險」嘅例子：一塊四代前嘅晶片，可以經由供應鏈變成地緣政治資產。再加上同集講嘅 Mamdani 對 Amazon DSP 司機勝利（市級監管可以改寫「邊個係僱主」），以及巴菲特 1,600 億美元遺囑外洩（長期資本控制權轉手），全部係同一條線：<strong>2027 年嘅 alpha，唔係揀邊個 AI 贏家，係睇邊間公司有能力把政治風險內化成成本、仲要賺錢。</strong></p>
  </div>

  <div class="theme">
    <div class="num">主線 03</div>
    <h2>身份先於結果，但身份要有定價</h2>
    <p>本週講「身份」最直接嘅係 Tyson 集：</p>
    <blockquote>“Confidence applied properly will surpass genius. Nothing surpasses confidence.”<cite>Founders #442（22:00 / 24:46，官方 shownotes）</cite></blockquote>
    <blockquote>“Champions behave like champions before they’re champions. They have a winning standard of performance before they are winners.”<cite>Founders #442（27:31，官方 shownotes）</cite></blockquote>
    <p>但同一週其他節目補上咗「身份」嘅另一面——<strong>定價</strong>。Guillaume 唔係賣晒公司走人：$250M 估值、$55M 落袋、保留 47% 股權，然後逐項公開流動組合。佢嘅答案唔係一個數字，係一個結構：變現一部分，但唔離開牌桌。Founders #441 嘅 Buffett 用「內部記分卡」講同一件事：你嘅定價應該由內部標準決定，唔係外界掌聲。Acquired 嘅 LEGO 則證明呢件事可以 scale：LEGO 賣嘅係一套可以不斷加蓋嘅系統，唔係一件產品。</p>
  </div>

  <h3>下週節奏預告（按過往更新時間推算）</h3>
  <table class="tl">
    <tr><th>節目</th><th>過往節奏</th><th>下一集最可能</th><th>優先度</th></tr>
    <tr><td>Diary of a CEO</td><td>週一／四／五</td><td class="n">12/21（週一）</td><td>最高——最先可能有新集</td></tr>
    <tr><td>My First Million</td><td>週三／五</td><td class="n">12/23（週三）</td><td>高</td></tr>
    <tr><td>Knowledge Project</td><td>每週四</td><td class="n">12/24（週四）</td><td>高</td></tr>
    <tr><td>Founders</td><td>長週期，近兩集 12/10、12/18</td><td class="n">12/25 前後</td><td>中</td></tr>
    <tr><td>All-In</td><td>週六</td><td class="n">12/26（週六）</td><td>中——週中可能插播訪談</td></tr>
    <tr><td>Acquired</td><td>月更</td><td class="n">2027 年 1 月</td><td>低——LEGO 4 小時已夠聽</td></tr>
  </table>

  <p class="intro">以下六張卡：每台「最近無更新」，列出最後已知劇集與掃描證據。完整逐集拆解在對應日期報告，連結已附在卡內。</p>

{''.join(card(p) for p in PODS)}

  <div class="footer">
    掃描器：scanner/scan_2026_12_20.py · 狀態檔：state.json · 前一日報告：<a href="daily-report-2026-12-19.html">2026-12-19</a> · 本週起點：<a href="daily-report-2026-12-14.html">2026-12-14</a><br>
    方法：RSS entries 與 state.json 的 GPT/guid 名單逐條比對；今日每台 20–25 條 entry，新 GUID 皆為 0。Jev 前置過濾：今日 0 條新項目，無需 triage。<br>
    所有引文逐字取自各集官方 shownotes；分析與推論已在報告內標明。未杜撰任何引述或數字。
  </div>
</div>
</body>
</html>
"""

open(f"{BASE}/daily-report-2026-12-20.html", "w").write(HTML)
print("wrote", len(HTML), "bytes")
