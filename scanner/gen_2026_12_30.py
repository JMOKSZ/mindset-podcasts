#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import re, json, subprocess, html

BASE = "/root/.openclaw/workspace/mindset-podcasts"
DATE = "2026-12-30"
STAMP = "2026-12-30 09:53 UTC"

src = open(f"{BASE}/daily-report-2026-12-27.html", encoding="utf-8").read()
style = re.search(r"<style>.*?</style>", src, re.S).group(0)

BODY = r"""
<header class="top">
    <div class="kicker">Mindset Podcast Daily Scan · 六個節目 · 為 James 而設</div>
    <h1>年尾靜默：六台零新集，2026 最後一輪掃描</h1>
    <div class="meta">2026-12-30（星期三）· 報告產生 2026-12-30 09:53 UTC / 2026-12-30 17:53 HKT · 6 個 feed 全部 HTTP 200 · 0 集新內容</div>
</header>

<div class="summary">
  <div class="stat"><div class="num">6/6</div><div class="lbl">Feed 成功</div></div>
  <div class="stat"><div class="num">0</div><div class="lbl">今日新集</div></div>
  <div class="stat"><div class="num">170</div><div class="lbl">本輪核對 entries</div></div>
  <div class="stat"><div class="num">3,073</div><div class="lbl">累計追蹤集數</div></div>
</div>

<p class="intro">今日係 2026 倒數第二日。六個 feed 全部 HTTP 200，170 條 entries 逐條對 GUID，<strong>零新集</strong>——連續第二日全線靜默（12/29 只有 MFM #896，12/30 連 MFM 都未出）。呢個係假期尾巴＋電台年度排程收尾，唔係漏掃。今日唔重印前幾日嘅拆解，改做三件年末該做嘅事：<strong>一、用 170 條 entries 把六台節奏同下一集窗口再算實；二、把過去七日四集新內容拉成同一條線——工具變平之後，瓶頸搬咗去人嘅狀態；三、列 2027 開年要盯嘅日曆。</strong></p>

<h3>今日掃描明細</h3>
<table class="tl">
  <tr><th>節目</th><th>抓取</th><th>最後一集</th><th>發佈</th><th>狀態</th></tr>
  <tr><td>Acquired</td><td>30</td><td>LEGO</td><td class="n">12/06</td><td>HTTP 200 · 無更新（月更）</td></tr>
  <tr><td>Founders</td><td>30</td><td>The Life of Jesus</td><td class="n">12/24</td><td>HTTP 200 · 無更新（聖誕重播）</td></tr>
  <tr><td>All-In</td><td>30</td><td>Hugging Face CEO: Inside the OpenAI Hack…</td><td class="n">12/24</td><td>HTTP 200 · 無更新</td></tr>
  <tr><td>My First Million</td><td>30</td><td>#896 The happiest billionaire I know…</td><td class="n">12/28</td><td>HTTP 200 · 無更新</td></tr>
  <tr><td>Knowledge Project</td><td>20</td><td>Year In Review: The Knowledge Project</td><td class="n">12/17</td><td>HTTP 200 · 無更新（年度精選）</td></tr>
  <tr><td>Diary of a CEO</td><td>30</td><td>Dopamine Detox: Dr Anna Lembke</td><td class="n">12/28</td><td>HTTP 200 · 無更新</td></tr>
</table>

<h3>節奏指紋：下一集幾時到</h3>
<table class="tl">
  <tr><th>節目</th><th>樣本</th><th>最常見發佈日</th><th>中位間隔</th><th>最後一集</th><th>距今</th><th>下一集窗口</th></tr>
  <tr><td>Acquired</td><td>30</td><td>週日（21/30）</td><td class="n">28 日</td><td class="n">12/06</td><td class="n">24 日</td><td>2027-01 上旬（1/3–1/10）</td></tr>
  <tr><td>Founders</td><td>30</td><td>週日／週一</td><td class="n">8 日</td><td class="n">12/24</td><td class="n">6 日</td><td>12/31–01/03</td></tr>
  <tr><td>All-In</td><td>30</td><td>週六（9）· 週三（5）</td><td class="n">2 日</td><td class="n">12/24</td><td class="n">6 日</td><td>12/31–01/02（週六 1/2）</td></tr>
  <tr><td>My First Million</td><td>30</td><td>週一（12）· 週三（11）</td><td class="n">2 日</td><td class="n">12/28</td><td class="n">2 日</td><td>12/30（今日）· 最遲 12/31</td></tr>
  <tr><td>Knowledge Project</td><td>20</td><td>週四（19/20）</td><td class="n">8 日</td><td class="n">12/17</td><td class="n">13 日</td><td>12/31（週四）</td></tr>
  <tr><td>Diary of a CEO</td><td>30</td><td>週一（10）· 週五（10）</td><td class="n">3 日</td><td class="n">12/28</td><td class="n">2 日</td><td>12/31–01/01</td></tr>
</table>

<p>兩個要留意嘅異常值：<strong>Knowledge Project 已靜默 13 日</strong>（20 條樣本中 19 條落週四，固定 7／14 日間隔），如果 12/31（週四）再冇，就要查 feed 或節目休播；<strong>All-In 由 12/24 起靜默 6 日</strong>，接住就係 1/2（週六）主場，大機會一次過補償。MFM 今日（週三）12:30 UTC 前後係正常更新窗口，今日掃描 09:53 仲未見——屬於「未到點」，唔算缺席。</p>

<h2 class="ep-title" style="margin-top:34px;font-size:29px;">年末主線：四集新內容，其實講緊同一件事</h2>
<div class="ep-sub">2026-12-23 → 12-28 · 四集真新內容 · 橫跨三個節目</div>

<p>把假期前最後四集真新內容按時間排開，會見到一個由外到內嘅收斂：<strong>模型供給（All-In）→ 個人能動性（MFM #895）→ 年度能量設計（MFM #896）→ 神經調節與控制（DOAC）</strong>。四集表面無關，但都係同一個前提嘅推論：<strong>當工具同資訊嘅成本塌到接近零，稀缺嘅唔再係能力，而係「一個穩定、肯動手、有電嘅人」。</strong></p>

<h3>一、供給塌價：All-In 12/24 · Clément Delangue</h3>
<p>Hugging Face 平台 2,000 萬開發者、300 萬個模型、100 萬個 dataset；Nvidia 收購價超過 100 億美元。Delangue 最硬嘅一句係「AI ≠ 前沿大模型」：平台上 <strong>99% 開發者起嘅係搜尋、翻譯、天氣預報等專門細模型</strong>，同前沿實驗室嘅安全場景係兩個世界。<strong>開放模型落後前沿 2–5 個月，但成本約六分之一</strong>；翻譯、搜尋等任務已反超。OpenRouter 上開放模型嘅 token 份額由 20% 升到 80%，即「夠用＋平」正在把整個市場價格拉低。</p>
<blockquote>「Open Source vs. Frontier Models」——把前沿安全框架套落 99% 嘅細模型開發者，係類比錯置。
<cite>All-In #（2026-12-24）· 官方章節 1:16</cite></blockquote>

<h3>二、行為溢價：MFM #895（12/23）· How to stay dangerous in the AI era</h3>
<p>當執行變平，拉開差距嘅係<strong>高能動性</strong>：唔使等人叫、肯做污糟嘢、自己搵到問題。節目舉例包括 Windows 接龍（約 10 億部電腦）、Kellogg's Apple Jacks、Werner Forssmann 自己插心導管——共同點唔係聰明，係「唔等批准」。AI 令「知道」同「做到」都便宜，唯獨「決定去做」仍然由人出。</p>

<h3>三、能量設計：MFM #896（12/28）· Jesse Itzler</h3>
<p>Jesse 嘅年度系統由 <strong>Misogi</strong>（一年一件硬到會失敗嘅大事）開始，再切成兩個學期、一日兩段，最後用減法清承諾；2027 年度字係 <strong>energy</strong>。佢把「success」同「fulfillment」分成兩門技藝，最可操作嘅係順序：先定旅行同大事，再將工作填入剩餘空位——唔係等有空先算。</p>
<blockquote>「Science of success vs. the art of fulfillment」·「Every day is two days」·「Subtraction」
<cite>MFM #896 官方章節標題（4:29 / 12:07 / 12:46）</cite></blockquote>

<h3>四、狀態調節：DOAC 12/28 · Dr Anna Lembke</h3>
<p>如果話前三集講「點解要動」，Lembke 講「點解動唔到」。佢新書《Radical Surrender》嘅核心係：大腦生物性咁想消滅不確定性，所以你會<strong>抱住可預測嘅痛苦</strong>（known misery）都唔肯冒險去攞未知嘅快樂；過度設計人生唔會帶嚟平靜，反而將你鎖入自戀牢籠。壓力一旦推爆神經系統，大腦就反射性去拉「cocaine lever」——所以要喺上游用慢釋放多巴胺（自然、靜觀）做緩衝。</p>
<blockquote>Because your brain is biologically wired to eliminate uncertainty, you will unconsciously cling to predictable suffering and self sabotage rather than risk the vulnerability of unknown joy.
<cite>Dr Anna Lembke · 官方節目描述（2026-12-28）</cite></blockquote>

<p><strong>合埋一齊嘅結論：</strong>供給側已經替你解決咗「有冇工具」；行為側嘅答案是「唔使許可」；能量側嘅答案係「年度設計＋減法」；神經側嘅答案係「先拆控制幻覺」。所以 2027 嘅規劃如果仲係列更多目標、裝更多工具，方向係錯；正確順序係倒過來：<strong>先選年度字、揀一件 Misogi、刪一個承諾、設計一個壓力緩衝，再談追咩 KPI。</strong></p>

<h3>今晚可以照做嘅四個動作</h3>
<ul class="depth">
  <li><strong>① 寫一個年度字：</strong>照 Jesse 嘅做法，一個詞定調 2027（他今年揀 energy）。</li>
  <li><strong>② 揀一件 Misogi：</strong>要大到有失敗可能、有截止日；官方有 Misogi Wall 可參考。</li>
  <li><strong>③ 做一次減法：</strong>刪一個 2027 唔再做嘅承諾，寫低「唔做清單」多過「待辦清單」。</li>
  <li><strong>④ 拆一個控制幻覺：</strong>Lembke 嘅做法係唔再優化，睇清現實，然後做「下一件對的事」。</li>
</ul>

<h3>六台狀態（最近無更新 · 最後已知劇集）</h3>

<section class="pod">
  <div class="pod-head">
    <div>
      <div class="pod-name">Acquired</div>
      <div class="pod-host">Host: Ben Gilbert &amp; David Rosenthal · 最後已知：LEGO</div>
    </div>
    <span class="badge quiet">最近無更新</span>
  </div>
  <h2 class="ep-title">LEGO</h2>
  <div class="ep-sub">最後一集發佈：2026-12-06 19:09 PST（12/07 03:09 UTC）· 4 小時 01 分 · <a href="https://jmoksz.github.io/mindset-podcasts/daily-report-2026-12-07.html">12/07 完整拆解</a> · <a href="https://www.acquired.fm/episodes/lego">節目頁</a></div>
  <div class="one-line">LEGO 賣的不是積木，而是一套可以不斷加蓋的系統；它差點死於忘記這件事，又靠回到積木活回來。</div>
  <ul class="depth">
    <li><strong>本輪狀態：</strong>距最後一集 24 日，仍在 28–48 日嘅月更區間內，無異常。</li>
    <li><strong>節奏：</strong>30 條中 21 條落週日；下一集預估 2027-01 上旬（1/3–1/10）。</li>
    <li><strong>未聽先讀：</strong>90 年歷史、系統效應、過度擴張、IP 槓桿、二級市場定價、Adults Welcome 六段，見 12/07 報告。</li>
  </ul>
</section>

<section class="pod">
  <div class="pod-head">
    <div>
      <div class="pod-name">Founders</div>
      <div class="pod-host">Host: David Senra · 最後已知：Paul Johnson《Jesus》</div>
    </div>
    <span class="badge quiet">最近無更新</span>
  </div>
  <h2 class="ep-title">The Life of Jesus</h2>
  <div class="ep-sub">最後一集發佈：2026-12-24 16:52 UTC · 34 分 24 秒 · 聖誕重播（原版 2023-12-24）· <a href="https://jmoksz.github.io/mindset-podcasts/daily-report-2026-12-25.html">12/25 完整拆解</a></div>
  <div class="one-line">Senra 用 34 分鐘講一本 200 頁傳記，抽出一個創辦人原型：最強的不是奇蹟，而是招募、眼神、決斷——同一套濃縮成兩個字：Be kind。</div>
  <ul class="depth">
    <li><strong>本輪狀態：</strong>12/24 為 2023 年原版重播；對上一個新號碼集係 12/18 #442 Mike Tyson，最新新集已隔 12 日。</li>
    <li><strong>節奏：</strong>中位 8 日，週日／週一為主；下一集窗口 12/31–01/03，過咗就要當節日延後處理。</li>
    <li><strong>未聽先讀：</strong>招募先於一切、性格清單、訊息設計三組重點，見 12/25 報告。</li>
  </ul>
</section>

<section class="pod">
  <div class="pod-head">
    <div>
      <div class="pod-name">All-In with Chamath, Jason, Sacks &amp; Friedberg</div>
      <div class="pod-host">Host: Jason Calacanis · 嘉賓：Clément Delangue（Hugging Face CEO）</div>
    </div>
    <span class="badge quiet">最近無更新</span>
  </div>
  <h2 class="ep-title">Hugging Face CEO: Inside the OpenAI Hack, Selling to Nvidia &amp; Fighting for Open Source</h2>
  <div class="ep-sub">最後一集發佈：2026-12-24 04:08 UTC · 約 45 分鐘 · <a href="https://jmoksz.github.io/mindset-podcasts/daily-report-2026-12-24.html">12/24 完整拆解</a></div>
  <div class="one-line">Hugging Face 以超過 100 億美元賣畀 Nvidia，同時成為開放權重對抗封閉前沿嘅前線：一邊被 AI agent 攻擊，一邊被遊說集團阻止收購。</div>
  <ul class="depth">
    <li><strong>本輪狀態：</strong>12/24 為真新集；距今日 6 日，超過中位 2 日，屬假期挪動。</li>
    <li><strong>節奏：</strong>週六主場、週三補位；下一集大機會落 1/2（週六），或 12/31 補一集。</li>
    <li><strong>未聽先讀：</strong>99% 開發者起細模型、開放模型落後 2–5 個月但平 6 倍、7/14 agent 攻擊約 17,000 個動作，見 12/24 報告。</li>
  </ul>
</section>

<section class="pod">
  <div class="pod-head">
    <div>
      <div class="pod-name">My First Million</div>
      <div class="pod-host">Host: Shaan Puri · 嘉賓：Jesse Itzler · 67 分 24 秒</div>
    </div>
    <span class="badge quiet">最近無更新</span>
  </div>
  <h2 class="ep-title">#896 The happiest billionaire I know showed me how he plans his year</h2>
  <div class="ep-sub">最後一集發佈：2026-12-28 13:30 UTC · 1 小時 07 分 · 20 個章節 · <a href="https://jmoksz.github.io/mindset-podcasts/daily-report-2026-12-29.html">12/29 完整拆解</a></div>
  <div class="one-line">Jesse Itzler 嘅年度規劃唔係「定目標靠紀律捱」：一件 Misogi、兩個學期、一日兩段、一份減法清單、一個年度字 energy，最後用 Everest 數驗收。</div>
  <ul class="depth">
    <li><strong>本輪狀態：</strong>12/28 為真新集，已完整拆解；今日 09:53 UTC 未見週三新集，屬「未到點」。</li>
    <li><strong>節奏：</strong>週一 12、週三 11；今日 12:30 UTC 前後若出，會係 2026 最後一集。</li>
    <li><strong>未聽先讀：</strong>Misogi、學期制、減法、A-team、年度字、Everesting 六段，見 12/29 報告。</li>
  </ul>
</section>

<section class="pod">
  <div class="pod-head">
    <div>
      <div class="pod-name">The Knowledge Project</div>
      <div class="pod-host">Host: Shane Parrish · 最後已知：Year In Review</div>
    </div>
    <span class="badge quiet">最近無更新</span>
  </div>
  <h2 class="ep-title">Year In Review: The Knowledge Project</h2>
  <div class="ep-sub">最後一集發佈：2026-12-17 10:55 UTC · 年度精選 · <a href="https://jmoksz.github.io/mindset-podcasts/daily-report-2026-12-18.html">12/18 完整拆解</a></div>
  <div class="one-line">把全年訪談抽段重組嘅年度精選：重點係把「学到的東西」變成 2027 可用的思維工具。</div>
  <ul class="depth">
    <li><strong>本輪狀態：</strong>已靜默 13 日；對上一個原創訪談係 12/03 嘅 Ron Johnson。</li>
    <li><strong>節奏：</strong>20 條中 19 條落週四，固定 7／14 日；下一集窗口 12/31（週四）——本輪最需要盯。</li>
    <li><strong>未聽先讀：</strong>年度精選各段重點見 12/18 報告；原創長訪談見 12/03/12/04 報告。</li>
  </ul>
</section>

<section class="pod">
  <div class="pod-head">
    <div>
      <div class="pod-name">The Diary of a CEO</div>
      <div class="pod-host">Host: Steven Bartlett · 嘉賓：Dr Anna Lembke（Stanford 精神科）</div>
    </div>
    <span class="badge quiet">最近無更新</span>
  </div>
  <h2 class="ep-title">Dopamine Detox: How To Fix Your Dopamine in 30 Days | Dr Anna Lembke</h2>
  <div class="ep-sub">最後一集發佈：2026-12-28 06:00 UTC · 約 1 小時 30 分 · <a href="https://jmoksz.github.io/mindset-podcasts/daily-report-2026-12-28.html">12/28 完整拆解</a></div>
  <div class="one-line">「更用力控制」只會更累：Lembke 講 radical surrender、known misery、同大腦嘅「God Network」——壓力要喺上游緩衝，唔係靠意志拉住。</div>
  <ul class="depth">
    <li><strong>本輪狀態：</strong>12/28 為真新集；距今日 2 日，屬正常節奏內。</li>
    <li><strong>節奏：</strong>週一／週五為主，中位 3 日；下一集窗口 12/31–01/01。</li>
    <li><strong>未聽先讀：</strong>30 日多巴胺重置、控制幻覺、cocaine lever、下一件對的事，見 12/28 報告。</li>
  </ul>
</section>

<h3>2027 開年觀察清單</h3>
<ul class="depth">
  <li><strong>12/30（今日）：</strong>MFM 週三檔——若出 #897，留意會唔會延續「年度規劃／AI 能動性」題材。</li>
  <li><strong>12/31（四）：</strong>KP 週四檔係最大驗證點；All-In 亦可能補集。除夕特輯大概率係年度預測／回顧，可與 KP 年度精選並讀。</li>
  <li><strong>01/01–01/02：</strong>DOAC 週五檔、All-In 週六主場；Founders 下一個新號碼集 #443 亦落呢個窗口。</li>
  <li><strong>01 月上旬：</strong>Acquired 下一部大片（LEGO 後）；若 1/10 前仍無，再查 feed。</li>
  <li><strong>驗證規則：</strong>連續靜默超過 3 日且跨過正常發佈窗口，就唔再當假期因素——下期報告會直接標「需查 feed／節目休播」。</li>
</ul>

<p class="intro" style="margin-top:22px;">一句總結：<strong>今日無新集，但 2026 嘅主線已經收斂完成。</strong>供給塌價、能動性溢價、能量設計、控制幻覺——四集新內容講同一個瓶頸：人。掃描器每日 09:53 UTC 自動接力，有新集即拆。</p>

<div class="footer">
  報告由 Vee Mok 自動生成 · 資料來源：6 個官方 RSS feed（全部 HTTP 200，共 170 條 entries）＋ 官方節目描述<br>
  今日新集：0；掃描器 <code>scanner/scan_2026_12_30.py</code>；state.json 已更新 lastScan · 2026-12-30 09:53 UTC<br>
  <a href="https://jmoksz.github.io/mindset-podcasts/">mindset-podcasts 首頁</a> · 前一日 <a href="https://jmoksz.github.io/mindset-podcasts/daily-report-2026-12-29.html">2026-12-29 報告</a>
</div>
"""

html_doc = f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>思維播客日報 · {DATE}</title>
{style}
</head>
<body>
<div class="wrap">
{BODY}
</div>
</body>
</html>
"""

out = f"{BASE}/daily-report-{DATE}.html"
open(out, "w", encoding="utf-8").write(html_doc)
print("wrote", out, len(html_doc))
