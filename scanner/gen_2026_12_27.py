#!/usr/bin/env python3
# Build daily-report-2026-12-27.html (quiet-day edition: cadence + supply structure)
import json

BASE = "/root/.openclaw/workspace/mindset-podcasts"
HEAD = open("/tmp/head_december.html").read()
HEAD = HEAD.replace("思維播客日報 · 2026-12-26", "思維播客日報 · 2026-12-27")

BODY = r'''</style>
</head>
<body>
<div class="wrap">

  <header class="top">
    <div class="kicker">Mindset Podcasts · Daily Scan</div>
    <h1>思維播客日報 · 2026-12-27</h1>
    <div class="meta">生成時間：2026-12-27 09:56 UTC · 掃描 6 個 feed · 新集 0 集 · 假期週日</div>
  </header>

  <div class="summary">
    <div class="stat"><div class="num">6/6</div><div class="lbl">Feeds HTTP 200</div></div>
    <div class="stat"><div class="num">0</div><div class="lbl">今日新集</div></div>
    <div class="stat"><div class="num">170</div><div class="lbl">本輪核對 entries</div></div>
    <div class="stat"><div class="num">3071</div><div class="lbl">累計追蹤集數</div></div>
  </div>

  <p class="intro">連續第二日零新集。六個 feed 全部 HTTP 200，抓取 170 條 entries 逐條對 GUID，結果全數已在 <code>state.json</code>——<strong>唔係漏掃，係假期真係無新料</strong>。昨日報告已做過「能動性／主權／意義」三線綜合，今日唔重複，改做一件昨日未做的事：<strong>用 170 條 entries 的發佈時間，倒推六台的產出節奏，並拆解假期週的「內容供應結構」——邊幾台係重播、邊幾台仍有真新集、幾時恢復正常。</strong></p>

  <h3>今日掃描明細</h3>
  <table class="tl">
    <tr><th>節目</th><th>抓取 entries</th><th>最後一集</th><th>發佈</th><th>狀態</th></tr>
    <tr><td>Acquired</td><td class="n">30</td><td>LEGO</td><td class="n">12/06</td><td>HTTP 200 · 無更新（月更節奏內）</td></tr>
    <tr><td>Founders</td><td class="n">30</td><td>The Life of Jesus</td><td class="n">12/24</td><td>HTTP 200 · 無更新（2023 年重播）</td></tr>
    <tr><td>All-In</td><td class="n">30</td><td>Hugging Face CEO: Inside the OpenAI Hack…</td><td class="n">12/24</td><td>HTTP 200 · 無更新</td></tr>
    <tr><td>My First Million</td><td class="n">30</td><td>#895 How to stay dangerous in the AI era</td><td class="n">12/23</td><td>HTTP 200 · 無更新</td></tr>
    <tr><td>Knowledge Project</td><td class="n">20</td><td>Year In Review: The Knowledge Project</td><td class="n">12/17</td><td>HTTP 200 · 無更新（年度精選）</td></tr>
    <tr><td>Diary of a CEO</td><td class="n">30</td><td>Most Replayed Moment: Wes Huff</td><td class="n">12/25</td><td>HTTP 200 · 無更新（熱門片段）</td></tr>
  </table>

  <h3>假期週的內容供應結構：六台最新一集，三台唔係新製作</h3>
  <p>把六台「最新一集」的性質排開，會見到一個昨日報告只隱約提到的模式：<strong>假期週真正的新增長內容，只剩 All-In 與 My First Million 兩個節目。</strong></p>
  <p>Founders 週四（12/24）出的是 2023 年聖誕夜原版的<strong>重播</strong>，官方描述寫得很白：「This episode was originally published on Christmas Eve 2023.」即係話 Senra 對上一個新號碼集數係 12/18 的 #442（Mike Tyson）。DOAC 週五（12/25）出的是 22 分 37 秒的「Most Replayed Moment」剪輯，母集係 2026-03-09 的 Wes Huff 訪談，完整新集要數返 12/24 的兒童心理學家。KP 更早就轉入年度模式：12/17 的 Year In Review 由全年訪談抽段重組，對上一個原創訪談係 12/03 的 Ron Johnson，12/10 與 12/24 兩週均無新集。Acquired 本身就係月更級數，12/06 LEGO 之後無動靜屬正常。</p>
  <p>换句话说：六台之中三台用「重播／精選／熱門片段」填假期檔，兩台維持真新集（All-In 12/24 的 Clément Delangue 專訪、MFM 12/23 的 #895），一台按自身長週期沉默。<strong>這解釋了為何 12/25 之後掃描連續靜默：不是產能出問題，是排期設計。</strong></p>
  <blockquote>“We’re revisiting the best advice and lessons from this year to guide your thinking in 2027.”<cite>The Knowledge Project · Year In Review（2026-12-17，官方描述）</cite></blockquote>
  <blockquote>“This episode was originally published on Christmas Eve 2023.”<cite>Founders · The Life of Jesus（2026-12-24 重播，官方描述）</cite></blockquote>

  <h3>六台節奏數據（用 170 條 entries 倒推）</h3>
  <table class="tl">
    <tr><th>節目</th><th>樣本</th><th>最常見發佈日</th><th>中位間隔</th><th>最後一集</th><th>距今</th><th>下一集預估</th></tr>
    <tr><td>Acquired</td><td class="n">30</td><td>週日 21/30</td><td class="n">約 35 日</td><td class="n">12/06</td><td class="n">21 日</td><td>2027-01 上旬（≈1/10）</td></tr>
    <tr><td>Founders</td><td class="n">30</td><td>週四／週五</td><td class="n">8 日</td><td class="n">12/24</td><td class="n">3 日</td><td>12/29–01/01</td></tr>
    <tr><td>All-In</td><td class="n">30</td><td>週六 9、週三 5</td><td class="n">4 日</td><td class="n">12/24</td><td class="n">3 日</td><td>12/28–12/31</td></tr>
    <tr><td>My First Million</td><td class="n">30</td><td>週一／週三 各 11</td><td class="n">2 日</td><td class="n">12/23</td><td class="n">4 日</td><td>12/28（一）／12/30（三）</td></tr>
    <tr><td>Knowledge Project</td><td class="n">20</td><td>週四 19/20</td><td class="n">7 日</td><td class="n">12/17</td><td class="n">10 日</td><td>12/31（四）</td></tr>
    <tr><td>Diary of a CEO</td><td class="n">30</td><td>週五／週一／週四</td><td class="n">3 日</td><td class="n">12/25</td><td class="n">2 日</td><td>12/28（一）</td></tr>
  </table>

  <p><strong>節奏指紋：</strong>KP 係最「守時」的一台——近 20 條中有 19 條落在星期四，間隔固定 7 或 14 日；MFM 最密，近 30 條幾乎每 2 – 3 日一集（一／三／五雙週穿插）；All-In 以週六為主場、週三補位，但本週四（12/24）出了一集，屬節日挪動；Founders 的 8 日中位數反映「通常每週一集、偶爾兩週」；DOAC 一／四／五三連發，密度等同隔日；Acquired 21/30 在週日，但實際間隔由 35 至 49 日，屬「月更 + 大片」模式。</p>
  <p>用中位間隔往前推：<strong>最可能先恢復的是 12/28（週一）的 MFM 與 DOAC</strong>，跟住 12/31（週四）的 KP，All-In 大概率在 12/28–12/31 之間，Founders 要等 12/29–01/01 的新號碼集，Acquired 最快要 1 月。換句話說，<strong>12/28 早上這一輪掃描，係假期後第一次「真更新」壓力測試</strong>——如果 MFM 與 DOAC 同日出手，下期報告會一下子多兩集要深拆。</p>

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
    <div class="ep-sub">最後一集發佈：2026-12-06 19:09 PST（12/07 03:09 UTC）· 4 小時 01 分 · <a href="https://jmoksz.github.io/mindset-podcasts/daily-report-2026-12-07.html">12/07 完整拆解</a></div>
    <div class="one-line">LEGO 賣的不是積木，而是一套可以不斷加蓋的系統；它差點死於忘記這件事，又靠回到積木活回來。</div>
    <ul class="depth">
      <li><strong>本輪狀態：</strong>距最後一集 21 日，仍在 35–49 日的月更區間內，無異常。</li>
      <li><strong>節奏：</strong>30 條中 21 條落週日；下一集預估 2027-01 上旬（以 12/06 + 35 日計，約 1/10）。</li>
      <li><strong>未聽先讀：</strong>90 年歷史、系統效應、過度擴張、IP 槓桿、二級市場定價、Adults Welcome 六段，見 12/07 報告。</li>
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
    <div class="ep-sub">最後一集發佈：2026-12-24 16:52 UTC · 34 分 24 秒 · 聖誕重播（原版 2023-12-24）· <a href="https://jmoksz.github.io/mindset-podcasts/daily-report-2026-12-25.html">12/25 完整拆解</a></div>
    <div class="one-line">Senra 用 34 分鐘講一本 200 頁傳記，抽出一個創辦人原型：最強的不是奇蹟，而是招募、眼神、決斷，同一套濃縮成兩個字——Be kind。</div>
    <ul class="depth">
      <li><strong>本輪狀態：</strong>12/24 為 2023 年原版重播，官方描述明言 originally published on Christmas Eve 2023；對上一個新號碼集係 12/18 #442 Mike Tyson。</li>
      <li><strong>性格清單可照抄：</strong>observant、detail oriented、intense eye contact、confident、decisive、charismatic、gifted communicator。</li>
      <li><strong>招募先於一切：</strong>「起任何新事物，最重要一步係招募願意幫你完成使命的人。」</li>
      <li><strong>訊息設計：</strong>愛你的敵人、轉過另一邊臉、不要論斷、寬恕——全部係短、可記、可轉述的 imperative。</li>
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
      <li><strong>本輪狀態：</strong>12/24 為真新集（假期週僅兩台之一）；章節由 Open Source vs. Frontier Models 到 Physical Robotics，全長 45 分鐘。</li>
      <li><strong>規模：</strong>2,000 萬 AI 開發者、300 萬個模型、100 萬個 dataset；99% 開發者做專門細模型，唔係前沿大模型。</li>
      <li><strong>經濟學：</strong>開放模型落後前沿 2–5 個月，但成本約六分之一；翻譯、搜尋等任務已領先。</li>
      <li><strong>攻擊事件：</strong>7 月 14 日 agent 驅動攻擊，數日內約 17,000 個不同動作；靠開放模型防禦成功，因為封閉模型的 API 安全過濾限制咗防禦方。</li>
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
      <li><strong>本輪狀態：</strong>12/23 為真新集；距今日 4 日，超出一貫 2–3 日間隔，屬假期跳過（12/25 應出未出），下一個窗口 12/28。</li>
      <li><strong>三個越級實習生：</strong>Windows 接龍（約 10 億部電腦）、Kellogg's Apple Jacks、Werner Forssmann 自插導管拿諾貝爾獎。</li>
      <li><strong>五層人才金字塔：</strong>L1 冇用 → L2 task monkey → L3 problem solver → L4 systems thinker（價值 L3 的 3–10 倍）→ L5 superstar；公司上限由 L5 數目決定。</li>
      <li><strong>最無聊但最賺錢：</strong>Mostly Metrics 年營收 15 萬（2023）→ 550 萬美元，團隊 1–3 人；創辦人自述成功率只有 30%。</li>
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
    <div class="ep-sub">最後一集發佈：2026-12-17 10:55 UTC · 8 段剪輯 · <a href="https://jmoksz.github.io/mindset-podcasts/daily-report-2026-12-18.html">12/18 完整拆解</a></div>
    <div class="one-line">四個嘉賓、四條規則——兩分鐘法則、速度文化、財富方程式、AI 議會；同一動作：把臨場判斷換成已設計嘅系統。</div>
    <ul class="depth">
      <li><strong>本輪狀態：</strong>12/17 為年度精選（官方：revisiting the best advice… to guide your thinking in 2027）；12/10、12/24 兩週未出新集。</li>
      <li><strong>節奏指紋：</strong>近 20 條 19 條落星期四，間隔固定 7 或 14 日——六台中最守時；下一集最可能 12/31（四）。</li>
      <li><strong>八段剪輯：</strong>習慣形成與身份、How to Impress Elon Musk、腸道迷思、Opendoor 翻轉、日常卓越、無推銷銷售、投資策略、用 AI agents 壓力測試決策。</li>
      <li><strong>跨集呼應：</strong>與 MFM #895 的 L4 systems thinker 同一結構——令問題離開你注意力都保持解決。</li>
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
      <li><strong>本輪狀態：</strong>12/25 為熱門片段剪輯（官方描述起句即問：Are we about to face a crisis of meaning that no one is prepared for?）；完整新集對上為 12/24 兒童心理學家。</li>
      <li><strong>模擬理論的限制：</strong>解釋機制 ≠ 解釋意義；把一切歸因於「上游有人寫程式」只係把問題推後一層。</li>
      <li><strong>意義真空：</strong>新無神論拆解信仰有力、建設替代品無力，留低一代人的共同體、儀式與目的感缺口，AI 正好填補。</li>
      <li><strong>人是被設計去崇拜的：</strong>問題唔係「會唔會崇拜 AI」，而是「唔給佢值得的對象，佢就自己造一個」。</li>
    </ul>
  </section>

  <h3>下週觀察清單（掃描器會自動接力）</h3>
  <ul class="depth">
    <li><strong>12/28（一）：</strong>MFM 與 DOAC 同時到期。MFM 若出 #896，優先聽「人才密度／AI 時代能動性」有沒有續集；DOAC 週一檔通常是完整訪談，值得預留時間。</li>
    <li><strong>12/31（四）：</strong>KP 若按週四節奏，會是元旦前最後一集；All-In 亦可能在此前後補週六場。除夕特輯大概率是年度預測／回顧，可與 KP 12/17 的年度精選並讀。</li>
    <li><strong>01/01 前後：</strong>Founders 下一個新號碼集（#443），若有，很可能是創辦人傳記長集；Acquired 則要等 1 月上旬 LEGO 之後的下一部大片。</li>
    <li><strong>驗證點：</strong>如果 12/28 之後仍全線靜默超過 3 日，就唔再係假期因素，需要檢查 feed 或節目排期——呢個係下期報告會明確標示的判斷線。</li>
  </ul>

  <p class="intro" style="margin-top:22px;">一句總結：<strong>今日無新集，但節奏圖已經畫好。</strong>假期週的供應結構係「三台重播、兩台真新、一台月更」；按數據，12/28 與 12/31 係兩個復更節點。掃描器每日 09:53 UTC 自動跑，有新集即拆。</p>

  <div class="footer">
    報告由 Vee Mok 自動生成 · 資料來源：6 個官方 RSS feed（全部 HTTP 200，共 170 條 entries）＋ 官方描述<br>
    今日新集：0；掃描器 <code>scanner/scan_2026_12_27.py</code>；state.json 已更新 lastScan · 2026-12-27 09:56 UTC<br>
    <a href="https://jmoksz.github.io/mindset-podcasts/">mindset-podcasts 首頁</a> · 前一日 <a href="https://jmoksz.github.io/mindset-podcasts/daily-report-2026-12-26.html">2026-12-26 報告</a>
  </div>

</div>
</body>
</html>
'''

open(f"{BASE}/daily-report-2026-12-27.html", "w").write(HEAD + BODY)
print("written", len(HEAD) + len(BODY))
