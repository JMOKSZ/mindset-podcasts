#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import re
from datetime import datetime, timezone, timedelta

SRC = "/root/.openclaw/workspace/mindset-podcasts/daily-report-2026-12-18.html"
OUT = "/root/.openclaw/workspace/mindset-podcasts/daily-report-2026-12-19.html"

old = open(SRC, encoding="utf-8").read()
m = re.search(r"<style>.*?</style>", old, re.S)
STYLE = m.group(0)

now = datetime.now(timezone.utc)
hkt = now.astimezone(timezone(timedelta(hours=8)))
now_utc = now.strftime("%Y-%m-%d %H:%M UTC")
now_hkt_human = hkt.strftime("%Y年%-m月%-d日 %H:%M")

CSS_EXTRA = """
<style>
  .heat{display:flex;gap:6px;margin:10px 0 2px;}
  .heat i{display:block;height:7px;border-radius:4px;background:var(--line);flex:1;}
  .heat i.on{background:var(--accent);}
  .two-col{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin:16px 0 6px;}
  @media(max-width:640px){.two-col{grid-template-columns:1fr;}}
  .mini{background:#fbf6ee;border:1px solid var(--line);border-radius:12px;padding:14px 16px;}
  .mini .k{display:block;font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;
    font-size:10.5px;letter-spacing:.13em;text-transform:uppercase;color:var(--accent);margin-bottom:6px;}
  .mini p{font-size:14.5px;margin:0;line-height:1.7;}
  .divider{height:1px;background:var(--line);margin:28px 0;}
  section.pod h3:first-of-type{margin-top:0;}
</style>
"""

sections = []

