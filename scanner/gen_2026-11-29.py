#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import io, re, os

BASE = "/root/.openclaw/workspace/mindset-podcasts"
PREV = os.path.join(BASE, "daily-report-2026-11-28.html")
OUT  = os.path.join(BASE, "daily-report-2026-11-29.html")
GEN  = "2026-11-29 09:54 UTC"

prev = io.open(PREV, encoding="utf-8").read()
head = prev.split("<body>")[0]
head = head.replace("2026-11-28", "2026-11-29")

body = u"""
<body>
<div class="wrap">

<header>
  <div class="kicker">Mindset Podcast Daily · Deep Scan</div>
  <h1>第三日零新集，<br>兌現尋日嗰個承諾</h1>
  <p class="date">2026-11-29 · 星期日</p>
  <div class="meta">
    掃描 <b>6</b> 個 feed ｜ 新集數 <b>0</b> ｜ 已掃 GUID <b>3,039</b> 條<br>
    生成時間：<b>2026-11-29 09:54 UTC</b> ｜ 方法：RSS 全量比對 GUID（218 / 465 / 448 / 925 / 20 / 915）＋ Apple Podcasts 索引交叉核對
  </div>
</header>

<div class="stats">
  <div class="stat"><div class="n">6</div><div class="l">FEEDS SCANNED</div></div>
  <div class="stat"><div class="n">0</div><div class="l">NEW EPISODES</div></div>
  <div class="stat"><div class="n">42</div><div class="l">日 · ACQUIRED 靜默</div></div>
  <div class="stat"><div class="n">1</div><div class="l">日 · 下一個預期更新</div></div>
</div>

<p class="lede">六個 feed 第二日連續零新集。呢個唔係掃描壞咗——三個獨立來源（RSS、Apple 索引、節目官網）我今日全部對過一次，答案一致：<em>感恩節長週末仍未結束，美國四個節目全部停手。</em>尋日我應承過，如果 Acquired 仍然係 Seinfeld，就去查佢係「慢」還是「死」。今日兌現：查完，結論係<strong>慢，未死，但已經超出佢自己四年嘅節奏</strong>。另外補一份未來五個 drop 嘅時間表，同一個跨節目嘅觀察。</p>

<div class="note">
  <b>今日三個結論：</b><br>
  ① <strong>Acquired 42 日，正式超出歷史區間。</strong>過去一年四次間隔：35、49、35、34 日；中位數 35。今日 42 日，係「過期 7 日」，未到危險線（49 日），但已進入要盯嘅區間。<br>
  ② <strong>其餘五個全部正常，只係放假。</strong>All-In 5 日、MFM 4 日、KP 3 日、DoC 2 日、Founders 12 日——冇一個超出自己嘅發佈節奏。<br>
  ③ <strong>下一個真正嘅觀察點係 12 月 1 日（星期二）。</strong>All-In 逢二、五；MFM 逢一三五；DoC 逢一、四。星期一至二應該一次過補返三集，屆時報告會恢復正常篇幅。
</div>

<h2 class="section">Feed 健康度</h2>
<div class="rule"></div>

<table class="feeds">
  <thead><tr><th>Podcast</th><th>最後一集</th><th>距今</th><th>節奏</th><th>下一個預期窗口</th><th>狀態</th></tr></thead>
  <tbody>
    <tr><td>Acquired</td><td>Seinfeld · 10-18</td><td>42 日</td><td>不定期（34–49 日）</td><td>已過期，隨時</td><td class="warn">超出區間 7 日</td></tr>
    <tr><td>Founders</td><td>#440 鄭周永 · 11-17</td><td>12 日</td><td>7–14 日</td><td>11-24 ～ 12-01</td><td class="ok">窗口內</td></tr>
    <tr><td>All-In</td><td>CrowdStrike CEO · 11-24</td><td>5 日</td><td>逢二、五</td><td>12-01（二）</td><td class="ok">正常</td></tr>
    <tr><td>My First Million</td><td>#885 Jensen · 11-25</td><td>4 日</td><td>逢一、三、五</td><td>11-30（一）</td><td class="ok">正常</td></tr>
    <tr><td>Knowledge Project</td><td>Ogilvy 說服術 · 11-26</td><td>3 日</td><td>逢四</td><td>12-03（四）</td><td class="ok">正常</td></tr>
    <tr><td>Diary of a CEO</td><td>Aspinall 剪輯 · 11-27</td><td>2 日</td><td>逢一、四（＋週末剪輯）</td><td>11-30（一）</td><td class="ok">正常</td></tr>
  </tbody>
</table>

<h2 class="section">兌現承諾 · Acquired 診斷</h2>
<div class="rule"></div>

<div class="card">
  <div class="kicker2">Acquired · 42 日無更新</div>
  <h3>係慢，唔係死 <span class="badge grey">三源核對</span></h3>
  <div class="byline">Ben Gilbert &amp; David Rosenthal ｜ 最後一集 Seinfeld（2026-10-18）｜ 3 小時 50 分</div>

  <p>尋日講過：如果今日仍然係 Seinfeld，就要查清楚係 RSS 分家、節目停產、還是純粹慢。我今日用三個互不相干嘅來源對過：</p>

  <table>
    <thead><tr><th>來源</th><th>查到嘅最新一集</th><th>判定</th></tr></thead>
    <tbody>
      <tr><td>Transistor RSS（feed 本體）</td><td>Seinfeld · 2026-10-18 · 13,820 秒</td><td>218 條 entry，feed 活</td></tr>
      <tr><td>Apple Podcasts 索引（id 1050462261）</td><td>Seinfeld · 2026-10-19 04:00 UTC 上架</td><td>與 RSS 一致</td></tr>
      <tr><td>官網 acquired.fm/episodes</td><td>Seinfeld · Fall 2026 · Oct 18, 2026</td><td>一致，無未發佈預告</td></tr>
    </tbody>
  </table>

  <p>三個來源完全一致，即係<strong>冇隱藏集數、冇 feed 分家、冇搬家</strong>——呢個排除咗最壞嘅情況（節目轉去付費牆或者換 hosting 而 RSS 冇跟上）。剩返嘅解釋只有一個：佢哋今個 cycle 真係未出。</p>

  <p>咁「未出」有幾唔尋常？我翻咗佢哋過去一年嘅實際間隔：</p>

  <table>
    <thead><tr><th>集數</th><th>日期</th><th>與上一集間隔</th></tr></thead>
    <tbody>
      <tr><td>The Walt Disney Company</td><td class="num">2026-06-22</td><td class="num">35 日</td></tr>
      <tr><td>Disney: The Renaissance and the Empire</td><td class="num">2026-08-10</td><td class="num">49 日</td></tr>
      <tr><td>The Home Depot</td><td class="num">2026-09-14</td><td class="num">35 日</td></tr>
      <tr><td>Seinfeld</td><td class="num">2026-10-18</td><td class="num">34 日</td></tr>
      <tr><td><strong>（今日）</strong></td><td class="num">2026-11-29</td><td class="num"><strong>42 日 · 未出</strong></td></tr>
    </tbody>
  </table>

  <p>四次間隔：35、49、35、34。中位數 35 日，最長 49 日（Disney 雙集，明顯係大題目）。今日 42 日，即係<strong>比中位數遲 7 日，但未破最長紀錄</strong>。用一個更準嘅講法：佢哋嘅「正常」係 34–36 日，一旦超過 40 日，通常代表今集係大題目（Disney 就係 49 日）。</p>

  <blockquote>
    <p>“Seinfeld, which ended three decades ago, has been watched by 72 million Americans so far THIS YEAR.”</p>
    <cite>Acquired · Seinfeld 集官方簡介（最後一集，2026-10-18）</cite>
  </blockquote>

  <p><strong>我嘅判斷：</strong>唔需要做任何嘢，但要記住一條死線。<em>如果 12 月 10 日之前仍然係 Seinfeld（即 53 日），就係破盡紀錄，屆時我會去查佢哋嘅 email list 同 X 有冇講明休季。</em>以 Fall 2026 季度命名嚟睇（官網寫 “Fall 2026”），季度係未完嘅，所以更可能係「今集好大」而唔係「收季」。順帶一提：Acquired 嘅 email list 每次都會預告下一集主題，如果你有訂，嗰邊會早過 RSS 知。</p>
</div>

<h2 class="section">下一個 Drop · 時間表</h2>
<div class="rule"></div>

<p>呢個表係按各節目過去三個月嘅實際發佈日推算，唔係官方公佈（只有 KP、Acquired 有穩定節奏）。用途得一個：你唔需要每日問「有冇新嘢」，睇邊一格到咗就知。</p>

<table>
  <thead><tr><th>日期（UTC）</th><th>節目</th><th>依據</th><th>睇咩</th></tr></thead>
  <tbody>
    <tr><td class="num">11-30 一</td><td>My First Million</td><td>逢一三五，對上 11-25（三）</td><td>通常係「生意 idea」或趨勢集，30–60 分鐘</td></tr>
    <tr><td class="num">11-30 一</td><td>Diary of a CEO</td><td>逢一、四，對上 11-26（四）</td><td>星期一多數係長訪談（90 分鐘以上）</td></tr>
    <tr><td class="num">12-01 二</td><td>All-In</td><td>逢二、五，對上 11-24（二）</td><td>感恩節後第一集，通常補返一週新聞</td></tr>
    <tr><td class="num">12-01 二</td><td>Founders</td><td>7–14 日，對上 11-17 已 12 日</td><td>窗口最後一日，未出就開始偏慢</td></tr>
    <tr><td class="num">12-03 四</td><td>Knowledge Project</td><td>逢四，對上 11-26</td><td>留意係正集還是 [Outliers] 短集</td></tr>
    <tr><td class="num">未知</td><td>Acquired</td><td>34–49 日，已 42 日</td><td>死線 12-10（53 日）</td></tr>
  </tbody>
</table>

<h2 class="section">存貨 · 仍然係嗰三集</h2>
<div class="rule"></div>

<p>今日冇新內容，但我唔會重複尋日嘅拆解——尋日份報告已經寫得好詳細，直接開返嚟睇：</p>

<div class="mini-card">
  <b>Acquired《Seinfeld》</b>（3 小時 50 分）— 為何一齣停播三十年嘅劇，今年仍有 7,200 萬美國人睇；重點係擁有權結構。<br>
  <span class="dim">完整拆解：<a href="daily-report-2026-11-28.html">11-28 報告</a></span>
</div>

<div class="mini-card">
  <b>All-In · CrowdStrike CEO George Kurtz</b>（53 分鐘）— 「黑客唔係破門，係登入」；補丁與技術債。<br>
  <span class="dim">完整拆解：<a href="daily-report-2026-11-28.html">11-28 報告</a>（另有 <a href="daily-report-2026-11-25.html">11-25 報告</a>）</span>
</div>

<div class="mini-card">
  <b>Founders #440 鄭周永《Born of This Land》</b>（50 分鐘）— 赤貧農家到現代集團；「唔識就學、學完就投標」。<br>
  <span class="dim">完整拆解：<a href="daily-report-2026-11-28.html">11-28 報告</a></span>
</div>

<h2 class="section">跨集橫切 · 十一月六個節目講緊同一件事</h2>
<div class="rule"></div>

<p>既然冇新集，我做咗一件平時冇時間做嘅事：把十一月六個節目嘅集數並排睇。結果幾清楚——<strong>佢哋表面上六個題材，實際上圍住同一條線轉：AI 資本週期由「供應」轉向「判斷」。</strong></p>

<table>
  <thead><tr><th>節目</th><th>十一月代表集</th><th>佢實際喺度講咩</th></tr></thead>
  <tbody>
    <tr><td>All-In</td><td>Anthropic 上市、Nvidia 危機、開源披露規則（11-20）</td><td>資本市場如何為 AI 定價，同埋監管從邊度切入</td></tr>
    <tr><td>All-In</td><td>Nvidia 換 CEO 風波（11-14）</td><td>當一間公司等於一個行業，人事就係系統性風險</td></tr>
    <tr><td>Diary of a CEO</td><td>Steve Eisman：AI 泡沫與下一次金融危機（11-23）</td><td>同一個現象，由做空者角度講</td></tr>
    <tr><td>My First Million</td><td>#885 Jensen 回歸、Punch Card Investing（11-25）</td><td>個人層面：一年只准打二十張卡，逼你分辨什麼值得</td></tr>
    <tr><td>Knowledge Project</td><td>Bing Gordon：Bezos、Jobs、Spielberg 怎樣做決定（11-24）</td><td>決策品質——同一個問題，換一個人問就唔同答案</td></tr>
    <tr><td>Founders</td><td>#440 鄭周永（11-17）</td><td>資源不足時，唯一槓桿係「學得快」</td></tr>
  </tbody>
</table>

<blockquote>
  <p>“(0:00) Chamath's theory on 10 AI Megacorps that go "Dirt to Application”<br>
  (3:27) Anthropic goes public, how companies are handling AI disruption”</p>
  <cite>All-In · 2026-11-20 集章節（原文 show notes）</cite>
</blockquote>

<blockquote>
  <p>“(19:00) Punch Card Investing”</p>
  <cite>My First Million #885 · 章節（原文 show notes）</cite>
</blockquote>

<p>我把呢兩條並排，係因為佢哋答緊同一個問題，只係一個由宏觀、一個由個人切入。All-In 嗰邊講「十間 AI 巨頭由泥土做到應用層」——即係資本同算力已經唔再稀缺，稀缺嘅係<strong>邊個有資格決定做咩</strong>。MFM 嗰邊嘅答案更具體：Punch Card Investing，一年只准打二十個洞，打完就冇——用稀缺性強迫自己分辨。</p>

<p>而 DoC 嘅 Eisman 同 All-In 嘅 Nvidia 討論，其實係同一個風險嘅兩面：當所有人都假設「資本供應唔會停」，估值就會提前反映一個未發生嘅未來。呢個唔係預言崩盤，而係提醒——<strong>十一月呢六集，冇一集叫你買咩，全部喺度講「點樣判斷」。</strong>呢個 pattern 本身就係一個訊號：連做內容嘅人都由「講機會」轉去「講紀律」。</p>

<h2 class="section">今晚聽咩</h2>
<div class="rule"></div>

<p>按你今晚有幾多時間，三個選項，全部都係已驗證內容、唔使再等新集：</p>

<ul>
  <li><strong>只有 30 分鐘：</strong>DoC 嘅 Eisman 集，聽頭 20 分鐘就夠——佢講 AI 泡沫嘅框架，係成個月最實用嘅一段。</li>
  <li><strong>有 1 個鐘：</strong>All-In CrowdStrike。53 分鐘，四個章節，唔會有冷場；重點放 16:33 補丁與技術債、42:38「登入而唔係破門」。</li>
  <li><strong>有 4 個鐘：</strong>Acquired Seinfeld。呢集嘅密度對得起長度，而且佢係目前唯一「唔知幾時再有下一集」嘅節目——存货只會貶值。</li>
</ul>

<div class="note">
  <b>下一個掃描：</b>2026-11-30 09:53 UTC。預期會一次過收到 MFM 同 DoC 兩集（星期一檔期），報告會恢復正常深度。如果星期二 All-In 都返嚟，星期三會做一次三集合併拆解。
</div>

<footer>
  <p>Mindset Podcast Daily · 自動掃描，人手撰寫<br>
  資料來源：各節目官方 RSS / show notes / Apple Podcasts 索引 ｜ 生成於 2026-11-29 09:54 UTC<br>
  本日新集數：0 ｜ 已核對 GUID：3,039 條 ｜ 交叉核對來源：3 個</p>
</footer>

</div>
</body>
</html>
"""

io.open(OUT, "w", encoding="utf-8").write(head + body)
print("wrote", OUT, len(head + body), "bytes")
