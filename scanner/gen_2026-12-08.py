#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, os, datetime, html

BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(BASE)
scan = json.load(open(os.path.join(BASE, 'scan_2026-12-08.json')))

NOW = datetime.datetime(2026, 12, 8, 9, 58, tzinfo=datetime.timezone.utc)
DATE = '2026-12-08'

def esc(s): return html.escape(s, quote=False)

# ---------- per-podcast editorial (grounded in feed descriptions / prior reports) ----------
EDIT = {
 'acquired': dict(
   days=1, cadence='約 4–6 週一集（近三次：9/14 → 10/19 → 12/7）',
   next='下一集約 2027 年 1 月上旬',
   verdict='節奏正常',
   recap=[
     '呢集講 LEGO：由 1916 年 Billund 小鎮木工學徒 Ole Kirk Christiansen 開始，到 2026 年成為全球最大玩具公司。核心命題係——LEGO 賣的不是產品，而是一套「System in Play」：一個讓 IP（Star Wars、F1、Nike）、藝術家、玩家在上面生長的平台。',
     '最有張力的段落係 2003 年瀕死：公司幾乎破產，最後靠「回到磚塊本身」救活。Ben 與 David 用專利、廣告、產品目錄等一手檔案還原每一個轉折，並附上 Brick by Brick、The LEGO Story 等四本參考書與完整章節時間戳。',
     '如果你只有 10 分鐘：聽 00:38:14 的「GKC Takes Over & The LEGO System in Play」與 00:59:43 的專利段落——護城河的定義就藏在那裡：1958 年的磚可以插進 2026 年的磚。',
   ],
   quote=None,
   link='https://www.acquired.fm/episodes/lego',
 ),
 'founders': dict(
   days=21, cadence='近半年約 9–12 日一集',
   next='已超期 9 日，隨時可能出（值得優先留意）',
   verdict='⚠️ 偏慢，已超期',
   recap=[
     '最新一集係 #440：David Senra 重讀鄭周永（Chung Ju-yung）自傳《Born of This Land: My Life Story》。鄭周永由北韓農村少年，逃亡南韓做苦力、開車房，最後建出現代建設與現代汽車——南韓財閥的原型。',
     'Founders 的選書邏輯一貫：只讀創辦人自己寫的原話，唔讀二手傳記。呢集係「由零到財閥」最完整的一條敘事線，適合想聽「一個人如何在廢墟裡開公司」的人。',
     '今次 RSS 的 show notes 只有三行（節目向來唔俾詳細 notes），贊助商為 Ramp、AppLovin、Vanta。要補背景可以睇 11 月 17 日報告。',
   ],
   quote=None,
   link='https://www.founderspodcast.com/',
 ),
 'all-in': dict(
   days=3, cadence='逢週六（美西時間週五晚）',
   next='下一集 2026-12-12（週六）',
   verdict='節奏正常',
   recap=[
     '12 月 5 日一集四段：① Warren Buffett 逝世（96 歲）與其遺產；② Jensen Huang 重返聽證會、被嚴厲質詢、「間諜敘事」轉向、國家控制的 AI；③ 市場反應、Nvidia 的新世界、開源衝擊與芯片政策真相；④ 加密恐慌——AI 是否即將破解密碼學。',
     '時間戳好清楚：0:00 Buffett、14:08 Jensen 聽證、29:33 市場與芯片政策、55:55 後量子加密。想跳聽就直接由 55:55 入——「AI 幾時破到 RSA」係今集技術含量最高的一段。',
     '本集已於 12 月 5 日報告完整拆解，未睇可以補回。',
   ],
   quote=None,
   link='https://allinchamathjason.libsyn.com/jensen-grilled-nvidia-under-fire-encryption-panic-warren-buffetts-legacy',
 ),
 'my-first-million': dict(
   days=4, cadence='每週 2–3 集（多為週一／三／五）',
   next='下一集 2026-12-09（週三）',
   verdict='節奏正常',
   recap=[
     'EP 889：Shaan Puri 同 Mohnish Pabrai 講 Warren Buffett——唔係講股票，係講「人」。由「寫信求免費幫 Buffett 打工」講到 Buffett 私人生活、辦公室、點解一日讀五份報紙。',
     'Show notes 有幾個硬料：Buffett 的兩個驚人統計（07:35）、「98% 錯都可以贏」（13:20）、Munger 的「去 pie counter」（16:58）與 60 億美元失誤（19:55）、以及為何 Buffett 從不做財務預測（55:30）。',
     '最實用的一段係 31:00 的「inner vs. outer scorecard」同 1:12:25 的「10 歲測試」——兩個都可以即刻用在自己身上。',
   ],
   quote=None,
   link='https://www.mfmpod.com/episodes/',
 ),
 'knowledge-project': dict(
   days=5, cadence='逢週四（會員早 5 日）',
   next='Ron Johnson 今日（12/8）正式公開發佈；下一集 12/10',
   verdict='⭐ 今日正式公開',
   recap=[
     'Ron Johnson 同 Steve Jobs 由零建 Apple Store。第一次見面時，Apple 全部產品只有四件，放得落一張細枱；Ron 由 Target 過來，嗰邊每間店 10 萬件貨。他問 Jobs：「Is this … it?」',
     '此後每個星期二，兩人在 Cupertino 附近的倉庫設計一間 6,000 平方呎的店：一半用來賣，一半用來「消除人對買嘢的恐懼」。早期店年收入只有 1,000 萬美元，而打和線係 1,500 萬——於是縮細店面、刪走 Jobs 最愛的部分，再搬入商場（行十步 vs 揸車十英里），並用五星酒店的方式營運樓面。',
     '最痛的一段：離開 Apple 去 JCPenney 前，Jobs 勸他唔好去；他到事後才明白「同世界上最頂尖的人共事」有幾重要，而在 JCPenney 想快而無贏到董事會與員工，他自稱整件事係 disaster。仲有 Boston 一排柱幾乎令他畀人炒、以及 Jobs 在 Stanford 演講後打電話問他拿評分、他給了 B+。',
   ],
   quote='“Is this … it?”',
   quote_attr='Ron Johnson 問 Steve Jobs（當時 Apple 全部產品只有四件）',
   link='https://fs.blog/knowledge-project-podcast/ron-johnson/',
 ),
 'diary-of-a-ceo': dict(
   days=1, cadence='逢週一、週四',
   next='下一集 2026-12-10（週四）',
   verdict='節奏正常',
   recap=[
     'Dr. Tina Seelig（Stanford 醫學院神經科學博士，在 Stanford 教 creativity / innovation / entrepreneurship 26 年，現任 Knight-Hennessy Scholars 執行總監）講「運氣可以被工程化」。',
     '五個可操作框架：① Fortune vs. Luck——前者是你拿到的牌，後者是你每日回應那手牌的複利；② 六維 Risk-Ometer（社交／情緒／財務／身體／智力／政治），找出你該伸延的那一維；③ 5 美元挑戰——「puzzle builder」等缺塊，「quilt maker」重新定義問題框架；④ 一分鐘人情：事前研究、隨時準備幫人；⑤ 微小行為的悖論：純粹的感謝卡、failure résumé，幾年後複利成機會。',
     '呢集係「行為設計」而非勵志：每個框架都指向一個可以今週就做的具體動作。',
   ],
   quote=None,
   link='https://thediaryofaceo.com/',
 ),
}