# ============================================================
# FOUNDERS
# ============================================================
sections.append("""
  <!-- ================= FOUNDERS ================= -->
  <section class="pod">
    <div class="pod-head">
      <div>
        <div class="pod-name">Founders</div>
        <div class="pod-host">Host: David Senra</div>
      </div>
      <span class="badge">今日新集</span>
    </div>

    <h2 class="ep-title">#442 How Mike Tyson Was Brainwashed Into Greatness</h2>
    <div class="ep-sub">發佈：2026-12-18 15:12 UTC · 長度 43 分 24 秒 · 精讀《Iron Ambition: My Life with Cus D'Amato》· <a href="https://www.founderspodcast.com/episodes/442-how-mike-tyson-was-brainwashed-into-greatness">節目頁</a></div>

    <div class="one-line">一句話：呢集表面上講拳擊，實際上係講一套<strong>「人格安裝程序」</strong>——Cus D'Amato 用五年時間，把一個街頭少年嘅自我形象、恐懼、紀律同標準，逐項改寫成冠軍版本。Senra 用「brainwashed」呢個字，係認真嘅：偉大唔係天生，係被植入。</div>

    <div class="status-grid">
      <div><span class="k">類型</span><span class="v">傳記精讀（重點劃線＋逐段講解）</span></div>
      <div><span class="k">主角</span><span class="v">Mike Tyson · Cus D'Amato</span></div>
      <div><span class="k">書</span><span class="v"><em>Iron Ambition: My Life with Cus D'Amato</em>（Mike Tyson，2006）</span></div>
      <div><span class="k">核心主題</span><span class="v">導師 · 恐懼 · 自信 · 紀律 · 身份</span></div>
    </div>

    <blockquote>“Confidence applied properly will surpass genius. Nothing surpasses confidence.”<cite>Founders #442 官方 shownotes，22:00 / 24:46 段</cite></blockquote>

    <p class="quiet-note"><strong>資料說明：</strong>本集係 David Senra 逐段讀《Iron Ambition》，官方 shownotes 提供咗帶時間碼嘅金句清單。以下<strong>所有引文均逐字取自官方 shownotes</strong>，時間碼照錄；背景脈絡（Cus 收養 Tyson、1985 年去世、Tyson 1986 年奪冠）係公開傳記事實，我另外標明。凡屬我嘅推論會寫「分析」。我唔會把 shownotes 冇講嘅說法扮成 Senra 原話。</p>

    <h3>點解個標題叫「brainwashed into greatness」</h3>
    <p>「洗腦」呢個詞一般係貶義，但 Senra 用嚟形容 Cus D'Amato 對 Tyson 嘅工作，係一種<strong>工程學式嘅描述</strong>：Cus 唔係教 Tyson 出拳，佢係先換掉 Tyson 對自己嘅定義。Tyson 自己講過，喺遇到 Cus 之前，佢以為自己嘅人生已經寫死；遇到 Cus 之後，第一次有人同佢講「你係最好嗰個」。</p>
    <blockquote>“For the first time in my life, someone was telling me that there was no one better than me.”<cite>Founders #442，16:43</cite></blockquote>
    <p>呢句係整套系統嘅第一塊磚：<strong>先安裝身份，再安裝行為</strong>。冇呢一步，後面所有紀律都會變成勉強；有咗呢一步，紀律變成「我係呢種人，所以呢啲係我應該做嘅事」。</p>

    <h3>本集七條主線</h3>

    <div class="point">
      <div class="tagline">01 · 起點 · 用傳記做座標</div>
      <h4>「搵第一個真正成功嘅人，然後一路讀到你自己」</h4>
      <p>Senra 開場就用咗佢招牌式嘅傳記方法論：唔好由理論入手，由「第一個真係做到嘅人」入手，順住佢嘅軌跡讀落去，讀到最後你會發現——<strong>嗰啲人只係著咗唔同衫嘅你</strong>。</p>
      <blockquote>“Find the first guy who really succeeded at this shit, even if he was a crook. Just go from there and read all the way until you get to you. Then you'll realize those people are just you in funny clothes.”<cite>Founders #442，0:00</cite></blockquote>
      <p>「even if he was a crook」呢半句好重要：Senra 要嘅唔係道德楷模，係<strong>已驗證嘅路徑</strong>。分析：呢種閱讀法嘅作用唔係提供知識，係提供「距離感」——當你知道每個成功者都係由一個唔確定嘅起點行出嚟，你對他嘅距離就會由「神」縮短成「時間差」。</p>
    </div>

    <div class="point">
      <div class="tagline">02 · 承諾 · 把上限講成既定事實</div>
      <h4>Cus 唔係鼓勵 Tyson，佢係「宣告」Tyson 嘅未來</h4>
      <p>Cus 對 Tyson 講嘅唔係「你可以試下」，而係一句帶條件嘅斷言：你會係世界重量級冠軍——前提係你繼續用而家呢種方式工作。</p>
      <blockquote>“Barring outside distractions, you will be the heavyweight champion of the world and probably the universe, but only if you continue to work like you've been working.”<cite>Founders #442，9:20</cite></blockquote>
      <p>注意個結構：<strong>結果係禮物，條件係工作</strong>。Cus 冇把條件放喺前面（「如果你努力，可能可以」），佢把結果放前面，然後用「only if」鎖住行為。分析：對一個從來冇人對佢有期望嘅少年，呢種講法嘅作用唔係預言，係<strong>給佢一個可以日日驗證嘅身份</strong>——每次操練，都係喺證明「佢講嘅嘢係真」。</p>
      <blockquote>“Nobody in the world could reach me in my soul like Cus did. I wanted to prove that what he was saying about me was right.”<cite>Founders #442，32:06</cite></blockquote>
      <p>呢句就係整套系統嘅燃料：Tyson 唔係為咗腰帶打拳，佢係為咗<strong>讓一個人嘅判斷被證明正確</strong>。分析：呢種驅動力比名利更持久，但也更危險——當那個人唔在，燃料就會斷。<span class="quote-src">（Cus 於 1985 年去世，Tyson 於 1986 年奪冠；此為公開傳記事實。）</span></p>
    </div>

    <div class="point">
      <div class="tagline">03 · 恐懼 · 唔係消除，係接管</div>
      <h4>「所有人都驚。驚係正常、健康嘅事。」</h4>
      <p>呢集其中一個最有價值嘅部分，係 Cus 對恐懼嘅處理。佢唔主張「唔好驚」，佢主張<strong>把恐懼變成燃料</strong>——控制唔到恐懼嘅人，會被恐懼控制；控制到嘅人，會做到之前做唔到嘅事。</p>
      <blockquote>“Controlling fear and making it work for you was the cornerstone of Cus' philosophy of life.”<cite>Founders #442，17:21</cite></blockquote>
      <blockquote>“All people are afraid. Being afraid is a very normal, healthy thing.”<cite>Founders #442，18:34</cite></blockquote>
      <blockquote>“The fighter who controls his fear can now function in a manner far and beyond anything he was capable of before.”<cite>Founders #442，19:03</cite></blockquote>
      <p>分析：呢個框架嘅關鍵係「<strong>normalize（正常化）→ 接管（control）→ 放大器（multiplier）</strong>」三步。第一步係去羞恥化：恐懼唔係你嘅缺陷，係人類標配。第二步係把恐懼由「逃避訊號」改寫成「準備訊號」。第三步係承認恐懼本身就係能量——擂台上怕輸嘅人，出手會更狠。</p>
      <div class="means"><strong>對 James：</strong>你唔需要「唔驚」。你要嘅係一個你驚嘅時候仍然會執行嘅程序。Cus 嘅做法係把恐懼同準備綁埋一齊：驚，就去練。</div>
    </div>

    <div class="point">
      <div class="tagline">04 · 自信 · 係技能，唔係天賦</div>
      <h4>「正確運用嘅自信，會超越天才」</h4>
      <p>呢句係全集爭議最大、亦最值得停低諗嘅一句。字面上佢近乎反智：自信點會勁過天才？但放返喺 Cus 嘅語境，佢講嘅「confidence applied properly」係有一個隱藏前提——<strong>自信必須嚟自可驗證嘅準備</strong>。冇準備嘅自信係妄想；有準備嘅自信係放大器。</p>
      <blockquote>“Confidence breeds success and success breeds confidence. Confidence applied properly will supersede genius.”<cite>Founders #442，22:00</cite></blockquote>
      <blockquote>“Confidence applied properly will surpass genius. Nothing surpasses confidence.”<cite>Founders #442，24:46</cite></blockquote>
      <p>分析：呢個係一個飛輪（flywheel）描述，唔係格言。自信 → 敢做更大嘅事 → 得到更多成功 → 更強自信。難嘅係起動：Cus 用「承諾」起動（見第 02 點），用「紀律」維持（見第 05 點），最後用「勝利」鎖死。所以佢唔係靠補習班式嘅打氣，係靠一個閉環。</p>
      <p>同集另一句補充咗「confidence」嘅質地：</p>
      <blockquote>“I just knew I was gonna be a success. Even though I talk negative and project myself as a bum, my inner core thinks I'm a god, and I know I'm gonna be successful.”<cite>Founders #442，11:10</cite></blockquote>
      <p>呢度有個好微妙嘅分裂：<strong>對外可以自貶，對內必須自認</strong>。分析：Senra 冇明講，但呢個「內核唔准動搖」嘅設計，正係佢所謂「brainwashed」嘅核心——外層嘅語言可以係噪音，底層嘅自我判定必須係絕對值。</p>
    </div>

    <div class="point">
      <div class="tagline">05 · 紀律 · 做你憎做嘅事，做到似你愛做咁</div>
      <h4>「專業」嘅定義：心情唔相干，動作照做</h4>
      <p>全集最實用嘅一句，通常都係呢句：</p>
      <blockquote>“Discipline is doing what you hate to do, but doing it like you love it.”<cite>Founders #442，22:36</cite></blockquote>
      <p>再加一句定義，把「專業」由身份變成行為：</p>
      <blockquote>“So long as a man can do what is required to be done regardless of how he feels within, the man is a professional in whatever field he's in.”<cite>Founders #442，23:00</cite></blockquote>
      <p>「regardless of how he feels within」——呢個係判斷專業嘅唯一標準，唔睇你有幾熱愛，睇你<strong>心情同狀態唔配合嗰陣，做唔做得出</strong>。同集仲有一句講得仲白：</p>
      <blockquote>“Your brain wants pleasure, but it's not time yet for you to deserve pleasure. When it's time for you to work, your brain wants to do something else.”<cite>Founders #442，24:22</cite></blockquote>
      <p>分析：呢個就係「延遲滿足」嘅街頭版本——唔係道德勸說，係一個時間錯配嘅警告：大腦嘅渴望同你應該做嘅事，永遠唔會同時出現。你要揀嘅唔係「做唔做」，係「信邊個」。</p>
      <p>仲有一句非常 Cus、非常有攻擊性嘅：</p>
      <blockquote>“If a man is secure in his position, then he's in the position to lose his position.”<cite>Founders #442，22:56</cite></blockquote>
      <p>分析：呢句係反安逸宣言。位置越穩，越容易鬆手；一鬆手，位置就唔係你嘅。Senra 揀呢句出嚟，明顯係因為佢自己都信呢套（佢整個節目都係講「唔好停」）。</p>
    </div>

    <div class="point">
      <div class="tagline">06 · 標準 · 冠軍先於冠軍</div>
      <h4>「Champions behave like champions before they're champions」</h4>
      <p>呢句係全集嘅另一個核心：先有標準，後有結果。Cus 教 Tyson 做嘅係「<strong>預演</strong>」——唔係幻想贏，係提前用冠軍嘅方式生活。</p>
      <blockquote>“Cus always preached that you should act like a champ before you become one.”<cite>Founders #442，27:15</cite></blockquote>
      <blockquote>“Champions behave like champions before they're champions. They have a winning standard of performance before they are winners.”<cite>Founders #442，27:31</cite></blockquote>
      <p>分析：注意「standard of performance」唔係「目標」。目標係贏；標準係你每日做嘢嘅品質下限。目標要靠比賽驗證，標準可以今日就執行。呢個就係「身份先行」嘅可操作版本。</p>
      <p>而「一個好字可以點燃一隻老虎」則講出咗導師語言嘅力量：</p>
      <blockquote>“The human mind can hear one good word and it can ignite a tiger.”<cite>Founders #442，31:47</cite></blockquote>
    </div>

    <div class="point">
      <div class="tagline">07 · 代價 · 怪物與深淵</div>
      <h4>同一套系統，可以造出冠軍，也可以造出悲劇</h4>
      <p>Senra 冇把呢集講成純勵志。佢引用咗尼采，然後用 Tyson 自己嘅話收尾——呢兩句放埋一齊，成個故事嘅重量就出嚟：</p>
      <blockquote>“Whoever fights monsters should see to it that in the process he does not become a monster. And if you gaze long enough into an abyss, the abyss will gaze back at you.”<cite>Founders #442，31:33（尼采語）</cite></blockquote>
      <blockquote>“All I wanna do is make one small scratch on this big rock before I go.”<cite>Founders #442，42:41</cite></blockquote>
      <p>分析：呢個係「洗腦」嘅另一面。把一個人嘅信念系統全部由單一導師供給，代價係<strong>單點失效</strong>：導師一走，系統就冇備援。Tyson 後來人生嘅崩壞，唔難由呢個結構睇出預兆。所以呢集對創辦人嘅真正教訓，唔係「你要有個 Cus」，而係「你要有一套你走得開都有得行嘅系統」。</p>
      <p>同集仲有一句，係 Tyson 講「弱」：</p>
      <blockquote>“You give a weak man some strength and it becomes an addiction.”<cite>Founders #442，13:50</cite></blockquote>
      <p>分析：力量會上癮——冠軍、權力、注意力，全部一樣。Senra 揀呢句，係為咗講「唔好只係求強，要諗清楚強之後你係邊個」。</p>
    </div>

    <h3>全集金句時間軸</h3>
    <table class="tl">
      <tr><td class="t">0:00</td><td>傳記方法論：讀到最後，那些成功者只是穿著不同衣服的你。</td></tr>
      <tr><td class="t">9:20</td><td>Cus 的承諾：你會是世界冠軍——只要你繼續像現在這樣練。</td></tr>
      <tr><td class="t">16:43</td><td>第一次有人告訴 Tyson：沒有人比你好。</td></tr>
      <tr><td class="t">17:21</td><td>控制恐懼，並讓它為你工作——Cus 人生哲學的基石。</td></tr>
      <tr><td class="t">22:00</td><td>自信孕育成功，成功孕育自信；正確的自信超越天才。</td></tr>
      <tr><td class="t">22:36</td><td>紀律＝做你討厭做的事，但做得像你愛它一樣。</td></tr>
      <tr><td class="t">24:46</td><td>正確運用的自信勝過天才。沒有東西勝過自信。</td></tr>
      <tr><td class="t">27:31</td><td>冠軍在成為冠軍前，已經像冠軍一樣行事。</td></tr>
      <tr><td class="t">31:33</td><td>與怪物搏鬥者，當心自己成為怪物。</td></tr>
      <tr><td class="t">42:41</td><td>走之前，只想在這塊大石上劃出一道小痕。</td></tr>
    </table>

    <div class="two-col">
      <div class="mini"><span class="k">最值得重聽</span><p>17:21–19:03 嘅「恐懼三段論」—— Senra 少數唔係講「贏」，而係講「點樣處理輸」嘅段落。</p></div>
      <div class="mini"><span class="k">最易實行</span><p>22:36「做你憎做嘅事，做到似你愛做咁」——今日就可以揀一件最想逃嘅事，用「似鍾意咁」嘅姿勢做十分鐘。</p></div>
    </div>
  </section>
""")

