#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import re
from datetime import datetime, timezone, timedelta

SRC = "/root/.openclaw/workspace/mindset-podcasts/daily-report-2026-12-17.html"
OUT = "/root/.openclaw/workspace/mindset-podcasts/daily-report-2026-12-18.html"

old = open(SRC, encoding="utf-8").read()
m = re.search(r"<style>.*?</style>", old, re.S)
STYLE = m.group(0)

now = datetime.now(timezone.utc)
hkt = now.astimezone(timezone(timedelta(hours=8)))
now_utc = now.strftime("%Y-%m-%d %H:%M UTC")
now_hkt = hkt.strftime("%Y-%m-%d %H:%M HKT")
now_hkt_human = hkt.strftime("%Y年%-m月%-d日 %H:%M")

CSS_EXTRA = """
<style>
  .heat{display:flex;gap:6px;margin:10px 0 2px;}
  .heat i{display:block;height:7px;border-radius:4px;background:var(--line);flex:1;}
  .heat i.on{background:var(--accent);}
  .quote-src{font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;font-size:11.5px;
    color:var(--muted);letter-spacing:.02em;}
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
# KNOWLEDGE PROJECT
# ============================================================
sections.append("""
  <!-- ================= KNOWLEDGE PROJECT ================= -->
  <section class="pod">
    <div class="pod-head">
      <div>
        <div class="pod-name">The Knowledge Project</div>
        <div class="pod-host">Host: Shane Parrish</div>
      </div>
      <span class="badge">今日新集 · 會員優先</span>
    </div>

    <h2 class="ep-title">Year In Review: The Knowledge Project</h2>
    <div class="ep-sub">發佈：2026-12-17 10:55 UTC · 公開日期：12-22 · 會員即日可聽 · <a href="https://fs.blog/knowledge-project-podcast/2026-year-in-review/">節目頁</a></div>

    <div class="one-line">一句話：四個嘉賓、四條規則——兩分鐘法則、速度文化、財富方程式、AI 議會。表面上係四個題目，實際上係同一個動作：把「要靠當下意志」嘅決定，改成「已經設計好」嘅系統。</div>

    <div class="status-grid">
      <div><span class="k">類型</span><span class="v">年度精選 · 精華重剪</span></div>
      <div><span class="k">嘉賓</span><span class="v">James Clear · Jon McNeill · Morgan Housel · Tobi Lütke</span></div>
      <div><span class="k">時效</span><span class="v">會員現已解鎖；公眾 12-22</span></div>
      <div><span class="k">來源年份</span><span class="v">2026 年四集原訪問</span></div>
    </div>

    <blockquote>“We’re revisiting the best advice and lessons from this year to guide your thinking in 2027.”<cite>Knowledge Project 官方頁面，2026-12-17</cite></blockquote>

    <p class="quiet-note"><strong>資料說明：</strong>這集是年度精選，官方頁只列出四條「你會在這一集學到什麼」，逐字稿與完整音檔為會員專屬。以下把官方描述與四位嘉賓今年原集的官方 shownotes／章節對齊重建，<strong>引文全部標明來源</strong>；凡屬我嘅推論會標「分析」。我唔會把摘要文字扮成講者逐字發言。</p>

    <h3>本集四條主線</h3>

    <div class="point">
      <div class="tagline">01 · James Clear · 兩分鐘法則</div>
      <h4>習慣唔係靠堅持，係靠「開始成本」低到你唔需要考慮</h4>
      <p>原集：《How to Build Good Habits &amp; Break Bad Ones》，2026-01-01。官方簡介的框架有三層：<strong>習慣塑造身份</strong>、<strong>進展在複利之前係睇唔見</strong>、<strong>設計環境令好行為成為預設</strong>。章節由「Identity in Habit Formation」（00:56）講到「Lack of Patience Changes the Outcome」（03:38）、「Seeing Invisible Progress」（07:20）、「Creating Conditions for Success」（13:46），最後落在「Consistency vs. Intensity」（01:54:40）。</p>
      <p>所謂兩分鐘法則，不是把目標縮小，而是<strong>先把「出現」變成默認，再談份量</strong>：一個習慣要先被建立，之後才談得上優化。官方簡介的原話是這樣寫的：</p>
      <blockquote>“James explains how habits shape identity, why progress often stays invisible before it compounds, and how to design your environment so good behavior becomes the default.”<cite>KP 原集官方簡介，2026-01-01</cite></blockquote>
      <div class="means"><strong>對 James：</strong>年尾重新開一個習慣，唔好問「我一星期可以做幾多」，問「我最低限度做成咩版本，連最差嘅日子都做到」。兩分鐘不是終點，是入口。</div>
    </div>

    <div class="point">
      <div class="tagline">02 · Jon McNeill · 速度文化</div>
      <h4>Tesla 的速度不是加班，是「資訊唔准等」</h4>
      <p>原集：《How Elon Musk Solves Problems》（KP 11-05 發佈；Apple 標示 11-10）。Jon McNeill 係前 Tesla 總裁，官方簡介開宗明義：</p>
      <blockquote>“Elon Musk believes speed creates a competitive advantage, whether it’s speed of decision, speed of cash, or speed of response. But what does that look like day to day, and how do you build a company around it?”<cite>KP 原集官方簡介，2026-11</cite></blockquote>
      <p>章節把「速度」拆成幾個可以複製的動作：跳過 chain of command（03:48）、壞消息唔可以等（09:32「Three-Sentence Emails and Fast Bad News」）、唔好等到有完美資訊才決定（26:41）、Elon 有「熄得掉失敗」的能力（28:28）、每次產品會議的開場方式（29:55）、五步簡化問題的 algorithm（22:51），以及 Tesla 零 marketing budget 的增長（13:58 起相關段落）。</p>
      <div class="means"><strong>對 James：</strong>「快」的單位不是工時，是<strong>訊息由發現到決策的延遲</strong>。如果你團隊的壞消息要經過三層才到你枱面，你唔係慢，你係設計上容許咗慢。</div>
    </div>

    <div class="point">
      <div class="tagline">03 · Morgan Housel · 財富方程式</div>
      <h4>致富同守富係兩種完全唔同的技能；而財富的單位是「減法」</h4>
      <p>原集：《Morgan Housel: Wealth is What You Have Minus What You Want》，2026-01-20。官方簡介的講法是：大部分財務建議教「點樣賺」，但真正難的是「點樣守」——而呢兩種技能完全唔同。內容包括：<strong>無聊的投資打敗複雜策略</strong>、<strong>避開摧毀財富的社交陷阱</strong>、以及<strong>一條滿足感的方程式</strong>。章節由「Happiness vs. Satisfaction」（07:22）、「Survival and Contrast」（14:40）、「Social Media: Expectations and Comparison」（48:46）、「Lessons From the Vanderbilts」（55:46）到「Index Funds Allocation」（01:47:46）與「What Is Success For You?」（01:53:36）。</p>
      <blockquote>“While most financial advice focuses on how to get rich, Morgan explains why the skills needed to stay rich are completely different.”<cite>KP 原集官方簡介，2026-01-20</cite></blockquote>
      <div class="means"><strong>對 James：</strong>年尾覆核財務，唔好只睇回報率。加一行「我想要嘅嘢有冇變多」——因為财富 = 你擁有嘅減去你想要嘅，分子同分母都可以改。</div>
    </div>

    <div class="point">
      <div class="tagline">04 · Tobi Lütke · AI 議會</div>
      <h4>唔係問一個 AI「答案係咩」，係開一個庭，等佢哋互相反駁</h4>
      <p>原集：《Tobi Lütke: AI Agents, Better Decisions, and the Future of Work》，2026-09-10。Shopify 創辦人兼 CEO 講嘅重點唔係「AI 有幾勁」，而係<strong>人喺 AI 時代應該點樣諗嘢</strong>：他用一組 AI agents 組成 council，去審視自己最難、選項都好似好好嘅決定；當執行被商品化，稀缺的是 taste、judgment 與 accountability。</p>
      <p>同集另一個細節：Shopify 內部的 AI 同事「River」有 memory、有 personality，並且<strong>被允許 challenge CEO</strong>——刻意設計成「會頂嘴的隊友」，而不是「聽話的工具」。Tobi 亦提到，要令一樣嘢長久，需要 pruning and rebuilding，像園藝一樣，唔係淨係加。</p>
      <div class="means"><strong>對 James：</strong>如果你用 AI 只係為咗快，你只係買咗一個更快的實習生。真正嘅槓桿係用它做「決策前嘅反方」：一次過叫它扮財務、扮客戶、扮對手，各自寫一份反對意見。</div>
    </div>

    <h3>橫向觀察 · 四條規則其實係同一條</h3>
    <p>把四段並排，會見到一個共同結構：<strong>它們都在移除「臨場判斷」的比重</strong>。James Clear 移除「今日有冇心情開始」；Jon McNeill 移除「壞消息要唔要等齊資料先講」；Morgan Housel 移除「同人比較之後嘅消費決定」；Tobi Lütke 移除「一個人拍板」。</p>
    <p>換句話說，2026 年這四段訪談各自用一個角度回答同一條問題：<strong>點樣令正確嘅行為，在你不夠好、唔夠快、唔夠自律嘅日子仍然發生？</strong>答案唔係更強嘅意志，而係一個在你唔在場時仍然運作嘅系統。年尾做 2027 規劃，這條比任何目標數字都值得先寫低。</p>

    <div class="two-col">
      <div class="mini"><span class="k">最值得重聽</span><p>Tobi Lütke 段——「taste / judgment / accountability」會係 2027 年最值錢的三個詞。</p></div>
      <div class="mini"><span class="k">最易實行</span><p>James Clear 段的兩分鐘版本：今日就可以把一個目標縮到一個唔需要決定嘅動作。</p></div>
    </div>
  </section>
