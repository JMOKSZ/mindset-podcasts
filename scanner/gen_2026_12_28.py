#!/usr/bin/env python3
# Build daily-report-2026-12-28.html — 1 new episode (DOAC · Anna Lembke)
import io

BASE = "/root/.openclaw/workspace/mindset-podcasts"
HEAD = open("/tmp/head_december.html").read()
HEAD = HEAD.replace("思維播客日報 · 2026-12-26", "思維播客日報 · 2026-12-28")
HEAD = HEAD.replace("思維播客日報 · 2026-12-27", "思維播客日報 · 2026-12-28")

BODY = r'''</style>
</head>
<body>
<div class="wrap">

  <header class="top">
    <div class="kicker">Mindset Podcasts · Daily Scan</div>
    <h1>思維播客日報 · 2026-12-28</h1>
    <div class="meta">生成時間：2026-12-28 09:53 UTC · 掃描 6 個 feed · 新集 1 集 · 假期後首個工作日</div>
  </header>

  <div class="summary">
    <div class="stat"><div class="num">6/6</div><div class="lbl">Feeds HTTP 200</div></div>
    <div class="stat"><div class="num">1</div><div class="lbl">今日新集</div></div>
    <div class="stat"><div class="num">170</div><div class="lbl">本輪核對 entries</div></div>
    <div class="stat"><div class="num">3072</div><div class="lbl">累計追蹤集數</div></div>
  </div>

  <p class="intro">昨日報告把 12/28 早上形容為「假期後第一次真更新壓力測試」，預測 DOAC 與 MFM 同日出手。結果：<strong>DOAC 準時兌現，06:00 UTC 上線一集 1 小時 54 分的 Anna Lembke 專訪；MFM 暫時未動。</strong>今日只有一集新料，所以整份報告集中火力深拆這一集——這集值得，因為 Lembke 講的是她新書《Radical Surrender》，而節目的敘事軸線罕有地把「神經科學」與「喪子之痛」放在同一條線上：一個精神科醫生係喺邊一刻發現，自己研究一世的控制感，原來救唔到自己。</p>

  <h3>今日掃描明細</h3>
  <table class="tl">
    <tr><th>節目</th><th>抓取 entries</th><th>最後一集</th><th>發佈</th><th>狀態</th></tr>
    <tr><td>Acquired</td><td class="n">30</td><td>LEGO</td><td class="n">12/06</td><td>HTTP 200 · 無更新（月更節奏內）</td></tr>
    <tr><td>Founders</td><td class="n">30</td><td>The Life of Jesus</td><td class="n">12/24</td><td>HTTP 200 · 無更新（2023 重播）</td></tr>
    <tr><td>All-In</td><td class="n">30</td><td>Hugging Face CEO: Inside the OpenAI Hack…</td><td class="n">12/24</td><td>HTTP 200 · 無更新</td></tr>
    <tr><td>My First Million</td><td class="n">30</td><td>How to stay dangerous in the AI era</td><td class="n">12/23</td><td>HTTP 200 · 無更新（昨日預測今日會出，暫未兌現）</td></tr>
    <tr><td>Knowledge Project</td><td class="n">20</td><td>Year In Review: The Knowledge Project</td><td class="n">12/17</td><td>HTTP 200 · 無更新（年度精選）</td></tr>
    <tr><td>Diary of a CEO</td><td class="n">30</td><td>Dopamine Detox: How To Fix Your Dopamine in 30 Days</td><td class="n">12/28</td><td><strong>新集</strong> · HTTP 200</td></tr>
  </table>

  <!-- ===================== DOAC ===================== -->
  <section class="pod">
    <div class="pod-head">
      <div>
        <div class="pod-name">The Diary Of A CEO with Steven Bartlett</div>
        <div class="pod-host">Host: Steven Bartlett · 嘉賓：Dr Anna Lembke · 1 小時 54 分 16 秒</div>
      </div>
      <span class="badge">今日新集</span>
    </div>

    <h2 class="ep-title">Dopamine Detox: How To Fix Your Dopamine in 30 Days | Dr Anna Lembke</h2>
    <div class="ep-sub">發佈：2026-12-28 06:00 UTC · 時長 1:54:16 · 集數 30+ 章節時間碼 · <a href="https://thediaryofaceo.com/">Diary of a CEO</a></div>

    <div class="one-line">Lembke 的方向係反直覺嘅：唔係再加一層自制力，而係承認「我已經無招」——當控制破產，大腦一個叫 periaqueductal gray 的中腦樞紐會啟動，灌出天然止痛劑、bonding 激素同神經可塑性，人才有機會真正改。Radical surrender 唔係躺平，係拆掉否認，睇清現實，然後做下一件對的事。</div>

    <div class="status-grid">
      <div><span class="k">主題</span><span class="v">控制成癮、radical surrender、多巴胺與 30 日重置、壓力與復發</span></div>
      <div><span class="k">嘉賓</span><span class="v">Dr Anna Lembke · Stanford 精神科醫生、《Dopamine Nation》作者</span></div>
      <div><span class="k">新書</span><span class="v"><em>Radical Surrender: Letting Go in a World Addicted to Control</em></span></div>
      <div><span class="k">份量</span><span class="v">30+ 章節時間碼；個人創傷 + 臨床神經科學双線並行</span></div>
    </div>

    <h3>背景：為什麼這個組合有份量</h3>
    <p>Lembke 唔係一般「戒斷名人」。官方介紹寫得好具體：佢係精神科醫生、<strong>重大 opioid 及社交媒體訴訟的專家證人</strong>，亦係多百萬銷量的《Dopamine Nation》作者。即係話，佢既喺診室看病人，亦喺法庭上作證、喺公共政策層面同大型科技公司對壘。今次上 DOAC，佢帶嚟嘅唔係舊書 recap，而係新書《Radical Surrender: Letting Go in a World Addicted to Control》——主題由「多巴胺過剩」推進到「<strong>控制過剩</strong>」：biohacking、自我優化、意志力崇拜，恰恰係當代最大的陷阱。</p>

    <h3>核心論點（依節目描述與章節順序重組）</h3>
    <ul class="depth">
      <li><strong>1. 大腦的「God Network」：危機時，中腦會接管。／</strong>節目用詞係 the brain's "God Network"：當你嘅計劃喺危機中一瞬間崩塌，一個叫 <strong>periaqueductal gray（PAG）</strong> 的中腦樞紐會點燃，向大腦灌入天然止痛劑、bonding 激素同神經可塑性，令你唔單止捱得住，仲可以重新適應。呢個解釋同時回答了「為何人喺危機中祈禱」——不是隐喻，係神經迴路。對應章節 00:10:46「The Brain's 'God Network' and Why We Pray in a Crisis」；33:56 佢亦直答「Does Anna Believe in God?」。</li>
      <li><strong>2. Known Misery 的陷阱：大腦天生想消滅不確定性。／</strong>節目描述最狠的一句：因為大腦生物性地想消除不確定，你會無意識地抓住可預測的痛苦、甚至自我破壞，都唔肯承受「未知的快樂」帶嚟的脆弱。對應章節 01:15:47「Why People Prefer the Misery They Know」。呢個機制解釋咗為何人明明受苦，仍然抗拒改變：唔係唔想好，係「已知地獄」比「未知天堂」更似安全。</li>
      <li><strong>3. 控制的幻覺：優化人生反而築成自戀的籠。／</strong>透過現代自我優化去過度工程人生，唔會帶來平靜；它會把你鎖在一個自戀的籠裡，而你會無意識地製造出你原本最恐懼的痛苦現實。章節 00:19:27「Why Trying to Control Everything Makes Us Anxious」、00:21:40「Endemic Narcissism: When We Make Gods of Ourselves」、00:26:06「Narcissus and the Covert Narcissist」。呢三段係全集的理論骨幹：控制欲嘅盡頭唔係安全，係自我神化。</li>
      <li><strong>4. 為何壓力會觸發復發：大腦會反射性按「cocaine lever」。／</strong>節目描述：把神經系統推到極限，大腦就會反射性去按成癮習慣那個「cocaine lever」。所以真正嘅工作在<strong>上游</strong>——用慢釋放多巴胺（nature、安靜嘅沉思）去 buffer 壓力，而不是等到臨界點用意志力硬抗。章節 01:42:04「Stress, the Cocaine Lever and Slow-Release Dopamine」。</li>
      <li><strong>5. Doing the Next Right Thing：投降不是被動。／</strong>Radical surrender 唔係 passive resignation，而係「drop denial」——放低否認，先睇清現實，然後把一個又一個细小但帶勇氣的道德行動串起來。章節 01:07:01「Obvious Pain Paralysis and Doing the Next Right Thing」、01:13:25「Why We Don't Do the Next Right Thing」。呢個係全集的實踐出口：唔需要宏大計劃，只需要下一件對的事。</li>
      <li><strong>6. 壓力與創傷面前，「見證」比「建議」更有用。／</strong>章節 00:56:18「Why Bearing Witness Helps More Than Giving Advice」。呢點對管理與教養都適用：多數人需要嘅係被看見，唔係被指導。</li>
    </ul>

    <h3>本集的私人軸線：由喪子到診治成癮</h3>
    <p>呢集唔係純理論課。節目由 00:02:11「The Story of Lucas, Anna's Son Who Died at Six Weeks」開場——Lembke 的兒子 Lucas 喺六週大時離世。跟住 00:08:15「The Shame Behind Anna's Need for Control」講佢控制需求背後的羞恥；00:36:54 用一句「"I'm Out of Moves"」做章節標題，講佢投降嘅那一夜；00:39:37「How Surrender Led Anna to Treat Addiction」把私人轉折連到專業道路——佢今日治療成癮嘅方法論，係由嗰晚開始。其他關鍵節點：00:44:51「The Mind Map vs Reality and the Email That Never Sent」、00:59:26「Anna on Feeling Like Something Was Always Missing」、01:23:30「Andrew Huberman, Science and Finding God」、01:19:26「Perfectionism and Living the Life You Already Have」、01:50:25「Who Would Anna Have Been Without Surrender?」。<strong>結構上，呢集係一條完整傳記弧線，唔係一堆 tips。</strong></p>

    <blockquote>“Radical surrender is not passive resignation, but the act of dropping denial so you can clearly see reality and string together small, courageous moral actions.”<cite>官方節目描述 · 本集要點</cite></blockquote>

    <blockquote>“Because your brain is biologically wired to eliminate uncertainty, you will unconsciously cling to predictable suffering and self sabotage rather than risk the vulnerability of unknown joy.”<cite>官方節目描述 · 本集要點</cite></blockquote>

    <blockquote>“Pushing your nervous system past its limit forces your brain to reflexively press the ‘cocaine lever’ of addictive habits, meaning you must buffer stress upstream with slow release dopamine like nature or quiet contemplation.”<cite>官方節目描述 · 本集要點</cite></blockquote>

    <blockquote>“I'm Out of Moves”: The Night Anna Surrendered<cite>官方章節時間碼 · 00:36:54</cite></blockquote>

    <h3>30 日多巴胺重置：節目承諾講清楚的實操部分</h3>
    <p>章節 01:36:50「How to Reset Your Dopamine in 30 Days」係實操核心；之前 01:32:26 講「ADHD, TikTok and Dopamine」，之後 01:42:04 接「Stress, the Cocaine Lever and Slow-Release Dopamine」，01:46:23 係「The Next Step: Prayer or Meditation, Even if You Don't Believe」，01:25:34「What Dopamine Still Has to Teach Us」。四段連起來係一個完整 protocol 框架：<strong>先睇清自己部「多巴胺機器」點被短影片同壓力劫持 → 用 30 日做一次系統重置 → 用慢釋放活動（自然、靜觀、祈禱或冥想，即使你唔信）做日常 buffer → 最後才談長期維持。</strong>值得注意嘅係，Lembke 唔係叫你「戒絕所有快樂」，而係把重置當成診斷工具：30 日之內讓大腦重新校準基準線，你才會知道自己原本嘅基線係邊。</p>
    <p>要留意一個容易被忽略的細節：節目特別把「ADHD、TikTok 與多巴胺」放喺重置段落之前。呢個排序有訊息量——<strong>短片平台嘅可變獎勵機制，對注意力系統嘅作用同成癮物質同構</strong>，所以「30 日重置」對一般上班族最直接嘅應用，往往唔係戒酒戒糖，而係戒無意識滑手機。</p>

    <h3>五個給 James 的 takeaway</h3>
    <ul class="depth">
      <li><strong>控制係 anxiogenic，不是 anxiolytic。／</strong>你越想「設計」人生，越會製造焦慮與自戀的封閉迴路。對創辦人尤其致命：把公司當自己意志的延伸，最後會親手製造最怕的災難。</li>
      <li><strong>壓力要喺上游 buffer，唔好等到臨界點靠意志力。／</strong>慢釋放多巴胺（行山、靜觀、安靜沉思）係「壓力疫苗」，唔係獎勵。呢點同創業者「衝完再休息」的直覺相反。</li>
      <li><strong>「下一件對的事」比五年計劃更抗崩潰。／</strong>當計劃失效，唔係重新設計一個更精密的計劃，而係做眼前一件細、清晰、帶勇氣嘅道德行動。</li>
      <li><strong>Known misery 係最難察覺的壁壘。／</strong>團隊與個人都會抱住已知的痛苦（舊流程、舊生意、舊關係）不放，因為未知的快樂需要先承受脆弱。</li>
      <li><strong>季度一次 30 日「多巴胺審計」。／</strong>對 James 而言，最實用的版本可能係：每季抽 30 日，把一個高刺激習慣（短影片、無盡滾動、深夜資訊流）完全移除，觀察基準線如何改變。</li>
    </ul>

    <h3>行業 insight</h3>
    <p>呢集反映咗兩個正在成形嘅內容趨勢。<strong>第一，「多巴胺」已經由神經科學術語變成大眾自我管理詞彙</strong>——Lembke 由《Dopamine Nation》到《Radical Surrender》，正好踩中由「戒斷」到「控制成癮」的敘事升級：市場上最痛的唔再係物質成癮，而係自我優化成癮。呢個係更大的可服務市場，亦更適合大眾播客。<strong>第二，DOAC 用「專家證人 + 私人創傷」的組合做可信度工程</strong>：Lembke 同時有法庭證詞（opioid、社交媒體訴訟）同喪子經歷，前者給權威，後者給溫度。呢種「機構權威 × 個人脆弱」的雙軌，係 DOAC 近期最穩定爆款的配方。另外值得一提：12/28 第一個工作日，DOAC 06:00 UTC 準時出擊而 MFM 仍未更新——<strong>假期後的內容供應權，明顯在 DOAC 手上。</strong></p>

    <blockquote>“Dr Anna Lembke is a renowned psychiatrist, expert witness in major opioid and social media litigation, and the author of the multi million copy bestseller Dopamine Nation.”<cite>官方節目描述 · 嘉賓介紹</cite></blockquote>
  </section>

  <!-- ===================== QUIET ===================== -->
  <h3>其他五台（最近無更新 · 最後已知劇集）</h3>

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
      <li><strong>本輪狀態：</strong>距最後一集 22 日，仍在 35–49 日月更區間內，無異常。</li>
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
      <li><strong>本輪狀態：</strong>官方描述明寫「This episode was originally published on Christmas Eve 2023.」；新集預估 12/29–01/01。</li>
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
      <li><strong>本輪狀態：</strong>距最後一集 4 日；節奏為週六主場、週三補位，預估 12/28–12/31 之間出新集。</li>
    </ul>
  </section>

  <!-- MFM -->
  <section class="pod">
    <div class="pod-head">
      <div>
        <div class="pod-name">My First Million</div>
        <div class="pod-host">Host: Sam Parr &amp; Shaan Puri · 最後已知：#895</div>
      </div>
      <span class="badge quiet">最近無更新</span>
    </div>
    <h2 class="ep-title">How to stay dangerous in the AI era</h2>
    <div class="ep-sub">最後一集發佈：2026-12-23 12:33 UTC · <a href="https://jmoksz.github.io/mindset-podcasts/daily-report-2026-12-24.html">12/24 拆解</a></div>
    <div class="one-line">昨日預測 12/28（一）會出新集，今早 09:53 UTC 仍未見——MFM 通常喺中午前後上線，下輪掃描再確認。</div>
    <ul class="depth">
      <li><strong>本輪狀態：</strong>距最後一集 5 日；近 30 條幾乎每 2–3 日一集（一／三為主）。</li>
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
      <li><strong>本輪狀態：</strong>距最後一集 11 日；近 20 條有 19 條落星期四，預估 12/31（四）恢復。</li>
    </ul>
  </section>

  <div class="footer">
    思維播客日報 · 自動掃描 6 個 RSS feed · 狀態檔 <code>scanner/state.json</code><br>
    本輪：6/6 feeds 成功 · 170 entries 核對 · 新增 1 集（DOAC）· 累計追蹤 3,072 集<br>
    <a href="https://jmoksz.github.io/mindset-podcasts/">全部日報存檔</a>
  </div>

</div>
</body>
</html>
'''

out = f"{BASE}/daily-report-2026-12-28.html"
with io.open(out, "w", encoding="utf-8") as f:
    f.write(HEAD + BODY)
print("wrote", out, len(HEAD + BODY))