# ============================================================
# ALL-IN
# ============================================================
sections.append("""
  <!-- ================= ALL-IN ================= -->
  <section class="pod">
    <div class="pod-head">
      <div>
        <div class="pod-name">All-In with Chamath, Jason, Sacks &amp; Friedberg</div>
        <div class="pod-host">Host: Chamath Palihapitiya · Jason Calacanis · David Sacks · David Friedberg</div>
      </div>
      <span class="badge">今日新集</span>
    </div>

    <h2 class="ep-title">Lutnick Testifies, Market Rallies, RSI Potential, Buffett's Leaked Will</h2>
    <div class="ep-sub">發佈：2026-12-19 00:45 UTC · 長度 1 小時 17 分 42 秒 · <a href="https://allinchamathjason.libsyn.com/lutnick-testifies-market-rallies-rsi-potential-buffetts-leaked-will">節目頁</a></div>

    <div class="one-line">一句話：四段議題——商務部長聽證、晶片與中國、紐約市對 Amazon 配送商的監管勝利、巴菲特 1,600 億美元遺囑——睇落鬆散，但全部指向同一條線：<strong>當政治開始直接介入企業嘅風險定價，市場會點反應？</strong></div>

    <div class="status-grid">
      <div><span class="k">類型</span><span class="v">四位合夥人時事清談</span></div>
      <div><span class="k">長度</span><span class="v">1:17:42</span></div>
      <div><span class="k">主題</span><span class="v">出口管制 · AI 加速度 · 勞工監管 · 遺產</span></div>
      <div><span class="k">資料披露</span><span class="v">官方 shownotes 只有章節標題＋參考連結</span></div>
    </div>

    <p class="quiet-note"><strong>資料說明：</strong>All-In 官方 shownotes 只有 5 條章節標題同十幾條參考連結，<strong>冇逐字稿或論點摘要</strong>。以下每一段我都區分三層：① 官方章節標題原文；② 官方參考連結所指向嘅公開報導事實（全部註明出處）；③ 我嘅解讀（標明「分析」）。我唔會將主持們嘅立場當成已知事實。</p>

    <h3>本集章節</h3>
    <table class="tl">
      <tr><td class="t">0:00</td><td>Bestie intros</td></tr>
      <tr><td class="t">0:20</td><td>Lutnick's Senate hearing, the “guilty until innocent” problem</td></tr>
      <tr><td class="t">23:22</td><td>China relationship, Nvidia rallies, RSI/AI escape velocity, hardware/software reaction</td></tr>
      <tr><td class="t">40:35</td><td>Mamdani scores big win over Amazon in NYC over DSP drivers</td></tr>
      <tr><td class="t">49:55</td><td>Reacting to Warren Buffett's leaked $160B will</td></tr>
    </table>

    <div class="point">
      <div class="tagline">01 · 0:20 · 商務部長聽證</div>
      <h4>「guilty until innocent」：出口管制時代，企業被預設有罪</h4>
      <p>官方章節標題係「Lutnick's Senate hearing, the 'guilty until innocent' problem」——即係主持們用「先假定有罪」去形容而家嘅監管／問責氣候。配合節目列出嘅參考連結：WSJ 關於拜登時期商務部長 Gina Raimondo 任內對華晶片製造政策嘅報導、CNBC 關於 Nvidia 晶片流向嘅調查、以及 CBS News 嘅聽證會片段。</p>
      <p>分析：呢條線嘅真正問題唔係「有冇罪」，而係<strong>舉證責任反轉</strong>。當監管者要企業自證清白（每一塊晶片最後去到邊、每一個 end user 係邊個），合規成本就會由「按規則做」變成「按最壞情況做」。對企業嚟講，呢個係一種新嘅風險溢價：你唔止要管自己，要管埋你嘅買家、買家嘅買家。</p>
      <div class="means"><strong>對 James：</strong>如果你睇跨國供應鏈公司，重點唔係佢盈利幾好，係佢<strong>「自證清白」嘅能力</strong>——要有審計鏈、要有終端用戶追蹤。呢種能力會變成 2027 年嘅護城河（同埋成本）。</div>
    </div>

    <div class="point">
      <div class="tagline">02 · 23:22 · 中國、Nvidia、AI 加速度</div>
      <h4>晶片去了中國衛星，衛星被伊朗用來打美軍基地</h4>
      <p>官方章節將「China relationship, Nvidia rallies, RSI/AI escape velocity, hardware/software reaction」併成一匾，並引用咗 CNBC 2026-12-03 嘅調查報導。該報導嘅已核實事實：</p>
      <ul class="check">
        <li>Nvidia 嘅 <strong>A800</strong> AI 晶片被用嚟訓練一顆中國某衛星公司製造、賣畀伊朗革命衛隊嘅衛星 AI，用以喺衛星影像中識別軍事目標。</li>
        <li>該衛星被指向沙特阿拉伯同約旦嘅美軍基地嘅攻擊，製造商其後被美國制裁。</li>
        <li>A800 自 2023 年起列入出口管制；Nvidia 嘅回應係：A800 係四代前嘅產品，2023 年後已停售，當時嘅交付符合美國出口管制。</li>
        <li>Jensen Huang 12 月 3 日喺參議院銀行委員會聽證會被參議員 Jim Banks 問到「咁你有咩感覺」，佢答「Terrible, sir」；再被問「點會發生」，佢答「I don't know」。</li>
      </ul>
      <p>另外，節目引用嘅 Marketwatch／Yahoo 盤勢報導標題提及 Dow、S&amp;P 500、Nasdaq 同日上升，以及 Micron 財報——所以「Nvidia rallies」係指晶片股嘅反彈。</p>
      <p><strong>「RSI」嘅歧義（重要思想提醒）</strong>：喺呢個章節，RSI 可以指兩樣嘢——① 技術指標 Relative Strength Index（同「Market Rallies」完全吻合），或者 ② AI 圈用語 recursive self-improvement（同「AI escape velocity」完全吻合）。章節將「RSI/AI escape velocity」連住寫，<strong>較可能係指後者（AI 遞迴自我改進）</strong>；但標題本身寫「RSI Potential」又似講市場尚有上升空間。我未聽到音檔，唔會替佢哋定論——兩者都值得記。（分析）</p>
      <p>分析：如果係講 recursive self-improvement（RSI），咁呢段係全場最重要嘅一段：四位主持討論 AI 係咪已經到咗「自己改進自己」嘅拐點（escape velocity），以及由此連帶嘅硬件需求、軟件反應。而配上 Nvidia 晶片流向嘅調查，實際上係同一個問題嘅兩面——<strong>當能力以幾何級數擴散，管控就由技術問題變成政治問題</strong>。</p>
    </div>

    <div class="point">
      <div class="tagline">03 · 40:35 · Mamdani 對 Amazon</div>
      <h4>「DSP 司機」係咩問題：亞馬遜的最後一哩，同責任嘅最後一哩</h4>
      <p>官方章節原文係「Mamdani scores big win over Amazon in NYC over DSP drivers」。參考連結包括：紐約市長嘅貼文、Amazon News 嘅回應、Business Insider 2019 年關於 Amazon 高管 Joy Covey 與公司送貨車嘅舊報導，以及 ProPublica 關於參議員不滿 Amazon 對司機安全問題「閃避回答」嘅報導。</p>
      <p>背景（公開資料）：Amazon 嘅最後一哩配送主要靠 <strong>DSP（Delivery Service Partner）</strong>——即係一間間獨立承包商同 Amazon 簽約、用 Amazon 嘅系統同車隊去做配送。司機名義上係 DSP 僱員，唔係 Amazon 僱員。<strong>「DSP drivers」嘅爭議核心，就係呢條法律上嘅縫。</strong></p>
      <p>分析：一個紐約市長可以對 Amazon 造成「big win」，唔係因為佢有權罰 Amazon，而係因為<strong>市級監管可以強制改寫「邊個係僱主」嘅定義</strong>。如果司機被重新歸類，成本曲線即刻變：保險、工時、加班、工會。呢類監管對平台嘅殺傷力唔在於罰款，在於<strong>商業模式重構</strong>——同歐盟把叫車司機當僱員係同一條戰線。</p>
      <div class="means"><strong>對 James：</strong>唔好只睇 Amazon 嘅裁員新聞。真正要盯嘅係「<strong>misclassification（錯分僱傭關係）</strong>」呢個法律關鍵字，佢一出現，平台股嘅 labor cost 就要重估。這是全球性趨勢，唔係紐約獨有。</div>
    </div>

    <div class="point">
      <div class="tagline">04 · 49:55 · 巴菲特 1,600 億美元遺囑</div>
      <h4>「洩漏」本身就係一條新聞</h4>
      <p>官方章節原文：「Reacting to Warren Buffett's leaked $160B will」。節目組嘅焦點係：一份<strong>洩漏</strong>出嚟嘅、規模 1,600 億美元嘅遺囑內容。</p>
      <p>分析：呢段有兩層。第一層係內容——一個 1,600 億美元嘅財富最終流向慈善信託／家族，會影響基金會版圖、慈善市場嘅「資金供應」、甚至某些行業嘅資本結構（大量捐股 = 長年拋壓）。第二層係<strong>「點解會漏」</strong>——對於一個一生推崇低調嘅人，遺囑內容外流本身就係一個信號：巴菲特時代嘅「閉門管理」模式，去到最後一步都守唔到。</p>
      <p>佢嘅遺囑安排（公開已講過嘅框架）係由三名子女管理一個慈善信託；呢個集只係喺「洩漏版本」出街之後即時反應。分析：對市場嘅真正啟示唔係「邊個分到錢」，而係<strong>長期資金嘅配置權喺 2027 年會轉手</strong>——呢個切換點，往往比一次財報更重要。</p>
    </div>

    <h3>橫向觀察 · 今日四段其實係一條線</h3>
    <p>用一句話串起四個題目：<strong>「政治而家會直接改寫商業嘅風險定價」</strong>。</p>
    <ul class="check">
      <li><strong>Lutnick 聽證</strong>：企業被要求為自己嘅產品流向負責（舉證責任反轉）。</li>
      <li><strong>Nvidia／中國</strong>：一塊四代前嘅晶片，可以經衛星變成攻擊美軍嘅工具——技術擴散令風險變得「非線性」。</li>
      <li><strong>Mamdani／Amazon</strong>：市政府可以改寫「僱主」定義，直接重構平台成本。</li>
      <li><strong>巴菲特遺囑</strong>：1,600 億美元嘅長期資本控制權交接，規則由政治（稅法）同家族決定。</li>
    </ul>
    <p>呢個框架對投資者嘅意思係：<strong>2027 年嘅 alpha 唔係揀邊個 AI 贏家，係睇邊間公司有能力把政治風險內化成成本、仲要賺錢。</strong></p>

    <div class="two-col">
      <div class="mini"><span class="k">最值得深挖</span><p>23:22 嘅 RSI／AI escape velocity 段——如果佢哋真係講 recursive self-improvement，呢集值得完整聽。</p></div>
      <div class="mini"><span class="k">最需要核實</span><p>40:35 嘅 Mamdani 勝利到底係立法、行政命令定法院裁決——官方 shownotes 冇講，值得搵原文。</p></div>
    </div>
  </section>
""")

