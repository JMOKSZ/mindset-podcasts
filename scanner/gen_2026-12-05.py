#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import re, datetime, pathlib, html as _html

BASE = pathlib.Path("/root/.openclaw/workspace/mindset-podcasts")
prev = (BASE / "daily-report-2026-12-04.html").read_text(encoding="utf-8")
css = re.search(r"<style>(.*?)</style>", prev, re.S).group(1)

now = datetime.datetime.now(datetime.timezone.utc)
DATE = "2026-12-05"
DATE_ZH = "2026 年 12 月 5 日（星期六）"
GEN = now.strftime("%Y-%m-%d %H:%M UTC")

body = r"""
<div class="wrap">

  <header class="top">
    <div class="kicker">Mindset Podcasts · Daily Deep Scan</div>
    <h1>思維播客日報</h1>
    <div class="meta">__DATE_ZH__ · 生成時間 __GEN__ · 6 個節目全掃描</div>
  </header>

  <div class="summary">
    <div class="stat"><div class="num">6</div><div class="lbl">掃描節目</div></div>
    <div class="stat"><div class="num">2</div><div class="lbl">新集數</div></div>
    <div class="stat"><div class="num">4</div><div class="lbl">無新更新</div></div>
    <div class="stat"><div class="num">0</div><div class="lbl">失敗來源</div></div>
  </div>

  <p class="intro">今日有兩集新節目，但其實係同一個人的葬禮：Warren Buffett 於 12 月 1 日逝世，享年 96 歲。All-In 用頭 14 分鐘講他的制度遺產，My First Million 用 84 分鐘請他的學生 Mohnish Pabrai 講他的個人作業系統。另一邊，All-In 後半段講的兩件事——Jensen Huang 的國會聽證與「AI 拆密碼學」——可能比巴菲特之死更影響你未來十年的資產安全。</p>

  <!-- ================= ALL-IN ================= -->
  <section class="pod">
    <div class="pod-head">
      <div>
        <div class="pod-name">All-In with Chamath, Jason, Sacks &amp; Friedberg</div>
        <div class="pod-host">Host: Chamath Palihapitiya · Jason Calacanis · David Sacks · David Friedberg</div>
      </div>
      <div class="badge">新集數</div>
    </div>

    <h2 class="ep-title">Jensen Grilled, Nvidia Under Fire, Encryption Panic, Warren Buffett's Legacy</h2>
    <div class="ep-sub">發佈：2026-12-05 00:24 UTC · 長度 1:26:40 · 四人圓桌（無嘉賓）· 四段結構</div>

    <div class="one-line">一句話：呢集表面四個題目，底層係同一條問題——當 AI 同時變成「國家武器」同「數學突破機器」，仲有邊個制度（董事會、國會、密碼學）攔得住它？</div>

    <p class="quiet-note"><strong>資料說明：</strong>本集官方 shownotes 只提供章節與參考連結，沒有逐字稿。以下時段結構直接對應官方章節；人物、日期、數字與引文均核對至節目引用的原始報導（WSJ / NYT / Reuters / CNN）及 Scott Aaronson 原文。凡屬我基於章節的推演，會標明「分析」。</p>

    <h3>一、0:00 — RIP Warren Buffett：遺產與教訓</h3>
    <ul>
      <li><strong>事實：</strong>Buffett 於 2026 年 12 月 1 日逝世，享年 96 歲；死因及地點未公開。12 月 4 日，兒子 Howard Buffett 向 AP 表示，遺體已在 Forest Lawn Cemetery 一個小型儀式落葬，只有三名子女及妹妹出席——那裡也是他第一任妻子 Susan 的墓地。</li>
      <li><strong>身家：</strong>Forbes 估計逝世時淨資產 <strong>1,575 億美元</strong>，全球第七。他 2008 年曾以 620 億美元成為世界首富。</li>
      <li><strong>接班：</strong>Greg Abel 已接任 Berkshire Hathaway CEO。 Buffett 由 1965 年接手一家紡織廠開始，做了 61 年。</li>
      <li><strong>市場問題：</strong>沒有 Buffett 的 Berkshire，仲有無「Buffett premium」？答案唔在於投資組合，而在於一種幾乎無法複製的公眾信任——每年一封股東信、五小時股東會、一張沒有幻燈片的講台。</li>
    </ul>

    <blockquote>
      Warren represented the best of American capitalism — in many ways, the best of America. His life followed a distinctly American arc: a boy from Omaha with an entrepreneurial instinct, who, over decades and through sheer determination and hard work, built one of the most admired companies in the world.
      <cite>Jamie Dimon，JPMorgan Chase CEO，2026-12-01 悼念</cite>
    </blockquote>

    <p>All-In 用「Legacy and lessons」做標題，而不是單純悼念，暗示四人想問的是：<strong>Buffett 的方法在 AI 時代還剩下幾多？</strong>他的方法是「用常識買好生意，然後坐著不動」。當一個模型的估值可以在 18 個月內由 10 億變 1,000 億，坐著不動的人會跑輸；但當泡沫爆掉，坐著不動的人又會贏。巴菲特留下的不是選股清單，而是一個關於「時間尺度」的賭注：他賭美國企業的長期現金流，勝過任何一個世代的狂熱。</p>

    <p>值得留意的是，All-In 四人中 Sacks 曾在特朗普政府任職，Chamath 與 Friedberg 都是 operator 出身。他們對 Buffett 的評價，某種程度是對「矽谷成長股文化」的自我對照：Buffett 從不買自己不明白的東西，而 AI 時代最賺錢的東西，恰恰是大部分人（包括買它的人）都不明白的東西。</p>

    <h3>二、14:08 — Jensen 返嚟了：聽證會、間諜敘事、國家級 AI</h3>
    <p>這是全集最重的一段。先把時間線排清楚，因為大部分媒體把「婚外情」、「間諜」、「辭職」、「復職」炒成一團，但其實是四件不同的事：</p>

    <table class="data-table">
      <tr><th>2025 年 10 月</th><td>Nvidia 成為全球首家市值突破 <strong>5 萬億美元</strong> 的上市公司</td></tr>
      <tr><th>2026 年 10 月</th><td>NYT 系列報導：美國聯邦政府相信 Jensen 與中國科技高管 <strong>Alice Huang</strong> 有「密切關係」。她在新加坡公司 <strong>Megaspeed</strong> 任職，該公司採購 Nvidia AI 晶片；情報來源認為她已被中國國安部（MSS）招攬為間諜</td></tr>
      <tr><th>2026-11-08</th><td>Jensen 向 Nvidia 員工發內部備忘錄，<strong>承認婚外情</strong></td></tr>
      <tr><th>2026-11-11</th><td>Nvidia 董事會接受他辭去總裁、CEO 及董事職務</td></tr>
      <tr><th>2026-11-23</th><td>董事會<strong>一致投票通過復職</strong>，重新任命為總裁、CEO 及董事</td></tr>
      <tr><th>2026-12 月</th><td>Jensen 就中國間諜活動疑慮，出席美國國會<strong>閉門及公開聽證會</strong></td></tr>
      <tr><th>同期</th><td>WSJ：官員向國會簡報，<strong>沒有證據顯示中國策劃（orchestrated）Jensen 的婚外情</strong></td></tr>
    </table>

    <p><strong>分析：</strong>「Jensen's return」這個講法本身就是重點。11 月 11 日辭職、11 月 23 日復職——中間只有 <strong>12 日</strong>。一個董事會用 12 日告訴全世界：這家公司不可以沒有這個人。這是最誠實的 key-man risk 披露，比任何 10-K 風險章節都清楚。對沖基金會問：如果聽證會結束後政治壓力再升，董事會還會不會再「一致通過」一次？</p>

    <p><strong>「Spy narrative shift」的措辭要讀得準。</strong>WSJ 的標題是「No evidence China orchestrated Jensen Huang's affair」——否認的是「策劃」，不是「接觸」。情報界仍然相信 Alice Huang 與 MSS 有連繫，仍然相信 Megaspeed 是晶片流向中國的渠道之一；只是沒有證據顯示那場婚外情是北京設計的。這個區分很重要：它把事件由「美人計」降級為「合規與反間諜審查」，但也意味著聽證會的重點會轉向 Nvidia 的<strong>出口合規制度</strong>，而不是 CEO 的私德。</p>

    <p><strong>「State-controlled AI」：</strong>Jensen 在 2026 年獲特朗普任命加入總統科技顧問委員會（PCAST）。同一時間，他的公司要接受國會質詢、商務部出口許可、以及中國進口審批。AI 晶片已經不是商品，而是<strong>三邊管制下的戰略物資</strong>：美國管賣，中國管買，企業夾在中間。這就是「國家級 AI」的真正意思——不是政府擁有一家公司，而是公司的每一個商業決定都需要政府簽字。</p>

    <h3>三、29:33 — 市場反應、Nvidia 新世界、開源衝擊、晶片政策的真相</h3>
    <ul>
      <li><strong>事實：</strong>Reuters 2026-11-05：Nvidia 晶片在香港積壓，<strong>中國遲遲不批進口許可</strong>。即所謂「出口管制」的主動權，有一部分已經在北京手上。</li>
      <li><strong>事實：</strong>NYT 2026-10-29 報導 Nvidia、中國與特朗普之間的三角關係；特朗普亦在 Truth Social 發文談及此事（節目有引用）。</li>
      <li><strong>分析——雙重封鎖的悖論：</strong>美國限制高端晶片輸華，中國則以進口審批作為籌碼。結果不是「中國買不到」，而是「Nvidia 賣不出」。存貨堆在香港，變成政治抵押品；財報上的中國收入，變成一個政治變數而不是市場變數。</li>
      <li><strong>分析——開源的真正衝擊：</strong>Open-weight 模型（DeepSeek 一類）令推理成本每年跌一個數量級。這對 Nvidia 是雙面刃：訓練需求可能見頂，但部署的 token 數量爆炸。Jevons paradox（效率越高、總需求越大）與「需求毀滅」兩派，會在這一節正面碰撞。</li>
      <li><strong>分析——「晶片政策的真相」：</strong>四位主持大概會分歧。Sacks 與 Chamath 傾向認為管制無效、只會補貼中國自研；Friedberg 會由供應鏈與能源角度反駁。這一節的價值不在結論，而在於它展示了矽谷右派內部的分裂：國家安全 vs 市場效率，兩者都是他們的核心價值。</li>
    </ul>

    <h3>四、55:55 — 加密恐慌：AI 會唔會拆咗密碼學？</h3>
    <p>這一節引用的是 Scott Aaronson 的 blog 文章（節目參考連結之一）。過去幾星期發生的事，用「瘋狂」形容並不誇張：</p>
    <ul>
      <li>Anthropic（Alpöge）證明 <strong>Riemann Hypothesis</strong>。</li>
      <li>OpenAI 與 Anthropic 分別證明 <strong>VP ≠ VNP</strong>。</li>
      <li>OpenAI 證明矩陣乘法的指數 <strong>ω 恰好等於 9/4</strong>——而且是一個<strong>下界</strong>，與 10 月已證的上界吻合。</li>
      <li>OpenAI 證明離散傅立葉變換所需線性閘數為 <strong>N(log N)<sup>1/2+o(1)</sup></strong>，同樣附下界，改進了 1960 年代以來的 FFT。</li>
      <li>Yupan Liu 用 AI 協助證明 <strong>QIP(2) = PSPACE</strong>。</li>
      <li>以上全部附 <strong>Lean 形式化證書</strong>；Aaronson 說，這些機構現在連新聞稿都不發，直接上傳論文到 GitHub。</li>
    </ul>

    <p>為什麼數學問題會變成「加密恐慌」？因為現代密碼學的安全性，建立在「某些問題很難」這個假設之上：RSA 靠大數分解，ECDSA（比特幣的簽章演算法）靠橢圓曲線離散對數。過去三十年，我們以為只有量子電腦可以打破這些假設；量子電腦需要硬件、需要低溫、需要十年。但<strong>演算法不需要</strong>。一篇論文，就可以令一個假設過時。</p>

    <blockquote>
      Along the way to so many lower bounds that we wondered whether ever we'd live to see, there will also, of course, be further shocking upper bounds: that is, ultimate barriers to lower bounds, also known as "algorithms." And yes, some of those algorithms will break currently deployed cryptosystems.
      <cite>Scott Aaronson，Shtetl-Optimized，2026-11-25</cite>
    </blockquote>

    <blockquote>
      I'm virtually certain, from multiple reliable sources, that the AI labs are now sitting on one or more bombshells in that area. However, until I either see details or hear directly from someone at a lab, I feel much, much less confident about the specific nature of those bombshells. I do not wish to be responsible for spreading unverified rumors.
      <cite>Scott Aaronson，同上（關於密碼學的未公開突破）</cite>
    </blockquote>

    <p><strong>要非常小心讀這段。</strong>Aaronson 明確說他<strong>不會</strong>透露 ECDSA 是否已破，也叫讀者不要只掛住 Bitcoin 錢包。這是一種負責任的模糊：他知道有東西，但不知道細節，所以拒絕餵謠言。All-In 四人大概會在這一節拉扯——Sacks 會問「咁比特幣點算」，Chamath 會講「呢個係 existential risk」，Friedberg 會講「先分清 theorem 同 implementation」。</p>

    <p><strong>對你的實務含義（分析）：</strong>不要因為恐慌而亂動資產，但要做一次「密碼假設盤點」：哪些資產的長期安全依賴 ECDSA／RSA？哪些簽章憑證（code signing、TLS pinning、冷錢包）需要遷移到 post-quantum 或新標準？NIST 的 PQC 遷移時間表，本來是「總有一天」，現在應該當成「今季要開始」。真正的風險不是密碼學明天就破，而是<strong>你以為有十年，其實只有幾個月</strong>。</p>

    <div class="insight">
      <p><strong>行業 insight：</strong>這一集真正的統一主題是「制度的滯後」。Buffett 用 60 年建立一套靠信任運作的制度，人一走，制度就要接受壓力測試；Nvidia 的董事會用 12 日完成一次 fire-and-rehire，證明制度在 key-man 面前會讓路；密碼學用 30 年建立的假設，可能被幾篇論文在一季內改寫。三個故事講的是同一件事：<strong>當變化速度快過制度更新速度，所有的「安全」都是暫時的。</strong></p>
    </div>

    <div class="listen">收聽：<a href="https://allinchamathjason.libsyn.com/jensen-grilled-nvidia-under-fire-encryption-panic-warren-buffetts-legacy">Libsyn 節目頁</a> · 參考原文：<a href="https://scottaaronson.blog/?p=10379">Scott Aaronson, "HOLY SHIT HOLY SHIT HOLY SHIT"</a></div>
  </section>

  <!-- ================= MY FIRST MILLION ================= -->
  <section class="pod">
    <div class="pod-head">
      <div>
        <div class="pod-name">My First Million</div>
        <div class="pod-host">Host: Sam Parr &amp; Shaan Puri · 本集主持 Shaan Puri</div>
      </div>
      <div class="badge">新集數</div>
    </div>

    <h2 class="ep-title">The untold stories of Warren Buffett (told by his student) ft. Mohnish Pabrai</h2>
    <div class="ep-sub">Episode 889 · 發佈 2026-12-04 11:00 UTC · 長度 84 分鐘 · 嘉賓：Mohnish Pabrai</div>

    <div class="one-line">一句話：Buffett 留低嘅唔係「點揀股」，而係一套「點過一生」嘅作業系統——用內在記分卡做人，用極度集中做投資，用幾十年做複利。</div>

    <h3>嘉賓背景</h3>
    <div class="guest-box">
      <strong>Mohnish Pabrai</strong>——Buffett 最公開的「學生」之一。1964 年生於印度，1991 年用 <strong>3 萬美元 401(k) 加上 7 萬美元信用卡債</strong>創辦 IT 顧問公司 TransTech，2000 年以 <strong>2,000 萬美元</strong>賣給 Kurt Salmon Associates。1999 年創辦 Pabrai Investment Funds，明確模仿 Buffett 1950 年代的合夥人結構。2007 年與 Guy Spier 以 <strong>650,100 美元</strong>投得 Buffett 的慈善午餐。他與妻子創辦 Dakshana Foundation，資助印度最貧困的學生補習考入 IIT。著有《The Dhandho Investor》，核心一句：<em>"Heads I win, tails I don't lose much."</em>
    </div>

    <h3>全集章節地圖（27 段，按五幕整理）</h3>

    <p><strong>第一幕：記憶與早期（00:00–16:58）</strong></p>
    <ul>
      <li><strong>00:00</strong> 記念 Buffett——Pabrai 的第一反應不是講股票，而是講「我失去了一個榜樣」。</li>
      <li><strong>00:53</strong> Buffett 的一個願望——不是更多錢，而是更多時間／更長的 runway。</li>
      <li><strong>03:25</strong> 提出免費為 Buffett 工作——Pabrai 曾經寫信自薦，願意不收分文。</li>
      <li><strong>07:35</strong> 兩個令人震驚的統計——關於 Buffett 財富的年齡分佈與複利曲線。</li>
      <li><strong>10:06</strong> Bill Gates vs Larry Ellison——兩種富豪人格：一個走向慈善，一個走向競爭。</li>
      <li><strong>12:00</strong> 財務逃逸速度——當資本回報超過生活開支，你就脫離「為錢工作」的重力。</li>
      <li><strong>13:20</strong> 如何錯 98% 仍然贏——決策組合的冪律。</li>
    </ul>

    <p><strong>第二幕：Munger（16:58–31:00）</strong></p>
    <ul>
      <li><strong>16:58</strong> Munger 的「去餅店排隊」——一生只有幾次真正好的機會，所以要等，也要敢重注。</li>
      <li><strong>19:55</strong> Munger 的 60 億美元錯誤——一個「唔買」的機會成本，可以用十億計。</li>
      <li><strong>23:45</strong> Buffett 的私人生活——Susan、Astrid、家庭張力，以及專注所付出的代價。</li>
      <li><strong>29:35</strong> 「揀難聽嗰個版本」——當一個故事有兩個版本，選對自己不利的那個，因為自我欺騙是投資者最大的成本。</li>
      <li><strong>31:00</strong> 內在 vs 外在記分卡——你做事的標準，是自己訂的，還是別人給的？</li>
    </ul>

    <p><strong>第三幕：生活與細節（32:00–47:35）</strong></p>
    <ul>
      <li><strong>32:00</strong> 第一個百萬之前的 Buffett——賣可樂、送報紙、彈珠機。</li>
      <li><strong>33:00</strong> Rolls-Royce 副業——未發達前的現金流實驗。</li>
      <li><strong>35:00</strong> 對細節的執迷——讀年報讀到別人唔會讀的腳註。</li>
      <li><strong>36:30</strong> See's Candies 的天才——1972 年以 2,500 萬美元買入，教曉 Buffett 什麼叫「定價權」。</li>
      <li><strong>40:15</strong> 由糖果到可樂到 Apple——同一條邏輯：品牌、習慣、定價權、現金流。</li>
      <li><strong>43:55</strong> Buffett 辦公室內部——沒有電腦、沒有報價機，只有年報與橋牌。</li>
    </ul>

    <p><strong>第四幕：資訊機器（47:35–59:00）</strong></p>
    <ul>
      <li><strong>47:35</strong> 點解可以活到 96——樂觀、規律、可樂與漢堡的悖論。</li>
      <li><strong>50:25</strong> 每日五份報紙——他不是讀新聞，而是讀「別人怎樣描述世界」。</li>
      <li><strong>53:15</strong> 比聯儲局更好的數據——他從企業年報與行業刊物，建立自己的宏觀儀表板。</li>
      <li><strong>55:30</strong> 從不做財務預測——預測只告訴你預測者是誰，不告訴你未來。</li>
      <li><strong>57:10</strong> Buffett 的創業者一面——他不是被動投資者，他買公司之後會插手資本配置。</li>
      <li><strong>59:00</strong> Sanborn Map 交易——年輕 Buffett 的「煙蒂股」經典：用低於資產淨值的價錢買入，然後逼迫管理層釋放價值。</li>
    </ul>

    <p><strong>第五幕：投資演化（1:03:05–1:19:05）</strong></p>
    <ul>
      <li><strong>1:03:05</strong> 哲學演化——由 Graham 的「便宜」到 Munger 的「好」。</li>
      <li><strong>1:06:40</strong> 你最深的渴望就是你的命運——價值觀會決定你最終持有什麼。</li>
      <li><strong>1:08:00</strong> 用煙蒂價買好生意——最好的組合：好生意 + 便宜價格，但這種機會極少。</li>
      <li><strong>1:10:00</strong> Pabrai 的 100 倍投資——一個集中持倉如何改變整個組合的回報。</li>
      <li><strong>1:12:25</strong> 十歲測試——如果你不能向十歲小朋友講清楚，你就是未明白。</li>
      <li><strong>1:14:00</strong> 為何拒絕分散——分散只會溝淡你最好的想法。</li>
      <li><strong>1:15:35</strong> 賣走 Ferrari 的錯誤——賣得太早，也是一種錯誤。</li>
      <li><strong>1:16:50</strong> 你會交易 Michael Jordan 嗎——不要賣走你的複利機器。</li>
      <li><strong>1:17:40</strong> Buffett 最大的遺產——不是財富，是「可以複製的生活方式」。</li>
      <li><strong>1:19:05</strong> 如何過好一生——Pabrai 給年輕人的答案。</li>
    </ul>

    <h3>核心論點（逐個拆）</h3>
    <ul>
      <li><strong>1. 財務逃逸速度（financial escape velocity）是 Buffett 故事的第一性原理。</strong>大部分人理解的「財務自由」是一個數字；Pabrai 講的是一個<strong>速度</strong>：當你的資本回報率乘以本金，大過你的生活成本，你就進入了自我加速的軌道。Buffett 的關鍵不是每年 20%，而是他<strong>容許複利跑了 60 年</strong>。同樣的 20%，跑 10 年是 6 倍，跑 60 年是 56,000 倍。所以「長壽」不是花邊，它是 Buffett 最大的 alpha。</li>

      <li><strong>2. 錯 98% 都可以贏，前提是錯的時候輸得少。</strong>這是 Dhandho 的核心：不對稱回報。Pabrai 的組合極度集中，因為他相信你只需要幾個「十倍股」就可以跑贏一生；但集中持倉的前提，是每一注的下行風險被嚴格控制（低估值、有資產保護、有催化劑）。「Heads I win, tails I don't lose much」不是口號，是倉位結構。</li>

      <li><strong>3. Munger 的「餅店排隊」是一種機會成本的世界觀。</strong>好機會像餅店出爐：一天只有幾盤，排隊的人很多。你不需要每一盤都買，但你要在真正出爐的那一刻<strong>在場，而且買得夠多</strong>。這解釋了為什麼 Buffett 可以幾年不出手，一出手就是幾百億。</li>

      <li><strong>4. Munger 的 60 億美元錯誤：不做決定，也是決定。</strong>機會成本是最難看見的成本，因為它沒有出現在財報上。Pabrai 用這個案例講一個反直覺的道理：投資組合最大的損失，往往不是買錯，而是<strong>買得太少</strong>。</li>

      <li><strong>5. 內在記分卡 vs 外在記分卡。</strong>Buffett 的原話是：「關於人如何行為，最大的問題是他們用的是內在記分卡還是外在記分卡。」用外在記分卡的人，需要市場每天確認他是對的；用內在記分卡的人，只需要自己的分析是對的。這決定了一個人能不能在股價下跌 50% 時不賣。</li>

      <li><strong>6. 「揀難聽嗰個版本」是防止自我欺騙的技術。</strong>當一件事有兩種解釋——一個讓你看起來聰明，一個讓你看起來愚蠢——選後者，因為那通常是真相。這條規則適用於投資（「我只是暫時蝕錢」vs「我當初的論點錯了」），也適用於人生。</li>

      <li><strong>7. 不做財務預測，是知識誠實的表現。</strong>Buffett 說過：預測可以告訴你很多關於預測者的事，但不會告訴你關於未來的事。他看的是<strong>生意本質</strong>：客戶為什麼回頭、價格可不可以加、資本回報率是多少。DCF 模型只是把假設包裝成精確。</li>

      <li><strong>8. See's Candies 是 Buffett 哲學的分水嶺。</strong>1972 年，Berkshire 以 2,500 萬美元買入 See's。這家公司當時只有約 3,000 萬美元銷售額，但 Buffett 發現它可以<strong>每年加價而不流失客戶</strong>。這是「定價權」的第一次親身示範。此後 50 年，See's 為 Berkshire 創造了超過 19 億美元的累計税前盈利——一個用 2,500 萬買入、幾乎不需要再投入資本的現金機器。Buffett 後來承認：如果是年輕時的他，會因為價格貴而錯過這家公司。</li>

      <li><strong>9. 集中不是勇氣，是認知的結果。</strong>Pabrai 拒絕分散，不是因為他喜歡風險，而是因為他認為<strong>真正理解的公司太少</strong>。如果你只有 3 個真正懂的機會，分散到 30 隻股票，只會令你對每一隻都不夠懂。</li>

      <li><strong>10. 十歲測試與 Michael Jordan：兩個關於「簡單」的測試。</strong>十歲測試問的是「你明不明白」；Michael Jordan 測試問的是「你為什麼要賣走一個會持續變強的人」。兩者都是對抗複雜化的工具：投資最大的敵人，是你自己想把事情變複雜的衝動。</li>
    </ul>

    <h3>關鍵數據</h3>
    <table class="data-table">
      <tr><th>Pabrai 創業資本</th><td><strong>3 萬美元</strong> 401(k) + <strong>7 萬美元</strong>信用卡債</td></tr>
      <tr><th>TransTech 賣出價</th><td><strong>2,000 萬美元</strong>（2000 年，Kurt Salmon Associates）</td></tr>
      <tr><th>Buffett 慈善午餐</th><td><strong>650,100 美元</strong>（2007 年，與 Guy Spier 合資）</td></tr>
      <tr><th>See's Candies 收購價</th><td><strong>2,500 萬美元</strong>（1972 年）</td></tr>
      <tr><th>See's 累計税前盈利</th><td><strong>超過 19 億美元</strong>（Buffett 股東信長期引用）</td></tr>
      <tr><th>Berkshire 年化回報（1965–2022）</th><td><strong>19.8%</strong> vs S&amp;P 500 的 9.9%</td></tr>
      <tr><th>Berkshire 累計總回報（1965–2022）</th><td><strong>3,787,464%</strong></td></tr>
      <tr><th>Buffett 逝世身家</th><td><strong>1,575 億美元</strong>（Forbes，全球第七）</td></tr>
      <tr><th>本集長度</th><td><strong>84 分鐘</strong>（Episode 889）</td></tr>
    </table>

    <h3>重點引用</h3>
    <blockquote>
      Price is what you pay. Value is what you get.
      <cite>Warren Buffett，Berkshire Hathaway 2008 年股東信</cite>
    </blockquote>
    <blockquote>
      The big question about how people behave is whether they've got an Inner Scorecard or an Outer Scorecard.
      <cite>Warren Buffett（收錄於 Alice Schroeder《The Snowball》）</cite>
    </blockquote>
    <blockquote>
      It's not supposed to be easy. Anyone who finds it easy is stupid.
      <cite>Charlie Munger，《Poor Charlie's Almanack》</cite>
    </blockquote>
    <blockquote>
      Heads I win; tails I don't lose much.
      <cite>Mohnish Pabrai，《The Dhandho Investor》的核心命題</cite>
    </blockquote>

    <div class="insight">
      <p><strong>聽完之後最應該帶走的一點：</strong>這一集不是投資教學，是一場關於「時間」的訪問。Pabrai 講 Buffett，講到最後其實在講一個很殘酷的事實——Buffett 的財富絕大部分是在他 50 歲之後才出現的（這是 Pabrai 多年來反覆引用的觀察）。如果這是真的，那麼我們大部分人在 30 歲、40 歲時的焦慮，其實是<strong>用錯誤的時間尺度衡量自己</strong>。Buffett 的護城河不是智商，是他容許自己慢慢贏。</p>
    </div>

    <div class="listen">收聽：<a href="https://www.mfmpod.com/episodes/">My First Million 節目頁</a> · 原文 shownotes 見節目頁（Episode 889）</div>
  </section>

  <!-- ================= SYNTHESIS ================= -->
  <section class="pod">
    <div class="pod-head">
      <div>
        <div class="pod-name">Cross-Show Synthesis</div>
        <div class="pod-host">今日三條線，其實係同一條</div>
      </div>
      <div class="badge quiet">綜合</div>
    </div>

    <h2 class="ep-title">今日三條線</h2>

    <h3>1. 巴菲特之死：兩種遺產</h3>
    <p>All-In 講的是<strong>制度遺產</strong>——沒有 Buffett 的 Berkshire，還能不能維持那種「股東信 + 股東會 + 長期主義」的公開承諾？MFM 講的是<strong>個人作業系統</strong>——內在記分卡、集中持倉、不做預測、容許複利慢慢跑。同一個人，兩個尺度。對 James 的實用結論：制度會隨人走，但作業系統可以複製。</p>

    <h3>2. Nvidia：key-man risk 的活教材</h3>
    <p>12 日內 fire-and-rehire，是 corporate governance 的極端案例。它告訴你：當一個人的不可替代性高到某個程度，董事會的所有程序都只是形式。這對任何持有 Nvidia（或任何創辦人主導公司）的人來說，是一個必須定價的風險——不是因為 Jensen 會再辭職，而是因為你現在知道，制度攔不住他。</p>

    <h3>3. 密碼學：你的資產安全假設，可能有保質期</h3>
    <p>Aaronson 的文章是今日最值得坐低慢慢讀的原文。重點不是「比特幣會不會歸零」，而是<strong>「難」這個概念正在被重新定義</strong>。如果 AI 可以在幾個月內攻穿多個被認為需要幾十年才能解決的數學問題，那麼所有建立在「計算困難」之上的系統——加密、簽章、身份驗證——都需要一次壓力測試。</p>

    <div class="insight">
      <p><strong>如果你只有 10 分鐘：</strong>聽 All-In 的 55:55 那段（加密恐慌），然後讀 Aaronson 原文；聽 MFM 的 1:03:05–1:19:05（投資演化與人生），其餘可以略過。Buffett 的部分，兩集都值得，但 MFM 的版本更深。</p>
    </div>
  </section>

  <!-- ================= ACQUIRED ================= -->
  <section class="pod">
    <div class="pod-head">
      <div>
        <div class="pod-name">Acquired</div>
        <div class="pod-host">Host: Ben Gilbert &amp; David Rosenthal</div>
      </div>
      <div class="badge quiet">最近無更新</div>
    </div>

    <h2 class="ep-title">最近無更新（已 48 日）</h2>
    <div class="ep-sub">最後一集：Seinfeld · 發佈 2026-10-18</div>

    <p class="quiet-note">Acquired 由 10 月 18 日播出《Seinfeld》之後，已經 <strong>48 日</strong>沒有新集。這個節目通常是每月一集的大型公司史，48 日仍在合理範圍，但已接近上限。值得注意的是，《Seinfeld》不是典型的公司拆解，而是一次關於「文化產品如何定價」的實驗——收視率、重播權、串流時代的版權經濟。如果 12 月中之前仍無更新，下次掃描應主動檢查其官網與 Apple 索引，確認不是 feed 問題。</p>

    <h3>最後已知劇集</h3>
    <ul class="last-eps">
      <li>Seinfeld<span class="d">2026-10-18 · 單集長篇 · 文化產品與版權經濟</span></li>
    </ul>
  </section>

  <!-- ================= FOUNDERS ================= -->
  <section class="pod">
    <div class="pod-head">
      <div>
        <div class="pod-name">Founders</div>
        <div class="pod-host">Host: David Senra</div>
      </div>
      <div class="badge quiet">最近無更新</div>
    </div>

    <h2 class="ep-title">最近無更新（已 18 日）</h2>
    <div class="ep-sub">最後一集：#440 The Most Inspiring Autobiography I've Ever Read: Born of This Land: Chung Ju-yung · 發佈 2026-11-17</div>

    <p class="quiet-note">Founders 由 11 月 17 日之後沒有新集，距今 <strong>18 日</strong>。David Senra 的正常節奏是每週一至兩集，18 日是明顯偏長的空窗。最後一集講現代集團創辦人鄭周永（Chung Ju-yung）的自傳《Born of This Land》——由一個逃離北韓的農家少年，做到韓國最大財閥。這一集的核心不是「成功學」，而是「一個人在沒有資源、沒有學歷、沒有人脈的條件下，如何用純粹的執行力把不可能變成工程問題」。</p>

    <h3>最後已知劇集</h3>
    <ul class="last-eps">
      <li>#440 The Most Inspiring Autobiography I've Ever Read: Born of This Land: Chung Ju-yung<span class="d">2026-11-17 · 鄭周永自傳 · 現代集團</span></li>
    </ul>
  </section>

  <!-- ================= KNOWLEDGE PROJECT ================= -->
  <section class="pod">
    <div class="pod-head">
      <div>
        <div class="pod-name">The Knowledge Project</div>
        <div class="pod-host">Host: Shane Parrish · Farnam Street</div>
      </div>
      <div class="badge quiet">昨日已覆蓋</div>
    </div>

    <h2 class="ep-title">Ron Johnson: Building the Apple Store with Steve Jobs</h2>
    <div class="ep-sub">發佈 2026-12-03 · 已在 12 月 4 日報告深度拆解 · 公開上線 12 月 8 日</div>

    <p class="quiet-note">昨日已完整拆解，今日不重複。重點回顧：Apple Store 的設計不是「賣電腦」，而是「一半面積賣貨、一半面積移除恐懼」；Genius Bar 的靈感來自酒店吧枱；初代店年收入 1,000 萬美元、打和點 1,500 萬美元，即每店皆蝕；解法是縮細舖面兼砍走 Steve Jobs 最愛的設計元素。Ron Johnson 給 Steve Jobs 的史丹福演講評分是 <strong>B+</strong>。</p>
  </section>

  <!-- ================= DIARY OF A CEO ================= -->
  <section class="pod">
    <div class="pod-head">
      <div>
        <div class="pod-name">The Diary of a CEO</div>
        <div class="pod-host">Host: Steven Bartlett</div>
      </div>
      <div class="badge quiet">昨日已覆蓋</div>
    </div>

    <h2 class="ep-title">Most Replayed Moment: Emma Grede — My Hidden Advantage As A Self-Made Founder</h2>
    <div class="ep-sub">發佈 2026-12-04 · 已在 12 月 4 日報告拆解 · 精華重播片段</div>

    <p class="quiet-note">昨日已覆蓋。這是 Emma Grede（Skims 共同創辦人、Good American CEO）的「Most Replayed Moment」精華，核心講她作為自製創辦人的「隱藏優勢」——不是資源，而是<strong>對被低估市場的直覺</strong>，以及婚姻／合作關係中每週不可讓步的一件事。完整訪談的深度內容，待下一集正式播出再拆。</p>
  </section>

  <footer>
    <strong>掃描方法：</strong>6 個 RSS feeds 全數 HTTP 200；GUID 對比 state.json，識別出 2 集新內容。所有事實核對至節目官方 shownotes、節目引用之原始報導（WSJ / NYT / Reuters / CNN / Fox40 / Spectrum Local News）及 Scott Aaronson 原文。無逐字稿的集數，分析部分已明確標示。<br>
    <strong>生成時間：</strong>__GEN__ · <strong>報告日期：</strong>__DATE__<br>
    <strong>Repo：</strong><a href="https://github.com/JMOKSZ/mindset-podcasts">github.com/JMOKSZ/mindset-podcasts</a> · <strong>Pages：</strong><a href="https://jmoksz.github.io/mindset-podcasts/">jmoksz.github.io/mindset-podcasts</a>
  </footer>

</div>
"""

body = body.replace("__DATE_ZH__", DATE_ZH).replace("__GEN__", GEN).replace("__DATE__", DATE)

doc = f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>思維播客日報 · {DATE}</title>
<style>{css}</style>
</head>
<body>
{body}
</body>
</html>
"""

out = BASE / f"daily-report-{DATE}.html"
out.write_text(doc, encoding="utf-8")
print("wrote", out, len(doc), "bytes")
print("generated at", GEN)