ORDER = ['acquired','founders','all-in','my-first-million','knowledge-project','diary-of-a-ceo']

cards = []
for pid in ORDER:
    e = next(x for x in scan if x['id'] == pid)
    ed = EDIT[pid]
    last = e['latest'][0]
    newest = e['new']
    badge = '<span class="badge quiet">最近無更新</span>' if not newest else '<span class="badge">新集</span>'
    recaps = '\n'.join(f'<p>{esc(p)}</p>' for p in ed['recap'])
    quote_html = ''
    if ed.get('quote'):
        quote_html = f'''<blockquote>{esc(ed["quote"])}<cite>{esc(ed["quote_attr"])}</cite></blockquote>'''
    others = ''.join(
        f'<li><span class="d">{esc(x["published"][:16])}</span> {esc(x["title"])}</li>'
        for x in e['latest'][1:4]
    )
    cards.append(f'''
  <section class="pod">
    <div class="pod-head">
      <div>
        <div class="pod-name">{esc(e['name'])}</div>
        <div class="pod-host">{esc(e['host'])}</div>
      </div>
      {badge}
    </div>

    <h2 class="ep-title">{esc(last['title'])}</h2>
    <div class="ep-sub">最後更新 {esc(last['published'][:16])} · 距今 {ed['days']} 日 · 時長 {esc(str(last['duration']) or '—')}</div>

    <div class="status-grid">
      <div><span class="k">更新節奏</span><span class="v">{esc(ed['cadence'])}</span></div>
      <div><span class="k">狀態判斷</span><span class="v">{esc(ed['verdict'])}</span></div>
      <div><span class="k">下一集預計</span><span class="v">{esc(ed['next'])}</span></div>
    </div>

    <h3>呢集講咩（存貨重溫）</h3>
    {recaps}
    {quote_html}

    <h3>最後已知劇集</h3>
    <ul class="ep-list">
      <li class="current"><span class="d">{esc(last['published'][:16])}</span> {esc(last['title'])} <span class="tag">最新</span></li>
      {others}
    </ul>

    <p class="src"><a href="{esc(ed['link'])}" target="_blank" rel="noopener">節目頁 / 單集連結 →</a></p>
  </section>''')