# ============================================================
# MY FIRST MILLION
# ============================================================
sections.append("""
  <!-- ================= MY FIRST MILLION ================= -->
  <section class="pod">
    <div class="pod-head">
      <div>
        <div class="pod-name">My First Million</div>
        <div class="pod-host">Host: Sam Parr &amp; Shaan Puri</div>
      </div>
      <span class="badge">今日新集</span>
    </div>

    <h2 class="ep-title">I interviewed the most transparent founder ever (and he revealed his bank balance)</h2>
    <div class="ep-sub">Episode 893 · 發佈：2026-12-18 11:44 UTC · 長度 68 分 · 嘉賓：Guillaume Moubeche（lemlist 創辦人）· <a href="https://www.mfmpod.com/episodes/">節目頁</a></div>

    <div class="one-line">一句話：一個 bootstrapper 由零做到 2.5 億美元估值、賣掉公司袋 5,500 萬，仲保留 47% 股權——然後喺節目逐項公開自己嘅流動資產組合。Sam Parr 話佢係「the most transparent founder ever」，唔係誇張。</div>

    <div class="status-grid">
      <div><span class="k">類型</span><span class="v">創辦人訪談 · 數字全公開</span></div>
      <div><span class="k">嘉賓</span><span class="v">Guillaume Moubeche（lemlist）</span></div>
      <div><span class="k">關鍵數字</span><span class="v">$55M 落袋 · $250M 估值 · 47% 持股</span></div>
      <div><span class="k">章節</span><span class="v">24 條，含 3 個 business idea</span></div>
    </div>

    <blockquote>“Episode 893: Sam Parr talks to Guillaume Moubeche about how he just made $55 million from a company he bootstrapped to a $250 million.”<cite>My First Million 官方 shownotes</cite></blockquote>

    <p class="quiet-note"><strong>資料說明：</strong>官方 shownotes 提供完整章節時間碼同連結，但冇逐字稿。以下所有數字（$55M、$250M、47%）同章節標題均取自官方；框架同解讀係我嘅分析並已標明。未在任何地方出現嘅細節我唔會補。</p>

    <h3>本集章節（官方時間碼）</h3>
    <table class="tl">
      <tr><td class="t">00:00</td><td>The numbers</td></tr>
      <tr><td class="t">05:05</td><td>I wanted to be rich</td></tr>
      <tr><td class="t">09:05</td><td>Does $10M change your life?</td></tr>
      <tr><td class="t">10:10</td><td>Why sell?</td></tr>
      <tr><td class="t">16:15</td><td>Guillaume's OS</td></tr>
      <tr><td class="t">21:45</td><td>Guillaume breaks down his liquid portfolio</td></tr>
      <tr><td class="t">25:25</td><td>The advantage of being rich while investing</td></tr>
      <tr><td class="t">30:15</td><td>$$$ milestones</td></tr>
      <tr><td class="t">31:20</td><td>Early hustle</td></tr>
      <tr><td class="t">33:15</td><td>Retaining 47% ownership</td></tr>
      <tr><td class="t">35:05</td><td>Beefing with Sam Altman</td></tr>
      <tr><td class="t">40:15</td><td>IDEA: Lab-grown gold</td></tr>
      <tr><td class="t">44:45</td><td>IDEA: Voluntary suffering</td></tr>
      <tr><td class="t">52:25</td><td>IDEA: The successor of the book</td></tr>
      <tr><td class="t">57:50</td><td>Being a bad first-time CEO</td></tr>
      <tr><td class="t">1:02:35</td><td>Hiring a CEO</td></tr>
    </table>

    <div class="point">
      <div class="tagline">01 · 00:00–10:10 · 數字</div>
      <h4>「一間 bootstrapped 到 $250M 嘅公司，我袋咗 $55M」</h4>
      <p>節目一開場就係「The numbers」——即係先講錢，再講故事。官方描述嘅三組數字：<strong>賣出時公司估值 $250M、佢個人落袋 $55M、佢喺賣盤前後保留 47% 股權</strong>。</p>
      <p><strong>算術練習（分析）：</strong>47% × $250M ≈ $117.5M，但佢落袋 $55M——呢個差額本身就有信息。可能係：① 分階段退出（partial secondary，賣一部分、留一部分）；② 交易對價包含股票／earnout；③ 估值同最終成交價唔同。無論邊個，重點係佢<strong>冇一次過清倉</strong>——「retaining 47% ownership」係獨立一章，證明呢個係佢故意講嘅設計。</p>
      <p>跟住嘅三個章節係遞進嘅自白：「I wanted to be rich」（我由細就想有錢）、「Does $10M change your life?」（1,000 萬會唔會改變你嘅人生？）、「Why sell?」（點解要賣？）。分析：呢三條係同一個問題嘅三個角度——<strong>錢嘅「夠」係幾多？</strong>而佢嘅答案似乎唔係一個數字，係一個結構（賣一部分、留大部分）。</p>
      <div class="means"><strong>對 James：</strong>如果有一日你要賣公司，最值錢嘅問題唔係「估值幾多」，係「<strong>我賣幾多%、留幾多%</strong>」——因為後者決定你仲有冇下一局。</div>
    </div>

    <div class="point">
      <div class="tagline">02 · 16:15 · Guillaume's OS</div>
      <h4>個人作業系統：佢點樣 run 自己</h4>
      <p>「Guillaume's OS」係全集最值得抄嘅一章：一個已經財富自由嘅創辦人，佢日常點樣分配時間、點樣做決定、用咩工具、點樣管理注意力。官方冇展開細節，但從前後章節（21:45 流動資產、25:25 有錢人投資優勢）可以睇到呢個 OS 至少有三個模組：<strong>公開（transparency）、系統化（systems）、同埋資本配置（capital allocation）</strong>。</p>
      <p>分析：「the most transparent founder ever」呢個 label 本身就係 OS 嘅一部分——佢連 bank balance 都攤出嚟講。透明度唔係性格，係策略：<strong>當你冇嘢要隱藏，你就唔使花錢維護形象</strong>，認知負擔即時歸零。</p>
    </div>

    <div class="point">
      <div class="tagline">03 · 21:45–30:15 · 錢嘅物理</div>
      <h4>公開流動組合 × 有錢人投資嘅結構性優勢</h4>
      <p>呢三章連住睇係一個完整嘅「錢嘅物理學」：</p>
      <ul class="check">
        <li><strong>21:45 Guillaume breaks down his liquid portfolio</strong> — 佢逐項講自己嘅流動資產（現金、股票、其他）。</li>
        <li><strong>25:25 The advantage of being rich while investing</strong> — 有錢嘅人投資有咩優勢。</li>
        <li><strong>30:15 $$$ milestones</strong> — 財富里程碑：每一級係咩感覺、下一個目標係咩。</li>
      </ul>
      <p>「有錢人投資優勢」呢個題目值得停低：一般講法係「有錢可以承受更高風險」，但更實在嘅優勢係<strong>時間</strong>——你唔需要喺最差嘅時候賣，你唔需要為交租而套現，你可以等。分析：呢個優勢唔係錢買嚟嘅「回報」，係錢買嚟嘅「<strong>唔賣嘅自由</strong>」。而呢種自由，正正係被動收入／bootstrapping 最想買到嘅嘢。</p>
    </div>

    <div class="point">
      <div class="tagline">04 · 33:15 · 47%</div>
      <h4>唔食盡：佢點解要留住 47%</h4>
      <p>「Retaining 47% ownership」係全集最有策略含量嘅一章。Bootstrapped 公司冇 VC，創辦人通常可以持有多數股權——但到賣盤時，大部分人都會選擇「全數退出，袋錢走人」。佢選擇留 47%。</p>
      <p>分析：留住 47% 有三重作用：① <strong>談判籌碼</strong>（賣方唔急，價錢唔易被壓）；② <strong>上行參與</strong>（如果公司再升，佢仲有份）；③ <strong>話語權</strong>（近半股權＝唔係一個可以無視嘅小股東）。代價係流動性——你嘅錢仍然綁在一間公司裡面。</p>
      <p>呢個就係「Why sell?」嘅答案：佢唔係要退出，佢係要<strong>變現一部分、但唔離開牌桌</strong>。</p>
    </div>

    <div class="point">
      <div class="tagline">05 · 35:05 · 同 Sam Altman 嘅過節</div>
      <h4>「Beefing with Sam Altman」</h4>
      <p>官方章節標題就係咁寫：「Beefing with Sam Altman」。shownotes 冇展開內容，所以我唔會代佢哋講故仔。但呢個章節嘅位置好有趣：佢夾喺「47% ownership」同「三個 idea」之間——即係講完「我點樣守住股權」，就講「我同 Sam Altman 有咩牙齒印」。</p>
      <p>分析：lemlist 係一間 cold-email／銷售自動化工具。呢個行業同「AI 巨頭」嘅張力幾乎係必然嘅：一邊係靠 outreach 嘅工具，另一邊係用 AI 直接生成個人化訊息、甚至取代 outreach 嘅模型商。無論具體過節係咩，<strong>呢個章節代表嘅係「應用層 vs 平台層」嘅位置衝突</strong>。</p>
    </div>

    <div class="point">
      <div class="tagline">06 · 40:15–52:25 · 三個 idea</div>
      <h4>人造金、自願受苦、書嘅接班人</h4>
      <p>MFM 嘅招牌環節：三個可以開公司嘅 idea。官方 shownotes 各配一條連結，等於暗示咗方向：</p>
      <ul class="check">
        <li><strong>IDEA: Lab-grown gold</strong> — 連結：Marathon Fusion。一間聚變（fusion）公司。分析：把「能源便宜到可以合成貴金屬」當成投資主題——如果電價跌到某個點，人造金嘅成本曲線就會穿過金價。呢個係一個「等一件事發生，然後收成」嘅押注。</li>
        <li><strong>IDEA: Voluntary suffering</strong> — 連結：WeRoad、The Adventurists: Monkey Run、Abercrombie &amp; Kent。分析：把「辛苦」包裝成產品——合法嘅受苦體驗（探險旅行、馬拉松、極地）。需求來源係都市人嘅「<strong>稀缺真實感</strong>」：喺一個乜都容易嘅世界，難度本身就係奢侈品。</li>
        <li><strong>IDEA: The successor of the book</strong> — 分析：書嘅下一個形態。唔係電子書（電子書只係換咗載體），係「<strong>書作為一個互動單位</strong>」——可能係 podcast、課程、作者親身陪伴嘅混合體。呢個題目同 MFM 自身商業模式（HubSpot 原創、內容機器）互相映照。</li>
      </ul>
    </div>

    <div class="point">
      <div class="tagline">07 · 57:50–1:02:35 · 創辦人嘅自我認知</div>
      <h4>「我第一次做 CEO 做得差」→「請一個 CEO」</h4>
      <p>最後兩章係全集最坦白嘅部分：佢承認自己第一次做 CEO 做得唔好（「Being a bad first-time CEO」），然後講佢點樣請咗一個 CEO（「Hiring a CEO」）。</p>
      <p>分析：一個 bootstrapper 由 $0 做到 $250M，所有嘢都係自己嚟——最容易犯嘅錯就係把「創辦人」同「CEO」當成同一份工。前者係從無到有，後者係規模化同治理。請 CEO 唔係退位，係<strong>把自己換到一個更擅長嘅位置</strong>。呢個章節接喺三個 idea 之後，其實係一個 meta 笑話：佢連「創辦人」呢個角色都當成一個 product idea 嚟優化。</p>
      <div class="means"><strong>對 James：</strong>呢集最值錢唔係「$55M 點樣嚟」，係「<strong>創辦人幾時應該唔做 CEO</strong>」——一個大部分人只會喺危機之後先答嘅問題。</div>
    </div>

    <div class="two-col">
      <div class="mini"><span class="k">最值得聽</span><p>21:45 流動組合 + 25:25 有錢人投資優勢——兩章連住，係一份「有錢之後點樣唔變窮」嘅通識課。</p></div>
      <div class="mini"><span class="k">最易實行</span><p>「Retaining 47%」：下次你賣任何嘢（公司、股票、甚至時間），問自己留低嘅部分有幾多。</p></div>
    </div>
  </section>
""")

