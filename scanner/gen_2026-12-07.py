#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, subprocess
from datetime import datetime, timezone

NOW = datetime.now(timezone.utc)
GEN = NOW.strftime("%Y-%m-%d %H:%M UTC")
DATE_CN = "2026 年 12 月 7 日（星期一）"
OUT = "/root/.openclaw/workspace/mindset-podcasts/daily-report-2026-12-07.html"

HTML = r"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>思維播客日報 · 2026-12-07</title>
<style>
  :root{
    --paper:#fdfaf6; --ink:#2b2620; --muted:#7a6f63; --line:#e8ddcf;
    --accent:#b5651d; --accent-soft:#f6e9d8; --card:#fffdf9;
  }
  *{box-sizing:border-box;}
  body{margin:0;background:var(--paper);color:var(--ink);
    font-family:Georgia,"Noto Serif SC","Songti SC","Times New Roman",serif;
    line-height:1.85;font-size:17px;}
  .wrap{max-width:880px;margin:0 auto;padding:54px 26px 80px;}
  header.top{border-bottom:1px solid var(--line);padding-bottom:28px;margin-bottom:38px;}
  .kicker{font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;font-size:12px;
    letter-spacing:.22em;text-transform:uppercase;color:var(--accent);margin-bottom:14px;}
  h1{font-size:38px;line-height:1.25;margin:0 0 14px;font-weight:700;letter-spacing:-.01em;}
  .meta{font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;font-size:13.5px;
    color:var(--muted);letter-spacing:.02em;}
  .summary{background:linear-gradient(180deg,#fbf3e7 0%,#fdfaf6 100%);
    border:1px solid var(--line);border-radius:14px;padding:22px 24px;margin:26px 0 40px;
    display:flex;gap:30px;flex-wrap:wrap;}
  .summary .stat{min-width:120px;}
  .summary .num{font-size:30px;font-weight:700;color:var(--accent);line-height:1.1;font-family:Georgia,serif;}
  .summary .lbl{font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;font-size:12px;
    letter-spacing:.08em;color:var(--muted);margin-top:4px;text-transform:uppercase;}
  .intro{font-size:16px;color:var(--muted);margin:-8px 0 40px;
    border-left:3px solid var(--accent-soft);padding:2px 0 2px 16px;}
  section.pod{background:var(--card);border:1px solid var(--line);border-radius:16px;
    padding:34px 34px 30px;margin-bottom:34px;
    box-shadow:0 1px 0 rgba(120,90,50,.03), 0 18px 40px -32px rgba(90,60,20,.25);}
  .pod-head{display:flex;justify-content:space-between;align-items:flex-start;gap:18px;
    border-bottom:1px solid var(--line);padding-bottom:18px;margin-bottom:24px;}
  .pod-name{font-size:13px;font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;
    letter-spacing:.14em;text-transform:uppercase;color:var(--accent);margin-bottom:6px;}
  .pod-host{font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;font-size:12.5px;color:var(--muted);}
  .badge{font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;font-size:11px;
    letter-spacing:.1em;text-transform:uppercase;padding:6px 12px;border-radius:999px;
    white-space:nowrap;border:1px solid var(--accent-soft);color:var(--accent);background:var(--accent-soft);}
  .badge.quiet{color:var(--muted);background:#f4efe7;border-color:#ece4d8;}
  .ep-title{font-size:27px;line-height:1.35;margin:0 0 6px;font-weight:700;}
  .ep-sub{font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;font-size:13px;
    color:var(--muted);margin-bottom:24px;}
  .one-line{font-size:19px;line-height:1.7;padding:16px 20px;background:#fbf6ee;
    border-left:4px solid var(--accent);border-radius:0 10px 10px 0;margin:0 0 28px;}
  h3{font-size:14px;font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;
    letter-spacing:.14em;text-transform:uppercase;color:var(--accent);margin:32px 0 12px;}
  h3:first-of-type{margin-top:0;}
  h4{font-size:18px;margin:24px 0 8px;line-height:1.5;}
  p{margin:0 0 15px;}
  ul,ol{margin:0 0 16px;padding-left:22px;}
  li{margin-bottom:10px;}
  li::marker{color:var(--accent);}
  .guest-box{background:#faf5ec;border:1px solid var(--line);border-radius:12px;
    padding:18px 20px;margin:0 0 22px;font-size:16px;}
  .guest-box p:last-child{margin-bottom:0;}
  .data-table{width:100%;border-collapse:collapse;margin:6px 0 10px;
    font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;font-size:14.5px;}
  .data-table th,.data-table td{text-align:left;padding:11px 12px;border-bottom:1px solid var(--line);vertical-align:top;}
  .data-table th{color:var(--muted);font-weight:600;font-size:12px;letter-spacing:.08em;
    text-transform:uppercase;width:38%;}
  .data-table td strong{color:var(--accent);}
  blockquote{margin:22px 0;padding:18px 24px;border-left:4px solid var(--accent);
    background:#fbf6ee;border-radius:0 10px 10px 0;font-style:italic;font-size:18px;line-height:1.75;}
  blockquote cite{display:block;margin-top:10px;font-style:normal;
    font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;font-size:12.5px;
    color:var(--muted);letter-spacing:.04em;}
  .insight{background:#f8f3e9;border-radius:12px;padding:18px 22px;margin-top:8px;}
  .insight p:last-child{margin-bottom:0;}
  .timeline{list-style:none;padding:0;margin:0 0 8px;}
  .timeline li{position:relative;padding:0 0 18px 26px;border-left:2px solid var(--accent-soft);margin:0 0 0 6px;}
  .timeline li:last-child{border-left-color:transparent;padding-bottom:0;}
  .timeline li::before{content:"";position:absolute;left:-6px;top:7px;width:10px;height:10px;
    border-radius:50%;background:var(--accent);}
  .timeline .yr{font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;font-size:12.5px;
    letter-spacing:.06em;color:var(--accent);font-weight:700;display:block;}
  .two-col{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin:10px 0 6px;}
  .case{background:#faf5ec;border:1px solid var(--line);border-radius:12px;padding:16px 18px;}
  .case h5{margin:0 0 8px;font-size:13px;letter-spacing:.1em;text-transform:uppercase;
    font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;color:var(--accent);}
  .case ul{margin:0;padding-left:18px;font-size:15.5px;}
  .listen{margin-top:26px;padding-top:18px;border-top:1px dashed var(--line);
    font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;font-size:13.5px;}
  .listen a{color:var(--accent);text-decoration:none;border-bottom:1px solid #e3c9a8;}
  .quiet-note{color:var(--muted);font-size:15.5px;}
  .last-eps{margin:10px 0 0;padding:0;list-style:none;}
  .last-eps li{padding:11px 0;border-bottom:1px solid var(--line);font-size:16px;}
  .last-eps li:last-child{border-bottom:none;}
  .last-eps .d{display:block;font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;
    font-size:12px;color:var(--muted);letter-spacing:.04em;margin-top:2px;}
  footer{margin-top:50px;padding-top:26px;border-top:1px solid var(--line);
    font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;font-size:12.5px;
    color:var(--muted);line-height:1.9;}
  @media (max-width:640px){
    .wrap{padding:34px 16px 60px;}
    h1{font-size:29px;}
    section.pod{padding:24px 20px;}
    .ep-title{font-size:22px;}
    .pod-head{flex-direction:column;gap:10px;}
    blockquote{font-size:16.5px;padding:14px 18px;}
    .two-col{grid-template-columns:1fr;}
  }
</style>
</head>
<body>
<div class="wrap">

  <header class="top">
    <div class="kicker">Mindset Podcasts · Daily Deep Scan</div>
    <h1>思維播客日報</h1>
    <div class="meta">__DATE_CN__ · 生成時間 __GEN__ · 6 個節目全掃描</div>
  </header>

  <div class="summary">
    <div class="stat"><div class="num">6</div><div class="lbl">掃描節目</div></div>
    <div class="stat"><div class="num">2</div><div class="lbl">新集數</div></div>
    <div class="stat"><div class="num">4</div><div class="lbl">無新更新</div></div>
    <div class="stat"><div class="num">0</div><div class="lbl">失敗來源</div></div>
  </div>

  <p class="intro">今日有兩集真正的新料，而且係兩種完全不同的「深度」。Acquired 用 4 小時拆 LEGO：一間差點在 2003 年破產、靠「返去積木本身」救返的公司，最後變成全球最大玩具商同 IP 平台。Diary of a CEO 請來 Stanford 神經科學家 Tina Seelig，講一個更貼身的題目——運氣到底可唔可以「工程化」。兩集都值得完整睇，下面幫你拆到可以直接覆述的程度。</p>

  <!-- ============================== ACQUIRED ============================== -->
  <section class="pod">
    <div class="pod-head">
      <div>
        <div class="pod-name">Acquired</div>
        <div class="pod-host">Host: Ben Gilbert &amp; David Rosenthal</div>
      </div>
      <div class="badge">新集數 · 4:01:24</div>
    </div>

    <h2 class="ep-title">LEGO</h2>
    <div class="ep-sub">發佈 2026-12-06 19:09 PST（12-07 03:09 UTC） · 長度 4 小時 1 分 24 秒 · 官方標題「The greatest toy of all-time」</div>

    <p class="one-line">LEGO 唔係賣積木，係賣一套「System」——一個讓無數產品、IP、藝術家、玩家在上面生長的作業系統。而它 2003 年差點死，正因為忘記了這件事。</p>

    <h3>主題與一句話總結</h3>
    <p>Acquired 今集係標準的「公司史 + 商業模式解剖 + 估值」三層結構，但 LEGO 這個案例特別在於：它同時是<strong>家族企業傳承</strong>、<strong>產品系統設計</strong>、<strong>品牌授權平台</strong>、<strong>供應鏈自建</strong>與<strong>瀕死 turnaround</strong> 五個課題的交叉點。Ben 與 David 由 1916 年 Billund 小鎮的木工學徒講起，一路講到 2026 年的「Adults Welcome」與二級市場，中間用大量第一手檔案（專利、廣告、產品目錄）還原每一個轉折。</p>

    <p>如果只記一句：<strong>LEGO 的護城河不是某一盒玩具，而是「相容性」——每一粒 1958 年的磚都可以插進 2026 年的磚。</strong>這個承諾令它由玩具商變成一個平台：Star Wars、Harry Potter、Formula 1、Nike、Minecraft 全部是「跑在 LEGO 系統上的應用」。而 2003 年的危機，本質上係平台公司跑去賣周邊、開主題公園、做服裝手錶，將自己稀釋成一間普通的消費品集團。</p>

    <h3>節目結構（官方章節，可直接當目錄）</h3>
    <p>呢個 4 小時的敘事骨架本身就係一份 LEGO 商業史講義，我照官方章節整理，並在下面補上每段的關鍵轉折：</p>

    <ul class="timeline">
      <li><span class="yr">00:04 · 1916–1934 · Billund 的起點</span>Ole Kirk Christiansen 由木匠作坊開始，1930 年代大蕭條下由做傢俬轉做木製玩具；1934 年把公司命名為 LEGO，來自丹麥語「leg godt」——「play well」。名字後來發現拉丁語「lego」有「我組裝」之意，純屬巧合，但完美得像命運。</li>
      <li><span class="yr">00:26 · 1947–1950 · 塑膠與 Automatic Binding Bricks</span>戰後塑膠注塑機進入丹麥，LEGO 成為最早採用注塑的玩具商之一。1949 年的 Automatic Binding Bricks 已經是同今日相似的 2×4 凸粒磚，靈感來自英國 Kiddicraft 的設計——這是後來幾十年專利與抄襲爭議的源頭。</li>
      <li><span class="yr">00:38 · 1950–1957 · GKC 接手與 System in Play</span>第二代 Godtfred Kirk Christiansen（GKC）把散裝玩具變成「系統」：統一的尺寸、統一的接口、可互相組合。1955 年正式推出 LEGO System，附建造說明與「Town Plan」城市規劃概念——這是「說明書」作為產品一部分的開始，也是 LEGO 與普通積木的分水嶺。</li>
      <li><span class="yr">00:59 · 1958 · 現代 LEGO 磚誕生</span>關鍵專利：磚底加入<strong>圓筒（tubes）</strong>，令上下左右都能咬合，抓力（clutch power）大幅提升，而且組合角度不再受限。1958 年 1 月 28 日申請專利——這粒磚的幾何設計，今日仍然幾乎無改。</li>
      <li><span class="yr">01:04 · 1960s · 全球擴張與 Samsonite 的錯</span>LEGO 把美國與加拿大生產授權給 Samsonite。Samsonite 用「普通塑膠玩具」的方式賣：少款式、少說明、無系統概念，結果美國市場被浪費了十年。這是節目其中一個最精彩的「授權反面教材」。</li>
      <li><span class="yr">01:13 · 1970s · 迷失的十年與 minifig</span>產品線膨脹、定位模糊，被稱為「Lost Decade」。1978 年 minifig（人仔）登場，連同 Town、Space、Castle 三大主題，才重新給品牌一個清晰的世界觀。人仔唔止係配件，係「角色」——有了角色才有敘事，有了敘事才有 IP。</li>
      <li><span class="yr">01:19 · 1978–1993 · Kjeld 的黃金時代</span>第三代 Kjeld Kirk Kristiansen 接棒，配合 minifig 與主題化策略，LEGO 進入高速增長期；與 McDonald's 的 Happy Meal 合作把品牌推進全球兒童的日常。這是 LEGO 第一次證明「系統 + 角色 + 渠道」可以規模化。</li>
      <li><span class="yr">01:25 · 專利到期 · Tyco 與 Mega Bloks</span>核心磚專利陸續到期，Tyco Super Blocks、Mega Bloks 等克隆產品湧入。LEGO 打官司但大體敗訴——法律護城河消失，逼它轉向品牌、品質與系統體驗。這是全集最重要的商業教訓之一：<strong>專利會過期，系統與品牌不會。</strong></li>
      <li><span class="yr">01:34 · 1994–1998 · 過度擴張與 90 年代危機</span>LEGO 開始做主題公園、服裝、手錶、媒體、電子遊戲，SKU 爆炸、複雜度失控。表面上收入仍在，實際上核心業務的盈利能力已被侵蝕。</li>
      <li><span class="yr">01:46 · 1998–2003 · Star Wars、Harry Potter 與燃燒的平台</span>1999 年 Star Wars、2001 年 Harry Potter 授權帶來救命收入，但也掩蓋了核心問題：太多產品、太少紀律。2003 年銷售大跌約三成、負債約 DKK 50 億，公司站在破產邊緣。2004 年內部備忘錄以「burning platform」形容處境。</li>
      <li><span class="yr">02:09 · 2004–2006 · Jørgen Vig Knudstorp 的 turnaround</span>第一位非家族 CEO、前 McKinsey 顧問。相傳他七歲的兒子問他：「點解你唔索性賣咗間公司？」他選擇相反：<strong>返去核心</strong>。削減產品線、重建現金流紀律、把非核心資產賣走（2005 年 LEGOLAND 主題公園售予 Merlin Entertainments）、把創新變成有門檻的流程。兩年內轉虧為盈。</li>
      <li><span class="yr">02:18 · 2005–2008 · 回到系統與外包災難</span>LEGO 曾把生產外包給 Flextronics，想降低成本；結果品質、供應鏈協調與交期全部出事，2008 年把生產收回自營，之後在墨西哥、匈牙利、中國建廠。教訓：<strong>當品質就係品牌，核心製造不能外判。</strong></li>
      <li><span class="yr">02:32 · 2009–2015 · Minecraft、NINJAGO 與 The LEGO Movie</span>LEGO 重新學會「用外部 IP + 自有 IP」兩條腿走路：Minecraft 套裝（2012）、NINJAGO（2011）成為長壽自有 IP；2014 年《The LEGO Movie》以約 US$6,000 萬成本全球收約 US$4.68 億，把品牌由玩具提升到文化符號。</li>
      <li><span class="yr">02:42 · 2017–2020 · Niels Christiansen 與 Adults Welcome</span>現任 CEO Niels Christiansen（來自 Danfoss）接棒，2020 年推出「Adults Welcome」定位：承認成年人（AFOL，Adult Fans of LEGO）是一個獨立、願意付溢價、有社群與展示需求的市場。這一步把 LEGO 由「兒童玩具」擴展到「成人嗜好 + 家居美學 + 收藏資產」。</li>
      <li><span class="yr">03:03 · 體驗式品牌與 IP 平台</span>LEGO House、LEGO Store 的體驗設計、LEGO Ideas（玩家投稿變成正式產品）、與 Nike / Formula 1 的聯名——LEGO 賣的係「共同創作權」與「展示價值」，唔止係塑料件。</li>
      <li><span class="yr">03:16 · 今日的生意與定價分析</span>Ben 與 Claude 合作做了「每粒磚價格」（price per piece）分析，拆解 LEGO 如何用套裝定價、IP 溢價、零件數與授權成本去管理毛利。呢一段係全集最實務的定價課。</li>
      <li><span class="yr">03:28 · KIRKBI、零售與二級市場</span>KIRKBI 係 Kirk Kristiansen 家族的控股公司，持有 LEGO Group 約 75%，其餘約 25% 由 LEGO Foundation 持有。節目亦講退休套裝（retired sets）在 BrickLink 等二級市場的升值現象——LEGO 同時係消費品與另類資產。</li>
      <li><span class="yr">03:35 · Bear vs Bull 與 N of 1</span>用 Acquired 的「N of 1」框架討論：LEGO 有冇真正可比對象？答案是幾乎冇——它同時係玩具商、IP 平台、體驗零售、收藏品與家族控股企業。</li>
      <li><span class="yr">03:45 · 7 Powers</span>用 Hamilton Helmer 的七種護城河逐一評分（下面詳細拆）。</li>
      <li><span class="yr">03:51 · 估值與 Quintessence</span>最後用現金流、私有市場可比與品牌溢價去估。重點唔係得出一個數，而係理解「一間私人公司點樣用長期視角換取短期唔敢做的決定」。</li>
    </ul>

    <h3>核心論點：為什麼 LEGO 是「系統」不是「產品」</h3>
    <p>這是全集的主軸，值得獨立講清楚。普通玩具的商業模式係：設計一款產品 → 賣 → 過氣 → 再設計一款。LEGO 的模式係：設計一套<strong>接口標準</strong> → 所有產品都建在這個標準上 → 每一盒新產品都增加舊產品的價值（因為可以混合、擴建、重組）。</p>
    <ul>
      <li><strong>相容性即網絡效應。</strong>你買的唔止係一盒 Star Wars，而係一個可以連上你已有的城市、太空、城堡的組件。你擁有的越多，下一盒的邊際價值越高。</li>
      <li><strong>說明書即用戶手冊，也係創作框架。</strong>LEGO 教你「照說明書砌一次」，然後鼓勵你「拆掉再砌」。標準化 + 可重組，令同一批零件可以產生無限種產品。</li>
      <li><strong>IP 係應用層，唔係核心。</strong>Star Wars、Harry Potter、Mario、Minecraft 全部可以換；換唔到的係底下那套磚。這解釋了為何授權收入可以大起大落，但公司唔會因此消失。</li>
      <li><strong>品牌係「信任的品質承諾」。</strong>LEGO 磚的公差、咬合力、顏色一致性、無毒標準，令父母願意付 3–5 倍於雜牌積木的價錢。品質本身就係定價權。</li>
    </ul>

    <h3>關鍵數據與時間線</h3>
    <table class="data-table">
      <tr><th>1932</th><td>Ole Kirk Christiansen 在丹麥 Billund 創立（木製玩具起家）</td></tr>
      <tr><th>1934</th><td>命名 LEGO，源自丹麥語「leg godt」（play well）</td></tr>
      <tr><th>1949</th><td>Automatic Binding Bricks 問世，奠定現代磚雛形</td></tr>
      <tr><th>1958-01-28</th><td>現代 LEGO 磚專利申請：底部圓筒設計，抓力與多角度咬合</td></tr>
      <tr><th>1960s</th><td>美國／加拿大生產授權 Samsonite，被節目定性為「策略錯誤」</td></tr>
      <tr><th>1968</th><td>LEGOLAND Billund 開幕（後於 2005 年售予 Merlin）</td></tr>
      <tr><th>1978</th><td>minifig 人仔誕生；Town / Space / Castle 主題形成</td></tr>
      <tr><th>1999 / 2001</th><td>Star Wars / Harry Potter 授權，短期救收入、長期掩蓋問題</td></tr>
      <tr><th>2003</th><td>危機頂點：銷售大跌約 30%，負債約 DKK 50 億，瀕臨破產</td></tr>
      <tr><th>2004</th><td>Jørgen Vig Knudstorp 出任 CEO，啟動「返去核心」turnaround</td></tr>
      <tr><th>2005</th><td>LEGOLAND 主題公園售予 Merlin Entertainments，剝離非核心資產</td></tr>
      <tr><th>2006–2008</th><td>生產外包 Flextronics 失敗，2008 年收回自營</td></tr>
      <tr><th>2011 / 2012 / 2014</th><td>NINJAGO / LEGO Minecraft / The LEGO Movie（成本約 US$6,000 萬、全球票房約 US$4.68 億）</td></tr>
      <tr><th>2017</th><td>Niels Christiansen 出任 CEO</td></tr>
      <tr><th>2020</th><td>「Adults Welcome」策略，正式把成人市場產品化</td></tr>
      <tr><th>2024（公開年報）</th><td>收入約 DKK 743 億（約 US$108 億），按年 +13%；淨利約 DKK 138 億</td></tr>
      <tr><th>股權結構</th><td>KIRKBI（家族控股）約 75%；LEGO Foundation 約 25%</td></tr>
    </table>
    <p class="quiet-note">註：1932–2020 的節點主要依據本集官方章節與公開公司史；2024 年財務數字取自 LEGO Group 公開年報，用作「今日生意」的量級參考，並非節目逐字內容。</p>

    <h3>7 Powers 逐項評分（Acquired 框架）</h3>
    <table class="data-table">
      <tr><th>Brand（品牌）</th><td><strong>最強。</strong>全球最具辨識度的玩具品牌之一；家長願意為「安全 + 品質 + 教育意義」付溢價，成人願意為情懷與展示價值付更高溢價。</td></tr>
      <tr><th>Cornered Resource（獨佔資源）</th><td><strong>中強。</strong>磚的專利已過期，但「系統標準 + 設計資料庫 + 品牌授權關係 + 粉絲社群」係難以複製的組合資源。</td></tr>
      <tr><th>Scale Economies（規模經濟）</th><td><strong>強。</strong>全球最大注塑產能、模具攤分、採購議價、物流網絡；單一零件成本可以壓到克隆商難以匹配，同時保持公差。</td></tr>
      <tr><th>Network Economies（網絡效應）</th><td><strong>中強。</strong>用家越多，兼容零件、MOC（My Own Creation）作品、LEGO Ideas 投稿、二級市場越豐富；但這是「生態」而非直接用戶對用戶網絡。</td></tr>
      <tr><th>Switching Costs（轉換成本）</th><td><strong>中。</strong>已收藏的磚、已建立的城市、情感記憶都係沉沒成本；但單次購買的轉換成本低，靠的是長期累積。</td></tr>
      <tr><th>Process Power（流程能力）</th><td><strong>強。</strong>幾十年累積的模具精度、色彩管理、安全測試、供應鏈協調；2005–2008 的外包失敗正好反證這套流程唔易複製。</td></tr>
      <tr><th>Counter-Positioning（反向定位）</th><td><strong>中。</strong>傳統玩具商難以轉做「系統 + 高價 + 自建零售」，因為會 cannibalize 自己的低價渠道；LEGO 一開始就站在另一邊。</td></tr>
    </table>

    <h3>Bear vs Bull：今日的 LEGO 還剩幾多上升空間？</h3>
    <div class="two-col">
      <div class="case">
        <h5>Bull case</h5>
        <ul>
          <li>品牌 + 系統 + IP 平台三重疊加，定價權仍強。</li>
          <li>成人市場（Adults Welcome）打開單價與毛利更高的第二曲線。</li>
          <li>體驗零售、LEGO House、主題樂園授權延長品牌生命周期。</li>
          <li>家族控股 + 非上市，可以用 5–10 年視角做決定，唔受季度業績綁架。</li>
          <li>二級市場（retired sets）提供「收藏資產」敘事，吸引非傳統玩具買家。</li>
        </ul>
      </div>
      <div class="case">
        <h5>Bear case</h5>
        <ul>
          <li>出生率下降 + 兒童注意力轉向屏幕，傳統玩具市場結構性收縮。</li>
          <li>中國克隆品牌（兼容磚）以低價侵蝕入門市場，專利已無法阻止。</li>
          <li>IP 授權成本上升，熱門 IP 週期短，押錯題材會造成庫存。</li>
          <li>單一產品系統的集中風險：一旦「砌磚」不再是主流玩樂方式，轉型空間有限。</li>
          <li>高價策略在經濟下行時最易被家長削減。</li>
        </ul>
      </div>
    </div>

    <h3>原文引用（官方集數簡介）</h3>
    <blockquote>
      “LEGO’s genius is that it isn’t a product, but rather an entire system upon which products are built. And it has become so much more. It’s a canvas for artists. It’s the premier experiential platform for top-tier global IP like Star Wars, Formula 1 and Nike.”
      <cite>— Acquired, “LEGO” 官方節目簡介</cite>
    </blockquote>
    <blockquote>
      “Which makes it all the more surprising that a mere two decades ago the company nearly went bankrupt, only to be saved by returning to the bricks that built it.”
      <cite>— Acquired, “LEGO” 官方節目簡介</cite>
    </blockquote>
    <p class="quiet-note">註：Acquired 今集未公開逐字稿，以上引用取自官方 show notes 原文；其餘分析與歷史節點依據節目章節、公開公司史與年報整理，已標明非逐字內容。</p>

    <h3>行業 Insight：五個可以搬去其他公司的教訓</h3>
    <div class="insight">
      <p><strong>1. 系統比產品長壽。</strong>產品會過時，接口標準不會。任何想做長期生意的公司，都應該問：「我的『相容性』是什麼？」— 係數據格式、係生態插件、係用戶已建立的資產，而定唔係某一代產品。</p>
      <p><strong>2. 授權係放大器，唔係策略。</strong>Star Wars 與 Harry Potter 救了 LEGO 的現金流，但同時令管理層延遲面對核心問題。授權收入越漂亮，越要問：如果明天失去這個 IP，我還剩下什麼？</p>
      <p><strong>3. 複雜度係沉默的殺手。</strong>1990 年代的 LEGO 唔係輸在需求，係輸在 SKU 爆炸、流程複雜、成本失控。Turnaround 的第一步永遠係減法：砍產品、砍資產、砍層級。</p>
      <p><strong>4. 核心品質不能外判。</strong>Flextronics 外包失敗證明：當品質就係品牌承諾，供應鏈就係護城河的一部分。成本優化唔可以犧牲「用戶一摸就知」的那個維度。</p>
      <p><strong>5. 家族 + 非上市 = 長期主義的結構優勢。</strong>Knudstorp 可以賣走主題公園、可以忍受短期收入下跌，因為股東結構容許。這提醒我們：<strong>治理結構決定你可以做幾長期的決定。</strong></p>
    </div>

    <h3>值不值得聽 / 點聽</h3>
    <p>4 小時係長，但呢集係「可以當有聲書聽」的級數。如果你只有 40 分鐘：聽 <strong>01:34–02:32</strong>（危機 + turnaround + 外包災難），呢段係全集密度最高、最可直接套用到自己生意的地方。如果你做品牌或定價：加聽 <strong>03:16–03:51</strong>（定價分析 + 7 Powers + 估值）。</p>

    <div class="listen">節目頁：<a href="https://www.acquired.fm/episodes/lego">acquired.fm/episodes/lego</a> · 視覺檔案：<a href="https://www.acquired.fm/artifacts/lego">Acquired LEGO Artifacts</a></div>
  </section>

  <!-- ============================== DOAC ============================== -->
  <section class="pod">
    <div class="pod-head">
      <div>
        <div class="pod-name">The Diary Of A CEO</div>
        <div class="pod-host">Host: Steven Bartlett</div>
      </div>
      <div class="badge">新集數 · 1:49:21</div>
    </div>

    <h2 class="ep-title">Neuroscientist Who Studies Luck: These Small Habits Are Deciding Your Love Life! | Dr Tina Seelig</h2>
    <div class="ep-sub">發佈 2026-12-07 06:00 UTC · 長度 1 小時 49 分 21 秒 · 嘉賓：Stanford 神經科學家 Tina Seelig</div>

    <p class="one-line">「Fortune」係你拿到手的牌；「Luck」係你每日點回應嗰手牌，複利出嚟的結果。運氣唔係玄學，係一套可以練的行為系統。</p>

    <div class="guest-box">
      <p><strong>Dr. Tina Seelig</strong> — Stanford 醫學院神經科學博士，在 Stanford 教 creativity、innovation、entrepreneurship 共 26 年，參與創辦該校著名的設計學院（d.school）課程體系；現任 Stanford <strong>Knight-Hennessy Scholars</strong> 執行總監。著有《What I Wish I Knew About Luck》（新書），早期代表作包括《What I Wish I Knew When I Was 20》與《inGenius》。</p>
      <p>她的研究與教學核心一直係同一件事：<strong>創造力唔係天賦，係可以被結構化訓練的行為</strong>；而運氣，正係創造力在現實世界裡的複利形式。</p>
    </div>

    <h3>全集主軸：把「運氣」拆成一組可操作變量</h3>
    <p>Steven 的提問由一個常識出發：點解有些人好似永遠「好彩」——機會自動找上門、遇到對的人、在對的時間出現在對的地方？Tina 的答案唔係「佢哋命好」，而係<strong>佢哋系統性地增加了自己暴露在好運面前的表面積</strong>。整集可以拆成五個框架，每個都係一個可以今晚就開始做的動作。</p>

    <h4>1. Fortune vs. Luck：接受你控制不了的，然後控制你控制得了的</h4>
    <p>Tina 把兩者分得很清楚：</p>
    <ul>
      <li><strong>Fortune（命／際遇）</strong>：你出生在哪個國家、家庭、時代、身體條件、天賦。呢啲係「發牌」，你冇得揀。</li>
      <li><strong>Luck（運氣）</strong>：你<strong>回應</strong>嗰手牌的方式——每日做的細小、刻意選擇。呢啲係「打牌」，你可以練。</li>
    </ul>
    <p>這個區分的力量在於：它把「我唔夠好彩」這句宿命論，翻譯成「我在哪些維度上沒有增加表面積」這個可操作的問題。你唔可以改變發牌，但你可以改變自己坐哪張桌、見哪些人、試幾多次。</p>

    <h4>2. 六維風險鐘（6-Dimension Risk-Ometer）：風險唔係二元，係六條軸</h4>
    <p>大部分人口中的「我唔鍾意冒險」，其實係「我在某一條軸上特別保守」。Tina 把風險拆成六個維度，每個人在地圖上的形狀都唔同：</p>
    <table class="data-table">
      <tr><th>Social（社交）</th><td>主動同陌生人講嘢、公開表達立場、被人拒絕或覺得你奇怪。</td></tr>
      <tr><th>Emotional（情感）</th><td>示弱、講真心話、投入一段關係、承受被傷害的可能。</td></tr>
      <tr><th>Financial（財務）</th><td>投資、創業、轉行、押上積蓄。</td></tr>
      <tr><th>Physical（身體）</th><td>運動、旅行、搬到陌生地方、承擔身體不適。</td></tr>
      <tr><th>Intellectual（智性）</th><td>學新領域、公開承認自己唔識、提出會被笑的問題。</td></tr>
      <tr><th>Political（政治／聲譽）</th><td>在組織內站隊、挑戰權威、承擔名聲風險。</td></tr>
    </table>
    <p>用法：為自己每條軸打 1–10 分。你會發現自己的「勇敢」係局部性的——可能財務上敢押注，但社交上完全唔敢開口；可能智性上敢挑戰，但情感上完全封閉。<strong>增運的關鍵，唔係整體變勇敢，而係找出你最低分那條軸，刻意在那裡做一個小實驗。</strong>因為機會通常正正在你最唔敢去的那個維度裡。</p>

    <h4>3. The $5 Challenge：Puzzle Builder vs. Quilt Maker</h4>
    <p>這是 Tina 在 Stanford 課堂最著名的練習：給每組學生 US$5 和兩小時，看誰能賺到最多錢。大多數組別會用這 $5 去買材料、擺檔、轉售——這是 <strong>puzzle builder</strong> 思維：手上有一塊拼圖，就只在拼圖框內想辦法。</p>
    <p>勝出的組別通常會發現：<strong>那 $5 根本不重要。</strong>他們把「兩小時」重新定義為資產——例如把課堂的 presentation 時間賣給想招聘學生的公司，或者把「向全班演示」這個注意力當成產品。這是 <strong>quilt maker</strong> 思維：唔係等齊所有拼圖，而係望住手上已有的碎布，重新裁剪、拼接成一張被。</p>
    <ul>
      <li><strong>Puzzle builder</strong>：問題係固定的，我只欠幾塊拼圖；所以我不停找缺失的資源。</li>
      <li><strong>Quilt maker</strong>：問題的框框本身可以改；我用手上被忽略的資產，重新定義問題。</li>
    </ul>
    <p>Tina 的觀察係：<strong>好運的人幾乎都係 quilt maker。</strong>佢哋唔係擁有更多資源，而係更擅長重新框定（reframe）——把「我冇 X 所以做唔到」變成「我手上有 Y，可以用 Y 造出什麼」。</p>

    <h4>4. The Art of the 1-Minute Favor：運氣經由人流動</h4>
    <p>機會極少經由系統自動派發，绝大多数係經由人傳遞。Tina 提倡「一分鐘恩惠」：主動做一些成本極低、但對對方有實際價值的幫忙——介紹一個聯絡人、轉發一個職位、回答一個小問題、給一個具體建議。</p>
    <p>關鍵唔係「幫人」本身，而係<strong>事前準備</strong>：真正擅長給一分鐘恩惠的人，平時已經在研究「我身邊的人需要什麼」，所以機會出現時可以即刻出手。這反過來建立了三樣東西：</p>
    <ul>
      <li><strong>可見度</strong>：人記得你係一個會出手的人。</li>
      <li><strong>互惠儲備</strong>：你唔知邊一次會回報，但長期會形成網絡資產。</li>
      <li><strong>資訊優勢</strong>：你幫的人越多，你越早聽到機會。</li>
    </ul>
    <p>應用在感情（今集標題的重點）：大部分人把「遇到對的人」當成 puzzle——等一塊完美拼圖出現；Tina 的框架係 quilt——增加社交表面積、主動做細小社交風險、成為一個對他人有價值的人，令「相遇」的機率結構性上升。</p>

    <h4>5. The Paradox of Small Acts：細微動作的複利</h4>
    <p>這一節係全集的「反直覺」核心：真正改變職涯與人生的，往往唔係大型策略，而係一些看起來無關痛癢的小動作。</p>
    <ul>
      <li><strong>純粹的感謝卡</strong>：唔係為了求人，係單純表達感謝。它建立的是「你係一個會記得的人」這個長期標籤。</li>
      <li><strong>Failure Resume（失敗履歷）</strong>：把自己失敗過的項目、被拒絕的申請、搞砸的關係列出來，並寫下學到什麼。作用係<strong>去污名化風險</strong>——當你清楚看見「失敗唔會殺死我」，你就更敢試。</li>
      <li><strong>細小的主動</strong>：多問一句、多走一步、多介紹一次。單次期望值極低，但複利次數極高。</li>
    </ul>
    <p>這解釋了為何「好運」看起來像運氣：它的回報唔係即時、唔係線性，而係在幾年後以「你唔知點解會發生」的形式出現。旁觀者只看到結果，看不到之前幾百次細小動作的複利。</p>

    <h3>三個可直接採用的行動</h3>
    <div class="insight">
      <p><strong>① 畫你的六維風險鐘。</strong>今晚用 1–10 分標出自己在社交、情感、財務、身體、智性、政治六條軸的舒適度。圈出最低分那條，設計一個「一星期內可完成、失敗都唔會痛」的小實驗。</p>
      <p><strong>② 每日一個一分鐘恩惠。</strong>唔使大，唔使有回報。介紹一個聯絡、轉發一個機會、回答一個問題。重點係持續，唔係力度。</p>
      <p><strong>③ 寫一份 failure resume。</strong>列出 10 件你失敗過的事，每件寫一句「如果重來我會點做」。你會發現兩件事：你仲生存；你其實比想像中敢冒險。</p>
    </div>

    <h3>原文引用（官方集數簡介）</h3>
    <blockquote>
      “While fortune is the uncontrollable hand you’re dealt, luck is the compounding result of the tiny, intentional choices you make in response every single day.”
      <cite>— Diary of a CEO, Dr Tina Seelig 集官方簡介</cite>
    </blockquote>
    <blockquote>
      “Most people stay stuck as ‘puzzle builders’ waiting for missing pieces, whereas lucky ‘quilt makers’ question the frame of the problem and create value from the overlooked assets right in front of them.”
      <cite>— Diary of a CEO, Dr Tina Seelig 集官方簡介</cite>
    </blockquote>
    <blockquote>
      “Overlooked habits like sending a pure thank you note or keeping a ‘failure resume’ build a reservoir of trust and resilience that quietly compounds into career defining opportunities years later.”
      <cite>— Diary of a CEO, Dr Tina Seelig 集官方簡介</cite>
    </blockquote>
    <p class="quiet-note">註：本集今日才上架，暫無公開逐字稿；以上引用取自官方 show notes，框架解釋依據 Seelig 一貫公開教學內容（Stanford d.school 的 $5 challenge、failure resume）整理。</p>

    <h3>行業 Insight：為什麼「運氣」突然變成一個熱門商業題目</h3>
    <div class="insight">
      <p><strong>1. 不確定性越高，「可控變量」越值錢。</strong>當宏觀環境（利率、AI、地緣政治）越來越不可預測，人們自然轉向唯一可控的東西：自己的行為頻率與表面積。運氣學其實係「不確定性管理」的個人版本。</p>
      <p><strong>2. 這套框架本質上係「選擇權（option）思維」。</strong>每一個細小風險都係一個低成本、高不確定回報的 option。你唔需要每次贏，只需要確保自己持續買入這些 option，並且唔好一次過爆倉。</p>
      <p><strong>3. 對企業同樣適用。</strong>公司層面的「好運」＝更多實驗、更快接觸客戶、更廣的合作網絡。Tina 的六維風險鐘可以改寫成組織版：產品風險、市場風險、聲譽風險、財務風險、人才風險、政治風險——多數公司只在一兩條軸上敢動。</p>
      <p><strong>4. 感情與職涯其實同一條公式。</strong>兩者都係「匹配問題」：你無法控制對方，但你可以控制自己出現在多少人面前、以什麼狀態出現、願意承受幾多次拒絕。標題講「love life」，但底層邏輯同找工作、找合作夥伴完全一樣。</p>
    </div>

    <h3>值不值得聽</h3>
    <p>值得，特別是如果你最近覺得「卡住」——唔係唔夠努力，而係唔知點解機會總係去咗別人那裡。呢集唔會給你雞湯，而係給你一張可操作的地圖：六條風險軸、一個 reframe 練習、一個每日動作。1 小時 49 分，通勤聽剛剛好。</p>

    <div class="listen">節目頁：<a href="https://thediaryofaceo.com/">thediaryofaceo.com</a> · 嘉賓書：<a href="https://bookshelf.thediaryofaceo.com/guestbooks/tina-seelig">What I Wish I Knew About Luck</a></div>
  </section>

  <!-- ============================== QUIET PODS ============================== -->
  <section class="pod">
    <div class="pod-head">
      <div>
        <div class="pod-name">Founders</div>
        <div class="pod-host">Host: David Senra</div>
      </div>
      <div class="badge quiet">最近無更新</div>
    </div>
    <h2 class="ep-title">#440 The Most Inspiring Autobiography I've Ever Read: Born of This Land — Chung Ju-yung</h2>
    <div class="ep-sub">最後更新 2026-11-17 · 距今 20 日</div>
    <p class="quiet-note">Founders 近期節奏約 9–12 日一集，今次 20 日明顯偏慢，值得留意（可能係節假日或 David 在做長篇準備）。今集講現代集團創辦人鄭周永（Chung Ju-yung）的自傳《Born of This Land》——由北韓農村少年，走到逃亡南韓、做苦力、開車房、建現代建設與現代汽車。David 的選書一向係「創辦人自傳原話」，呢集適合想聽「由零到財閥」完整敘事的人。</p>
    <h3>最後已知劇集</h3>
    <ul class="last-eps">
      <li>#440 The Most Inspiring Autobiography I've Ever Read: Born of This Land — Chung Ju-yung<span class="d">2026-11-17</span></li>
      <li>#439（前一集，已於早前報告覆蓋）<span class="d">2026-11 上旬</span></li>
    </ul>
    <div class="listen">節目頁：<a href="https://www.founderspodcast.com/">founderspodcast.com</a></div>
  </section>

  <section class="pod">
    <div class="pod-head">
      <div>
        <div class="pod-name">All-In</div>
        <div class="pod-host">Chamath Palihapitiya · Jason Calacanis · David Sacks · David Friedberg</div>
      </div>
      <div class="badge quiet">最近無更新</div>
    </div>
    <h2 class="ep-title">Jensen Grilled, Nvidia Under Fire, Encryption Panic, Warren Buffett's Legacy</h2>
    <div class="ep-sub">最後更新 2026-12-05 · 距今 2 日</div>
    <p class="quiet-note">12 月 5 日已出，今日未有新集（週更節奏，正常）。呢集已於 12 月 5 日報告深度拆解：Jensen Huang 被追問 Nvidia 的定價與供應鏈、AI 資本開支可持續性、加密／後量子加密恐慌，以及 Buffett 交棒後的价值投資遺產。未睇可以補回昨日報告。</p>
    <h3>最後已知劇集</h3>
    <ul class="last-eps">
      <li>Jensen Grilled, Nvidia Under Fire, Encryption Panic, Warren Buffett's Legacy<span class="d">2026-12-05 · 已覆蓋</span></li>
    </ul>
    <div class="listen">節目頁：<a href="https://allin.com/">allin.com</a></div>
  </section>

  <section class="pod">
    <div class="pod-head">
      <div>
        <div class="pod-name">My First Million</div>
        <div class="pod-host">Host: Sam Parr &amp; Shaan Puri</div>
      </div>
      <div class="badge quiet">最近無更新</div>
    </div>
    <h2 class="ep-title">The untold stories of Warren Buffett (told by his student) ft. Mohnish Pabrai</h2>
    <div class="ep-sub">最後更新 2026-12-04 · 距今 3 日</div>
    <p class="quiet-note">MFM 每週約 2–3 集，3 日未更新屬正常浮動。呢集已於 12 月 5 日報告拆解：Mohnish Pabrai 講 Buffett 早期合夥人結構、浮存金（float）的威力、以及「用別人的錢但唔收管理費」的復刻實驗。想重溫可以睇 12 月 5 日報告。</p>
    <h3>最後已知劇集</h3>
    <ul class="last-eps">
      <li>The untold stories of Warren Buffett (told by his student) ft. Mohnish Pabrai<span class="d">2026-12-04 · 已覆蓋</span></li>
    </ul>
    <div class="listen">節目頁：<a href="https://www.mfmpod.com/episodes/">mfmpod.com</a></div>
  </section>

  <section class="pod">
    <div class="pod-head">
      <div>
        <div class="pod-name">The Knowledge Project</div>
        <div class="pod-host">Host: Shane Parrish</div>
      </div>
      <div class="badge quiet">最近無更新</div>
    </div>
    <h2 class="ep-title">Ron Johnson: Building the Apple Store with Steve Jobs</h2>
    <div class="ep-sub">最後更新 2026-12-03 · 距今 4 日</div>
    <p class="quiet-note">KP 逢週四更新，下次大約 12 月 10 日。呢集係近期最實務的一集：Ron Johnson 講 Apple Store 由零到全球零售標桿的過程——「Genius Bar」點嚟、為何用「體驗」而唔係「貨架」、以及 Steve Jobs 對細節的否決權。適合做零售、品牌、門店體驗的人。</p>
    <h3>最後已知劇集</h3>
    <ul class="last-eps">
      <li>Ron Johnson: Building the Apple Store with Steve Jobs<span class="d">2026-12-03</span></li>
    </ul>
    <div class="listen">節目頁：<a href="https://fs.blog/knowledge-project/">fs.blog/knowledge-project</a></div>
  </section>

  <footer>
    <strong>掃描方法：</strong>6 個 RSS feed 全量抓取，對比 <code>state.json</code> 已記錄的 episode GUID；新集以官方 show notes 為第一來源，Apple Podcasts 描述交叉核對；無逐字稿的集數，歷史與財務數字以公開公司史／年報補充，並在文中標明。<br>
    <strong>前置過濾：</strong>Jev（TypeSafe）triage 已跑，兩條新集均為 keep（Acquired 0.69、DOAC 0.63，高於 0.6 噪音線）。<br>
    <strong>生成：</strong>__GEN__ · Vee Mok · <a href="https://jmoksz.github.io/mindset-podcasts/">jmoksz.github.io/mindset-podcasts</a>
  </footer>

</div>
</body>
</html>
"""

html = HTML.replace("__GEN__", GEN).replace("__DATE_CN__", DATE_CN)
open(OUT, "w", encoding="utf-8").write(html)
print("wrote", OUT, len(html))