HTML = f'''<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>思維播客日報 · {DATE}</title>
<style>
  :root{{
    --paper:#fdfaf6; --ink:#2b2620; --muted:#7a6f63; --line:#e8ddcf;
    --accent:#b5651d; --accent-soft:#f6e9d8; --card:#fffdf9;
  }}
  *{{box-sizing:border-box;}}
  body{{margin:0;background:var(--paper);color:var(--ink);
    font-family:Georgia,"Noto Serif SC","Songti SC","Times New Roman",serif;
    line-height:1.85;font-size:17px;-webkit-font-smoothing:antialiased;}}
  .wrap{{max-width:880px;margin:0 auto;padding:54px 26px 80px;}}
  header.top{{border-bottom:1px solid var(--line);padding-bottom:28px;margin-bottom:34px;}}
  .kicker{{font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;font-size:12px;
    letter-spacing:.22em;text-transform:uppercase;color:var(--accent);margin-bottom:14px;}}
  h1{{font-size:38px;line-height:1.25;margin:0 0 14px;font-weight:700;letter-spacing:-.01em;}}
  .meta{{font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;font-size:13.5px;
    color:var(--muted);letter-spacing:.02em;}}
  .summary{{background:linear-gradient(180deg,#fbf3e7 0%,#fdfaf6 100%);
    border:1px solid var(--line);border-radius:14px;padding:22px 24px;margin:26px 0 30px;
    display:flex;gap:30px;flex-wrap:wrap;}}
  .summary .stat{{min-width:118px;}}
  .summary .num{{font-size:30px;font-weight:700;color:var(--accent);line-height:1.1;font-family:Georgia,serif;}}
  .summary .lbl{{font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;font-size:12px;
    letter-spacing:.08em;color:var(--muted);margin-top:4px;text-transform:uppercase;}}
  .intro{{font-size:16px;color:var(--muted);margin:0 0 34px;
    border-left:3px solid var(--accent-soft);padding:2px 0 2px 16px;}}
  table.next{{width:100%;border-collapse:collapse;margin:8px 0 44px;
    font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;font-size:14.5px;
    background:var(--card);border:1px solid var(--line);border-radius:12px;overflow:hidden;}}
  table.next th{{text-align:left;padding:12px 14px;background:#f7efe4;color:var(--accent);
    font-size:11.5px;letter-spacing:.12em;text-transform:uppercase;font-weight:600;}}
  table.next td{{padding:12px 14px;border-top:1px solid var(--line);vertical-align:top;}}
  table.next td:last-child{{color:var(--muted);}}
  section.pod{{background:var(--card);border:1px solid var(--line);border-radius:16px;
    padding:34px 34px 28px;margin-bottom:34px;
    box-shadow:0 1px 0 rgba(120,90,50,.03), 0 18px 40px -32px rgba(90,60,20,.25);}}
  .pod-head{{display:flex;justify-content:space-between;align-items:flex-start;gap:18px;
    border-bottom:1px solid var(--line);padding-bottom:18px;margin-bottom:24px;}}
  .pod-name{{font-size:13px;font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;
    letter-spacing:.14em;text-transform:uppercase;color:var(--accent);margin-bottom:6px;}}
  .pod-host{{font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;font-size:12.5px;color:var(--muted);}}
  .badge{{font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;font-size:11px;
    letter-spacing:.1em;text-transform:uppercase;padding:6px 12px;border-radius:999px;
    white-space:nowrap;border:1px solid var(--accent-soft);color:var(--accent);background:var(--accent-soft);}}
  .badge.quiet{{color:var(--muted);background:#f4efe7;border-color:#ece4d8;}}
  .ep-title{{font-size:26px;line-height:1.38;margin:0 0 6px;font-weight:700;}}
  .ep-sub{{font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;font-size:13px;
    color:var(--muted);margin-bottom:22px;}}
  .status-grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:12px;
    margin:0 0 26px;}}
  .status-grid > div{{background:#faf5ec;border:1px solid var(--line);border-radius:10px;padding:12px 14px;}}
  .status-grid .k{{display:block;font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;
    font-size:10.5px;letter-spacing:.13em;text-transform:uppercase;color:var(--muted);margin-bottom:5px;}}
  .status-grid .v{{display:block;font-size:14.5px;line-height:1.6;}}
  h3{{font-size:13px;font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;
    letter-spacing:.14em;text-transform:uppercase;color:var(--accent);margin:30px 0 12px;}}
  p{{margin:0 0 15px;}}
  blockquote{{margin:20px 0 24px;padding:16px 22px;background:#fbf6ee;
    border-left:4px solid var(--accent);border-radius:0 10px 10px 0;
    font-size:19px;font-style:italic;line-height:1.7;}}
  blockquote cite{{display:block;margin-top:10px;font-size:13px;font-style:normal;
    font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;color:var(--muted);}}
  ul.ep-list{{list-style:none;padding:0;margin:0 0 6px;font-size:15.5px;}}
  ul.ep-list li{{padding:9px 0;border-bottom:1px dashed var(--line);line-height:1.6;}}
  ul.ep-list li:last-child{{border-bottom:none;}}
  ul.ep-list li.current{{color:var(--ink);font-weight:600;}}
  ul.ep-list .d{{font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;font-size:12px;
    color:var(--muted);margin-right:10px;white-space:nowrap;}}
  .tag{{font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;font-size:10px;
    letter-spacing:.1em;text-transform:uppercase;color:var(--accent);
    border:1px solid var(--accent-soft);background:var(--accent-soft);
    padding:2px 7px;border-radius:999px;margin-left:6px;}}
  .src{{margin:18px 0 0;font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;font-size:13.5px;}}
  .src a{{color:var(--accent);text-decoration:none;border-bottom:1px solid var(--accent-soft);}}
  footer{{margin-top:20px;padding-top:26px;border-top:1px solid var(--line);
    font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;font-size:13px;color:var(--muted);}}
  footer p{{margin:0 0 8px;}}
  footer a{{color:var(--accent);text-decoration:none;}}
  @media (max-width:640px){{
    .wrap{{padding:34px 18px 60px;}}
    h1{{font-size:29px;}}
    section.pod{{padding:24px 20px 22px;}}
    .ep-title{{font-size:22px;}}
    .summary{{gap:18px;}}
  }}
</style>
</head>
<body>
<div class="wrap">

  <header class="top">
    <div class="kicker">Mindset Podcast Daily Scan · 六個節目 · 為 James 而設</div>
    <h1>今日六個節目，全部靜音</h1>
    <div class="meta">生成時間：2026-12-08 09:58 UTC · 掃描窗口：過去 24 小時（對上一次掃描 2026-12-07 09:56 UTC）</div>
  </header>

  <div class="summary">
    <div class="stat"><div class="num">6</div><div class="lbl">RSS Feed</div></div>
    <div class="stat"><div class="num">0</div><div class="lbl">新集數</div></div>
    <div class="stat"><div class="num">6</div><div class="lbl">靜音節目</div></div>
    <div class="stat"><div class="num">12-09</div><div class="lbl">下一波預計</div></div>
  </div>

  <p class="intro">六個 feed 全部抓取成功、零錯誤，但過去 24 小時沒有任何新集數。我用 Apple Podcasts 的官方 lookup API 逐個交叉核對，結果一致——唔係 RSS 延遲，係真係靜。下面逐個節目交代：最後一集、更新節奏、以及「呢集值唔值得補聽」。今日冇新內容，所以我唔會硬砌深度分析；深度留給有集數的日子。</p>

  <table class="next">
    <thead><tr><th>節目</th><th>最後更新</th><th>距今</th><th>下一集預計</th></tr></thead>
    <tbody>
      <tr><td>Acquired</td><td>2026-12-07</td><td>1 日</td><td>約 2027-01 上旬</td></tr>
      <tr><td>Founders</td><td>2026-11-17</td><td>21 日</td><td>⚠️ 已超期，隨時</td></tr>
      <tr><td>All-In</td><td>2026-12-05</td><td>3 日</td><td>2026-12-12（週六）</td></tr>
      <tr><td>My First Million</td><td>2026-12-04</td><td>4 日</td><td>2026-12-09（週三）</td></tr>
      <tr><td>The Knowledge Project</td><td>2026-12-03</td><td>5 日</td><td>⭐ 今日 12-08 正式公開</td></tr>
      <tr><td>Diary of a CEO</td><td>2026-12-07</td><td>1 日</td><td>2026-12-10（週四）</td></tr>
    </tbody>
  </table>

{''.join(cards)}

  <footer>
    <p><strong>掃描方法：</strong>6 個 RSS feed 直取 → GUID 對比 state.json → Apple Podcasts lookup API 交叉核對發佈日期。今日 6/6 feed 成功、0 錯誤、0 新集。</p>
    <p><strong>值得留意：</strong>Founders 已 21 日未更新，超出其 9–12 日節奏，屬唯一異常訊號。</p>
    <p>近期報告：<a href="daily-report-2026-12-07.html">12-07</a> · <a href="daily-report-2026-12-06.html">12-06</a> · <a href="daily-report-2026-12-05.html">12-05</a> · <a href="daily-report-2026-12-04.html">12-04</a> · <a href="daily-report-2026-12-03.html">12-03</a></p>
  </footer>

</div>
</body>
</html>
'''

out = os.path.join(ROOT, f'daily-report-{DATE}.html')
open(out, 'w', encoding='utf-8').write(HTML)
print('written', out, len(HTML), 'bytes')