# ============================================================
# QUIET: ACQUIRED
# ============================================================
sections.append("""
  <!-- ================= QUIET: ACQUIRED ================= -->
  <section class="pod">
    <div class="pod-head">
      <div>
        <div class="pod-name">Acquired</div>
        <div class="pod-host">Host: Ben Gilbert &amp; David Rosenthal</div>
      </div>
      <span class="badge quiet">最近無更新</span>
    </div>
    <h2 class="ep-title">LEGO</h2>
    <div class="ep-sub">最後一集發佈：2026-12-06 19:09 UTC · 長度 4 小時 01 分 · <a href="https://www.acquired.fm/episodes/lego">節目頁</a></div>
    <div class="quiet-note">今日 feed HTTP 200，25 條 entry，新 GUID 為 0；上面係最後已知劇集，已記錄於 state.json。</div>
    <div class="one-line">LEGO：一間 90 年歷史嘅丹麥玩具公司，點樣由破產邊緣走到全球最大玩具品牌（4 小時深度史）。</div>
    <div class="status-grid">
      <div><span class="k">節奏觀察</span><span class="v">月更級別（上一集 Seinfeld 10/18，今集 12/06）；下一集預計 2027 年 1 月。</span></div>
      <div><span class="k">掃描備註</span><span class="v">完整拆解見 <a href="daily-report-2026-12-07.html">12/07 報告</a>。</span></div>
    </div>
  </section>
""")