""")

# ============================================================
# DIARY OF A CEO
# ============================================================
sections.append("""
  <!-- ================= DIARY OF A CEO ================= -->
  <section class="pod">
    <div class="pod-head">
      <div>
        <div class="pod-name">The Diary of a CEO</div>
        <div class="pod-host">Host: Steven Bartlett</div>
      </div>
      <span class="badge">今日新集</span>
    </div>

    <h2 class="ep-title">Most Replayed Moment: Rick Rubin — Why You Doubt Yourself And How To Stop</h2>
    <div class="ep-sub">發佈：2026-12-18 06:00 UTC · 長度 20 分 20 秒 · 精選片段（母集：2026-09-21，2 小時 46 分） · <a href="https://podcasts.apple.com/us/podcast/most-replayed-moment-rick-rubin-why-you-doubt-yourself/id1291423644?i=1000808167557">Apple Podcasts</a></div>

    <div class="one-line">一句話：自我懷疑的源頭，通常不是「你唔夠好」，而是你將一句「我唔喜歡」誤讀成一句客觀判決。Rick Rubin 的解法唔係叫你更有信心，而係把判斷搬返去「我」身上：我唔喜歡，就只係我唔喜歡。</div>

    <div class="status-grid">
      <div><span class="k">類型</span><span class="v">Most Replayed Moment 剪輯</span></div>
      <div><span class="k">嘉賓</span><span class="v">Rick Rubin · Def Jam 共同創辦人</span></div>
      <div><span class="k">母集</span><span class="v">How Do You Know When Your Art Is Actually Finished?</span></div>
      <div><span class="k">為什麼重聽</span><span class="v">節目把最多人重播的一段獨立抽出，主題正是自我懷疑</span></div>
    </div>

    <p class="quiet-note"><strong>資料說明：</strong>本集是 9 月 21 日母集的精選剪輯。以下內容基於 Apple Podcasts 官方簡介、母集官方章節表，以及母集 YouTube 自動字幕（字幕重複行已清理、語氣詞略作整理）。引文原文照錄；標明「分析」的段落係我嘅推演。母集官方章節包括「The 'Indefensible' Rule」（00:02:38）、「Stop Comparing Yourself」（00:33:51）、「How Rick Rubin Knows an Artist Will Be Great」（00:48:15）、「My Depressive Episode at 33 and What It Taught Me」（01:07:39）、「When the World Rejects Your Work」（01:46:45）與「What If Your Art Isn't Good?」（02:02:24）。</p>

    <h3>嘉賓背景</h3>
    <p>Rick Rubin 係 Def Jam Recordings 共同創辦人，做過 Johnny Cash、Adele、Jay-Z、Red Hot Chili Peppers、Tom Petty、Kanye West 等。寫過暢銷書《The Creative Act: A Way of Being》。他的工作方式有個出名嘅特徵：<strong>不用商業指標或市場測試做決定</strong>，而是把「品味」當成一種可以被訓練、也可以被信任的能力。</p>

    <h3>剪集成員：四個問題，一個答案</h3>

    <div class="point">
      <div class="tagline">01 · 自我懷疑從哪裡來</div>
      <h4>通常係童年一句無心嘅話，被鎖成一個身份</h4>
      <p>Steven 在母集問到「相信自己唔夠好」這個創意障礙。Rubin 的回答好具體：你細細個唱歌，有人話「你唔識唱歌」，然後呢句話<strong>住咗入去</strong>，变成「唱歌呢件事，我永遠做唔到」。</p>
      <blockquote>“Someone at some point in time you were singing and someone’s like, ‘Ah, you can’t sing.’ … And that gets lodged in you, singing is not something I can ever do.”<cite>Rick Rubin · 母集自動字幕</cite></blockquote>
      <p>他亦把「Believing you're not good enough」列為創意的主要障礙之一，並答：「That's a big one.」分析：呢個機制嘅狠處在於，它把一個<strong>具體場合嘅評價</strong>，儲存成一個<strong>關於自己嘅一般命題</strong>。之後每次要創作，你都唔係面对作品，而係面对嗰句舊判詞。</p>
      <div class="means"><strong>對 James：</strong>當你發現自己「未開始就覺得唔得」，試下分開兩句：一句係「某人曾咁講」，一句係「我而家認為」。第二句通常都係你自己補上去嘅。</div>
    </div>

    <div class="point">
      <div class="tagline">02 · 簡單測試 · 「好唔好」vs「我喜唔喜歡」</div>
      <h4>他分開「客觀品質」同「個人偏好」：後者唔需要辯護，只需要誠實</h4>
      <p>Steven 問：你點樣有咁大信心去判一個作品唔好？Rubin 的答案係整集嘅核心：他唔係在判「客觀上唔好」，他只在講「我唔喜歡」。他用了一個披薩的比喻——你唔會說「呢個披薩對其他人嚟講更好」，你會說「我覺得呢個好食啲」。而<strong>目標就是去到「我覺得」</strong>。</p>
      <blockquote>“I’m asked, ‘How do I have the confidence?’ … I have the confidence that I don’t like the pizza. It doesn’t mean more than that.”<cite>Rick Rubin · 母集自動字幕</cite></blockquote>
      <blockquote>“You’d say, ‘This one tastes better to me.’ That’s the goal — getting to that ‘this one tastes better to me.’ Simple. We don’t believe that it can be as simple as it is, and it is simple.”<cite>Rick Rubin · 母集自動字幕</cite></blockquote>
      <p>他亦坦白講了一個反例：他曾被邀請製作 Guns N' Roses 首張專輯，聽過現場之後拒絕，因為「I don't really get it」——後來他們紅了。但他唔覺得自己錯：如果當時他做，可能會變成另一樣嘢；「it wasn't the right fit」。分析：這正是「主觀判斷」的完整樣貌——唔係預測市場，而係<strong>辨認自己是否對得上</strong>。你可以誠實又「錯過」一件大作，兩者並不矛盾。</p>
      <div class="means"><strong>對 James：</strong>下次你評估一個想法、一份設計、一個人，試下只答「我喜唔喜歡」，唔好急住加上「因為市場/數據/其他人會…」。先聽到自己嘅答案，再黎第二輪。</div>
    </div>

    <div class="point">
      <div class="tagline">03 · 日記測試 · 對抗觀眾壓力</div>
      <h4>如果你嘅作品係日記，別人就無權話它「錯」</h4>
      <p>面對「無人明」或「世界拒絕你嘅作品」，Rubin 的講法是把作品定義為日記：一個真誠的個人表達。別人可以唔鍾意，但唔可以話你嘅日記「錯」或「唔夠好」。</p>
      <blockquote>“Everything we make is a diary entry. … Can someone else read your diary entry and tell you it’s wrong? … Everything we make is our personal true expression.”<cite>Rick Rubin · 母集自動字幕</cite></blockquote>
      <p>他接着說：如果無人明白，可能只係「they just don't get it yet」，也可能「they'll never get it」——而那都可以接受。分析：呢個測試嘅功能不是自我安慰，而係<strong>把回饋的層次講清楚</strong>：市場回饋係「有幾多人共鳴」，品味判斷係「我有冇講到我想講嘅嘢」。兩者可以分開記錄，唔好混成一條分數。</p>
      <div class="means"><strong>對 James：</strong>做內容/產品時，為每個作品記兩欄：「我想表達嘅係咩」同「外面反應係咩」。第二欄低分，唔代表第一欄失敗。</div>
    </div>

    <div class="point">
      <div class="tagline">04 · 崩塌 · 33 歲那两年</div>
      <h4>「我覺得腳下嘅地毯被人抽走」——成功之後的創傷，比失敗更少人講</h4>
      <p>母集官方章節把這一段叫「The Trauma of Success」。1980 年代末 Def Jam 經歷企業重組，Rubin 離開了自己創辦的公司。他在訪問中描述 33 歲時那段時間：</p>
      <blockquote>“I felt like the rug had been pulled out from under me. Started having panic attacks and couldn’t sleep. I got really sick.”<cite>Rick Rubin · 母集自動字幕</cite></blockquote>
      <p>他提到自己一直係獨生子、父母很愛他、一直支持他——所以這次崩塌不是來自「無人愛」，而是來自<strong>身份被拆掉</strong>：你一直以為你係「做這件事的人」，突然間件事唔再屬於你。官方章節「Your Identity Is the Trap: How to Start Over」正是同一條線。</p>
      <p>這段為什麼放在「自我懷疑」主題下？因為它把懷疑的來源推到最底層：<strong>當你的價值感完全綁在一個角色上，失去角色就等於失去自己。</strong>分析：這也解釋了為何他後來強調「I'm honest about what I see, and it's true. But it's only true for me」——把自我價值從「正確」搬去「誠實」，就唔容易被外界的一次判決摧毀。</p>
      <div class="means"><strong>對 James：</strong>如果你嘅自我價值 = 你而家做緊嘅崗位，咁任何重組都會變成存在危機。年尾值得寫低：拿掉這個角色之後，仲有咩係你？</div>
    </div>

    <div class="point">
      <div class="tagline">05 · 他點樣判斷一個人值唔值得信</div>
      <h4>不是看一首歌，是看這個人「點樣看音樂」</h4>
      <p>Steven 問：你合作過咁多大師，有冇一些共同特徵，令你一開始就覺得「呢個人得」？Rubin 借了一位創投朋友嘅說法：投資揀嘅永遠係 founder，唔係 business。「If I believe in the person, I'll back them.」他認為藝術都一樣：</p>
      <blockquote>“It’s the artist, not like, ‘Well, they wrote a great song.’ The great song is more like the great product. … But if you see that the way that they see music, the way that they innovate in the things that they make, that’s a good sign.”<cite>Rick Rubin · 母集自動字幕</cite></blockquote>
      <p>分析：這同「一次成功可能係運氣」係同一個道理。你要判斷嘅唔係作品，而係<strong>產生作品嘅那個系統</strong>——佢點樣觀察、點樣取捨、點樣處理失敗。呢個標準，其實適用於揀合夥人、揀員工、甚至揀自己下一步。</p>
      <div class="means"><strong>對 James：</strong>評估一個人（或一個項目）唔好只看 past performance，要看他「點樣產生下一個結果」：佢嘅資訊來源、決策方式、同面對失敗嘅反應。</div>
    </div>

    <h3>原文金句</h3>
    <blockquote>“All of the best things involve risk. It’s only through the risk that the greatness is shown.”<cite>Rick Rubin · 母集自動字幕</cite></blockquote>
    <blockquote>“If you make something where you think this is for everyone or they’re going to love it — it’s too easy. The most interesting things are the ones that are personal.”<cite>Rick Rubin · 母集自動字幕（語氣詞整理）</cite></blockquote>
    <blockquote>“Everything we make is a diary entry.”<cite>Rick Rubin · 母集自動字幕</cite></blockquote>

    <p><strong>分析 · 點解要聽：</strong>呢 20 分鐘唔係講「唔好懷疑自己」呢種廢話。它把自我懷疑拆成一場<strong>類別錯誤</strong>：你把「我唔喜歡」講成「它唔好」，再把「別人唔明」講成「我錯」。Rick Rubin 的答案不是自信，而是校準：回到自己的品味、承自己的判斷只有一個座位、並且接受有些作品是日記而唔係競賽。年尾聽，格外應景。</p>
  </section>
