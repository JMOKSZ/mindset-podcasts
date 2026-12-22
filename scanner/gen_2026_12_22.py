#!/usr/bin/env python3
import datetime

BASE = "/root/.openclaw/workspace/mindset-podcasts"
NOW_UTC = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
hkt = datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=8)
NOW_HKT = hkt.strftime("%Y-%m-%d %H:%M HKT")

CSS = open("/tmp/report.css").read()

QUIET = [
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
        "note": "今日 feed HTTP 200，25 條 entry，新 GUID 為 0。12/21 已掃描，完整拆解見 12/21 報告。",
        "line": "三個順風、五個動作、一條 $17 起嘅 lead 管道：2027 年最容易嘅唔係賺錢，係說服人買。",
        "cadence": "每週 2–3 集（多數一／四／五）。下一集最可能 12/24–12/25。",
        "remark": "主拆解見 <a href=\"daily-report-2026-12-21.html\">12/21 報告</a>；Rick Rubin 12/18 見 <a href=\"daily-report-2026-12-18.html\">12/18</a>；Joe Hudson 12/17 見 <a href=\"daily-report-2026-12-17.html\">12/17</a>。",
    },
]


def quiet_card(p):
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


HTML = """<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>思維播客日報 · 2026-12-22</title>
<style>__CSS__</style>
</head>
<body>
<div class="wrap">
  <header class="top">
    <div class="kicker">Mindset Podcast Daily Scan · 六個節目 · 為 James 而設</div>
    <h1>日本七個被低估的生意：把「更好」變成可以觸摸的體驗</h1>
    <div class="meta">2026-12-22（星期二）· 報告產生 __NOW_UTC__ / __NOW_HKT__ · 6 個 feed 全部 HTTP 200 · 1 集新內容（53 分鐘）</div>
  </header>

  <div class="summary">
    <div class="stat"><div class="num">6/6</div><div class="lbl">Feed 成功</div></div>
    <div class="stat"><div class="num">1</div><div class="lbl">今日新集</div></div>
    <div class="stat"><div class="num">5</div><div class="lbl">台靜默</div></div>
    <div class="stat"><div class="num">0</div><div class="lbl">失敗來源</div></div>
    <div class="stat"><div class="num">53m</div><div class="lbl">新內容長度</div></div>
  </div>

  <p class="intro">今日只有一個新 GUID：<strong>My First Million</strong> 12 月 21 日上架、53 分鐘的 Episode 894，嘉賓係 Steph Smith（前 Trends 主編、The Hustle 編輯，以「掃趨勢」聞名）。其餘五台全部 HTTP 200、零新集。呢集唔係普通清談——佢一次過帶回 10 個來自日本的具體生意案例，而且節目頁有完整逐字稿（約 59,000 字）。所以今日份報告係逐段拆：每個案例講清楚「日本做咗乜、點解成立、點抄去美國、要打幾多折」。英文引文全部取自節目逐字稿（只清走口語重複），中文係我翻譯；分析與嘉賓原話會分開標明。</p>

  <div class="quiet-note"><strong>Jev 前置篩查備註：</strong>把今日唯一新集摘要送入 <code>jev.py triage --profile news</code>，得 <code>worth 0.3 / category business / primary_source 0.24</code>。分數低係因為輸入只有 show notes、欠缺可核實數字；但核對完整逐字稿後確認係真實新集、且案例可驗證，按 fail-open 原則保留並拆解。呢個案例正好說明 Jev 適合做排序、唔宜單靠閾值硬砍。</div>

  <h3>今日掃描明細</h3>
  <table class="tl">
    <tr><th>節目</th><th>RSS entries</th><th>最後一集</th><th>發佈</th><th>狀態</th></tr>
    <tr><td>Acquired</td><td class="n">25</td><td>LEGO</td><td class="n">12/06</td><td>HTTP 200 · 無更新</td></tr>
    <tr><td>Founders</td><td class="n">25</td><td>#442 How Mike Tyson Was Brainwashed…</td><td class="n">12/18</td><td>HTTP 200 · 無更新</td></tr>
    <tr><td>All-In</td><td class="n">25</td><td>Lutnick Testifies, Market Rallies…</td><td class="n">12/19</td><td>HTTP 200 · 無更新</td></tr>
    <tr><td>My First Million</td><td class="n">25</td><td>#894 7 criminally overlooked ideas from Japan</td><td class="n">12/21</td><td><strong>HTTP 200 · 1 集新內容</strong></td></tr>
    <tr><td>Knowledge Project</td><td class="n">20</td><td>Year In Review: The Knowledge Project</td><td class="n">12/17</td><td>HTTP 200 · 無更新</td></tr>
    <tr><td>Diary of a CEO</td><td class="n">25</td><td>Passive Income Experts: They're Making $1M…</td><td class="n">12/21</td><td>HTTP 200 · 無更新</td></tr>
  </table>

  <section class="pod">
    <div class="pod-head">
      <div>
        <div class="pod-name">My First Million</div>
        <div class="pod-host">Host: Sam Parr &amp; Shaan Puri · 嘉賓：Steph Smith</div>
      </div>
      <span class="badge">今日新集 · 深度拆解</span>
    </div>

    <h2 class="ep-title">7 criminally overlooked ideas from Japan ft. Steph Smith</h2>
    <div class="ep-sub">Episode 894 · 2026-12-21 12:17 UTC · 53 分鐘 · <a href="https://www.mfmpod.com/podcast/7-criminally-overlooked-ideas-from-japan-ft-steph-smith">節目頁（含逐字稿）</a> · RSS GUID a18a5bb2-fce9-11f1-ba03-f7f4237736fb</div>

    <div class="one-line">日本人把「一杯咖啡」「一盒牛奶」「一隻雞」「一個枕頭」都當成可以被研究到極致的物件，然後向消費者解釋點解佢哋嘅版本更好。呢個「care 的經濟學」——不是技術突破，而是把 commodity 重新分類、重新定價——就係整集真正的可抄襲框架。</div>

    <div class="status-grid">
      <div><span class="k">主題</span><span class="v">從日本帶回美國的 10 個 commodity-upgrade 生意；消費者教育、體驗設計、高齡勞動、空屋套利、文化輸入</span></div>
      <div><span class="k">收聽建議</span><span class="v">如果只聽四段：03:09 咖啡 sommelier／06:13 北海道牛奶／19:58 高齡抹茶店／25:58 Akiya $5K 空屋</span></div>
    </div>

    <h3>一句總結：呢集實際講咗乜</h3>
    <p>題目叫「7 個被低估的日本 idea」，但 Steph 同 Sam／Shaan 傾落去，其實係同一條主線重複 10 次：<strong>你以為係 commodity 嘅嘢（咖啡、牛奶、雞、蘋果、蛋、枕頭、木頭），在日本都有人認真研究過「邊個版本最好、點分級、點令客人感受到差異」，然後收更高價。</strong>Steph 的原話係：「I've just become hyper aware of the differences across countries」，而 Sam 的總結係：「people have an infinite appetite for whatever is better, but there's this gap in companies actually educating people on what that better version is.」</p>
    <p>整集可以拆成三層：<strong>第一層是產品（咖啡、牛奶、雞、蘋果、蛋、枕頭）；第二層是體驗與勞動（coffee tasting、aging seniors 做 host、空屋改造＋Airbnb）；第三層是文化輸入（日本憑什麼成為「另一個世界」、美國人怎樣把日本當 input 工廠）。</strong>最後 Steph 把一切收束成一句：「the Japanese entrepreneurial market [is] called to care way more about a thing than you realized you could」。</p>

    <h3>嘉賓：點解 Steph Smith 值得聽</h3>
    <p><strong>Steph Smith</strong>：前 The Hustle 旗下趨勢出版物 Trends 的主編，現時做獨立研究／寫作（The Digits database，節目贊助連結提供 100+ 條「會定義下一個十年」的統計）；她過去十年每天的工作就是從互聯網角落找趨勢、找被忽略的生意。Sam 的介紹係：「steph's entire job is to find interesting trends」。她今次先講自己今年去日本三次、累計八次；她先生 Cal 亦一齊去，兩人都係「行山式」研究日本（包括做北海道牛奶 blind tasting）。</p>
    <p><strong>語境</strong>：她同 Sam／Shaan 已係第十次同台；Sam 形容她「superpower is spotting generational defining trends」。今集亦有一個副問題好重要：Sam 問她「你 spotting 咁多 trend，點解唔自己去做？」Steph 答自己「pretty risk intolerant」，喜歡做自己擅長的事、留在「happy place」；Sam 形容她同 Cal 係「cursed with happiness and contentment」。呢段係整集一個隱藏嘅「人生策略」主題（見下面第 9 段）。</p>

    <h3>核心論點 1：咖啡——把 latte 變成 wine tasting</h3>
    <p>Steph 的起點係東京的 <strong>Glitch Coffee</strong>（3–4 間分店）。佢唔係普通 cafè：店內擺出一整排豆，客人可以聞、可以揀「你想要咩 notes」——檸檬、莓果、威士忌感——然後咖啡師用你揀的豆做 latte。Steph 形容：「you choose your notes and then you have this latte and it tastes like melon or tastes like whiskey in this beautiful way」。</p>
    <table class="tl">
      <tr><th>案例</th><th>做法</th><th>價位／規模</th></tr>
      <tr><td><strong>Glitch Coffee（東京）</strong></td><td>單品豆、客人聞香選豆、可選熱／冷／latte；像 wine tasting 一樣講風味</td><td>約 $5 起跳，最貴可到 $40 一杯；只有 3–4 間店。Reddit r/espresso 有人話單品 Bolivia natural 一杯 $23「tasted incredible」</td></tr>
      <tr><td><strong>Cocoon（咖啡體驗店）</strong></td><td>Steph 自己去過兩次：付約 $100、坐 1–2 小時，菜單有 5 種不同咖啡 drink，唔一定係 latte；有冷萃加桃、加果乾等實驗性做法</td><td>高單價、時間長、像 tasting menu</td></tr>
    </table>
    <p>Sam 的反應係整集最好的一句總結：「coffee 已經係一個 solved problem，唔係四周都有咖啡店咩？」但 Steph 一講完，Sam 自己答：「you just blew the ceiling way higher」。呢個就係 commodity-upgrade 的核心：<strong>市場唔係冇咖啡，係冇「咖啡體驗」；你唔係賣新發明，係賣一個更高解像度的版本。</strong></p>
    <p>Steph 亦提到自己同 Cal 喺美國做過一次「Glitch 式」tasting 的延伸：買好多唔同來源的豆、比較風味。她認為這種 tasting 文化（salt &amp; straw 式的「試幾個小匙再揀」）可以搬到咖啡、朱古力、茶、橄欖油。</p>

    <h3>核心論點 2：牛奶——北海道只係「普通奶」，但對外人係 premium</h3>
    <p>Steph 話，她去 Glitch 之後才意識到：「the thing that actually makes these beans taste much better is the milk」。日本 cafè 用<strong>北海道牛奶</strong>——對日本人嚟講，北海道奶係全國約 <strong>50%</strong> 的牛奶來源，係「普通嘢」；但入口美國，就變成稀缺品：三藩市一間日本超市每隔幾個月才入一批，每次賣完，$6–7 一盒（約美國普通奶的兩倍價），Cal 影相時攞住成籃。</p>
    <p>她同 Cal 喺 SF 做過北海道奶 tasting（「not all Hokkaido milk are gonna be the same」），比較不同品牌。她的判斷：<strong>北海道只係一個產地標籤，唔係品牌</strong>——好似 Champagne 咁，可以有好多品牌；問題係「點解我哋冇？」</p>
    <p>Sam 問：如果我是 entrepreneur，想入口北海道奶，點解做唔到？Steph 答：主要係<strong>冷鏈同運輸成本</strong>（牛奶重、易壞），但她在 SF 的 anecdata 看到「willingness to pay double even triple」；每次入貨幾日內賣光，證明有需求。</p>
    <p><strong>A2 牛奶插曲</strong>：Steph 由「奶有分等級」延伸到 A1 vs A2 蛋白。她解釋，美國主流牛奶係 A1，因為過去幾十年育種標準化、只留一種牛；A2 係另一種天然形式，對部分人更好消化。她引述一位前 NFL 四分衛（OWYN 蛋白飲創辦人，OWYN 以數億美元賣出）之後創立的 <strong>Pioneer Pastures</strong>：同樣係奶，A2 版本可以有「double the protein, roughly half the sugar」——而且味道一樣。她自己的小朋友飲 A2 濃縮奶，30 克蛋白質，但成分表「just milk」，唔係 protein shake。她的結論：「I'm fully A2 milk-pilled now。」</p>
    <div class="quiet-note"><strong>事實核查：</strong>「A2 奶蛋白質雙倍、糖減半」係嘉賓在節目中的講法，取決於比較基準（濃縮 vs 普通奶、品牌配方）；唔好當成所有 A2 奶的普遍常識。A2 蛋白本身係天然存在，但「更易消化」對部分人有效、對其他人可能無分別，項目要自己做測試。</div>

    <h3>核心論點 3：雞、蘋果、蛋——「教育消費者」就係差價的來源</h3>
    <p>Sam 先講了一個不在日本、但同一個邏輯的案例：奧斯丁的肉店 <strong>Radius Butcher</strong> 出了一份「The Radius Guide to Bad, Better, and Great Chicken」。佢哋把雞按品種、飼料、收成年齡、處理方式分級，仲用顏色做視覺對比：最便宜的品牌雞「super white」、Whole Foods 的「a little bit more yellow」、最好的「bright yellow with some fat on there」。Sam 形容呢種對比好似「吸煙者對比健康肺」的廣告——你唔需要讀數據，一眼就知邊個好。</p>
    <p>Steph 接著講<strong>蘋果 tasting</strong>：大部分人知道自己喜歡邊種蘋果，但幾時真係坐低、一次過按順序試勻所有品種？她認為 tasting 本身可以係產品的一部分，唔止好玩，而係幫客人發現「自己嘅偏好」。</p>
    <p>Sam 更分享自己公司每兩星期做一次 blind tasting：買同一樣嘢五個價位（cheap → expensive），切好、貼標籤、公司同事一齊試，然後投票。做過蘋果、雪糕、H mart 的蜜瓜（$100 一個 vs 最便宜）、提子。之前喺 The Hustle 都做過。佢的結論：「people have an infinite appetite for whatever is better」。而市場缺口係：<strong>冇公司肯教客人乜嘢係「better」</strong>。</p>
    <p>Steph 補一個日本例子：<strong>蛋專門店</strong>——一間餐廳/concept 專門比較不同蛋；她覺得所有 commodity 都可以用同一條 formula：<strong>一，認真研究；二，用體驗／視覺／分級呈現；三，教客人分辨；四，收 premium。</strong></p>

    <h3>核心論點 4：高齡勞動——「元氣」的抹茶店</h3>
    <p>Steph 講東京一間叫 <strong>Jicha／Jicha-ba</strong>（音譯）的抹茶店，今年三月才開。賣點唔係茶，而係<strong>員工係「able senior」——平均年齡 73 歲</strong>。流程有兩個細節設計得很好：</p>
    <ul>
      <li><strong>Opt-in 對話：</strong>你打開紙仔點抹茶時，上面有 checkbox 問「would you like to talk to our senior staff and hang out with them」；你要主動剔先會安排你入小房間同長者傾五分鐘。Steph 話「they actually make you opt in, which is even better」——唔想社交的客人可以直接跳過，想聽故事的客人得到一個高質體驗。</li>
      <li><strong>員工可以隨時休息：</strong>店舖設計到長者「always warm chatter」，累咗可以 break；她說有個「grandchild system」——繁忙時客人可以幫手（她自己在場時未見到運行）。</li>
    </ul>
    <p>品牌非常刻意：t-shirt 印「Forever Young」同「元気」（genki，健康／有活力）；Instagram 文案、相片、制服全部走「swag grandparents」路線。Steph 話自己喺加拿大朋友同長者對話，長者唔識英文，畫圖解釋加拿大同日本國旗都係白底加紅色圓形（日本同加拿大國旗好似），覺得好窩心。</p>
    <p>Sam 的評語係：「this is the most random business idea」——但正因為佢隨機、真誠、有清晰 brand，先可以喺大量「aging population」服務入面突圍。Steph 認為呢個模式可以複製到好多地方：唔只抹茶，可以係咖啡、花店、修理、旅遊 guide。</p>

    <h3>核心論點 5：Akiya——9 百萬間空屋的套利</h3>
    <p>呢段係全集最具體、最可以計數的部分。Steph 定義：<strong>akiya（空き家）＝空置屋</strong>。日本因為人口老化、鄉村收縮，有大量冇人繼承的房屋。她引用的數字：<strong>900 萬間空屋、等於全日本住宅的 13.8%</strong>。</p>
    <table class="tl">
      <tr><th>項目</th><th>數字／做法</th></tr>
      <tr><td>價格</td><td>需要翻新的「pretty rundown」akiya：<strong>$5,000–$10,000</strong>；已翻新、可即住的「turnkey」：約 <strong>$100,000</strong>；all-in（自己翻新）亦約 $100k</td></tr>
      <tr><td>擁有權</td><td>外國人可以直接買，<strong>唔需要國籍或居留權</strong>（Steph 強調呢點喺好多國家唔成立）</td></tr>
      <tr><td>市場平台</td><td>Akiya banks、Akiya Mart 等網站；有啲屋「haunted」——如果前一任去世，部分日本人唔想住，價格會更低</td></tr>
      <tr><td>創作者模式</td><td>Anton in Japan：YouTube 70 萬+ 訂閱、2 億+ 觀看；買平屋、自己翻新（$50–100k），拍片、然後放 Airbnb，年收 $50k+；有自己網站 japanhouses.com</td></tr>
      <tr><td>小鎮活化</td><td>Steph 在一個叫「Tomura」的小鎮（音譯）見過一群美國人買起 akiya、想活化整個鎮；有人每年春季、秋季各住兩個月，其餘時間返 LA</td></tr>
    </table>
    <p>Sam 問：點解會有人放棄祖先的屋？Steph 答：人口收縮、繼承人唔要、或者根本冇繼承人。她亦提醒：唔好以為日本人好 welcome 外國人掃平屋——過去兩三年外國買家／旅客大增，已開始有反感；文化衝擊係真實成本。</p>

    <h3>核心論點 6：森林浴、檜木、CNC——「五感」與材料</h3>
    <p>Steph 由最宏觀的「forest bathing」講到最具體的木製品：</p>
    <ul>
      <li><strong>Shinrin-yoku（森林浴）：</strong>低衝擊的 mindfulness——慢慢喺樹林行。Sam 話呢個就係「a walk in the park」，Steph 同意但話「when people talk about grounding, it's just being a kid in summer」——即係好多 trend 其實係「重新命名舊行為」，命名本身就係價值。</li>
      <li><strong>Hiba wood（檜木，青森檜葉）：</strong>抗菌、除味、稀有；已進入西方 fragrance／candle／spa 產品。Steph 在旅程中見到一塊原始 hiba 木，認為可以做「premium version」——好似之前某啲品牌把日本元素做成高級產品，但今次材料更稀有、供應有限。</li>
      <li><strong>CNC + Claude：</strong>Steph 朋友買咗部約 <strong>$2,000 的 CNC 機</strong>（computer numerical control，可切木／鋁），用 Claude 等 AI 寫 CAD 檔，做木製 MagSafe 充電座；仲做了一個「無螢幕冥想鐘」——木殼、有電路板但冇 iPhone 感，扭掣設定時間，完成時有 gong 聲。Sam 的評語：「the real meditation is the cutting and crafting」，唔係坐低用 app。</li>
    </ul>
    <p>呢段隱含一個更大的判斷：<strong>AI 令「設計＋小批量實體製造」的門檻大跌</strong>；一個人可以用 $2k 機器＋Claude 做以前要一個設計師＋一個工廠才做得到的產品。呢個同「日本 craft 文化」結合，就係一個美國未飽和的 premium hardware / home goods 市場。</p>

    <h3>核心論點 7：Kei trucks——$5–10k 的「卡車界 Golf Cart」</h3>
    <p>Steph 講日本／韓國的 <strong>kei truck</strong>（小型貨車）：車身極迷你，只有司機同乘客兩個位，後面一個小貨斗；街上通常見於公園管理處（Central Park、Golden Gate Park）、校園、農業。你可以買一輛二手、入口美國，價格約 <strong>$5,000–$10,000</strong>，當係露營車／van life 的替代品——買車後再花錢 retrofit，加床、微波爐。</p>
    <p>市場訊號：<strong>美國約 25 個州未合法</strong>，其他州係灰色地帶；但每年入口量約 <strong>10,000 輛</strong>並且上升（Steph 引用公開入口申報數據；有網站 Kei Scout 幫人找車、處理入口，仲有 white-glove 服務）。YouTuber 同 Instagram 的 camper 內容係主要推力——「people go camping and barely talk」，非常 therapeutic。</p>
    <p>Sam 補充：如果當 RV 嘅替代品，RV 平嘅要 $30k、貴嘅可以去到 $1M；kei van 只要 $3–4k 買車＋改裝，所以呢個 subculture 有真實經濟基礎。法律風險係主要 concern：安全標準、排放、安全帶、座位數量。</p>

    <h3>核心論點 8：枕頭——「你睡八個鐘嘅嘢，你從未研究過」</h3>
    <p>Steph 用枕頭做全集最後一個 commodity 例子：日本有店會<strong>量你頸部同頭部的弧線</strong>，然後建議你需要厚啲定薄啲枕頭。她先生 Cal 頸痛好多年，最後發現自己需要「extremely thin pillow」，因為身體結構問題。Sam 笑：「you sleep on this thing 8 hours a day and you'd likely not have taken the time to figure out what the hardness should be」。</p>
    <p>呢個就係「care 的經濟學」最小單元：大部分商品（枕頭、床褥、鞋、椅子）我哋用最多時間，但決策最少；只要有人肯做 measurement ＋ education，就可以把 commodity 變成「個人化產品」。</p>

    <h3>核心論點 9：日本商業哲學——「care 更多」＋「換 input」</h3>
    <p>Steph 的結論：「the Japanese entrepreneurial market is called to care way more about a thing than you realized you could and [realize] that there is an infinite amount of variation in that thing that if you cared more you could go discover」。Sam 補：「when you care a lot, you could kinda get other people to care because they'll realize oh which one do I like, which one's good for me, which one suits me?」</p>
    <p>第二個原則是<strong>換 input</strong>。Sam 引用兩個創業者：<strong>Kevin Ryan</strong>（Gilt Groupe 創辦人）因為去咗法國見到 sample sale 模式，返美國照抄；<strong>Eric Ryan</strong>（Method 肥皂創辦人）講自己設計 packaging／brand 之前會去日本「take a camera, walk around, get inspired」。Sam 的總結：「if we're all reading the same things, watching the same things, thinking the same things, and then we go try to make something new, what are the odds we're really gonna differentiate?」</p>
    <p>Sam 進一步講：世界上大部分發達城市都「差不多的」——巴黎、紐約、里斯本、三藩市都係同一種嘢；<strong>日本係少數「literally a different world」</strong>的地方。 Steph 亦提到一本書<strong>《Ametora》</strong>（講美國戰後文化如何被日本吸收、轉化）：美國士兵在戰後對日本友善，令日本年輕人崇拜美國文化；日本人再把美式東西（Harley、Levi's、常春藤風格）加上自己嘅 craftsmanship，形成獨特日系美式風格。呢個「文化混合」本身就係一個可以複製的創意方法。</p>

    <h3>Steph 的隱藏主題：留在 happy place 都係一種策略</h3>
    <p>Sam 問她 spotting 咁多 trend、點解唔自己開一間（牛奶公司、咖啡品牌、買間 akiya）。Steph 答：她「pretty risk intolerant」，喜歡做自己擅長的事；她過去十年在 Trends 專注做研究，公司都給了她一直上升的機會，唔需要為咗創業承受巨大風險。她承認有時見到別人 take massive risk、get massive reward 會「bothered」，但最終接受「that is not really my psychology」。</p>
    <p>Sam 用一個好刻薄但好笑嘅比喻：「We're just so used to finding people raging with desire for more and more and more. It's so strange to see this creature walk into the zoo who's happy.」Steph 補：她先生 Cal 好 zen、可能接觸佛教；兩人都係 calm and even-keeled。呢段對 James 的啟示唔係「唔好創業」，而係：<strong>如果你嘅 comparative advantage 係「識睇」而唔係「識做」，你可以用 research／content／advisory 變現，唔一定要做 operator。</strong></p>

    <h3>重點引用（英文原文 + 中譯）</h3>
    <blockquote>“Most people just think, ‘Oh, this is pretty good milk.’ But I've somehow become hyper aware of the differences across countries.”<cite>Steph Smith · 約 06:13</cite><span class="zh">中譯：大部分人只會覺得「呢盒奶幾好飲」；但我在過去十年，慢慢變成對唔同國家之間嘅差異極度敏感。</span></blockquote>
    <blockquote>“You choose your notes, and then you have this latte and it tastes like melon or tastes like whiskey in this beautiful way.”<cite>Steph Smith · 約 03:09（講 Glitch Coffee）</cite><span class="zh">中譯：你揀你想要嘅風味 notes，然後杯 latte 真係飲到蜜瓜味或者威士忌味，好靚。</span></blockquote>
    <blockquote>“They have these checkboxes that ask: would you like to talk to our senior staff and hang out with them? They actually make you opt in.”<cite>Steph Smith · 約 19:58（講高齡抹茶店）</cite><span class="zh">中譯：佢哋有 checkbox 問你：想唔想同我哋嘅長者員工傾偈、坐低交流？你要主動剔先得——刻意令你 opt in。</span></blockquote>
    <blockquote>“You can buy a pretty rundown akiya that needs renovations for five to ten k... a more turnkey akiya for something on the order of a hundred k.”<cite>Steph Smith · 約 25:58</cite><span class="zh">中譯：一間要翻新嘅殘屋，大約 $5,000–$10,000；已翻新、即住嘅，大約 $100,000。</span></blockquote>
    <blockquote>“Thirteen point eight percent of all Japanese homes are just vacant.”<cite>Steph Smith · 約 25:58（引述資料）</cite><span class="zh">中譯：全日本 13.8% 嘅住宅係空置嘅。</span></blockquote>
    <blockquote>“I'm fully A2 milk-pilled now.”<cite>Steph Smith · 約 12:30</cite><span class="zh">中譯：我而家完全係 A2 牛奶信徒。</span></blockquote>
    <blockquote>“When you care a lot, you could kinda get other people to care, because they'll realize: oh, which one do I like? Which one's good for me? Which one suits me?”<cite>Sam Parr · 約 45:09</cite><span class="zh">中譯：當你真的很 care，你就有辦法令別人也 care——因為佢哋會開始問：我鍾意邊個？邊個適合我？</span></blockquote>
    <blockquote>“If we're all reading the same things, watching the same things, thinking the same things, and then we go try to make something new, what are the odds we're really gonna differentiate?”<cite>Sam Parr · 約 47:30</cite><span class="zh">中譯：如果我哋全部睇同一啲嘢、諗同一啲嘢，然後走去嘗試做新東西——我哋真係區隔到嘅機率有幾大？</span></blockquote>
    <blockquote>“I'm pretty risk intolerant, and so I really like doing things I'm great at.”<cite>Steph Smith · 約 33:00</cite><span class="zh">中譯：我對風險嘅承受度好低，所以我好鍾意做自己擅長嘅事。</span></blockquote>
    <blockquote>“We're just so used to finding people raging with desire for more and more. It's so strange to see this creature walk into the zoo who's happy.”<cite>Sam Parr · 約 35:00（講 Steph）</cite><span class="zh">中譯：我哋太習慣見到人對「更多」充滿渴望；突然見到一隻「開心嘅生物」行入動物園，反而覺得好奇怪。</span></blockquote>

    <h3>關鍵數據表</h3>
    <table class="tl">
      <tr><th>數字</th><th>意思</th><th>出處／時間</th></tr>
      <tr><td class="n">Episode 894</td><td>My First Million；53 分鐘；2026-12-21 12:17 UTC 上架</td><td>RSS／節目頁</td></tr>
      <tr><td class="n">$5–$40</td><td>Glitch Coffee 一杯咖啡的價格範圍；最貴可到 $40；r/espresso 提到 $23 的 Bolivia natural</td><td>約 03:09</td></tr>
      <tr><td class="n">$100 / 1–2h</td><td>Cocoon 咖啡體驗：約 $100、坐 1–2 小時、5 種咖啡飲品</td><td>約 05:30</td></tr>
      <tr><td class="n">50%</td><td>北海道牛奶佔日本牛奶使用量約一半；在美國被當成 premium</td><td>約 06:13</td></tr>
      <tr><td class="n">$6–7</td><td>SF 日本超市一盒北海道奶的售價，約美國普通奶兩倍；每次入貨幾日賣完</td><td>約 08:30</td></tr>
      <tr><td class="n">2× / ½</td><td>A2 奶 vs A1：嘉賓稱蛋白質雙倍、糖減半（需按基準核查）</td><td>約 11:00</td></tr>
      <tr><td class="n">73 歲</td><td>高齡抹茶店員工平均年齡；2026 年 3 月開幕</td><td>約 19:58</td></tr>
      <tr><td class="n">9M / 13.8%</td><td>日本空屋數量；佔全部住宅比例</td><td>約 25:58</td></tr>
      <tr><td class="n">$5–10k / $100k</td><td>Akiya 殘屋價／turnkey 或 all-in 價</td><td>約 27:00</td></tr>
      <tr><td class="n">700k / 200M</td><td>Anton in Japan：YouTube 訂閱／總觀看；翻新後 Airbnb 年收 $50k+</td><td>約 29:00</td></tr>
      <tr><td class="n">$2k</td><td>Steph 朋友買的 CNC 機價格；用 Claude 寫 CAD，做木製 MagSafe／冥想鐘</td><td>約 37:06</td></tr>
      <tr><td class="n">$5–10k / 25 states</td><td>Kei truck 入口價；美國約 25 州未合法；每年約 10,000 輛入口</td><td>約 39:56</td></tr>
      <tr><td class="n">$3–4k vs $30k</td><td>Kei van 買入＋改裝 vs 最便宜 RV 的起跳價</td><td>約 41:30</td></tr>
    </table>

    <h3>技術細節：一條「commodity → premium」的五步 playbook</h3>
    <p>把整集所有案例濃縮，Steph 示範的方法其實一樣：</p>
    <ol>
      <li><strong>選一個你以為已經「 solved」嘅 commodity。</strong>咖啡、牛奶、雞、蘋果、蛋、枕頭、木頭、茶。<em>判斷標準：</em>人人都用、但冇人講得出「點解呢個牌子好過那個」。</li>
      <li><strong>去源頭研究 variation。</strong>日本（或任何文化）點樣分級？有幾多品種、幾多處理方法、幾多產地？Steph 的做法係去當地、行店、同人傾、做 blind tasting。成本低，但需要好奇心同時間。</li>
      <li><strong>設計一個「感受差異」的體驗。</strong>Glitch 的聞香選豆、Radius 的雞肉顏色對比、Steph 朋友公司的 blind tasting、抹茶店的長者對話框。唔係寫規格表，係令客人親身 compare。</li>
      <li><strong>教育＋定價。</strong>把「better」講清楚（風味、健康、來源、工藝），然後收 premium：一盒奶 double、一杯咖啡 $23、一間 akiya $100k turnkey、一個枕頭可以按頸弧賣。</li>
      <li><strong>建立可重複的 distribution。</strong>Glitch 用排隊／口碑、Akiya 用 YouTube＋Airbnb、抹茶店用 Instagram＋brand、CNC 用 Etsy／直接 selling。Sam 的版本更簡單：YouTube 內容＋ newsletter＋ 一個 landing page。</li>
    </ol>
    <p>Sam 另外提出一個佢自己好想要嘅版本：<strong>「World Foods」超市</strong>——好似 Costco 試食，但每個區由「懂呢個文化嘅長者」做 host，試食之餘講解來源、食法、點解好食；他願意付會員費。呢個就係「體驗＋教育＋長者就業」三合一的 packaging。</p>

    <h3>行業 Insight：為什麼「care」在日本可以變成生意</h3>
    <ul>
      <li><strong>文化當作 product input：</strong>日本品牌（Harley、Levi's、Ametora、craft）證明「文化混合」可以溢價；反之，外國品牌入日本要打七折（除非當地化）。Sam 講「a strong culture brand」係少數國家有嘅資產：美國係 wild ambition／freedom；中國係 hardworking／製造力；日本係 honor／craftsmanship／focus。</li>
      <li><strong>人口結構係供應，也是需求：</strong>高齡化令「長者勞動」變成一個 brand asset（抹茶店）；鄉村收縮令 akiya 變成 $5k 的資產；但同時意味本地需求在收縮——所以呢啲 model 必須靠外國買家／旅客／Airbnb 才成立。</li>
      <li><strong>「教育」係新的 marketing：</strong>Sam 的觀察「people have infinite appetite for whatever is better」意味住 consumer 唔缺錢，缺嘅係「知道邊個係 better」。呢個同上一集（12/21 DOAC）講嘅「semantic algorithm + trust」互相呼應：資訊爆炸下，能幫人做選擇的人／品牌最有價值。</li>
      <li><strong>法規套利＝時間窗口：</strong>Kei truck 在 25 州非法、Akiya 外國人可買、北海道奶冷鏈限制——呢啲「唔方便」就係 moat；一旦法規／物流解決，套利消失。想做就要快，亦要計合規成本。</li>
      <li><strong>AI + 實體：</strong>CNC＋Claude 的組合代表「個人化小批量製造」正在可行化；未來五年，premium home goods／hardware 可能由一個人＋AI＋$2k 機器做出，唔再需要深圳開模。</li>
    </ul>

    <h3>批判性觀察：呢集要打幾多折</h3>
    <ul>
      <li><strong>全部係 anecdote，唔係數據：</strong>Glitch 排隊、北海道奶賣光、Anton 的 Airbnb 收入，全部都係單點觀察／自述；冇 TAM、冇 margin、冇 customer acquisition cost。當係「idea 種子」，唔好當 investment case。</li>
      <li><strong>Survivorship bias：</strong>Steph 見到的係「做得成」的店；日本每年倒閉的咖啡店、空屋翻新失敗、Kei truck 入口被扣關的案例唔會出現在節目。她的「superpower」係 spotting trends，不是 predicting winners。</li>
      <li><strong>「日本嘢自動變高級」的濾鏡：</strong>節目有強烈 Japanophile 傾向（Sam 自己講「Japan is like a different world」）。同樣的 commodity-upgrade 在韓國、台灣、墨西哥、義大利都成立；唔好將「日本」當成策略本身。真正的變數係「craft + storytelling + 法規環境」。</li>
      <li><strong>可複製性低估：</strong>北海道奶難在冷鏈、Akiya 難在日文／仲介／裝修網絡、Kei truck 難在 50 州法規、抹茶店難在 brand 同長者招聘。Steph 自己都話「there's much easier ways to make money」——呢句係全集最誠實的一句。</li>
      <li><strong>勞工倫理：</strong>「高齡員工係 brand asset」聽落好 warm，但要問：薪酬、保險、體力負擔、旅客拍照消費長者是否 ethical？呢啲節目完全冇提。</li>
      <li><strong>A2 牛奶的健康聲稱：</strong>「double protein, half sugar」係 specific product 的 formulation 對比，唔係 A2 牛奶的普遍效果；節目冇區分，容易被 marketing 濫用。</li>
      <li><strong>文化挪用 vs 文化交流：</strong>《Ametora》講美國文化被日本吸收再出口；反過來，美國人買 akiya、抄抹茶店，日本本地人已開始有反彈（Steph 自己提及）。做呢類生意要預留 community pushback 的風險。</li>
    </ul>
    <p><strong>我的判斷：</strong>呢集嘅價值唔在於「10 個可以照抄嘅生意」——大部分要日本本地網絡、日文、時間，對 James 而言直接落地不易。真正可拿走嘅係三個可遷移的原則：<strong>一，任何 commodity 都可以被「重新分級＋教育」；二，體驗（tasting、measurement、對話）比規格更有說服力；三，換 input（去一個完全唔同嘅地方住兩星期）係最低成本的創意方法。</strong>如果只做一件事：揀一個你熟悉嘅品類，做一次五人 blind tasting，然後用結果寫一頁 landing page——呢個就係 Steph 方法的 1% 版本。</p>

    <h3>如果只得 30 分鐘：三個可以即刻做嘅動作</h3>
    <ol>
      <li><strong>揀一個 commodity 做 blind tasting：</strong>今個週末買同一樣嘢（咖啡豆／朱古力／橄欖油／蘋果）五個價位，找五個朋友盲試、排名次、記錄理由。成本 $50 以內，但你會得到一條可以寫成內容／產品定位的真實數據。</li>
      <li><strong>寫一頁「點解我哋嘅版本更好」：</strong>把你 tasting 的結果做成三欄比較（便宜／中價／最好），用顏色／照片／風味詞。呢個就係 Radius 的雞肉 guide 的縮小版；貼上 IG／小紅書／newsletter 測試反應。</li>
      <li><strong>計劃一次「換 input」：</strong>唔一定要去日本。揀一個你未去過、文化差異最大的地方（例如日本、韓國、墨西哥、摩洛哥），今次行程只做一件事：行市場、試食、同店主傾，影 100 張相。返嚟寫 10 個「呢樣嘢喺我哋市場沒有」的清單。</li>
    </ol>
    <p>如果只記一句：Steph 的「care more about a thing than you realized you could」＋ Sam 的「change your inputs if you want to change your output」。呢兩個動作，今日就可以開始。</p>

    <h3>如果只聽 20 分鐘：時間軸</h3>
    <table class="tl">
      <tr><th>時間</th><th>內容</th><th>為何值得聽</th></tr>
      <tr><td class="n">03:09</td><td>Coffee sommeliers / Glitch Coffee</td><td>由「咖啡已經 solved」到「$23 一杯仍是體驗」的示範。</td></tr>
      <tr><td class="n">06:13</td><td>Japanese milk：北海道／A2</td><td>同樣是奶，一條產地標籤＋一個蛋白質故事就可以 double price。</td></tr>
      <tr><td class="n">17:43</td><td>Apple tasting / Radius chicken guide</td><td>「教育消費者」如何變成視覺差異＋分級。</td></tr>
      <tr><td class="n">19:58</td><td>Matcha shop run by seniors</td><td>高齡勞動＋體驗設計＋品牌；最容易被抄但最難抄得真。</td></tr>
      <tr><td class="n">25:58</td><td>Akiya：$5K homes</td><td>9 百萬空屋、$5–10k 入場、$100k turnkey、YouTube＋Airbnb flywheel。</td></tr>
      <tr><td class="n">31:55</td><td>Steph's best trends ever</td><td>Chief Automation Officer（早過 AI 熱潮幾年）、hinoki oil、succulent；她的 prediction track record。</td></tr>
      <tr><td class="n">36:05</td><td>Forest bathing / Hiba wood / CNC</td><td>命名即價值；稀有材料 premium；AI＋$2k CNC 做實體產品。</td></tr>
      <tr><td class="n">39:56</td><td>Kei trucks</td><td>法規灰色地帶＋$3–4k 改裝 van；10,000 輛／年的入口訊號。</td></tr>
      <tr><td class="n">43:58</td><td>Pillow optimization</td><td>最日常的 commodity：量頸弧、賣個人化。</td></tr>
      <tr><td class="n">45:09</td><td>Japanese philosophy of business</td><td>Care economy＋換 input；Sam 的「World Foods」idea。</td></tr>
    </table>
  </section>
"""

