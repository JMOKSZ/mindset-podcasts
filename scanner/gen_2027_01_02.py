#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import re

BASE = "/root/.openclaw/workspace/mindset-podcasts"
DATE = "2027-01-02"
STAMP = "2027-01-02 09:53 UTC"

src = open(f"{BASE}/daily-report-2027-01-01.html", encoding="utf-8").read()
style = re.search(r"<style>.*?</style>", src, re.S).group(0)

BODY = r"""
<header class="top">
    <div class="kicker">Mindset Podcast Daily Scan · 六個節目 · 為 James 而設</div>
    <h1>27 年先成名，365 日熄屏幕</h1>
    <div class="meta">2027-01-02（星期六）· 報告產生 2027-01-02 09:53 UTC / 2027-01-02 17:53 HKT · 6 個 feed 全部 HTTP 200 · 170 條 entries 逐條對 GUID · 2 集新內容</div>
</header>

<div class="summary">
  <div class="stat"><div class="num">6/6</div><div class="lbl">Feed 成功</div></div>
  <div class="stat"><div class="num">2</div><div class="lbl">今日新集</div></div>
  <div class="stat"><div class="num">170</div><div class="lbl">本輪核對 entries</div></div>
  <div class="stat"><div class="num">3,080</div><div class="lbl">累計追蹤集數</div></div>
</div>

<p class="intro">2027 第二日，兩集新內容都係講<strong>時間點用</strong>，但方向剛剛相反：Founders #443 講 Cormac McCarthy 由 32 歲出第一本小說，到 59 歲先第一次真正成功——<strong>用 27 年換一個位置</strong>；My First Million #898 講 David Daines 由 11 小時 7 分屏幕時間，減到 0——<strong>用 365 日攞返每日 11 個鐘</strong>。一個係加法做到極致，一個係減法做到極致。兩集夾埋其實問同一條問題：<em>你每日嘅時間，其實賣咗俾邊個？</em></p>

<h3>今日掃描明細</h3>
<table class="tl">
  <tr><th>節目</th><th>抓取</th><th>最後一集</th><th>發佈</th><th>狀態</th></tr>
  <tr><td>Acquired</td><td>30</td><td>LEGO</td><td class="n">12/06</td><td>HTTP 200 · 無更新（第 27 日）</td></tr>
  <tr><td>Founders</td><td>30</td><td>#443 Cormac McCarthy</td><td class="n">01/02</td><td>HTTP 200 · <strong>新集（1 小時 7 分 36 秒）</strong></td></tr>
  <tr><td>All-In</td><td>30</td><td>2026 Bestie Awards…</td><td class="n">12/30</td><td>HTTP 200 · 無更新（週六檔未出）</td></tr>
  <tr><td>My First Million</td><td>30</td><td>This guy is going 365 days without using a screen</td><td class="n">01/01</td><td>HTTP 200 · <strong>新集（#898 · 31 分）</strong></td></tr>
  <tr><td>Knowledge Project</td><td>20</td><td>Joe Hudson: How to Quiet Your Inner Critic…</td><td class="n">12/31</td><td>HTTP 200 · 無更新（會員先行，公開 1/5）</td></tr>
  <tr><td>Diary of a CEO</td><td>30</td><td>Most Replayed Moment… Dr Joe Dispenza</td><td class="n">01/01</td><td>HTTP 200 · 無更新（第 1 日）</td></tr>
</table>

<p>昨日預測 Founders 會喺 1/1–1/4 出新集，果然今朝 02:58 UTC 上線，係新號碼集 <strong>#443</strong>——即係話聖誕嗰集《The Life of Jesus》真係重播，唔係新錄。MFM 亦如預期喺 1/1 下午出 #898。All-In 週六檔到 09:53 UTC 仍未上 feed，稍後同日再出唔出奇（美西星期五錄、星期六上）。</p>

<h2 class="ep-title" style="margin-top:34px;font-size:29px;">今日主線：一個加、一個減</h2>
<div class="ep-sub">Founders #443 Cormac McCarthy（67:36）· MFM #898 David Daines / Year Unplugged（31 分）· 相隔 11 小時</div>

<p>Cormac McCarthy 係美國文學史上其中一個最極端嘅「慢」案例：12 本小說、2 齣舞台劇、5 個劇本，橫跨 60 年；頭 27 年得批評界留意、市場幾乎唔理；到 59 歲《All the Pretty Horses》先拿 National Book Award，73 歲《The Road》拿普立茲獎。David Daines 係另一個極端：做一個 n=1 實驗，把 11 小時 7 分屏幕時間直接歸零，用四種腦掃描、認知測試、血液同睡眠數據，去量度「冇屏幕之後，人會攞返啲乜」。兩集都冇賣心靈雞湯，只有一個共同結論：<strong>你唔會因為知道而改變，你只會因為設計咗一個環境而改變。</strong></p>

<!-- ============ FOUNDERS ============ -->
<section class="pod">
  <div class="pod-head">
    <div>
      <div class="pod-name">Founders</div>
      <div class="pod-host">Host: David Senra · 讀書：《Cormac McCarthy: A Legacy Revisited》(Tracy Daugherty)</div>
    </div>
    <span class="badge">新集 · #443</span>
  </div>

  <h2 class="ep-title">#443 Cormac McCarthy</h2>
  <div class="ep-sub">發佈：2027-01-02 02:58 UTC · 1 小時 7 分 36 秒（4,056 秒）· <a href="https://www.founderspodcast.com/episodes/443-cormac-mccarthy">節目頁</a> · Apple 頁（Founders id 1141877104）</div>

  <div class="one-line">一個 20 世紀最偉大嘅美國小說家，32 歲出第一本書，59 歲先第一次被市場真正看見，73 歲拿普立茲獎；佢中間嗰 27 年冇轉行，冇寫暢銷書，冇上電視——只係繼續寫。</div>

  <div class="status-grid">
    <div><span class="k">集數類型</span><span class="v">David Senra 讀書式傳記拆解（非訪談）</span></div>
    <div><span class="k">書目</span><span class="v">《Cormac McCarthy: A Legacy Revisited》 by Tracy Daugherty</span></div>
    <div><span class="k">主角</span><span class="v">Cormac McCarthy（1933–2023），美國小說家</span></div>
    <div><span class="k">長度</span><span class="v">1 小時 7 分 36 秒 · #443</span></div>
  </div>

  <div class="quiet-note"><strong>資料說明：</strong>Founders 嘅 RSS 描述今集只有一句「What I learned from reading Cormac McCarthy: A Legacy Revisited by Tracy Daugherty.」——同 #442 那種逐分鐘引文唔同，今集冇公開 show notes 亦冇 Apple 逐字引文。以下生平資料取自公開傳記紀錄（Wikipedia 條目、出版社資料、普遍報道），<strong>唔係逐字聽寫</strong>；講「Senra 觀點」嘅部分係依 Founders 一貫框架解讀，已清楚分開標示。</div>

  <h3>呢個人係邊個</h3>
  <p>Cormac McCarthy（本名 Charles Joseph McCarthy Jr.）1933 年 7 月 20 日生於羅德島 Providence，喺田納西 Knoxville 長大。1951 年入讀 University of Tennessee，讀咗兩年就退學，加入美國空軍（1953–1957）。退伍後返大學讀文學，之後再退學，搬到芝加哥、去過阿拉斯加、靠打散工維生——呢段時間佢開始寫第一本小說。</p>
  <p>1965 年，《The Orchard Keeper》由 Random House 出版，當時 32 歲，編輯係 Albert Erskine（福克納嘅編輯）。之後係《Outer Dark》(1968)、《Child of God》(1973)——三本都係南方哥德，評論唔錯，銷量好差。第四本《Suttree》寫咗差不多 20 年（1979 年出版），係佢自己最重視嘅一本。1981 年拿到 MacArthur Fellowship（所謂「天才獎」），有咗一筆錢，佢搬去西南部，做咗大量邊境歷史研究，寫出《Blood Meridian》(1985)——今日公認係佢嘅代表作，但當年銷量冷淡。</p>
  <p>轉折點係 1992 年：《All the Pretty Horses》同時拿 National Book Award 同 National Book Critics Circle Award，佢 59 歲，第一次真正上到暢銷榜。之後有《The Crossing》(1994)、《Cities of the Plain》(1998) 完成邊境三部曲；《No Country for Old Men》(2005) 改編電影由 Coen 兄弟拍，2007 年拿四項奧斯卡包括最佳電影；《The Road》(2006) 拿 2007 年普立茲小說獎同 James Tait Black Memorial Prize。佢最後兩本《The Passenger》同《Stella Maris》喺 2022 年出版，2023 年 6 月 13 日喺 Santa Fe 離世，89 歲。</p>
  <p>佢亦係 Santa Fe Institute 嘅長期成員，2017 年喺度發表論文〈The Kekulé Problem〉，講潛意識同一語言的起源——一個寫小說嘅人同理論物理學家、生物學家混埋一齊，呢個細節充分解釋佢晚期作品點解越寫越哲學。</p>

  <h3>時間線：27 年係咩概念</h3>
  <table class="tl">
    <tr><th>年</th><th>歲</th><th>事件</th><th>市場反應</th></tr>
    <tr><td class="n">1965</td><td>32</td><td>首本小說《The Orchard Keeper》</td><td>評論好，銷量低</td></tr>
    <tr><td class="n">1979</td><td>46</td><td>《Suttree》（寫了近 20 年）</td><td>評論好，銷量低</td></tr>
    <tr><td class="n">1985</td><td>52</td><td>《Blood Meridian》</td><td>當年冷淡，後來封神</td></tr>
    <tr><td class="n">1992</td><td>59</td><td>《All the Pretty Horses》</td><td>National Book Award · 首次暢銷</td></tr>
    <tr><td class="n">2006</td><td>73</td><td>《The Road》</td><td>2007 普立茲小說獎</td></tr>
    <tr><td class="n">2023</td><td>89</td><td>Santa Fe 逝世</td><td>12 本小說 · 2 劇本 · 5 電影劇本</td></tr>
  </table>

  <h3>核心論點：一個「慢」到極致嘅職涯，拆出五條可搬走嘅原則</h3>
  <ul class="depth">
    <li><strong>① 前 27 年唔係「失敗期」，係「存貨期」。</strong>1965 到 1992，佢出咗五本長篇，全部 critics 有反應、市場冇反應。任何用「市場回報」做進度條嘅人，第 3 年就會放棄。<em>Senra 框架解讀：</em>創作者最大嘅風險唔係做得差，係用一個錯嘅時間尺度去判斷自己。</li>
    <li><strong>② 用低生活成本買時間。</strong>McCarthy 出名生活簡樸、唔追求物質；公開報道最經典嘅一個細節：佢 1963 年用 50 美元買嘅 Olivetti Lettera 32 打字機，一直用到 2009 年拿去 Christie's 拍賣，成交 254,500 美元，之後佢用 20 美元買咗部同款嘅二手機繼續寫。<strong>工具換代唔係產能問題；便宜嘅生活，先係長期創作嘅真正資本。</strong></li>
    <li><strong>③ Craft 用年計，唔用本計。</strong>《Suttree》寫咗近 20 年。60 年出 12 本小說，平均 5 年一本——唔係高產，係高密度。呢個同軟件世界「ship fast」相反：<em>某啲領域，質量嘅速度上限係時間，唔可以靠加班壓縮。</em></li>
    <li><strong>④ 聲譽係滯後指標，可以滯後幾十年。</strong>《Blood Meridian》1985 年出，當年評價同銷量都冷淡，今日被視為係佢嘅 magnum opus，有評論甚至叫佢做 Great American Novel。即係話：市場嘅即時反應，同作品嘅長期價值，相關性可以接近零。</li>
    <li><strong>⑤ 補助金同獎學金係「時間嘅投資」。</strong>1981 年 MacArthur Fellowship 冇令佢改變風格，只係令佢可以搬去西南部、做幾年研究。對創業者嘅翻譯：<em>一筆唔需要交數嘅錢，最值錢嘅用途係買「唔需要短期變現嘅時間」。</em></li>
  </ul>

  <h3>幾句原文（引文出處已標明）</h3>
  <blockquote>What I learned from reading Cormac McCarthy: A Legacy Revisited by Tracy Daugherty.
  <cite>Founders #443 官方節目描述（全集描述只有這一句）</cite></blockquote>

  <blockquote>War is god.
  <cite>Cormac McCarthy《Blood Meridian》(1985) · Judge Holden</cite></blockquote>

  <blockquote>Whatever in creation exists without my knowledge exists without my conscience.
  <cite>Cormac McCarthy《Blood Meridian》(1985) · Judge Holden</cite></blockquote>

  <div class="quiet-note"><strong>備註：</strong>上面兩句小說原文係 McCarthy 作品本身嘅名句，唔係本集主持講嘅話；今集冇公開逐字稿或引文時間碼，所以報告唔會假造「Senra 原話」。</div>

  <h3>點解一個文學家會上 Founders</h3>
  <p>Founders 由 2016 年做到今日 469 集，方法論一直冇變：David Senra 每週讀一本傳記，抽出入面可以搬去「做生意」嘅決策框架。佢引用 Marc Andreessen 嗰句做節目說明：<em>「幾千年嚟無數聰明人 run 過無數實驗，最後有人將呢啲教訓寫成一本書；用幾蚊同幾個鐘，你就可以得到別人一生累積嘅經驗。」</em>所以 Cormac McCarthy 上 Founders，唔係因為佢做生意得，而係因為佢提供一個極端樣本：<strong>一個人點樣喺完全冇市場回饋嘅情況下，維持 27 年嘅高強度創作標準。</strong></p>
  <p>對 James 呢類做產品／內容嘅人，最直接可借嘅係第 ① 同 ② 條：先檢查自己個「時間尺度」係季度定十年；再檢查自己嘅 burn rate 係唔係容許你捱一個長周期。其餘嘅（打字機、普立茲獎）係故事，唔係策略。</p>

  <h3>行業 insight：長周期資產正在被重新定價</h3>
  <p>2025–2026 年 AI 令短周期內容嘅邊際成本跌到零：一日可以出 50 條短片、10 篇文章。結果係「快」唔再係優勢，反而係「耐得住嘅作品」變稀缺。呢個亦解釋咗點解 Founders 近年越揀越多「長周期人物」——由 Buffett、Mike Tyson 到 McCarthy：<strong>當所有人都可以高速生產，唯一唔可以被複製嘅係一個人用幾十年養出嚟嘅品味同世界觀。</strong></p>
</section>

<!-- ============ MY FIRST MILLION ============ -->
<section class="pod">
  <div class="pod-head">
    <div>
      <div class="pod-name">My First Million</div>
      <div class="pod-host">Host: Sam Parr · 嘉賓：David Daines（Year Unplugged）</div>
    </div>
    <span class="badge">新集 · #898</span>
  </div>

  <h2 class="ep-title">This guy is going 365 days without using a screen</h2>
  <div class="ep-sub">發佈：2027-01-01 13:58 UTC · #898 · 31 分 · <a href="https://www.mfmpod.com/episodes/">節目頁</a> · <a href="https://yearunplugged.com/">Year Unplugged</a></div>

  <div class="one-line">佢每日平均 11 小時 7 分對著屏幕；2026 年 11 月 1 日開始，連續 365 日，手機、電腦、平板、電視全部歸零。佢唔係去修行，佢照樣返工、寫 email、出 X——用一部「AI 屏幕無關電話」。</div>

  <div class="status-grid">
    <div><span class="k">實驗</span><span class="v">Year Unplugged · 365 日無屏幕（2026-11-01 起）</span></div>
    <div><span class="k">基線</span><span class="v">11 小時 7 分／日屏幕時間（Mac + iPhone）</span></div>
    <div><span class="k">方法</span><span class="v">n=1 自我實驗 · 腦掃描、血液、認知、睡眠</span></div>
    <div><span class="k">主持</span><span class="v">Sam Parr 單人訪談</span></div>
  </div>

  <h3>遊戲規則：99% 消除，唔係坐監</h3>
  <p>David Daines 嘅定義好清楚：<strong>冇 smartphone、冇 laptop、冇 tablet、冇 TV，連 Kindle 都冇。</strong>但「日常屏幕」唔計——超市結帳篤十秒、恆溫器、路邊廣告牌；佢盡量避，但呢個係實驗唔係苦行：「99% elimination is enough」。醫療測試（例如認知測試）要睇屏幕係例外；一年入面去幾次演唱會都會見到屏幕。</p>
  <p>佢仲照樣工作（會做顧問），所以壓力變化唔會係因為「唔使做嘢」。佢點出 post？細團隊幫佢剪片；email 同 X 由佢<strong>手寫</strong>，再交由一部自製「Screenless Phone」：「我寫命令落紙，放入槽，一個 custom AI agent 掃描文字再執行——send email、send text、post to X，回覆就用紙印出嚟。」呢個設計係全集最聰明嘅一點：<strong>佢冇退出科技，佢係將科技壓縮成一個只做「輸出」、唔做「餵養」嘅介面。</strong></p>

  <h3>佢量度咩：唔止「感覺好咗」</h3>
  <p>官網 biomarkers 頁列咗四類腦影像（fNCI 任務型 fMRI、靜息態 fMRI、定量 MRI、PET-CT），每類分月／分階段重測；認知測試由 Steinmann Health 做，前後兩日測試，半年後同一年後再測；血液「一年 160+ 項 lab tests」由 Function 提供（付費合作，網站有 $25 credit link）。身體方面：Oura 睡眠、24 小時唾液皮質醇／褪黑素、血壓（家用血壓計，每週）、體重、年度 MRI 體組成、眼科檢查。</p>

  <table class="tl">
    <tr><th>指標</th><th>數值</th><th>備註</th></tr>
    <tr><td>屏幕時間（基線）</td><td class="n">11 小時 7 分／日</td><td>Mac + iPhone，重疊只計一次（Timing app）</td></tr>
    <tr><td>睡眠（Oura）</td><td class="n">7.3 小時 · +20.5%</td><td>30 日平均 vs 10 月基線；FAQ 自述「平均多睡一小時」</td></tr>
    <tr><td>高壓力時間</td><td class="n">82 分鐘／日</td><td>30 日平均（HRV 推算）</td></tr>
    <tr><td>血壓</td><td class="n">116/59 mmHg</td><td>12 月 27 日，家用血壓計</td></tr>
    <tr><td>體重</td><td class="n">150.8 lb</td><td>12 月 27 日</td></tr>
    <tr><td>視力</td><td class="n">右 20/25 · 左 20/40</td><td>10 月 27 日基線，輕度近視、左眼較弱</td></tr>
    <tr><td>腦 fNCI</td><td class="n">54 區中 12 低活躍、7 過度活躍</td><td>基線標為 mildly impaired；執行功能 9 區中 2 低、1 高</td></tr>
    <tr><td>褪黑素</td><td class="n">中午／夜晚 &lt;1.0 pg/mL</td><td>4 個時點中 2 個低；皮質醇四個時點全部正常</td></tr>
  </table>

  <div class="quiet-note"><strong>要留神嘅細節：</strong>① 呢個係 n=1 自我實驗，作者自己喺 FAQ 講明「唔係臨床試驗」，數據變化可能來自「無屏幕嘅生活」整體（睡眠、活動、社交），唔可以單獨歸因屏幕。② 頁面進度條寫住「Baseline 0/365」，但 FAQ 本文（我 1/2 抓取時）自稱 day 56——即係網站計數器未更新，唔係冇開始。③ 所有數據係實驗者自報兼第三方儀器，未經同行評審。</div>

  <h3>核心論點（依官方 show notes 章節順序）</h3>
  <ul class="depth">
    <li><strong>①「無屏幕」第一個改善唔係心情，係睡眠。</strong>時間碼 07:30「The results after 30 days without screens」；FAQ 亦直接講「sleep was the first thing to improve... sleeping an hour more per night on average」。呢點同生物學預期一致：屏幕延遲入睡，先切走最大嗰塊影響。</li>
    <li><strong>② 唔需要辭工先做到。</strong>08:49「How to go screenless without quitting your job」——佢自己就係用 AI 電話＋團隊維持工作。「全戒」之所以可持續，係因為佢設計咗一個唔需要意志力嘅替代介面，而唔係靠紀律。</li>
    <li><strong>③ 11 個鐘嘅意義：你唔係「多咗時間」，你係「要決定點用」。</strong>14:05「What do you do with 11 extra hours a day?」呢一章係真實問題：多咗 11 個鐘唔會自動變生產力，可以變更懶。實驗最難嘅部分唔係戒斷，係<strong>填滿</strong>。</li>
    <li><strong>④ 關係會暴露真相。</strong>16:07「How going screenless affects relationships」＋ 17:00「What David misses most」——屏幕唔止係個人習慣，係共同生活嘅默認語言；你單方面抽走，身邊人要重新協商。</li>
    <li><strong>⑤ 離線正在變成奢侈品。</strong>19:06「Is being offline the new luxury?」＋ 10:10「The economics of going offline」——當大部分服務預設「要 app、要 screen」，拒用屏幕嘅成本（時間、金錢、社交摩擦）就越嚟越高，於是「離線」由貧窮象徵變成階級象徵。呢個係全集最值錢嘅商業洞察。</li>
  </ul>

  <h3>佢點將實驗變成生意</h3>
  <p>show notes 直接有兩章咁寫：10:52「Turning the experiment into a business」、22:51「Predictions for day 365」。實際見到嘅商業結構有幾層：</p>
  <ul class="depth">
    <li><strong>內容：</strong>Substack newsletter（yearunplugged.substack.com，我抓取時 archive 仍未有 post，屬 early stage）、X account（@davidd_org，有「Screenless Saturdays」固定欄）、YouTube 發佈會影片。</li>
    <li><strong>Lead magnet：</strong>免費「80/20 Guide to Going Screenless」（HubSpot 連結——即係就算唔上 podcast 都攞到名單）。</li>
    <li><strong>聯盟／合作：</strong>Function Health（160+ lab tests 嘅檢驗服務）有明確 paid partnership 標示同 $25 credit。</li>
    <li><strong>產品伏線：</strong>「Screenless Phone」——如果 AI agent 可以幫你處理 email／X／SMS，呢部機本身就係一個產品類別（"a phone for people who don't want screens"）。</li>
    <li><strong>敘事資產：</strong>365 日倒數本身就有訂閱節奏：day 30、day 90、day 180、day 365 每個里程碑都係一次內容發佈。</li>
  </ul>

  <blockquote>What is our relationship with technology costing us? And could there be a better way?
  <cite>Year Unplugged FAQ · David Daines</cite></blockquote>

  <blockquote>I started out averaging eleven hours of screen time per day. Then it went to zero on November 1st. ... sleep was the first thing to improve ... I'm sleeping an hour more per night on average.
  <cite>Year Unplugged FAQ（2027-01-02 抓取）</cite></blockquote>

  <blockquote>I write commands on paper, put them in a slot, and a custom AI agent scans the text and follows my instructions: send an email, send a text, post to X, etc. Replies print out on paper.
  <cite>Year Unplugged FAQ · Screenless Phone 運作方式</cite></blockquote>

  <h3>行業 insight：2027 第一個「反科技」產品類別</h3>
  <p>呢集表面上係 lifestyle 訪談，實際係一個新品類嘅 pitch。過去數碼排毒產品賣嘅係「時間限制」（app blockers、focus mode、Forest）；Year Unplugged 賣嘅係另外三樣：<strong>(1) 可量度嘅身體證據（腦掃描、IQ、荷爾蒙）；(2) 一個身份（offline as luxury）；(3) 一個替代介面（AI 幫你操作，但唔畀你 scroll）。</strong>如果佢 day 365 數據有顯著變化（特別係認知測試同腦影像），呢個會由「個人實驗」變成「旗艦證據」，然後好可能出現 B2B 版本：企業高管 screen-free retreat、screen-free 會議室、screenless device。</p>
  <p>反面亦要講：screen-free 唔係人人做得到——佢自己都係「有用團隊、有本錢、有醫療夥伴」嘅人。呢個實驗嘅階級性，正正就係佢第 ⑤ 條講嘅「offline as new luxury」：<strong>當一件好處要花錢同特權先買到，佢就會變成身份商品。</strong></p>
</section>

<h2 class="ep-title" style="margin-top:34px;font-size:29px;">對讀：兩集夾埋，講咗三件事</h2>
<div class="ep-sub">McCarthy（27 年）× Daines（365 日）× 時間預算</div>

<h3>一、你嘅時間尺度，決定你嘅人生形狀</h3>
<p>McCarthy 嘅故事係「長周期複利」：頭 27 年市場回報係零，但作品同聲譽一直喺度疊；到咗臨界點，一次過爆出嚟（59 歲 National Book Award、73 歲普立茲）。Daines 嘅故事係「短周期減法」：唔係等 27 年後爆，而係由 11 月 1 日起每日少 11 個鐘。兩者都係同一樣：<strong>把時間由「默認使用者」手上，拿返自己做主。</strong></p>

<h3>二、改變環境，唔好靠改變意志力</h3>
<p>McCarthy 用嘅係「低 burn rate + 一張書桌」：環境令佢可以唔理市場；Daines 用嘅係「紙筆 + AI agent」：環境令佢唔使碰屏幕。兩集都冇講「我要堅持」——佢哋講嘅係<strong>設計一個令正確行為變成最容易選項嘅系統</strong>。呢點同 12/28 MFM #896 Jesse Itzler 嘅年度規劃、KP Joe Hudson 嘅「兩日實驗」係同一條線。</p>

<h3>三、「退休」係錯誤問題，正確問題係「你賣咗幾多鐘頭」</h3>
<p>Daines 把「11 個鐘」當成一個可量度負債來處理；McCarthy 一生人嘅自由，係用低消費換返嚟。對 James 嘅直接翻譯：<strong>如果你今日想知自己嘅人生成本，唔係睇年薪，係睇你每日有幾多鐘頭可以自由分配。</strong></p>

<h3>今日可以照做嘅四個動作</h3>
<ul class="depth">
  <li><strong>① 查一次自己嘅真實屏幕時間（唔係估）：</strong>iPhone iOS／Timing／RescueTime 都做到，睇 7 日平均。冇基線就冇實驗。</li>
  <li><strong>② 揀一個「99% 消除」嘅小版本：</strong>唔好學人戒一年。跟 Daines 嘅 80/20 思路：只戒「床頭手機」或「餐桌手機」30 日，量睡眠。</li>
  <li><strong>③ 寫一個 27 年算式：</strong>揀一件你想做十年嘅事，問「如果 27 年後先有人認，我仲會唔會做？」如果會，先係你真正嘅項目。</li>
  <li><strong>④ 計一次自己嘅 burn rate：</strong>月支出 × 12，睇你換到幾多年「唔交數嘅時間」——呢個就係 McCarthy 版本嘅自由。</li>
</ul>

<h3>另外四台：最近無更新 · 最後已知劇集</h3>

<section class="pod">
  <div class="pod-head">
    <div>
      <div class="pod-name">Acquired</div>
      <div class="pod-host">Host: Ben Gilbert &amp; David Rosenthal</div>
    </div>
    <span class="badge quiet">最近無更新</span>
  </div>
  <h2 class="ep-title">LEGO</h2>
  <div class="ep-sub">最後一集：2026-12-06 · 4 小時 01 分 · <a href="https://jmoksz.github.io/mindset-podcasts/daily-report-2026-12-07.html">12/07 完整拆解</a></div>
  <ul class="depth">
    <li><strong>本輪狀態：</strong>距最後一集第 27 日，仍在 28–48 日月更區間，無異常。</li>
    <li><strong>下一集窗口：</strong>1 月上旬（1/3–1/10）；若 1/10 仍未出，查 feed。</li>
  </ul>
</section>

<section class="pod">
  <div class="pod-head">
    <div>
      <div class="pod-name">All-In</div>
      <div class="pod-host">Host: Chamath · Jason · Sacks · Friedberg</div>
    </div>
    <span class="badge quiet">最近無更新</span>
  </div>
  <h2 class="ep-title">All-In's 2026 Bestie Awards and Reactions to the US bombing Cuba</h2>
  <div class="ep-sub">最後一集：2026-12-30 20:05 UTC · <a href="https://jmoksz.github.io/mindset-podcasts/daily-report-2026-12-31.html">12/31 完整拆解</a></div>
  <ul class="depth">
    <li><strong>本輪狀態：</strong>距 3 日。週六檔（美國週五錄）到 09:53 UTC 仍未見，稍後同日出現屬正常。</li>
    <li><strong>下一集窗口：</strong>1/2–1/3；主題大概率係 2027 開年政策／市場。</li>
  </ul>
</section>

<section class="pod">
  <div class="pod-head">
    <div>
      <div class="pod-name">The Knowledge Project</div>
      <div class="pod-host">Host: Shane Parrish</div>
    </div>
    <span class="badge quiet">最近無更新</span>
  </div>
  <h2 class="ep-title">Joe Hudson: How to Quiet Your Inner Critic Without Losing Your Edge</h2>
  <div class="ep-sub">最後一集：2026-12-31 10:55 UTC（會員先行）· 公開版 2027-01-05 · <a href="https://jmoksz.github.io/mindset-podcasts/daily-report-2027-01-01.html">1/1 完整拆解</a></div>
  <ul class="depth">
    <li><strong>本輪狀態：</strong>距 2 日；公開版 1/5 上線，屆時可補逐字稿引用。</li>
    <li><strong>下一集窗口：</strong>1/7（週四檔）或 1/14。</li>
  </ul>
</section>

<section class="pod">
  <div class="pod-head">
    <div>
      <div class="pod-name">The Diary of a CEO</div>
      <div class="pod-host">Host: Steven Bartlett</div>
    </div>
    <span class="badge quiet">最近無更新</span>
  </div>
  <h2 class="ep-title">Most Replayed Moment: How To Make Your New Year's Resolutions Actually Stick — Dr Joe Dispenza</h2>
  <div class="ep-sub">最後一集：2027-01-01 06:00 UTC · 31 分 12 秒剪輯 · <a href="https://jmoksz.github.io/mindset-podcasts/daily-report-2027-01-01.html">1/1 完整拆解</a></div>
  <ul class="depth">
    <li><strong>本輪狀態：</strong>距 1 日，正常（常規週一、週四檔）。</li>
    <li><strong>下一集窗口：</strong>1/4–1/5。</li>
  </ul>
</section>

<h3>下週要盯</h3>
<table class="tl">
  <tr><th>日期</th><th>節目 / 事件</th><th>為何要盯</th></tr>
  <tr><td class="n">01/02–01/03</td><td>All-In 週六檔</td><td>截至 09:53 UTC 未上 feed；2027 第一集大機會講政策／市場</td></tr>
  <tr><td class="n">01/04</td><td>MFM 週一檔 + DOAC</td><td>MFM 週一常規；DOAC 週一檔新集</td></tr>
  <tr><td class="n">01/05（二）</td><td>KP Joe Hudson 公開版</td><td>公開頁／逐字稿上線，可補全文引用</td></tr>
  <tr><td class="n">01/07（四）</td><td>KP 週四檔</td><td>Joe Hudson 後下一集</td></tr>
  <tr><td class="n">01/03–01/10</td><td>Acquired 新片窗口</td><td>LEGO 之後首集；1/10 仍未出就查 feed</td></tr>
</table>

<p class="intro" style="margin-top:22px;">一句總結：<strong>McCarthy 教你用 27 年換一樣值得嘅嘢；Daines 教你用 365 日攞返每日 11 個鐘。兩集都唔係叫你「加油」，係叫你計數。</strong>掃描器每日 09:53 UTC 自動接力，有新集即拆。</p>

<div class="footer">
  報告由 Vee Mok 自動生成 · 資料來源：6 個官方 RSS feed（全部 HTTP 200，170 條 entries）＋ 官方節目描述 ＋ 公開傳記／官網資料<br>
  今日新集：2（Founders #443 · Cormac McCarthy；MFM #898 · Year Unplugged）；掃描器 <code>scanner/scan_2027_01_02.py</code>；state.json 已更新 lastScan · 2027-01-02 09:53 UTC<br>
  <a href="https://jmoksz.github.io/mindset-podcasts/">mindset-podcasts 首頁</a> · 前一日 <a href="https://jmoksz.github.io/mindset-podcasts/daily-report-2027-01-01.html">2027-01-01 報告</a>
</div>

"""

html = f"""<!DOCTYPE html>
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

open(f"{BASE}/daily-report-{DATE}.html", "w", encoding="utf-8").write(html)
print("wrote", len(html), "chars")