""")

# ============================================================
# QUIET SHOWS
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
    <div class="ep-sub">最後一集發佈：2026-12-06 19:09 PST · 長度 4 小時 01 分 · <a href="https://www.acquired.fm/episodes/lego">節目頁</a></div>
    <div class="quiet-note">今日 feed HTTP 200，但未見新 GUID；上面係最後已知劇集，已記錄於 state.json。</div>
    <div class="one-line">LEGO 賣的不是積木，而是一套可以不斷加蓋的系統；它差點死於忘記這件事，又靠回到積木活回來。</div>
    <div class="status-grid">
      <div><span class="k">節奏觀察</span><span class="v">月更，上次發佈 12 日前 — 下集預計 1 月初，靜默屬正常。</span></div>
      <div><span class="k">掃描備註</span><span class="v">完整深度筆記（系統效應、過度擴張、IP 槓桿、二級市場定價、Adults Welcome）見 <a href="daily-report-2026-12-15.html">12/15 報告</a>。</span></div>
    </div>
  </section>

  <!-- ================= QUIET: FOUNDERS ================= -->
  <section class="pod">
    <div class="pod-head">
      <div>
        <div class="pod-name">Founders</div>
        <div class="pod-host">Host: David Senra</div>
      </div>
      <span class="badge quiet">最近無更新</span>
    </div>
    <h2 class="ep-title">#441 The Mind of Warren Buffett</h2>
    <div class="ep-sub">最後一集發佈：2026-12-10 00:14 UTC · 長度 45 分 30 秒 · <a href="https://www.founderspodcast.com/episodes">節目頁</a></div>
    <div class="quiet-note">今日 feed HTTP 200，但未見新 GUID；上面係最後已知劇集，已記錄於 state.json。</div>
    <div class="one-line">45 分鐘、24 段 Buffett 原話：護城河、機會成本、內在記分卡，一部活的資本配置手冊。</div>
    <div class="status-grid">
      <div><span class="k">節奏觀察</span><span class="v">約每週至十日一集，#441 已 8 日；下集隨時出。</span></div>
      <div><span class="k">掃描備註</span><span class="v">Founders 近期節奏偏慢（#440 → #441 隔 23 日），屬 Senra 一貫的長製作週期，不當作異常。原話重點見 <a href="daily-report-2026-12-15.html">12/15 報告</a>。</span></div>
    </div>
  </section>

  <!-- ================= QUIET: ALL-IN ================= -->
  <section class="pod">
    <div class="pod-head">
      <div>
        <div class="pod-name">All-In with Chamath, Jason, Sacks &amp; Friedberg</div>
        <div class="pod-host">Host: Chamath Palihapitiya · Jason Calacanis · David Sacks · David Friedberg</div>
      </div>
      <span class="badge quiet">最近無更新</span>
    </div>
    <h2 class="ep-title">Andy Jassy: Amazon's AI Buildout, $1T AWS, Open Source, NYC vs Amazon &amp; the Data Center Fight</h2>
    <div class="ep-sub">最後一集發佈：2026-12-16 17:00 UTC · 長度 66 分 31 秒 · <a href="https://allinchamathjason.libsyn.com/andy-jassy-amazons-ai-buildout-1t-aws-open-source-nyc-vs-amazon-the-data-center-fight">節目頁</a></div>
    <div class="quiet-note">今日 feed HTTP 200，但未見新 GUID；上面係最後已知劇集，已記錄於 state.json。</div>
    <div class="one-line">Jassy 講的不是「哪個模型贏」，而是 Amazon 點樣用 $220B 一年、用電力同土地做瓶頸、用「開放 vs 封閉」的選擇權去做一個十年的基建賭注。</div>
    <div class="status-grid">
      <div><span class="k">節奏觀察</span><span class="v">週更（多數週六），上一集 12/16 屬特別安排；下集預計 12/19–20。</span></div>
      <div><span class="k">掃描備註</span><span class="v">完整深度拆解（7 條主線、9 段章節）見 <a href="daily-report-2026-12-17.html">12/17 報告</a>。</span></div>
    </div>
  </section>

  <!-- ================= QUIET: MFM ================= -->
  <section class="pod">
    <div class="pod-head">
      <div>
        <div class="pod-name">My First Million</div>
        <div class="pod-host">Host: Sam Parr &amp; Shaan Puri</div>
      </div>
      <span class="badge quiet">最近無更新</span>
    </div>
    <h2 class="ep-title">#892 The marketing strategy of the business that makes $2.7M per day</h2>
    <div class="ep-sub">最後一集發佈：2026-12-16 11:00 UTC · 長度 53 分 40 秒 · <a href="https://www.mfmpod.com/episodes/">節目頁</a></div>
    <div class="quiet-note">今日 feed HTTP 200，但未見新 GUID；上面係最後已知劇集，已記錄於 state.json。</div>
    <div class="one-line">一間網上賭場點樣做到日賺 $2.7M；同一集順路拆「怪發現賺 $100M」、Carnegie / Nobel / Buffett / Musk 嘅傳記教訓。</div>
    <div class="status-grid">
      <div><span class="k">節奏觀察</span><span class="v">每週兩集（多數三/五），#892 已 2 日；下一集預計 12/18–19。</span></div>
      <div><span class="k">掃描備註</span><span class="v">完整 business breakdown 見 <a href="daily-report-2026-12-17.html">12/17 報告</a>。</span></div>
    </div>
  </section>
""")