QUIET_HTML = "".join(quiet_card(p) for p in QUIET)

FOOT = """
  <div class="footer">
    報告由 Vee Mok 自動生成 · 資料來源：6 個官方 RSS feed（HTTP 200）、My First Million 節目頁逐字稿、Apple Podcasts 描述。<br>
    今日新集：My First Million #894（GUID a18a5bb2-fce9-11f1-ba03-f7f4237736fb）；state.json 已更新 · 2026-12-22。<br>
    <a href="https://jmoksz.github.io/mindset-podcasts/">mindset-podcasts 首頁</a>
  </div>
</div>
</body>
</html>
"""

html = HTML.replace("__CSS__", CSS).replace("__NOW_UTC__", NOW_UTC).replace("__NOW_HKT__", NOW_HKT)
# insert quiet cards after the main episode section
html = html.replace("    </table>\n  </section>\n", "    </table>\n  </section>\n\n  <h3>其餘五台：今日無更新</h3>\n" + QUIET_HTML + "\n")
# append footer and close the document
html = html + """
  <div class="footer">
    報告由 Vee Mok 自動生成 · 資料來源：6 個官方 RSS feed（HTTP 200）、My First Million 節目頁逐字稿、Apple Podcasts 描述。<br>
    今日新集：My First Million #894（GUID a18a5bb2-fce9-11f1-ba03-f7f4237736fb）；state.json 已更新 · 2026-12-22。<br>
    <a href="https://jmoksz.github.io/mindset-podcasts/">mindset-podcasts 首頁</a>
  </div>
</div>
</body>
</html>
"""

open(f"{BASE}/daily-report-2026-12-22.html", "w").write(html)
print("written", len(html))
