#!/usr/bin/env python3
# Build daily-report-2026-12-29.html — 1 new episode (MFM #896 · Jesse Itzler)
import io

BASE = "/root/.openclaw/workspace/mindset-podcasts"
HEAD = open("/tmp/head_december.html").read()
HEAD = HEAD.replace("思維播客日報 · 2026-12-26", "思維播客日報 · 2026-12-29")

BODY = r'''</style>
</head>
<body>
<div class="wrap">

  <header class="top">
    <div class="kicker">Mindset Podcasts · Daily Scan</div>
    <h1>思維播客日報 · 2026-12-29</h1>
    <div class="meta">生成時間：2026-12-29 09:53 UTC · 掃描 6 個 feed · 新集 1 集 · 假期週第二天</div>
  </header>

  <div class="summary">
    <div class="stat"><div class="num">6/6</div><div class="lbl">Feeds HTTP 200</div></div>
    <div class="stat"><div class="num">1</div><div class="lbl">今日新集</div></div>
    <div class="stat"><div class="num">170</div><div class="lbl">本輪核對 entries</div></div>
    <div class="stat"><div class="num">3073</div><div class="lbl">累計追蹤集數</div></div>
  </div>

  <p class="intro">假期週第二日，局面同昨日預測一樣：<strong>MFM 中午補上 #896（Jesse Itzler），DOAC 昨日已出，其餘四個 feed 繼續沉默。</strong>呢集題目係「我認識嘅最快樂嘅億萬富翁，教我佢點樣計劃一年」——表面係年度規劃，實際上係一份完整的「人生設計作業系統」：一件 Misogi、兩個學期、一日當兩日、一份要減唔係要加的清單、一個年度字「energy」，最後用 29,029 呎嘅 Everest 數去驗收。今日只有一集，所以整份報告就當係一次工作坊咁拆。</p>

  <h3>今日掃描明細</h3>
  <table class="tl">
    <tr><th>節目</th><th>抓取 entries</th><th>最後一集</th><th>發佈</th><th>狀態</th></tr>
    <tr><td>Acquired</td><td class="n">30</td><td>LEGO</td><td class="n">12/06</td><td>HTTP 200 · 無更新（月更節奏內）</td></tr>
    <tr><td>Founders</td><td class="n">30</td><td>The Life of Jesus</td><td class="n">12/24</td><td>HTTP 200 · 無更新（2023 重播）</td></tr>
    <tr><td>All-In</td><td class="n">30</td><td>Hugging Face CEO: Inside the OpenAI Hack…</td><td class="n">12/24</td><td>HTTP 200 · 無更新（仍在 12/28–12/31 窗口）</td></tr>
    <tr><td>My First Million</td><td class="n">30</td><td>#896 · The happiest billionaire I know…</td><td class="n">12/28</td><td><strong>新集</strong> · HTTP 200</td></tr>
    <tr><td>Knowledge Project</td><td class="n">20</td><td>Year In Review: The Knowledge Project</td><td class="n">12/17</td><td>HTTP 200 · 無更新（預估 12/31 四）</td></tr>
    <tr><td>Diary of a CEO</td><td class="n">30</td><td>Dopamine Detox: How To Fix Your Dopamine in 30 Days</td><td class="n">12/28</td><td>HTTP 200 · 昨日已出（無新）</td></tr>
  </table>

  <!-- ===================== MFM ===================== -->
  <section class="pod">
    <div class="pod-head">
      <div>
        <div class="pod-name">My First Million</div>
        <div class="pod-host">Host: Shaan Puri（Sam Parr 缺席）· 嘉賓：Jesse Itzler · 67 分 24 秒</div>
      </div>
      <span class="badge">今日新集</span>
    </div>

    <h2 class="ep-title">The happiest billionaire I know showed me how he plans his year</h2>
    <div class="ep-sub">Episode 896 · 發佈 2026-12-28 13:30 UTC · 時長 1:07:24（4,044 秒）· 20 個章節時間碼 · <a href="https://www.youtube.com/watch?v=_GflnIBL--4">YouTube</a> · <a href="https://mfmpod.com/podcast">mfmpod.com</a></div>

    <div class="one-line">Jesse Itzler 的年度規劃唔係「定目標然後靠紀律捱」。佢嘅順序係：先揀一件硬到會失敗嘅大事（Misogi），再把一年切成兩個學期、每日切成兩段，然後用「減法」清走多餘承諾，用「年度字」定調狀態，最後用一班會推你嘅人同年曆上寫滿嘅旅行日去兌現。核心資產唔係時間管理，係 <strong>energy</strong>。</div>

    <div class="status-grid">
      <div><span class="k">主題</span><span class="v">年度規劃系統、Misogi、學期制、減法、能量、Everesting</span></div>
      <div><span class="k">嘉賓</span><span class="v">Jesse Itzler · Marquis Jet／Zico／29029／The Big A## Calendar 創辦人、《Living with a SEAL》作者</span></div>
      <div><span class="k">份量</span><span class="v">20 章；由「為什麼要計劃」講到「用一座山驗收一年」</span></div>
      <div><span class="k">熱度</span><span class="v">YouTube 上線約 20 小時，約 2.7 萬 views</span></div>
    </div>

    <h3>背景：點解係 Jesse Itzler</h3>
    <p>Jesse 唔係一般「目標設定導師」。佢嘅履歷係一連串「重新設計自己」：由音樂行業起步，之後做過 <strong>Marquis Jet</strong>（私人飛機時數卡，後來賣畀 NetJets）、<strong>Zico</strong> 椰子水（後來被 Coca-Cola 收購）、創辦耐力賽事 <strong>29029</strong>、開 <strong>The Big A## Calendar</strong> 年曆公司，亦係《Living with a SEAL》同《Before You Quit》作者。佢太太係 Spanx 創辦人 Sara Blakely。</p>
    <p>MFM 早就用「The Happiest Billionaire」稱呼佢——今年初仲有一集係 24 小時跟拍（YouTube 15:30，50 萬 views）。所以今集唔係第一次講佢點規劃；但今次係<strong>第一次將整套系統由頭到尾攤開</strong>，節目描述直接叫大家「偷走 Jesse 的年度規劃系統」，並配上一份官方 2027 一頁工作表。</p>

    <h3>成集骨架：由 20 個章節讀出的一套系統</h3>
    <p>官方 show notes 冇寫長篇論述，但 20 個章節順序本身就係一條設計過的施工流程：<strong>時間錨 → 目的 → 大事 → 日曆 → 人與場 → 能量 → 身份 → 驗收 → 對照組</strong>。下面按呢個順序拆。</p>

    <ul class="depth">
      <li><strong>① 00:00「Mr. December」——時間錨。</strong>成集由「十二月先生」開場。呢個稱呼嘅意思係：一年嘅規劃唔係一月一日醒來許願，而係<strong>在十二月、喺上年完之前就坐低做</strong>。呢個係整套系統嘅入口：當全世界仲喺度盤點今年，佢已經喺度畫明年。對應 12 月執行的實際時間——今日（12/29）正好係最後幾天。</li>
      <li><strong>② 04:29「Science of success vs. art of fulfillment」——目的。</strong>第一個真問題唔係「你明年想賺幾多」，而係「success」同「fulfillment」係兩門唔同嘅技藝：前者可以量化、可以科學化管理；後者係關乎記憶、故事、關係，係一種藝術。呢個分野係全集的底層前提：一個只追 success 嘅人，可以達到所有 KPI 都見頂，但仍然覺得自己冇活過。</li>
      <li><strong>③ 05:37「Misogi」＋ 09:38「You vs. you」——一年一件大事。</strong>Misogi 係整套系統嘅心臟：每年揀一件大到足以定義全年、硬到有機會失敗嘅事，為佢設一個截止日。跟住嘅「You vs. you」直接點明比賽對象：唔係同人比，係同年頭嗰個自己比。呢兩段合埋，就係「年度規劃」同「年度目標」嘅分別——後者係清單，前者係一個你會記住嘅故事。</li>
      <li><strong>④ 10:35「Think in semesters」＋ 12:07「Every day is two days」＋ 12:46「Subtraction」——日曆架構。</strong>三件事由大到細：一年切成兩個<strong>學期</strong>（好似運動季，有開季有收季，中途可以重新調整，唔係一條 365 日嘅直線）；一日切成<strong>兩段</strong>（每個上晝／下晝各自係一場可以贏嘅比賽，唔會因為朝早搞砸就放棄成日）；然後係<strong>減法</strong>——規劃嘅重點唔係加更多，而係決定唔做乜。呢個三連係全場最可操作嘅部分：先切學期，再切日，最後刪項目。</li>
      <li><strong>⑤ 18:04「Adult adventure trips」＋ 21:51「Put together the A-team」＋ 23:41「Get out of your house」——人與場。</strong>Jesse 的做法係反日曆：「你唔係喺空位度塞旅行，你係先定旅行，工作填返剩低嘅位。」成人探險旅行係要主動設計、提早訂、唔可以「等有假期先算」嘅事。跟住係人（A-team：一班會推你、又真正識你嘅人）同場（離開屋企：換空間就換到能量同身份）。呢三段合起來，係「環境設計」大於「意志力」。</li>
      <li><strong>⑥ 25:37「Jesse's word of the year: energy」＋ 26:04／29:36／34:09 三種「energy」——能量貨幣。</strong>佢 2027 嘅年度字係 <strong>energy</strong>。跟住連續三段都用「energy」命名，講嘅係同一件事：同一件差事，用唔同狀態去做，產出完全唔同。三種框架係「最後一次造訪」嘅新鮮感、一個官方 notes 冇解釋嘅「tamago」、同「我返嚟喇」嘅歸屬感——即係分別對應<strong>當下、玩心、家</strong>三種能量來源。呢三段係全集的感性核心：年度字唔係口號，係你每日入場前嘅一個設定。</li>
      <li><strong>⑦ 35:34「Reinventing yourself」＋ 44:32「Everesting」＋ 49:42「A year-defining misogi」——身份與驗收。</strong>「重新發明自己」係 Jesse 自己嘅履歷主題，佢由音樂到私人飛機到椰子水到雪山赛事，五次換赛道。之後用 <strong>Everesting</strong>（29,029 呎，等於聖母峰高度）做例子：呢種挑戰唔係為咗健康，係為咗「你係邊個」提供證據。49:42 再拉返去年度主題：一年揀一個 Misogi，年底就有資格講「2027 係我做咗嗰件事嘅一年」。</li>
      <li><strong>⑧ 55:37「Habits of the most successful people」＋ 1:04:55「Tricky bastards who always find a way」——對照組。</strong>最後兩段由系統拉到人：他們有咩習慣，同埋一種人——節目用語「tricky bastards」——即係唔一定最有資源、但總會搵到路嘅人。呢個係全集收尾的價值判斷：資源唔稀缺，<strong>resourcefulness</strong> 才稀缺；而 resourcefulness 係可以喺一年一度嘅規劃裡練出嚟嘅。</li>
    </ul>

    <h3>Misogi：佢嘅定義，比「年度目標」嚴格得多</h3>
    <p>節目官方周邊（Jesse 自己公司嘅 Misogi FAQ）把條件寫得好清楚，呢個係理解全集的鎖匙：</p>

    <blockquote>“You need 3 things for it to be a Misogi: Needs to be hard. Hard for you, physically or mentally. There has to be a chance you fail. Needs to be earned. You have to plan, save, train, or sacrifice to do it. Needs an end date. A goal without a deadline is just a dream.”<cite>The Big A## Calendar Co. · Misogi FAQ（官方網站）</cite></blockquote>

    <p>三個條件缺一不可，而且全部係用來篩走「舒服」：<strong>會失敗、要先付出、有死線</strong>。呢個解釋咗為何「減肥十磅」唔算 Misogi，但「寫一本書」、「跑完 29029」、「開一間公司」可能算——FAQ 明講唔一定要體能，關鍵係「唔易，同埋唔確定」。</p>

    <blockquote>“Say you're 40 years old and you live to 80. If you do one year-defining thing every year, that's 40 year-defining things on your life resume. That's an incredible life.”<cite>同上 · Misogi FAQ</cite></blockquote>

    <p>呢條算式係整集最「狠」嘅一句：<strong>80 減你而家幾多歲，就係你仲有幾多次呢種機會。</strong>唔係激勵口號，係一個倒數。佢嘅結論係：唔好等「總有一年」，就今年（即使已經年中）。</p>

    <h3>兩個學期、一日兩段、然後減法：日曆嘅工程學</h3>
    <p>好多人之所以規劃完就崩，係因為佢哋當一年係一條直線：一月充滿希望，三月開始落後，六月放棄，十二月自責。Jesse 嘅設計用三個動作拆掉呢個結構：</p>
    <ul class="depth">
      <li><strong>學期制：</strong>一年唔係一條直線，係<strong>兩季</strong>。好似球隊咁，有季前、有賽程、有季後，中間可以重新編隊。呢個設計令「五月已經落後」唔再等於「今年玩完」——只係意味住你進入下半場，可以重新選人、重新排陣。</li>
      <li><strong>一日兩段：</strong>如果一日只有一次機會，搞砸朝早就會傳染到夜晚；如果一日係兩場獨立比賽，你就永遠有下一節。呢個係防止「全有或全無」心態嘅微型機制。</li>
      <li><strong>減法：</strong>規劃最難嘅唔係加，係刪。每一樣你應承咗嘅事，都係一個未來要還嘅債。所以佢嘅日曆係「先放入最重要嘅（旅行、家人、Misogi），再睇剩幾多空位可以接工作」——呢個順序一倒轉，人生就會被別人的優先次序填滿。</li>
    </ul>

    <h3>Everesting 與 29029：點樣用一座山做「年度驗收」</h3>
    <p>節目 44:32 講 Everesting，對應佢創辦嘅 29029 賽事。官方講法好直接：</p>

    <blockquote>“36 hours to climb 29029 feet — the equivalent height of Mt. Everest. Do you have what it takes?”<cite>29029.co（Jesse Itzler 創辦之耐力賽事）</cite></blockquote>

    <p>玩法係「Hike Up. Gondola Down. Repeat.」——上山自己行，落山坐纜車，重複到累積 29,029 呎。另有 Trail 版本係「3 Marathons. 3 Days.」。呢個設計嘅聰明之處：把一個模糊嘅「挑戰自己」變成一個<strong>可數、可檢查、有明確終點</strong>嘅指標。呢個就係佢用嚟做年度驗收嘅模型——12 月你唔需要問「我今年有冇進步」，你只需要問「我有冇完成嗰件事」。</p>

    <p>同一個邏輯放返落「年度規劃」：一年需要一個你<strong>可以指住講</strong>嘅成果，唔係一堆感覺良好嘅習慣。習慣係過程，Misogi 係故事；人記得住故事。</p>

    <h3>三種 energy：全集最貼地嘅一段</h3>
    <p>「年度字」呢個做法唔新，但 Jesse 嘅版本唔係貼喺牆上面，而係拆成三個具體場景：</p>
    <ul class="depth">
      <li><strong>Last visit energy（26:04）：</strong>用「呢次係我最後一次嚟」嘅心情去經歷一件日常事——最後一次見呢個人、最後一次行呢條路。同樣嘅事，注入「唔會再有」就會即刻變得清晰、珍貴、有行動力。</li>
      <li><strong>Tamago energy（29:36）：</strong>官方 notes 只留低呢個標題，冇解釋。我唔會幫佢編一個意思——呢個留返做你聽原音時嘅彩蛋。（「Tamago」日文係蛋；喺壽司文化裡係最平凡、最遲出現、但做得好食就見師傅功力嘅一件。呢個只係我嘅聯想，唔係節目講法。）</li>
      <li><strong>Honey, I'm home energy（34:09）：</strong>返到屋企嗰一秒嘅能量——鬆、真、唔使表演。呢個係三種裡面最被低估嘅：大部分人只諗點樣「出場」有能量，好少人諗點樣「返場」有能量。</li>
    </ul>
    <p>三個場景共同講嘅係：<strong>energy 唔係等你心情好先有，係你入場前揀嘅一個狀態。</strong>而年度字就係提醒你，全年都要揀返同一個狀態。</p>

    <h3>關鍵數據</h3>
    <table class="tl">
      <tr><th>數字</th><th>意義</th></tr>
      <tr><td class="n">29,029 ft</td><td>Everesting／29029 要累積嘅爬升＝聖母峰高度</td></tr>
      <tr><td class="n">36 hrs</td><td>29029 賽事時限（上山自己行、落山纜車）</td></tr>
      <tr><td class="n">3 × 3</td><td>Trail 版本：3 日 3 個山地馬拉松</td></tr>
      <tr><td class="n">365</td><td>Big A## Calendar 嘅一格一日：一年一眼睇完</td></tr>
      <tr><td class="n">42%</td><td>官方引用：把目標寫低，達成人機會高 42%</td></tr>
      <tr><td class="n">40</td><td>40 歲、活到 80 歲：仲有 40 件「定義一年」嘅事可做</td></tr>
      <tr><td class="n">20 章</td><td>本集章節數（由 00:00 到 1:04:55）</td></tr>
    </table>

    <h3>如果你今日就想跟一次：四個可以即刻做嘅動作</h3>
    <ul class="depth">
      <li><strong>1. 畫一張一年曆，先寫玩樂。</strong>攞一張年曆（或官方 2027 工作表），先填 3–5 個「成人探險旅行」同家人日子，再將工作放入去。次序一錯，成件事就會變成「等有空先」。這是全集最具體、最反直覺嘅一招。</li>
      <li><strong>2. 揀一件 Misogi，而且要夠羞恥。</strong>條件檢查：會唔會失敗？要唔要儲錢／練習／犧牲？有冇一个日期？三個都答「係」才算。寫落日曆，唔好寫喺 notes app。</li>
      <li><strong>3. 把一年切兩半，今日只規劃上半場。</strong>第一個學期（1–6 月）揀一個主題、一個大目標；7 月再開第二季。咁樣「六月仲未做到」唔會摧毀全年，只會變成中場調整。</li>
      <li><strong>4. 揀一個年度字，然後每日用佢入場。</strong>Jesse 揀 energy。你可以揀 calm、bold、curious——重點係每日開工前問一句「我而家係咪用呢個字嘅狀態做嘢」。</li>
    </ul>

    <h3>今日三個 takeaway</h3>
    <div class="one-line" style="border-left-color:#b5651d">
      <strong>1. 規劃唔係目標管理，係故事管理。</strong>到今年底，你唔會記得自己完成過幾多個 to-do，你只會記得「2027 係我做咗嗰件事嘅一年」。所以先揀故事，再排時間表。<br><br>
      <strong>2. 時間唔夠係假問題，能量唔夠係真問題。</strong>同一日，朝早一段、下晝一段；同一年，上下兩個學期。呢個「切」嘅動作用嚟保護能量，而唔係擠更多嘢入去。<br><br>
      <strong>3. 先減後加。</strong>你嘅日曆已經滿；問題唔係點樣再塞一個目標入去，而係你要刪走邊三樣嘢，先有位置放你真正想寫落去嘅人生。
    </div>
  </section>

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
      <li><strong>本輪狀態：</strong>距最後一集 23 日，仍在 35–49 日月更區間內，無異常。</li>
      <li><strong>節奏：</strong>30 條中 21 條落週日；下一集預估 2027-01 上旬（約 1/10）。</li>
    </ul>
  </section>

  <!-- Founders -->
  <section class="pod">
    <div class="pod-head">
      <div>
        <div class="pod-name">Founders</div>
        <div class="pod-host">Host: David Senra · 最後已知：The Life of Jesus</div>
      </div>
      <span class="badge quiet">最近無更新</span>
    </div>
    <h2 class="ep-title">The Life of Jesus</h2>
    <div class="ep-sub">最後一集發佈：2026-12-24 16:52 UTC · 2023 年聖誕夜原版重播 · <a href="https://jmoksz.github.io/mindset-podcasts/daily-report-2026-12-25.html">12/25 拆解</a></div>
    <div class="one-line">假期檔重播：Senra 對上一個新號碼集係 12/18 的 #442（Mike Tyson）。</div>
    <ul class="depth">
      <li><strong>本輪狀態：</strong>官方描述明寫「This episode was originally published on Christmas Eve 2023.」；新集窗口 12/29–01/01，今日 09:53 UTC 未見。</li>
      <li><strong>節奏：</strong>近 30 條中位間隔 8 日，週四／週五為主。</li>
    </ul>
  </section>

  <!-- All-In -->
  <section class="pod">
    <div class="pod-head">
      <div>
        <div class="pod-name">All-In with Chamath, Jason, Sacks &amp; Friedberg</div>
        <div class="pod-host">最後已知：Hugging Face CEO 專訪</div>
      </div>
      <span class="badge quiet">最近無更新</span>
    </div>
    <h2 class="ep-title">Hugging Face CEO: Inside the OpenAI Hack, Selling to Nvidia &amp; Fighting for Open Source</h2>
    <div class="ep-sub">最後一集發佈：2026-12-24 04:08 UTC · <a href="https://jmoksz.github.io/mindset-podcasts/daily-report-2026-12-24.html">12/24 拆解</a></div>
    <div class="one-line">Clément Delangue 專訪：OpenAI 被入侵事件、Nvidia 收購傳聞與開源之爭。</div>
    <ul class="depth">
      <li><strong>本輪狀態：</strong>距最後一集 5 日；昨日預估窗口 12/28–12/31，今日 09:53 UTC 未見，仍在窗口內。</li>
      <li><strong>節奏：</strong>週六主場、週三補位；假期週有可能順延至 1/3。</li>
    </ul>
  </section>

  <!-- KP -->
  <section class="pod">
    <div class="pod-head">
      <div>
        <div class="pod-name">The Knowledge Project</div>
        <div class="pod-host">Host: Shane Parrish · 最後已知：Year In Review</div>
      </div>
      <span class="badge quiet">最近無更新</span>
    </div>
    <h2 class="ep-title">Year In Review: The Knowledge Project</h2>
    <div class="ep-sub">最後一集發佈：2026-12-17 10:55 UTC · 年度訪談精選 · <a href="https://jmoksz.github.io/mindset-podcasts/daily-report-2026-12-17.html">12/17 拆解</a></div>
    <div class="one-line">全年訪談抽段重組；對上一個原創訪談係 12/03 的 Ron Johnson。</div>
    <ul class="depth">
      <li><strong>本輪狀態：</strong>距最後一集 12 日；近 20 條有 19 條落星期四，預估 12/31（四）恢復。</li>
    </ul>
  </section>

  <!-- DOAC -->
  <section class="pod">
    <div class="pod-head">
      <div>
        <div class="pod-name">The Diary Of A CEO with Steven Bartlett</div>
        <div class="pod-host">Host: Steven Bartlett · 最後已知：Anna Lembke</div>
      </div>
      <span class="badge quiet">最近無更新</span>
    </div>
    <h2 class="ep-title">Dopamine Detox: How To Fix Your Dopamine in 30 Days | Dr Anna Lembke</h2>
    <div class="ep-sub">最後一集發佈：2026-12-28 06:00 UTC · 1 小時 54 分 · <a href="https://jmoksz.github.io/mindset-podcasts/daily-report-2026-12-28.html">12/28 完整拆解</a></div>
    <div class="one-line">Lembke 新書《Radical Surrender》：控制過剩係當代最大陷阱；投降唔係躺平，係拆掉否認，做下一件對的事。</div>
    <ul class="depth">
      <li><strong>本輪狀態：</strong>昨日 06:00 UTC 上線，本輪掃描未見更新（間隔約 1 日）。</li>
      <li><strong>節奏：</strong>近 30 條中位間隔 3 日，下一集預估 12/31–01/01。</li>
    </ul>
  </section>

  <div class="footer">
    思維播客日報 · 自動掃描 6 個 RSS feed · 狀態檔 <code>scanner/state.json</code><br>
    本輪：6/6 feeds 成功 · 170 entries 核對 · 新增 1 集（MFM #896）· 累計追蹤 3,073 集<br>
    方法註記：本集萃取基於官方 show notes（20 章章節時間碼）、MFM 官方 2027 規劃工作表、The Big A## Calendar 官方 Misogi FAQ、29029 官網資料；YouTube 字幕取用時遇平台限流，未取得逐字稿，故文中除官網 blockquote 外，其餘為章節結構嘅分析與解讀，非逐句引述。<br>
    <a href="https://jmoksz.github.io/mindset-podcasts/">全部日報存檔</a>
  </div>

</div>
</body>
</html>
'''

out = f"{BASE}/daily-report-2026-12-29.html"
with io.open(out, "w", encoding="utf-8") as f:
    f.write(HEAD + BODY)
print("wrote", out, len(HEAD + BODY))