body = "\n".join(sections)

html_out = f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>思維播客日報 · 2026-12-18</title>
{STYLE}
{CSS_EXTRA}
</head>
<body>
<div class="wrap">
  <header class="top">
    <div class="kicker">Mindset Podcast Daily</div>
    <h1>思維播客日報 · 2026-12-18</h1>
    <div class="meta">掃描時間：{now_hkt_human}（{now_utc}）· 6 個英文商業／思維播客</div>

    <div class="summary">
      <div class="stat"><div class="num">6/6</div><div class="lbl">Feed 成功</div></div>
      <div class="stat"><div class="num">2</div><div class="lbl">新集數</div></div>
      <div class="stat"><div class="num">4</div><div class="lbl">台靜默</div></div>
      <div class="stat"><div class="num">0</div><div class="lbl">失敗來源</div></div>
    </div>

    <p class="intro">今日兩台開閘，而且兩集都係<strong>年尾回顧型</strong>內容：Knowledge Project 的 <em>Year In Review</em> 把 2026 年四位嘉賓（James Clear、Jon McNeill、Morgan Housel、Tobi Lütke）的精華重剪成一集；Diary of a CEO 把 9 月 Rick Rubin 那集的最多人重播片段獨立抽出。兩者都唔係新訪問，但都適合用嚟做 2027 的年前校準。</p>

    <p class="intro"><strong>四台靜默：</strong>Acquired（12/06 LEGO，月更）、Founders（12/10 #441 Buffett）、All-In（12/16 Andy Jassy）、My First Million（12/16 #892）。全部按其更新節奏正常，無需動作。</p>

    <h3 style="margin-top:0">今日掃描明細</h3>
    <table class="data-table">
      <tr><th>節目</th><th>最新一集</th><th>發佈</th><th>長度</th><th>狀態</th></tr>
      <tr><td>Acquired</td><td>LEGO</td><td>12/06</td><td>4:01:24</td><td>已掃描 · 無更新</td></tr>
      <tr><td>Founders</td><td>#441 The Mind of Warren Buffett</td><td>12/10</td><td>45:30</td><td>已掃描 · 無更新</td></tr>
      <tr><td>All-In</td><td>Andy Jassy: Amazon's AI Buildout…</td><td>12/16</td><td>1:06:31</td><td>已掃描 · 無更新</td></tr>
      <tr><td>My First Million</td><td>#892 The marketing strategy of…$2.7M per day</td><td>12/16</td><td>53:40</td><td>已掃描 · 無更新</td></tr>
      <tr><td>Knowledge Project</td><td>Year In Review: The Knowledge Project</td><td>12/17</td><td>會員解鎖</td><td><strong>新集</strong></td></tr>
      <tr><td>Diary of a CEO</td><td>Most Replayed Moment: Rick Rubin…</td><td>12/18</td><td>20:20</td><td><strong>新集</strong></td></tr>
    </table>
  </header>

{body}

  <footer>
    掃描器：<code>scanner/scan_2026_12_18.py</code> · 狀態檔：<code>state.json</code> ·
    前一日報告：<a href="daily-report-2026-12-17.html">2026-12-17</a> ·
    六集補聽地圖：<a href="daily-report-2026-12-15.html">2026-12-15</a><br>
    所有內容基於 RSS 官方 shownotes、Apple Podcasts 官方描述、節目官方頁；Rick Rubin 段引文取自母集 YouTube 自動字幕並清理重複字幕。未杜撰任何引述或數字；算術換算與分析均已標明。
  </footer>
</div>
</body>
</html>
"""

open(OUT, "w", encoding="utf-8").write(html_out)
print("written", OUT, len(html_out))