# ============================================================
# QUIET: KNOWLEDGE PROJECT
# ============================================================
sections.append("""
  <!-- ================= QUIET: KNOWLEDGE PROJECT ================= -->
  <section class="pod">
    <div class="pod-head">
      <div>
        <div class="pod-name">The Knowledge Project</div>
        <div class="pod-host">Host: Shane Parrish</div>
      </div>
      <span class="badge quiet">最近無更新</span>
    </div>
    <h2 class="ep-title">Year In Review: The Knowledge Project</h2>
    <div class="ep-sub">最後一集發佈：2026-12-17 10:55 UTC · <a href="https://fs.blog/knowledge-project-podcast/2026-year-in-review/">節目頁</a></div>
    <div class="quiet-note">今日 feed HTTP 200，20 條 entry，新 GUID 為 0。昨日（12/17）已掃描，完整拆解見 <a href="daily-report-2026-12-18.html">12/18 報告</a>。</div>
    <div class="one-line">2026 年度精選：James Clear（兩分鐘法則）、Jon McNeill（速度文化）、Morgan Housel（財富方程式）、Tobi Lütke（AI 議會）——四條規則，其實係同一條：把「臨場判斷」換成「已設計嘅系統」。</div>
    <div class="status-grid">
      <div><span class="k">節奏觀察</span><span class="v">每週四（會員優先，公眾延後）。下一集預計 12/24 前後。</span></div>
      <div><span class="k">掃描備註</span><span class="v">本集係年度精選，逐條拆解已於 12/18 報告完成。</span></div>
    </div>
  </section>
""")

