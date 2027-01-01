#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import re

BASE = "/root/.openclaw/workspace/mindset-podcasts"
DATE = "2027-01-01"
STAMP = "2027-01-01 09:53 UTC"

src = open(f"{BASE}/daily-report-2026-12-31.html", encoding="utf-8").read()
style = re.search(r"<style>.*?</style>", src, re.S).group(0)

BODY = r"""
<header class="top">
    <div class="kicker">Mindset Podcast Daily Scan · 六個節目 · 為 James 而設</div>
    <h1>元旦：你唔係唔知，你係未改</h1>
    <div class="meta">2027-01-01（星期五）· 報告產生 2027-01-01 09:53 UTC / 2027-01-01 17:53 HKT · 6 個 feed 全部 HTTP 200 · 170 條 entries 逐條對 GUID · 2 集新內容</div>
</header>

<div class="summary">
  <div class="stat"><div class="num">6/6</div><div class="lbl">Feed 成功</div></div>
  <div class="stat"><div class="num">2</div><div class="lbl">今日新集</div></div>
  <div class="stat"><div class="num">170</div><div class="lbl">本輪核對 entries</div></div>
  <div class="stat"><div class="num">3,078</div><div class="lbl">累計追蹤集數</div></div>
</div>

<p class="intro">2027 第一日，兩個節目同時踩正同一個題：<strong>改變唔係靠「明白」，係靠日日做嘅行為。</strong>Knowledge Project 出咗 Joe Hudson（12/31 10:55 UTC 上 feed，會員先行、公開版 1/5）——「你唔折磨自己，唔代表你會失去競爭力」；Diary of a CEO 揀喺元旦 06:00 UTC 出 Dr Joe Dispenza 嘅「Most Replayed Moment」31 分鐘剪輯——「你唔可以一邊跑住舊程式，一邊想創造新未來」。兩集都唔係新年勵志，反而係潑冷水：<strong>洞察（insight）從來唔係瓶頸。</strong></p>

<h3>今日掃描明細</h3>
<table class="tl">
  <tr><th>節目</th><th>抓取</th><th>最後一集</th><th>發佈</th><th>狀態</th></tr>
  <tr><td>Acquired</td><td>30</td><td>LEGO</td><td class="n">12/06</td><td>HTTP 200 · 無更新（月更）</td></tr>
  <tr><td>Founders</td><td>30</td><td>The Life of Jesus</td><td class="n">12/24</td><td>HTTP 200 · 無更新（聖誕重播）</td></tr>
  <tr><td>All-In</td><td>30</td><td>All-In's 2026 Bestie Awards…</td><td class="n">12/30</td><td>HTTP 200 · 無更新（12/31 已拆）</td></tr>
  <tr><td>My First Million</td><td>30</td><td>The 2026 Milly Awards</td><td class="n">12/30</td><td>HTTP 200 · 無更新（12/31 已拆）</td></tr>
  <tr><td>Knowledge Project</td><td>20</td><td>Joe Hudson: How to Quiet Your Inner Critic…</td><td class="n">12/31</td><td>HTTP 200 · <strong>新集（會員先行，公開 1/5）</strong></td></tr>
  <tr><td>Diary of a CEO</td><td>30</td><td>Most Replayed Moment: …Resolutions… Dr Joe Dispenza</td><td class="n">01/01</td><td>HTTP 200 · <strong>新集（31 分 12 秒剪輯）</strong></td></tr>
</table>

<p>昨晚（12/31）本報告已拆 All-In Bestie Awards 同 MFM Milly Awards；今日兩集新內容全部落喺「行為改變」呢條線。順帶更正昨日預測：<strong>KP 果然喺週四檔出集</strong>（12/31 10:55 UTC），只係會員優先——所以昨晚 09:53 掃描時未見到，係時差，唔係休播。</p>

<h2 class="ep-title" style="margin-top:34px;font-size:29px;">今日主線：兩集同一個反命題</h2>
<div class="ep-sub">Joe Hudson（KP）· Dr Joe Dispenza（DOAC）· 兩集相隔 19 小時 · 主題：改變唔靠洞察</div>

<p>兩個人都係美國最貴嗰種「改人」嘅人——一個教 OpenAI、Apple、Alphabet 嘅高層，一個教過百萬人冥想改寫人生。兩個人由完全唔同嘅入口入（一個係羞恥與情緒，一個係神經迴路與冥想），但結論一模一樣：<strong>你知咗，唔等於你會改。</strong></p>

<p>Hudson 講嘅係「你點對自己」——<em>self-abuse 唔係推進器，係手掣</em>；Dispenza 講嘅係「你點對自己講嘢」——<em>你唔可以一邊行舊程式，一邊想有新未來</em>。兩集夾埋，就係 2027 開年最唔好聽但最實用嘅一句：<strong>唔好再 plan，開始做一個會失敗嘅兩日實驗。</strong></p>

<!-- ============ KNOWLEDGE PROJECT ============ -->
<section class="pod">
  <div class="pod-head">
    <div>
      <div class="pod-name">The Knowledge Project</div>
      <div class="pod-host">Host: Shane Parrish · 嘉賓：Joe Hudson（Art of Accomplishment 創辦人）</div>
    </div>
    <span class="badge">新集 · 會員先行</span>
  </div>

  <h2 class="ep-title">Joe Hudson: How to Quiet Your Inner Critic Without Losing Your Edge</h2>
  <div class="ep-sub">上 feed：2026-12-31 10:55 UTC · 公開版：2027-01-05 · <a href="https://fs.blog/knowledge-project-podcast/joe-hudson/">節目頁</a> · 逐字稿會員限定</div>

  <div class="one-line">高能動者最信嘅一條教條係「唔逼自己就會鬆」；Joe Hudson 話啱啱相反——自我虐待正正係令你卡住嘅行為，而羞恥唔係燃料，係鎖。</div>

  <div class="status-grid">
    <div><span class="k">主題</span><span class="v">內心批判者（inner critic）與績效／領導力嘅關係</span></div>
    <div><span class="k">場合</span><span class="v">Shane Parrish × Joe Hudson 深度對談（KP 常規長篇）</span></div>
    <div><span class="k">公開時間</span><span class="v">會員即聽；公眾 2027-01-05</span></div>
    <div><span class="k">可即用</span><span class="v">一個「兩日實驗」＋ 三句換句話</span></div>
  </div>

  <h3>嘉賓係邊個，憑咩講</h3>
  <p>Joe Hudson 係 Art of Accomplishment 創辦人，客戶包括 <strong>OpenAI、Alphabet、Apple、Google</strong> 嘅頂層領導人（官方簡介用字：one of the most sought-after teachers among the world's top leaders）。佢自己嘅履歷好唔「人生教練」：七年度日少過 12,000 美元、全日研究自我認識；之後 <strong>做咗 13 年創投</strong>、管理過一個慈善基金會、係 <strong>Nasdaq 第一間可持續農業 IPO 嘅最大投資者</strong>。Twitter 共同創辦人 Ev Williams 嘅評語被佢放喺官網首頁：「佢切穿廢話好似把刀；我只係後悔咁遲先識佢。」</p>
  <p>呢個背景解釋咗佢套方法嘅怪處：<strong>佢唔係叫你「放鬆啲」，佢係用做deal嘅精度去處理情緒。</strong>佢嘅立場係「野心同內在功夫唔止兼容，兩者互相推動」——所以矽谷最 aggressive 嗰班人肯聽佢。</p>

  <h3>核心論點（五個，順住節目描述嘅骨架）</h3>
  <ul class="depth">
    <li><strong>① 反直覺命題：自我虐待唔係 edge，係 handbrake。</strong>節目開宗明義打一個主流信念——「Most high performers believe that if they stop beating themselves up, they will lose their edge.」Hudson 嘅觀察係「self-abuse is usually the exact behavior that keeps people stuck」：你以為羞辱自己會逼出表現，實際係令你避開風險、隱藏錯誤、重複同一套安全動作。</li>
    <li><strong>② 你點對自己，靜靜決定你點對全世界。</strong>Shane 嘅描述用字好準："The way you treat yourself quietly dictates how you lead, how you decide, and how you treat the people closest to you." 即係話：內心批判者唔係私人癖好，佢係你 management style 嘅底層 code——對自己苛刻嘅人，好難真誠授權（因為佢假設人人都會出錯，而錯要罰）。</li>
    <li><strong>③ 羞恥會鎖死壞習慣。</strong>節目講 «why shame locks bad habits in place»。機制上唔難明：羞恥令你唔想望住件事，唔望就無 feedback，無 feedback 就無修正；於是壞習慣被保護喺「唔好提」嘅黑盒入面。呢句同戒癮、行為科學嘅主流一致：羞恥降低求助率，唔降低復發率。</li>
    <li><strong>④ 你避開嘅情緒，會縮窄你見到嘅選項。</strong>«how the emotions you avoid shrink the options you can see» 係全集最實用嘅決策論：恐懼／羞恥／煩躁一到，你嘅認知範圍會收窄到只剩「唔好感受」嘅幾條路。所以「避免不舒服」唔係性格問題，係<strong>資訊問題</strong>——你根本睇唔到更好嘅選擇，因為你嘅視野被情緒收窄咗。反過來講：肯坐低感受 90 秒，選項會自己彈返出嚟。</li>
    <li><strong>⑤ 享受工作係競爭優勢，唔係福利。</strong>«why enjoying your work is a competitive advantage»；對應 bullet「shift from should to want so you run on clean fuel instead of burning out」。should 係外部汽油，燒完有煙；want 係內在燃料，可再生。呢個唔係心靈雞湯，係可持續產出問題——你唔會靠憎自己做十年。</li>
  </ul>

  <h3>技術細節：佢實際用咩工具</h3>
  <p>節目描述明確提到佢「同 executive teams 用嘅實務工具」，包括三樣：<strong>build alignment</strong>（對齊）、<strong>delegate real authority</strong>（真正授權，唔係假授權）、<strong>create genuine ownership</strong>（真正擁有感）。呢三樣係管理學老題，但佢嘅角度唔同：<em>如果領導者內心係靠羞恥驅動，佢就唔敢真授權</em>——因為授權等於暴露「我唔控制就唔安全」。所以「授權失敗」多數唔係流程問題，係領導者嘅情緒容忍度問題。</p>
  <p>另外節目講「<strong>two-day experiments</strong>」：唔用意志力戒，而係設計一個兩日、可觀察、可拒絕嘅小實驗去測試一個信念。呢個係行為改變文獻裡面最穩嘅做法（小樣本、短周期、即時反饋），而 Hudson 加咗一層：實驗嘅目的唔係改行為，係<strong>攞數據去推翻你個內心批判者講嘅故事</strong>。</p>

  <div class="quiet-note"><strong>對讀（來自 Joe 其他已公開內容，唔係本集）：</strong>① 佢喺 Art of Accomplishment 公開過一套「公司健康三指標」——hard conversation 幾快去講、講完幾快變 productive、員工有幾覺得自己有權改變現狀；強調「trust 只會透過『講咗又講得好』嘅硬對話建立」，而「being nice」往往係真誠連結嘅敵人。KP 描述寫嘅係「<strong>two metrics</strong>」，兩邊可以對照聽。② 佢另一集 coaching 示範處理內心批判者嘅三步：<strong>回應它（respond）、查證它（fact-check）、留意它四十年都無用</strong>——要求當事人用對方名字，將腦入面嘅聲音逐句講出口，然後由 Joe 代為回應。呢個「講出聲」嘅做法，係本集「兩日實驗」嘅實際操作版。</div>

  <blockquote>Most high performers believe that if they stop beating themselves up, they will lose their edge. Executive coach Joe Hudson, who has worked with Sam Altman and top leaders at Apple and Google, sees the opposite: self-abuse is usually the exact behavior that keeps people stuck.
  <cite>KP 官方節目描述 · 2026-12-31</cite></blockquote>

  <blockquote>The way you treat yourself quietly dictates how you lead, how you decide, and how you treat the people closest to you.
  <cite>KP 官方節目描述 · Shane Parrish 寫嘅開場框架</cite></blockquote>

  <h3>行業 insight：為什麼呢集會喺 2027 開年出</h3>
  <p>呢類題目近兩年喺美國高層圈爆紅，原因好現實：AI 令「產出」變便宜，剩低最貴嘅係<strong>判斷質素同團隊信任</strong>，而兩樣都直接受領導者自我對話影響。Hudson 賣嘅唔係減壓，係「<strong>決策帶寬</strong>」——一個唔用 30% 腦力自我攻擊嘅人，同樣時間睇到嘅選項多好多。呢點同 12/28 Lembke 講嘅「壓力推爆神經系統就用 cocaine lever」係同一條神經科學線，只係 Hudson 由管理層切入、Lembke 由成癮切入。</p>

  <h3>James 可以即試（唔使等 1/5 公開）</h3>
  <ul class="depth">
    <li><strong>兩日實驗：</strong>揀一個你經常罵自己嘅場景（例：開會前、寫 report 前），連續兩日唔罵，只記錄「我頭先諗咩、身體邊度緊」。目的係攞證據，唔係改變。</li>
    <li><strong>查證句：</strong>當把聲講「你一定會搞砸」，問一句「事實根據係咩？過去十次幾次真係搞砸？」——Hudson 版本係「fact-check it」。</li>
    <li><strong>換燃料：</strong>將一件 to-do 改寫由「我應該」變「我想」；改唔到嘅，就係要考慮刪嘅。</li>
    <li><strong>硬對話計時：</strong>揀一件你拖咗兩星期嘅對話，記低今日。呢個就係「公司健康第一指標」嘅個人版。</li>
  </ul>
</section>

<!-- ============ DIARY OF A CEO ============ -->
<section class="pod">
  <div class="pod-head">
    <div>
      <div class="pod-name">The Diary of a CEO</div>
      <div class="pod-host">Host: Steven Bartlett · 嘉賓：Dr Joe Dispenza · 31 分 12 秒剪輯</div>
    </div>
    <span class="badge">新集 · 精選重播剪輯</span>
  </div>

  <h2 class="ep-title">Most Replayed Moment: How To Make Your New Year's Resolutions Actually Stick - Dr Joe Dispenza</h2>
  <div class="ep-sub">發佈：2027-01-01 06:00 UTC · 31:12 · 出自 2025-03-13 完整版（1 小時 46 分）· <a href="https://podcasts.apple.com/us/podcast/most-replayed-moment-how-to-make-your-new-years-resolutions/id1291423644?i=1000810388677">Apple 頁</a></div>

  <div class="one-line">你唔可以一邊 run 住舊程式，一邊想 create 一個新未來；今年唔會由你今日嘅承諾決定，而係由你由今日起每日做嘅行為決定。</div>

  <div class="status-grid">
    <div><span class="k">集數類型</span><span class="v">「Most Replayed Moment」——全集中被重播最多嘅一段</span></div>
    <div><span class="k">原始集</span><span class="v">2025-03-13《Secret To Living Without Fear &amp; Anxiety Forever》1:46:14</span></div>
    <div><span class="k">核心主張</span><span class="v">理解過去 ≠ 改變行為；潛意識信念＋每日行為才決定命運</span></div>
    <div><span class="k">關鍵數字</span><span class="v">95% 人生由潛意識控制（節目框架）；「壓力係 90% 疾病根源」（原集標題主張）</span></div>
  </div>

  <h3>點解會揀「呢一段」做 Most Replayed</h3>
  <p>呢個節目嘅 Most Replayed Moment 係用眾多重播行為揀出嚟嘅——即係話，喺一條 1 小時 46 分、講創傷、冥想、量子、寬恕嘅長片入面，全球聽眾返回去重播最多次嘅，係<strong>「點樣令新年目標真係成事」</strong>嗰段。<strong>呢個本身就係數據：觀眾真正想買嘅唔係宇宙論，係「點解我年年立志年年失敗」。</strong></p>

  <h3>核心論點（三個，全部出自本集描述與原集章節）</h3>
  <ul class="depth">
    <li><strong>① 舊程式問題：</strong>「You can't create a new future while running the same old programs.」Dispenza 嘅框架係人格＝一套重複嘅思維—情緒—行為模式；你嘅過去唔係歷史，係一條仍然運行緊嘅 program。所以要「stop repeating the same year over and over」，要換嘅係 program，唔係日曆。</li>
    <li><strong>② 明白過去唔夠：</strong>「why understanding your past isn't enough to change your behaviour」。呢句直接打現代治療文化最流行嘅假設——分析童年、理解創傷、睇清 relationship pattern，全部都係意識層面嘅 insight；而驅動行為嘅係<strong>潛意識嘅信念與情緒</strong>。理解只係 map，唔係 driver。</li>
    <li><strong>③ 等危機係最貴嘅路：</strong>「why waiting for a crisis is the hardest way to transform」。人通常要等到身體出事、婚姻爆、生意冧，先有足夠能量去改。呢個係「轉化成本」問題：主動改要付一點面子／不適；被動改要付一切。</li>
  </ul>

  <h3>佢嘅操作：三個步驟（原集章節骨架）</h3>
  <p>原集有一段明確嘅「Step 1: Insight, Awareness &amp; Consciousness」（21:59），之後接「How to Increase Your Awareness」（22:47）同「The Meditation Process」（25:30）。睇章節順序就睇到方法論：<strong>第一步唔係行動，係覺察</strong>——先睇見自己正在自動跑邊個 program（通常係一句童年學識嘅信念），再透過冥想／反覆練習將新嘅心像同情緒狀態「做」到身體記得。節目講嘅「3-step process to reprogram your mind」即呢個：insight → awareness（每日練）→ 新身份／新行為。</p>
  <p>幾個重要限定條件亦寫得好清楚，唔係一味正能量：</p>
  <ul class="depth">
    <li><strong>目標要具體：</strong>原集章節 44:28「You Need to Be Specific With Your Goals」。模糊嘅「我想變健康」無法觸發具體神經迴路。</li>
    <li><strong>要處理身份：</strong>40:36「Is the Identity We've Created Helping or Hurting Us?」——你嘅身份敘事（「我係一個唔擅長⋯⋯嘅人」）會否決你嘅目標。</li>
    <li><strong>要原諒：</strong>51:34「The Importance of Forgiveness」，55:32「Should We Forgive Anyone No Matter What?」——未放低嘅情緒會持續供電畀舊 program。</li>
    <li><strong>唔係一次過：</strong>原集 1:40:33「The Overcoming Process」＋ 1:06:45「Psychedelics and Medication」嘅討論，反映佢立場係冥想唔取代醫療，但兩者可以並行（節目自己有獨立 fact-check 文件）。</li>
  </ul>

  <blockquote>You can't create a new future while running the same old programs. Here’s how to stop repeating the same year over and over.
  <cite>DOAC 官方節目描述 · 2027-01-01</cite></blockquote>

  <blockquote>This year won't be shaped by the promises you make today, but by the actions you take every day from here on out.
  <cite>DOAC 官方節目描述 · 2027-01-01</cite></blockquote>

  <blockquote>What if 95% of your life is controlled by your subconscious mind?
  <cite>原集 2025-03-13 官方簡介開場句</cite></blockquote>

  <div class="quiet-note"><strong>健康備註（要保留）：</strong>「95% 由潛意識控制」係流行心理學常用嘅粗略說法（源自 CPG Grey／心理學科普）；「壓力係 90% 疾病根源」係原集標題嘅主張，屬節目立場而非同行評審結論。聽嘅時候可以攞佢嘅<strong>操作程序</strong>（覺察 → 具體目標 → 重複練習 → 原諒 → 新行為），但數字請當修辭。DOAC 亦為該集附咗獨立 fact-check 文件，值得喺批評之前先睇。</div>

  <h3>行業 insight：剪輯即定位</h3>
  <p>DOAC 近半年不停出「Most Replayed Moment」單集——呢個係 podcast 增長圈嘅成熟打法：一條 106 分鐘長片養出一個 30 分鐘爆點，再喺節日檔（元旦）重推。對創作者嘅意思係：<strong>最貴嘅內容資產唔係新錄，係「已驗證嘅重播數據」</strong>；對聽眾嘅意思係：呢 31 分鐘係被全球數據驗證過嘅「最有用一段」，時間投資報酬率最高。</p>
</section>

<h2 class="ep-title" style="margin-top:34px;font-size:29px;">對讀：兩集夾埋，講咗三件 2027 應該記住嘅事</h2>
<div class="ep-sub">Hudson（內在批判者）× Dispenza（舊程式）× Lembke（12/28 控制幻覺）</div>

<h3>一、洞察唔係瓶頸，重複才係</h3>
<p>Hudson 講「shame locks bad habits」——你明知唔應該罵自己，但每日照罵；Dispenza 講「understanding your past isn't enough」——你明白晒童年，但行為照舊。兩個人由唔同門入，指向同一個機制：<strong>意識層面嘅理解，改唔到自動化嘅情緒—行為迴路。</strong>所以兩集都唔係提供新知識，而係提供<strong>練習設計</strong>：Hudson 嘅兩日實驗，Dispenza 嘅每日覺察＋重複。</p>

<h3>二、羞恥係最快見效、最貴嘅燃料</h3>
<p>「逼自己」短期真係會出數，所以高能動者唔肯放——呢個就係陷阱。Hudson 講明 self-abuse 令你避開風險同錯誤回報，長期卡住；Dispenza 講嘅係你帶住羞恥去 repeat，只會強化舊身份。兩集合埋嘅實務結論：<strong>唔係唔可以有標準，係唔可以用羞恥做管理工具——對自己同對团队都一樣。</strong></p>

<h3>三、唔好等危機，亦唔好等 1 月 2 號</h3>
<p>Dispenza 話 waiting for a crisis is the hardest way to transform；Hudson 話用「兩日」而唔用「一年」做單位。呢兩個建議其實係同一件事嘅兩端：<strong>把改變嘅單位縮細到今日做得完，把改變嘅觸發條件由「頂唔順」改成「今日就試」。</strong>元旦嘅意義唔係一個新日曆，而係一個已經有人幫你計好數嘅時間窗——DOAC 特登揀 1/1 06:00 UTC 出呢集，就係賭你今日會想改啲嘢。</p>

<h3>今晚可以照做嘅四個動作（元旦版）</h3>
<ul class="depth">
  <li><strong>① 寫低一個唔再罵自己嘅場景：</strong>只寫一個，寫足兩日。呢個就係 Hudson 嘅實驗。</li>
  <li><strong>② 將一個 resolution 改成「每日行為」：</strong>「今年讀 24 本書」→「每晚 10:30 睇 10 頁」。Dispenza 嘅條件係具體到身體做得到。</li>
  <li><strong>③ 揀一句你對自己講得最多嘅舊台詞：</strong>寫低，然後查證佢（「幾時開始？證據？」）。呢步係拆 identity。</li>
  <li><strong>④ 刪一個承諾：</strong>同 12/28 MFM #896（Jesse Itzler）嘅減法一致——2027 唔加目標，先減一個。</li>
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
    <li><strong>本輪狀態：</strong>距最後一集 26 日，仍在 28–48 日月更區間，無異常。</li>
    <li><strong>下一集窗口：</strong>2027-01 上旬（1/3–1/10）為合理落點。</li>
  </ul>
</section>

<section class="pod">
  <div class="pod-head">
    <div>
      <div class="pod-name">Founders</div>
      <div class="pod-host">Host: David Senra</div>
    </div>
    <span class="badge quiet">最近無更新</span>
  </div>
  <h2 class="ep-title">The Life of Jesus</h2>
  <div class="ep-sub">最後一集：2026-12-24 · 34 分 24 秒 · 聖誕重播 · <a href="https://jmoksz.github.io/mindset-podcasts/daily-report-2026-12-25.html">12/25 完整拆解</a></div>
  <ul class="depth">
    <li><strong>本輪狀態：</strong>距 8 日，過咗中位間隔（8 日）；下集係新號碼集 #443，節日延後屬正常。</li>
    <li><strong>下一集窗口：</strong>1/1–1/4（週日／週一）。</li>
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
    <li><strong>本輪狀態：</strong>距 1 日，正常。</li>
    <li><strong>下一集窗口：</strong>1/2（週六主場）——2027 第一集大機會講年度預測／政策。</li>
  </ul>
</section>

<section class="pod">
  <div class="pod-head">
    <div>
      <div class="pod-name">My First Million</div>
      <div class="pod-host">Host: Sam Parr &amp; Shaan Puri</div>
    </div>
    <span class="badge quiet">最近無更新</span>
  </div>
  <h2 class="ep-title">The 2026 Milly Awards: Best and worst of the year</h2>
  <div class="ep-sub">最後一集：2026-12-30 12:20 UTC · <a href="https://jmoksz.github.io/mindset-podcasts/daily-report-2026-12-31.html">12/31 完整拆解</a></div>
  <ul class="depth">
    <li><strong>本輪狀態：</strong>距 1 日，正常（週一／週三檔）。</li>
    <li><strong>下一集窗口：</strong>1/4（週一）。</li>
  </ul>
</section>

<h3>下週要盯</h3>
<table class="tl">
  <tr><th>日期</th><th>節目 / 事件</th><th>為何要盯</th></tr>
  <tr><td class="n">01/05（二）</td><td>KP Joe Hudson 公開版</td><td>公開頁／逐字稿上線，屆時可補全文引用</td></tr>
  <tr><td class="n">01/02（六）</td><td>All-In 週六主場</td><td>2027 第一集；Bestie Awards 後通常接年度預測</td></tr>
  <tr><td class="n">01/04（一）</td><td>MFM + DOAC 週一檔</td><td>MFM 週一係主檔；DOAC 週一常規新集</td></tr>
  <tr><td class="n">01/03–01/10</td><td>Acquired 新片窗口</td><td>LEGO 之後首集；若 1/10 仍未出，查 feed</td></tr>
</table>

<p class="intro" style="margin-top:22px;">一句總結：<strong>2027 第一日，兩集新內容夾埋講一句最唔浪漫嘅話——你唔會因為聽完而改變，你只會因為今日做咗一件小事而改變。</strong>掃描器每日 09:53 UTC 自動接力，有新集即拆。</p>

<div class="footer">
  報告由 Vee Mok 自動生成 · 資料來源：6 個官方 RSS feed（全部 HTTP 200，170 條 entries）＋ 官方節目描述<br>
  今日新集：2（KP · 會員先行；DOAC · 精選剪輯）；掃描器 <code>scanner/scan_2027_01_01.py</code>；state.json 已更新 lastScan · 2027-01-01 09:53 UTC<br>
  <a href="https://jmoksz.github.io/mindset-podcasts/">mindset-podcasts 首頁</a> · 前一日 <a href="https://jmoksz.github.io/mindset-podcasts/daily-report-2026-12-31.html">2026-12-31 報告</a>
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
