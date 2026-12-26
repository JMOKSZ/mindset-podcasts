#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, re, datetime

BASE = "/root/.openclaw/workspace/mindset-podcasts"
now = datetime.datetime.now(datetime.timezone.utc)
gen = now.strftime("%Y-%m-%d %H:%M UTC")
date = "2026-12-26"

prev = open(f"{BASE}/daily-report-2026-12-25.html").read()
style = prev[prev.find("<style>"):prev.find("</style>")+8]

state = json.load(open(f"{BASE}/scanner/state.json"))
total = sum(len(v) for v in state["scannedEpisodes"].values())

html = f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>思維播客日報 · {date}</title>
{style}
</head>
<body>
<div class="wrap">

  <header class="top">
    <div class="kicker">Mindset Podcasts · Daily Scan</div>
    <h1>思維播客日報 · {date}</h1>
    <div class="meta">生成時間：{gen} · 掃描 6 個 feed · 新集 0 集 · 聖誕翌日靜默</div>
  </header>

  <div class="summary">
    <div class="stat"><div class="num">6/6</div><div class="lbl">Feeds HTTP 200</div></div>
    <div class="stat"><div class="num">0</div><div class="lbl">今日新集</div></div>
    <div class="stat"><div class="num">6</div><div class="lbl">節目靜默</div></div>
    <div class="stat"><div class="num">{total}</div><div class="lbl">累計追蹤集數</div></div>
  </div>

  <p class="intro">聖誕翌日（星期六），六個 feed 全部 HTTP 200，<strong>零新集數</strong>。最新一批（KP 12/17、MFM 12/23、All-In 12/24、Founders 12/24、DOAC 12/25）全部已在 state.json 的 GUID 名單內——今日係真正無新料，唔係漏掃。所以本報告唔硬湊新聞，改做兩件事：<strong>一，把本週五集排成三條主線（能動性、主權、意義），方便一次過吸收；二，完整狀態板＋下週節奏預測。</strong>逐集深拆仍留在各自日期報告，連結在卡內。</p>

  <h3>今日掃描明細</h3>
  <table class="tl">
    <tr><th>節目</th><th>抓取 entries</th><th>最後一集</th><th>發佈</th><th>狀態</th></tr>
    <tr><td>Acquired</td><td class="n">30</td><td>LEGO</td><td class="n">12/06</td><td>HTTP 200 · 無更新</td></tr>
    <tr><td>Founders</td><td class="n">30</td><td>The Life of Jesus</td><td class="n">12/24</td><td>HTTP 200 · 無更新（重播）</td></tr>
    <tr><td>All-In</td><td class="n">30</td><td>Hugging Face CEO: Inside the OpenAI Hack…</td><td class="n">12/24</td><td>HTTP 200 · 無更新</td></tr>
    <tr><td>My First Million</td><td class="n">30</td><td>#895 How to stay dangerous in the AI era</td><td class="n">12/23</td><td>HTTP 200 · 無更新</td></tr>
    <tr><td>Knowledge Project</td><td class="n">20</td><td>Year In Review: The Knowledge Project</td><td class="n">12/17</td><td>HTTP 200 · 無更新</td></tr>
    <tr><td>Diary of a CEO</td><td class="n">30</td><td>Most Replayed Moment: Wes Huff</td><td class="n">12/25</td><td>HTTP 200 · 無更新（剪輯）</td></tr>
  </table>

  <h3>本週五集，其實係同一條線的三段</h3>
  <p>把 12/23–12/25 的五集並排，會見到一個少見的巧合：三個節目（MFM、Founders、DOAC）講<strong>同一個人的能力點樣形成</strong>；另外三個（All-In、MFM、KP）講<strong>同一種能力點樣留在自己手上</strong>；而最後 DOAC 與 Founders 又把問題推高一層：<strong>有能力之後，為咩而做</strong>。以下三條主線，每條都附原文引用與可操作結論。</p>

  <div class="theme">
    <div class="num">主線 01 · 能動性</div>
    <h2>Agency 唔係性格，係可以設計出來的</h2>
    <p>MFM #895 開場用三個「越級實習生」定調：Windows 接龍本來係實習生 project，最後裝喺約 10 億部電腦；Kellogg's 實習生發明 Apple Jacks；Werner Forssmann 做實習時自己插導管入心臟，被醫界排斥多年後拿諾貝爾獎。三件事共同點：<strong>冇人叫佢做，佢自己做，而且做嘅事遠超人工。</strong>Shaan 請人睇三樣：肯刮芝士（做污糟嘢）、自由嘅腦（睇到別人忽略的問題）、figure-it-out-ness（自己搵到答案）。</p>
    <p>Founders 的耶穌集給咗同一件事的「由零到一」版本：<strong>起任何新事物，最重要一步係招募</strong>；而耶穌教人改變自己、以身作則、鼓勵模仿。Dr. Becky 則由童年講起：父母唔應該替孩子優化快樂，要幫佢哋 <em>get good at struggling</em>；孩子嘅壞行為，係感受大過應付感受嘅技能。三集拼埋，結論係：<strong>能動性係肌肉，要在「有人接住」同「自己接住」之間慢慢練出來。</strong></p>
    <blockquote>“The most important step when starting anything new is recruiting the people who are going to help you on your mission.”<cite>Founders · The Life of Jesus（12/24）</cite></blockquote>
    <blockquote>“The company that you will have will always be a byproduct of how many level fives you have in your company.”<cite>My First Million #895 · Shaan Puri（12/23）</cite></blockquote>
    <blockquote>“If their dysregulation is met with our regulation, that starts to get absorbed.”<cite>The Diary of a CEO · Dr. Becky Kennedy（12/24）</cite></blockquote>
    <p><strong>可操作：</strong>招聘時把「唔使等人叫」寫成可觀察的行為（有冇自己開過 project、有冇越級修過問題）；管理時用 L1–L5 分層，唔好把 L5 當 L3 用；教養時留低「失望長椅」的時間，唔好即刻抱去快樂長椅。</p>
  </div>

  <div class="theme">
    <div class="num">主線 02 · 主權</div>
    <h2>租最舒服，但議價權留喺對方手上</h2>
    <p>All-In 的 Hugging Face 專訪把 AI 競爭講成主權問題：平台上 2,000 萬開發者、300 萬個模型、100 萬個 dataset；99% 開發者起嘅係搜尋、翻譯、天氣等專門細模型，唔係前沿大模型。開放模型在通用能力上落後前沿 2–5 個月，但成本約為六分之一——「足夠好 + 平 6 倍」對多數企業更有戰略價值。7 月 14 日的攻擊係 agent 驅動（幾日內約 17,000 個不同動作），最諷刺係佢哋靠<strong>開放模型</strong>成功防禦，因為高階封閉模型的 API 安全過濾反過來限制咗防禦方。</p>
    <p>MFM 的人才金字塔係同一結構的組織版：L4 systems thinker 建立人＋流程，令問題離開你注意力都保持解決；L5 superstar 自己識揀應該做乜。Mostly Metrics 用 1–3 人做到年營收 550 萬美元（2023 年第一年 15 萬），證明「細團隊 × 高密度」可以打贏人海。KP 年度精選則把同一件事變成 rule：兩分鐘法則、速度文化、財富方程式、AI 議會——<strong>同一個動作：把臨場判斷換成已設計嘅系統。</strong></p>
    <blockquote>“Companies that learn to create AI themselves, rather than renting it from cutting-edge technology developers, will be in a better position to create the same differentiated value.”<cite>All-In · Clément Delangue（12/24）</cite></blockquote>
    <blockquote>“To me, this is one of the most anti-competitive things I have ever heard. It's like Microsoft, at the time of the PC, would have said: you cannot use our PCs to build other PCs or operating systems.”<cite>All-In · Clément Delangue（12/24）</cite></blockquote>
    <p><strong>可操作：</strong>列一份「租用依賴清單」——模型、雲、分發、身份、關鍵供應商——每項問一句：如果對方明天加價或停供，我幾時可以切換？把所有「只有一個人識做」的流程寫成文件或系統，系統才是主權的載體。</p>
  </div>

  <div class="theme">
    <div class="num">主線 03 · 意義</div>
    <h2>AI 最大嘅威脅，唔係大家驚嗰個</h2>
    <p>DOAC 把 Wes Huff 訪談入面最多人重看的一段抽出（22 分 37 秒）：模擬理論解唔到最大嘅問題、令無數男人覺得自己一文不值的謊言、同 AI 真正嘅威脅<strong>唔係大家驚嗰個</strong>。母集章節顯示呢段緊貼「Religion vs. A.I.」「Why Young People… Crisis of Meaning」「A Message for Anyone Feeling Lost or Without Purpose」——即係：AI、意義危機、無目的感係同一段對話的三條線。佢嘅論點係：新無神論拆解信仰很有力，建設替代品很弱，留低一個意義真空，而 AI 正好填補，因為便宜、即時、永不疲倦；人係「被設計去崇拜」的動物，唔係會唔會崇拜，而是崇拜邊個對象。</p>
    <p>Founders 的耶穌集剛好提供另一面：整套教學壓縮成兩個字 <em>Be kind</em>；把「對某一個人的偶發同情」升級成「愛全人類」的 scalable 制度；而耶穌「先改變自己、以身作則、鼓勵模仿」。<strong>主權解決「做得到」，能動性解決「邊個做」，但兩者都唔解決「為咩做」。</strong>呢條線可能係下週最值得留意的主題：AI 年代，內容與意義的生產成本趨零，稀缺的是「可轉述、可示範、可共同承擔」的意義。</p>
    <blockquote>“In this moment, Wesley explains why simulation theory might not solve the biggest question of all, reveals the lie that leaves so many men feeling worthless, and why he believes the greatest threat from AI isn't the one most people are worried about.”<cite>The Diary of a CEO · Wes Huff（12/25，官方描述）</cite></blockquote>
    <blockquote>“A summary of Jesus's teaching in two words: Be kind.”<cite>Founders · The Life of Jesus（12/24）</cite></blockquote>
    <p><strong>可操作：</strong>如果你用 AI 做內容或產品，先問「我幫人省咗時間之後，佢用嗰啲時間做咩？」；如果答案係「更多資訊」，你只係加了噪音。第二，任何 value proposition 試試壓縮成兩個字或一句 imperative；壓唔到，通常係因為你自己未想清楚。</p>
  </div>

  <h3>六台狀態（最近無更新 · 最後已知劇集）</h3>

  <!-- Acquired -->
  <section class="pod">
    <div class="pod-head">
      <div>
        <div class="pod-name">Acquired</div>
        <div class="pod-host">Host: Ben Gilbert &amp; David Rosenthal · 最後已知：LEGO</div>
      </div>
      <span class="badge quiet">最近無更新</span>
    </div>
    <h2 class="ep-title">LEGO</h2>
    <div class="ep-sub">最後一集發佈：2026-12-06 19:09 PST（12/07 03:09 UTC）· 長度 4 小時 01 分 · <a href="https://jmoksz.github.io/mindset-podcasts/daily-report-2026-12-07.html">12/07 完整拆解</a></div>
    <div class="one-line">LEGO 賣的不是積木，而是一套可以不斷加蓋的系統；它差點死於忘記這件事，又靠回到積木活回來。</div>
    <ul class="depth">
      <li>四年一集的節奏：上一集 Seinfeld 10/18，LEGO 12/06。下一集預計 2027 年 1 月，靜默屬正常。</li>
      <li>完整拆解涵蓋 90 年歷史、系統效應、過度擴張、IP 槓桿、二級市場定價、Adults Welcome，見 12/07 報告。</li>
      <li>收聽提示：4 小時長度適合分段聽；先聽「差點死於忘記自己賣咩」那一段，再補史前史。</li>
    </ul>
  </section>

  <!-- Founders -->
  <section class="pod">
    <div class="pod-head">
      <div>
        <div class="pod-name">Founders</div>
        <div class="pod-host">Host: David Senra · 最後已知：Paul Johnson《Jesus》</div>
      </div>
      <span class="badge quiet">最近無更新</span>
    </div>
    <h2 class="ep-title">The Life of Jesus</h2>
    <div class="ep-sub">最後一集發佈：2026-12-24 16:52 UTC · 34 分 24 秒 · 聖誕重播（原版 #332，2023-12-24）· <a href="https://jmoksz.github.io/mindset-podcasts/daily-report-2026-12-25.html">12/25 完整拆解</a></div>
    <div class="one-line">Senra 用 34 分鐘講一本 200 頁傳記，抽出一個創辦人原型：最強的不是奇蹟，而是招募、眼神、決斷，同一套濃縮成兩個字的教學——Be kind。</div>
    <ul class="depth">
      <li><strong>性格清單可照抄：</strong>observant、detail oriented、intense eye contact、confident、decisive、charismatic、gifted communicator。</li>
      <li><strong>招募先於一切：</strong>「起任何新事物，最重要一步係招募願意幫你完成使命的人。」</li>
      <li><strong>訊息設計：</strong>愛你的敵人、轉過另一邊臉、不要論斷、寬恕——全部係 imperative，短、可記、可轉述。</li>
      <li><strong>「新十誡」：</strong>由個人品格到世界觀、行為、認知、權力邊界，順序本身就是一份 operating principles 模板。</li>
    </ul>
  </section>

  <!-- All-In -->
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
    <div class="one-line">Hugging Face 以超過 100 億美元賣畀 Nvidia，同時成為開放權重對抗封閉前沿模型的前線：一邊被 AI agent 攻擊，一邊被遊說集團阻止收購。</div>
    <ul class="depth">
      <li><strong>規模：</strong>2,000 萬 AI 開發者、300 萬個模型、100 萬個 dataset；99% 開發者做的是專門細模型，不是前沿大模型。</li>
      <li><strong>經濟學：</strong>開放模型落後前沿 2–5 個月，但成本約六分之一；翻譯、搜尋等任務已領先。</li>
      <li><strong>攻擊事件：</strong>7 月 14 日 agent 驅動攻擊，數日內約 17,000 個不同動作；靠開放模型防禦成功，因為封閉模型的 API 安全過濾限制咗防禦方。</li>
      <li><strong>收購戰：</strong>Nvidia &gt;100 億美元收購未完成，華盛頓遊說壓力；Delangue 形容阻止使用開放模型係「最反競爭的事」。</li>
    </ul>
  </section>

  <!-- MFM -->
  <section class="pod">
    <div class="pod-head">
      <div>
        <div class="pod-name">My First Million</div>
        <div class="pod-host">Host: Sam Parr &amp; Shaan Puri · 最後已知 #895</div>
      </div>
      <span class="badge quiet">最近無更新</span>
    </div>
    <h2 class="ep-title">#895 How to stay dangerous in the AI era</h2>
    <div class="ep-sub">最後一集發佈：2026-12-23 12:33 UTC · 約 1 小時 · <a href="https://jmoksz.github.io/mindset-podcasts/daily-report-2026-12-24.html">12/24 完整拆解</a></div>
    <div class="one-line">AI 令知識同執行變平，真正拉開差距嘅係「高能動性」：唔使等人叫、肯做污糟嘢、自己搵到問題嘅人。</div>
    <ul class="depth">
      <li><strong>三個越級實習生：</strong>Windows 接龍（約 10 億部電腦／年）、Kellogg's Apple Jacks、Werner Forssmann 自插導管拿諾貝爾獎。</li>
      <li><strong>五層人才金字塔：</strong>L1 冇用 → L2 task monkey → L3 problem solver → L4 systems thinker（價值 L3 的 3–10 倍）→ L5 superstar；公司上限由 L5 數目決定。</li>
      <li><strong>最無聊但最賺錢：</strong>Mostly Metrics 年營收 15 萬（2023）→ 550 萬美元，團隊 1–3 人；創辦人自述成功率只有 30%。</li>
      <li><strong>AI 的開放迴圈：</strong>未完成任務霸住工作記憶（1920 年代侍應研究）；AI 令你可以同時開十倍 project，所以要刻意 closure。</li>
    </ul>
  </section>

  <!-- Knowledge Project -->
  <section class="pod">
    <div class="pod-head">
      <div>
        <div class="pod-name">The Knowledge Project</div>
        <div class="pod-host">Host: Shane Parrish · 最後已知：年度精選</div>
      </div>
      <span class="badge quiet">最近無更新</span>
    </div>
    <h2 class="ep-title">Year In Review: The Knowledge Project</h2>
    <div class="ep-sub">最後一集發佈：2026-12-17 10:55 UTC · 每週四更新 · <a href="https://jmoksz.github.io/mindset-podcasts/daily-report-2026-12-18.html">12/18 完整拆解</a></div>
    <div class="one-line">四個嘉賓、四條規則——兩分鐘法則、速度文化、財富方程式、AI 議會；同一動作：把臨場判斷換成已設計嘅系統。</div>
    <ul class="depth">
      <li>年度回顧把全年訪談濃縮成可背誦的規則，而非金句合集——每條規則都指向一個可執行的默認動作。</li>
      <li>與 MFM #895 的 L4 systems thinker 呼應：系統思維的價值在於令問題離開你注意力都保持解決。</li>
      <li>12/24 未出集（節日週），下一集若按週四節奏約 12/31。</li>
    </ul>
  </section>

  <!-- DOAC -->
  <section class="pod">
    <div class="pod-head">
      <div>
        <div class="pod-name">The Diary of a CEO</div>
        <div class="pod-host">Host: Steven Bartlett · 嘉賓：Wesley Huff</div>
      </div>
      <span class="badge quiet">最近無更新</span>
    </div>
    <h2 class="ep-title">Most Replayed Moment: How Will AI Influence Religion and Purpose? Wes Huff</h2>
    <div class="ep-sub">最後一集發佈：2026-12-25 06:00 UTC · 22 分 37 秒 · 剪自 2026-03-09 完整訪談 · <a href="https://jmoksz.github.io/mindset-podcasts/daily-report-2026-12-25.html">12/25 完整拆解</a></div>
    <div class="one-line">AI 真正嘅威脅唔係大家驚嗰個；模擬理論解唔到最大嘅問題；而令無數男人覺得自己一文不值嘅，係一個謊言。</div>
    <ul class="depth">
      <li><strong>模擬理論的限制：</strong>解釋機制 ≠ 解釋意義；把一切歸因於「上游有人寫程式」只係把問題推後一層。</li>
      <li><strong>意義真空：</strong>新無神論拆解信仰有力、建設替代品無力，留低一代人的共同體、儀式與目的感缺口，AI 正好填補。</li>
      <li><strong>人被設計去崇拜：</strong>問題唔係「會唔會崇拜 AI」，而是「唔給佢值得的對象，佢就自己造一個」。</li>
      <li><strong>苦難問題：</strong>Huff 唔迴避；童年癱瘓經歷令佢係當事人，唔係純理論家（母集章節「From Paralyzed Child to Apologist」）。</li>
    </ul>
  </section>

  <h3>下週節奏預測（按過往更新時間）</h3>
  <table class="tl">
    <tr><th>節目</th><th>過往節奏</th><th>下一集最可能</th><th>優先度</th></tr>
    <tr><td>My First Million</td><td>週一／三／五</td><td class="n">12/28（一）</td><td>高</td></tr>
    <tr><td>Diary of a CEO</td><td>週一／四／五</td><td class="n">12/28（一）</td><td>高</td></tr>
    <tr><td>Knowledge Project</td><td>每週四</td><td class="n">12/31（四）</td><td>中高</td></tr>
    <tr><td>All-In</td><td>本週四（12/24）</td><td class="n">12/31（四）前後</td><td>中高</td></tr>
    <tr><td>Founders</td><td>週五／六</td><td class="n">12/25 已出，下一集約 1/1</td><td>中</td></tr>
    <tr><td>Acquired</td><td>月更級別</td><td class="n">2027 年 1 月</td><td>低</td></tr>
  </table>

  <p class="intro" style="margin-top:22px;">下週最值得留意：除夕週的「年終／新年」特輯通常會集中講<strong>年度回顧、預測與目標設定</strong>；如果 DOAC 或 KP 出年度精選，會同今日主線 03（意義）直接接上。掃描器每日 09:53 UTC 自動跑，有新集即拆。</p>

  <div class="footer">
    報告由 Vee Mok 自動生成 · 資料來源：6 個官方 RSS feed（全部 HTTP 200）＋ 已存檔逐字稿／官方描述<br>
    今日新集：0；掃描器 <code>scanner/scan_2026_12_26.py</code>；state.json 已更新 lastScan · {gen}<br>
    <a href="https://jmoksz.github.io/mindset-podcasts/">mindset-podcasts 首頁</a> · 前一日 <a href="https://jmoksz.github.io/mindset-podcasts/daily-report-2026-12-25.html">2026-12-25 報告</a>
  </div>

</div>
</body>
</html>
"""

open(f"{BASE}/daily-report-{date}.html","w").write(html)
print("wrote", len(html), "bytes")

state["lastScan"] = now.strftime("%Y-%m-%dT%H:%M:%SZ")
state["lastRun"] = state["lastScan"]
state["lastReport"] = f"daily-report-{date}.html"
state["lastScanResult"] = {"date": date, "new": 0, "podcasts": 6, "noUpdate": 6, "episodes": []}
state["lastScanNote"] = "2026-12-26: 0 new. All 6 feeds HTTP 200; 30/20 recent entries all in state. Latest: Acquired LEGO 12/06; Founders The Life of Jesus 12/24; All-In Hugging Face CEO 12/24; MFM #895 12/23; KP Year In Review 12/17; DOAC Wes Huff 12/25. Quiet Christmas-week Saturday, no gaps."
json.dump(state, open(f"{BASE}/scanner/state.json","w"), ensure_ascii=False)
print("state updated", state["lastScan"], "total", total)