# ============================================================
# QUIET: DIARY OF A CEO
# ============================================================
sections.append("""
  <!-- ================= QUIET: DIARY OF A CEO ================= -->
  <section class="pod">
    <div class="pod-head">
      <div>
        <div class="pod-name">The Diary of a CEO</div>
        <div class="pod-host">Host: Steven Bartlett</div>
      </div>
      <span class="badge quiet">最近無更新</span>
    </div>
    <h2 class="ep-title">Most Replayed Moment: Rick Rubin — Why You Doubt Yourself And How To Stop</h2>
    <div class="ep-sub">最後一集發佈：2026-12-18 06:00 UTC · <a href="https://thediaryofaceo.com/">節目頁</a></div>
    <div class="quiet-note">今日 feed HTTP 200，25 條 entry，新 GUID 為 0。昨日（12/18）已掃描；同日較早前亦有一集 Joe Hudson（12/17）。</div>
    <div class="one-line">Rick Rubin 講「自我懷疑」：你會懷疑自己，但你唔需要停。呢集係 9 月 Rick Rubin 原訪問嘅「最多人重播」片段獨立抽出。</div>
    <div class="status-grid">
      <div><span class="k">節奏觀察</span><span class="v">每週 2–3 集（多數一/四/五）。下一集預計 12/21。</span></div>
      <div><span class="k">掃描備註</span><span class="v">Rick Rubin 段引文見 <a href="daily-report-2026-12-18.html">12/18 報告</a>。</span></div>
    </div>
  </section>
""")

body = "\n".join(sections)

html_out = f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>思維播客日報 · 2026-12-19</title>
{STYLE}
{CSS_EXTRA}
</head>
<body>
<div class="wrap">
  <header class="top">
    <div class="kicker">Mindset Podcast Daily</div>
    <h1>思維播客日報 · 2026-12-19</h1>
    <div class="meta">掃描時間：{now_hkt_human}（{now_utc}）· 6 個英文商業／思維播客</div>

    <div class="summary">
      <div class="stat"><div class="num">6/6</div><div class="lbl">Feed 成功</div></div>
      <div class="stat"><div class="num">3</div><div class="lbl">新集數</div></div>
      <div class="stat"><div class="num">3</div><div class="lbl">台靜默</div></div>
      <div class="stat"><div class="num">0</div><div class="lbl">失敗來源</div></div>
    </div>

    <p class="intro">今日三台齊開，而且三集都係「<strong>現金、權力與身份</strong>」嘅不同切面：Founders 讀 Mike Tyson 傳記，講一個人點樣被重新編程成冠軍；All-In 由商務部長聽證講到 Nvidia 晶片流向，講政治點樣改寫企業風險；My First Million 請嚟 lemlist 創辦人，逐項公開銀行餘額同流動組合，講「賣幾多、留幾多」。</p>

    <p class="intro"><strong>三台靜默：</strong>Acquired（12/06 LEGO，月更）、Knowledge Project（12/17 年度精選，昨日已拆）、Diary of a CEO（12/18 Rick Rubin 重播片段）。全部按其更新節奏正常，無需動作。</p>

    <h3 style="margin-top:0">今日掃描明細</h3>
    <table class="data-table">
      <tr><th>節目</th><th>最新一集</th><th>發佈</th><th>長度</th><th>狀態</th></tr>
      <tr><td>Acquired</td><td>LEGO</td><td>12/06</td><td>4:01:24</td><td>已掃描 · 無更新</td></tr>
      <tr><td>Founders</td><td>#442 How Mike Tyson Was Brainwashed…</td><td>12/18</td><td>43:24</td><td><strong>新集</strong></td></tr>
      <tr><td>All-In</td><td>Lutnick Testifies, Market Rallies…</td><td>12/19</td><td>1:17:42</td><td><strong>新集</strong></td></tr>
      <tr><td>My First Million</td><td>I interviewed the most transparent founder…</td><td>12/18</td><td>1:08:04</td><td><strong>新集</strong></td></tr>
      <tr><td>Knowledge Project</td><td>Year In Review: The Knowledge Project</td><td>12/17</td><td>—</td><td>已掃描 · 無更新</td></tr>
      <tr><td>Diary of a CEO</td><td>Most Replayed Moment: Rick Rubin…</td><td>12/18</td><td>—</td><td>已掃描 · 無更新</td></tr>
    </table>
  </header>

{body}

  <footer>
    掃描器：<code>scanner/scan_2026_12_18.py</code> · 狀態檔：<code>state.json</code> ·
    前一日報告：<a href="daily-report-2026-12-18.html">2026-12-18</a> ·
    六集補聽地圖：<a href="daily-report-2026-12-15.html">2026-12-15</a><br>
    所有內容基於 RSS 官方 shownotes、節目官方頁、以及節目引用嘅公開報導（CNBC、WSJ 等）。引文逐字取自官方 shownotes；分析與推論已逐段標明。未杜撰任何引述或數字。
  </footer>
</div>
</body>
</html>
"""

open(OUT, "w", encoding="utf-8").write(html_out)
print("written", OUT, len(html_out))
