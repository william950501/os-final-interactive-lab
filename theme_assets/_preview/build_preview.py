# -*- coding: utf-8 -*-
"""Generate theme_assets/_preview/preview.html — a local, offline gallery for the asset pack.

Run:  PYTHONIOENCODING=utf-8 python theme_assets/_preview/build_preview.py
Reads _meta/manifest.json; all links are relative so the page opens by double-click (file://).
"""
import html
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
META = os.path.join(ROOT, "_meta")

LANG_LABEL = {"schinese": "簡中文字", "japanese": "日文", "english": "英文", "none": "無文字", "neutral": "無文字"}
NEUTRAL_TEXT = {
    "screenshots/screenshot_01_1920x1080.jpg": "少量簡中 UI 字",
    "screenshots/screenshot_02_1920x1080.jpg": "簡中 UI 字",
    "screenshots/screenshot_03_1920x1080.jpg": "簡中 UI 字",
    "screenshots/screenshot_04_1920x1080.jpg": "簡中 UI 字",
}
NO_TEXT = {
    "library/library_hero.jpg": "無文字", "library/library_hero_2x.jpg": "無文字",
    "background/page_bg_raw.jpg": "無文字", "background/page_bg_v6.jpg": "無文字",
    "community/community_icon.jpg": "無文字",
    "workshop/workshop_3855712186_preview.gif": "無文字（僅 ∞ 符號）",
    "web/dvg_ax7kbw880hhfcove_800x450.webp": "無文字",
}


def kb(n):
    return "%.0f KB" % (n / 1024) if n < 1024 * 1024 else "%.2f MB" % (n / 1048576)


def E(s):
    return html.escape(str(s), quote=True)


def flag_of(e):
    p = e["path"]
    if p in NO_TEXT:
        return NO_TEXT[p]
    if p in NEUTRAL_TEXT:
        return NEUTRAL_TEXT[p]
    if e["group"] == "tenor":
        return "無文字"
    return LANG_LABEL.get(e["lang"], e["lang"])


def badge(flag):
    if "簡中" in flag or "中文" in flag:
        return '<span class="badge bad">含中文</span>'
    if "日文" in flag:
        return '<span class="badge warn">含日文</span>'
    if "英文" in flag:
        return '<span class="badge ok">英文</span>'
    return '<span class="badge ok">無文字</span>'


CSS = r"""
:root{--bg:#120814;--card:#221024;--card2:#1a0c1c;--fg:#f4e9ec;--sub:#c4aab4;--acc:#ffc454;
--pink:#ff5c8a;--cyan:#3fe0d0;--violet:#b58cff;--border:#603c54;--bad:#ff5c6c;--ok:#3fe0a0;--warn:#ffb020}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--fg);
font-family:"Microsoft JhengHei","PingFang TC","Noto Sans TC",system-ui,sans-serif;line-height:1.6}
a{color:var(--acc)}
header.top{padding:34px 28px 22px;border-bottom:1px solid var(--border);
background:radial-gradient(1200px 320px at 85% 0%,rgba(255,92,138,.22),transparent 60%),
radial-gradient(900px 260px at 10% 100%,rgba(63,224,208,.12),transparent 60%),#1c0c1e}
header.top h1{margin:0 0 6px;font-size:30px;letter-spacing:.5px}
header.top p{margin:4px 0;color:var(--sub);max-width:980px}
.stats{display:flex;flex-wrap:wrap;gap:10px;margin-top:14px}
.stat{background:rgba(16,6,18,.72);border:1px solid var(--border);border-radius:8px;padding:8px 14px;min-width:150px}
.stat b{display:block;color:var(--acc);font-size:19px}
.stat span{font-size:12.5px;color:var(--sub)}
nav.chips{position:sticky;top:0;z-index:20;display:flex;flex-wrap:wrap;gap:8px;padding:10px 28px;
background:rgba(18,8,20,.94);backdrop-filter:blur(6px);border-bottom:1px solid var(--border)}
nav.chips a{color:var(--fg);text-decoration:none;font-size:13.5px;padding:5px 12px;border-radius:999px;
border:1px solid var(--border);background:var(--card)}
nav.chips a:hover{border-color:var(--acc);color:var(--acc)}
main{padding:8px 28px 60px;max-width:1500px;margin:0 auto}
section{margin-top:34px}
h2{font-size:22px;margin:0 0 4px;display:flex;align-items:center;gap:10px}
h2 .num{display:inline-flex;align-items:center;justify-content:center;min-width:32px;height:32px;border-radius:8px;
background:var(--card);border:1px solid var(--acc);color:var(--acc);font-size:15px}
.sub{color:var(--sub);font-size:14px;margin:0 0 14px}
.note{background:var(--card2);border:1px solid var(--border);border-left:3px solid var(--acc);
border-radius:8px;padding:10px 14px;margin:10px 0;font-size:14px;color:var(--fg)}
.note.pink{border-left-color:var(--pink)}
.note.cyan{border-left-color:var(--cyan)}
.grid{display:grid;gap:14px;grid-template-columns:repeat(auto-fill,minmax(310px,1fr))}
.grid.wide{grid-template-columns:repeat(auto-fill,minmax(430px,1fr))}
.card{background:var(--card);border:1px solid var(--border);border-radius:10px;overflow:hidden;display:flex;flex-direction:column}
.card .thumb{display:flex;align-items:center;justify-content:center;background:#0e0610;min-height:150px;padding:8px}
.card img,.card video{max-width:100%;max-height:270px;display:block;border-radius:4px;cursor:zoom-in}
.card video{cursor:default}
.card.small img{max-height:200px}
.card .body{padding:10px 12px 12px;display:flex;flex-direction:column;gap:4px;flex:1}
.fname{font-size:13.5px;font-weight:700;word-break:break-all}
.meta{font-size:12.5px;color:var(--sub);display:flex;flex-wrap:wrap;gap:6px;align-items:center}
.desc{font-size:13px;color:var(--fg);opacity:.92}
.path{font-size:11.5px;color:var(--sub);word-break:break-all;font-family:Consolas,monospace}
.badge{display:inline-block;font-size:11.5px;padding:1px 8px;border-radius:999px;border:1px solid;white-space:nowrap}
.badge.ok{color:var(--ok);border-color:rgba(63,224,160,.5)}
.badge.bad{color:var(--bad);border-color:rgba(255,92,108,.6);background:rgba(255,92,108,.1)}
.badge.warn{color:var(--warn);border-color:rgba(255,176,32,.55)}
.badge.dim{color:var(--sub);border-color:var(--border)}
table{border-collapse:collapse;width:100%;font-size:13.5px;background:var(--card);border-radius:8px;overflow:hidden}
th,td{border:1px solid var(--border);padding:7px 10px;text-align:left;vertical-align:top}
th{background:#2c1430;color:var(--acc);font-weight:700;white-space:nowrap}
td code{font-family:Consolas,monospace;font-size:12.5px;color:#ffd9e2;word-break:break-all}
.tblwrap{overflow-x:auto;border-radius:8px}
.clipcard{background:var(--card);border:1px solid var(--border);border-radius:10px;margin-bottom:16px;overflow:hidden}
.clipcard .head{display:flex;flex-wrap:wrap;gap:10px;align-items:center;padding:10px 14px;background:#2a122c}
.clipcard .head .t{font-weight:700}
.clipcard .row{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;padding:12px 14px}
.clipcard .row .slot{background:#0e0610;border-radius:8px;padding:8px;display:flex;flex-direction:column;align-items:center;gap:6px}
.clipcard .row .slot .lab{font-size:12px;color:var(--sub)}
.clipcard video{width:100%;max-height:230px;border-radius:6px;background:#000}
.clipcard img{max-width:100%;max-height:230px;border-radius:6px;cursor:zoom-in}
.tenorcard{background:var(--card);border:1px solid var(--border);border-radius:10px;margin-bottom:14px;overflow:hidden}
.tenorcard .head{padding:10px 14px;background:#2a122c;display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.tenorcard .row{display:grid;grid-template-columns:1fr 1fr;gap:12px;padding:12px 14px}
.tenorcard .slot{background:#0e0610;border-radius:8px;padding:10px;display:flex;flex-direction:column;align-items:center;gap:6px}
.tenorcard img{max-width:100%;max-height:300px;border-radius:6px;cursor:zoom-in}
.two{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.sheets{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:14px}
.sheets a{display:block;background:var(--card);border:1px solid var(--border);border-radius:10px;overflow:hidden;text-decoration:none;color:var(--fg)}
.sheets img{width:100%;display:block}
.sheets span{display:block;padding:8px 12px;font-size:13px}
details{background:var(--card2);border:1px solid var(--border);border-radius:8px;padding:8px 14px;margin:10px 0}
summary{cursor:pointer;color:var(--acc);font-weight:700}
dialog#lb{background:transparent;border:0;padding:0;max-width:96vw;max-height:96vh}
dialog#lb::backdrop{background:rgba(5,2,6,.88)}
dialog#lb img{max-width:94vw;max-height:86vh;border-radius:8px;box-shadow:0 10px 40px #000;display:block;margin:0 auto}
dialog#lb .cap{color:var(--fg);text-align:center;margin-top:8px;font-size:14px;background:rgba(18,8,20,.85);padding:6px 10px;border-radius:6px}
footer{margin-top:40px;padding:18px 0 0;border-top:1px solid var(--border);color:var(--sub);font-size:13px}
@media (max-width:760px){
  header.top,main,nav.chips{padding-left:14px;padding-right:14px}
  .clipcard .row{grid-template-columns:1fr}
  .tenorcard .row,.two{grid-template-columns:1fr}
  .grid.wide{grid-template-columns:1fr}
}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
"""

JS = r"""
(() => {
  const lb = document.getElementById('lb');
  const lbImg = lb.querySelector('img');
  const lbCap = lb.querySelector('.cap');
  document.addEventListener('click', (ev) => {
    const img = ev.target.closest('img.zoom');
    if (img) {
      lbImg.src = img.currentSrc || img.src;
      lbCap.textContent = img.dataset.cap || img.alt || '';
      if (typeof lb.showModal === 'function') lb.showModal(); else lb.setAttribute('open', '');
    }
  });
  lb.addEventListener('click', () => lb.close());
  // play muted looping videos only while visible
  const vids = [...document.querySelectorAll('video.loopvid')];
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver((entries) => {
      for (const en of entries) {
        const v = en.target;
        if (en.isIntersecting) { const p = v.play(); if (p && p.catch) p.catch(() => {}); }
        else v.pause();
      }
    }, {rootMargin: '120px'});
    vids.forEach((v) => io.observe(v));
  } else {
    vids.forEach((v) => { const p = v.play(); if (p && p.catch) p.catch(() => {}); });
  }
})();
"""


def main():
    with open(os.path.join(META, "manifest.json"), encoding="utf-8") as f:
        m = json.load(f)
    off = m["official"]
    der = m["derived"]
    by = {e["path"]: e for e in off}
    dby = {e["path"]: e for e in der}

    def rel(path):
        return "../" + path

    def img_card(e, extra_cls="", cap_prefix="", max_h=None):
        p = e["path"]
        fl = flag_of(e)
        wh = "%dx%d" % (e["width"], e["height"]) if "width" in e else ""
        dim = ("%s · %s" % (wh, kb(e["bytes"]))) if wh else kb(e["bytes"])
        cap = "%s %s %s" % (p, wh, kb(e["bytes"]))
        return ('<div class="card %s"><div class="thumb"><img class="zoom" loading="lazy" src="%s" alt="%s" data-cap="%s"></div>'
                '<div class="body"><div class="fname">%s</div>'
                '<div class="meta">%s %s %s</div>'
                '<div class="desc">%s</div><div class="path">%s</div></div></div>') % (
            extra_cls, E(rel(p)), E(os.path.basename(p)), E(cap), E(os.path.basename(p)),
            badge(fl), E(dim), ('<span class="badge dim">%s</span>' % E(cap_prefix) if cap_prefix else ""),
            E(e["note"]), E(p))

    parts = []
    A = parts.append
    verify_line = ""
    vr = os.path.join(META, "verify_report.txt")
    if os.path.exists(vr):
        with open(vr, encoding="utf-8") as f:
            verify_line = f.readline().strip()
    tot_o = sum(e["bytes"] for e in off)
    tot_d = sum(e["bytes"] for e in der)

    A('<!doctype html><html lang="zh-Hant"><head><meta charset="utf-8">')
    A('<meta name="viewport" content="width=device-width,initial-scale=1">')
    A('<title>主題素材包檢查 — 酒鬼女神的酒詭</title>')
    A('<style>%s</style></head><body>' % CSS)
    A('<header class="top" id="top"><h1>酒鬼女神的酒詭 · 主題素材檢查包</h1>')
    A('<p>Steam App ID 4150720（PUKEY GODDESS SHOT TRICK／Drunken Goddess Reflux）。本頁是本機檢查用畫廊，所有路徑皆為相對路徑，離線雙擊即可開。'
      '目前 <code>games/final_sprint.html</code> 尚未被改動。</p>')
    A('<div class="stats">')
    for b, s in [("%d 檔 · %s" % (len(off), kb(tot_o)), "來源原始檔（官方商店 62 ＋ Tenor 6 ＋ Workshop 1 ＋ dvg 1）"),
                 ("%d 檔 · %s" % (len(der), kb(tot_d)), "本地轉檔（GIF／動態 WebP／JPG 海報）"),
                 ("%d / %d" % (len(off), len(off)) if "OK" in verify_line else "-", "來源逐檔 sha256 比對通過"),
                 ("7 槽位", "主題 CSS 圖片變數（hero／part1-3／bg／logo／mascot）"),
                 ("0 檔", "Sigstick 貼圖包（Cloudflare 封鎖，未取得）")]:
        A('<div class="stat"><b>%s</b><span>%s</span></div>' % (E(b), E(s)))
    A('</div></header>')
    A('<nav class="chips">')
    for href, label in [("#slots", "主題 7 槽位建議"), ("#screens", "商店截圖"), ("#caps", "膠囊與頁首"),
                        ("#lib", "收藏庫／背景"), ("#clips", "循環短片 9 支"), ("#tenor", "Tenor GIF 6 個"),
                        ("#extra", "Workshop 預覽＋dvg"), ("#trailer", "預告片縮圖"), ("#sigstick", "Sigstick 狀態"),
                        ("#sheets", "縮圖總表"), ("#rules", "選材規則：不出現中文"), ("#all", "完整清單")]:
        A('<a href="%s">%s</a>' % (href, label))
    A('</nav><main>')

    # ---- rules ---------------------------------------------------------
    A('<section id="rules"><h2><span class="num">規</span>放上網頁的選材規則：盡量不出現中文</h2>')
    A('<p class="sub">依使用者 2026-12-21 指示。以下依實際檢視每張總表圖的結果分類。</p>')
    A('<div class="note cyan"><b>可直接用（無中文字）</b>：截圖 05、06、07；英文版膠囊／頁首／Hero 膠囊；<code>library_hero.jpg</code>／<code>library_hero_2x.jpg</code>；'
      '<code>page_bg_raw.jpg</code>、<code>page_bg_v6.jpg</code>；<code>community_icon.jpg</code>；短片 clip_02、clip_04、clip_05（完全無字）與 clip_06、clip_07（僅英文）；'
      'Tenor 6 個 GIF、Workshop 預覽 GIF、dvg.cn WebP。</div>')
    A('<div class="note pink"><b>避免放網頁（含中文）</b>：截圖 01（少量簡中 UI）、02、03、04；所有 <code>*_schinese*.jpg</code>、'
      '<code>small_capsule_184x69_schinese.jpg</code>、<code>library_capsule_schinese*.jpg</code>；短片 clip_01、clip_03 及其轉檔；'
      '兩張預告片縮圖。舊主題 logo 槽用的 <code>capsule_616_zh.jpg</code> 就是簡中標題，需改成英文版 <code>main_capsule_616x353_2x.jpg</code>。</div>')
    A('<div class="note"><b>非中文但含日文（建議避開）</b>：短片 clip_08、clip_09 及其轉檔，因漢字視覺上易誤認為中文。</div>')
    A('</section>')

    # ---- slots ---------------------------------------------------------
    A('<section id="slots"><h2><span class="num">1</span>主題 7 槽位：現況與建議替換</h2>')
    A('<p class="sub">現行主題圖由 <code>notes/_source/build_theme.py</code> 的 SPEC 產生，內嵌成 <code>:root</code> 的 <code>--img-*</code> base64 WebP。以下建議皆已在包內、無中文字。</p>')
    A('<div class="tblwrap"><table><thead><tr><th>槽位</th><th>CSS 變數</th><th>位置與顯示方式</th><th>目前素材（圖上文字）</th><th>建議替換（大小）</th><th>理由</th></tr></thead><tbody>')
    slots = [
        ("hero", "--img-hero", ".ep-head-top 頁首標題帶 min-height 250px，右置 cover，左疊深色漸層",
         "ss4.jpg = screenshot_04（簡中 UI 字）", "library/library_hero_2x.jpg（1.10 MB）或 library_hero.jpg（396 KB）",
         "無文字、官方主視覺、橫幅比例合；2x 更清楚但 base64 後約 1.47 MB"),
        ("part1", "--img-part1", ".ep-part-head 第一部分標題帶 min-height 104px，右置 cover，青色框",
         "ss1.jpg = screenshot_01（少量簡中 UI）", "screenshots/screenshot_05_1920x1080.jpg（308 KB）",
         "無文字；女神趴桌嘟嘴，右置裁切落在角色身上"),
        ("part2", "--img-part2", "第二部分標題帶，同上，粉色框",
         "ss2.jpg = screenshot_02（簡中 UI）", "screenshots/screenshot_06_1920x1080.jpg（218 KB）或 web/dvg…webp（21 KB）",
         "無文字；暗色房間與鏡子，粉紅框對比好"),
        ("part3", "--img-part3", "第三部分標題帶，同上，紫色框",
         "ss3.jpg = screenshot_03（簡中 UI）", "screenshots/screenshot_07_1920x1080.jpg（154 KB）或 library/library_hero.jpg",
         "無文字；暗紅走廊，紫框合"),
        ("bg", "--img-bg", "body 全頁背景，center top cover fixed，上疊深色漸層",
         "bg_page.jpg = page_bg_raw（無文字）", "維持 page_bg_raw.jpg（707 KB）或 background/page_bg_v6.jpg（129 KB）",
         "兩張都無文字；page_bg_v6 是素藍漸層，較不搶字"),
        ("logo", "--img-logo", ".ep-foot-brand 頁尾標誌 150x86 contain（手機 130x74），粉色光暈",
         "capsule_616_zh.jpg（中文標題）", "capsules/main_capsule_616x353_2x.jpg（364 KB）；備選 header/header_2x.jpg（192 KB）",
         "英文標題 DRUNKEN GODDESS REFLUX，符合不出現中文規則"),
        ("mascot", "--img-mascot", ".ep-empty 空狀態插圖，右置 contain，min-height 180px",
         "ss5.jpg = screenshot_05（無文字）", "維持 screenshot_05；或改動態 WebP（見下）",
         "目前就無文字；可換 tenor_03（震驚臉 93 KB）等動態圖"),
    ]
    for s in slots:
        A("<tr><td><b>%s</b></td><td><code>%s</code></td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>" % tuple(E(x) for x in s))
    A("</tbody></table></div>")
    A('<div class="note">動態素材（無文字）體積：<code>web/dvg…webp</code> 21 KB（靜態特寫）；'
      '<code>tenor/webp/tenor_03</code> 93 KB（震驚臉白底，3 格）；<code>tenor_01</code> 171 KB（Q 版跳舞深底）；'
      '<code>tenor_04</code> 208 KB（滑入白底）；<code>tenor_05</code> 243 KB（閉眼冒汗白底）；<code>tenor_06</code> 244 KB（旋轉跌落黑底）；'
      '<code>workshop…webp</code> 370 KB（星空底雙手比指）；<code>tenor_02</code> 577 KB（張臂粉紅酒櫃）；'
      '短片轉檔 <code>gifs/clip_04.webp</code> 287 KB、<code>clip_05.webp</code> 357 KB、<code>clip_02.webp</code> 549 KB（皆完全無字）。'
      'base64 內嵌約再膨脹 33%。</div>')
    A('</section>')

    # ---- screenshots ---------------------------------------------------
    A('<section id="screens"><h2><span class="num">2</span>官方商店截圖（7 張，1920x1080）</h2>')
    A('<p class="sub">來源：Steam appdetails <code>screenshots[].path_full</code>，順序＝商店頁輪播順序。點圖可放大。</p><div class="grid">')
    for i in range(1, 8):
        A(img_card(by["screenshots/screenshot_%02d_1920x1080.jpg" % i]))
    A('</div></section>')

    # ---- capsules / header --------------------------------------------
    A('<section id="caps"><h2><span class="num">3</span>膠囊圖 Capsules ＋ 頁首 Header</h2>')
    A('<p class="sub">來源：Steam StoreBrowse <code>assets</code>（english／schinese）。英文版 8 張、簡中版 9 張。簡中版含中文標題，放網頁時避開。</p>')
    A('<h3 style="margin:6px 0 8px;color:var(--cyan)">英文版（可用）</h3><div class="grid small">')
    for p in ["capsules/main_capsule_616x353.jpg", "capsules/main_capsule_616x353_2x.jpg",
              "header/header.jpg", "header/header_2x.jpg",
              "capsules/small_capsule_231x87.jpg", "capsules/small_capsule_231x87_2x.jpg",
              "capsules/hero_capsule.jpg", "capsules/hero_capsule_2x.jpg"]:
        A(img_card(by[p], "small"))
    A('</div><h3 style="margin:16px 0 8px;color:var(--pink)">簡中版（含中文標題，避免放網頁）</h3><div class="grid small">')
    for p in ["capsules/main_capsule_616x353_schinese.jpg", "capsules/main_capsule_616x353_schinese_2x.jpg",
              "header/header_schinese.jpg", "header/header_schinese_2x.jpg",
              "capsules/small_capsule_231x87_schinese.jpg", "capsules/small_capsule_231x87_schinese_2x.jpg",
              "capsules/small_capsule_184x69_schinese.jpg",
              "capsules/hero_capsule_schinese.jpg", "capsules/hero_capsule_schinese_2x.jpg"]:
        A(img_card(by[p], "small"))
    A('</div></section>')

    # ---- library / background / community ------------------------------
    A('<section id="lib"><h2><span class="num">4</span>收藏庫素材 ＋ 商店背景 ＋ 社群圖示</h2>')
    A('<p class="sub">library_hero_2x.jpg 是 3840x1240、全套最大的無文字主視覺；community_icon 原圖僅 32x32（此處放大 8 倍顯示）。</p><div class="grid">')
    for p in ["library/library_hero.jpg", "library/library_hero_2x.jpg",
              "library/library_capsule.jpg", "library/library_capsule_2x.jpg",
              "library/library_capsule_schinese.jpg", "library/library_capsule_schinese_2x.jpg",
              "background/page_bg_v6.jpg", "background/page_bg_raw.jpg",
              "community/community_icon.jpg"]:
        e = by[p]
        if p == "community/community_icon.jpg":
            fl = flag_of(e)
            A('<div class="card small"><div class="thumb"><img class="zoom" style="width:128px;height:128px;image-rendering:pixelated" src="%s" alt="%s" data-cap="%s"></div>'
              '<div class="body"><div class="fname">community_icon.jpg</div><div class="meta">%s <span class="badge dim">原圖 32x32</span> %s</div>'
              '<div class="desc">%s</div><div class="path">%s</div></div></div>' % (
                  E(rel(p)), E(p), E(p + " 32x32 1 KB"), badge(fl), E(kb(e["bytes"])), E(e["note"]), E(p)))
        else:
            A(img_card(e, "small"))
    A('</div></section>')

    # ---- clips ---------------------------------------------------------
    A('<section id="clips"><h2><span class="num">5</span>商店頁循環短片 clips（9 支）</h2>')
    A('<p class="sub">每支：左＝官方 webm＋mp4（滑到可見才播放，無聲循環，海報格 JPG）；中＝本地轉出的 GIF；右＝本地動態 WebP。點 GIF／WebP 可放大。</p>')
    for nid in ["%02d" % i for i in range(1, 10)]:
        webm = by["clips/clip_%s.webm" % nid]
        mp4 = by["clips/clip_%s.mp4" % nid]
        jpg = dby.get("clips_posters/clip_%s.poster.jpg" % nid, {})
        avif = by["clips_posters/clip_%s.poster.avif" % nid]
        gif = dby.get("gifs/clip_%s.gif" % nid, {})
        wp = dby.get("gifs/clip_%s.webp" % nid, {})
        fl = flag_of(webm)
        spec = webm["note"].split("；")[0]
        desc = webm["note"].split("；", 1)[1] if "；" in webm["note"] else ""
        A('<div class="clipcard"><div class="head"><span class="t">clip_%s</span>%s<span class="badge dim">%s</span>'
          '<span class="meta">webm %s · mp4 %s · AVIF 海報 %s / JPG 海報 %s</span></div>' % (
              nid, badge(fl), E(spec), kb(webm["bytes"]), kb(mp4["bytes"]), kb(avif["bytes"]), kb(jpg.get("bytes", 0))))
        A('<div class="row">')
        A('<div class="slot"><span class="lab">官方短片（webm → mp4 fallback）%s</span>' % E(kb(webm["bytes"])))
        A('<video class="loopvid" muted loop playsinline controls preload="none" poster="%s"><source src="%s" type="video/webm"><source src="%s" type="video/mp4"></video>' % (
            E(rel(jpg["path"]) if jpg else ""), E(rel(webm["path"])), E(rel(mp4["path"]))))
        A('<span class="lab">%s</span></div>' % E(desc))
        A('<div class="slot"><span class="lab">本地 GIF（12fps 520w）%s</span><img class="zoom" loading="lazy" src="%s" alt="clip_%s gif" data-cap="gifs/clip_%s.gif %s"></div>' % (
            E(kb(gif.get("bytes", 0))), E(rel(gif.get("path", ""))), nid, nid, E(kb(gif.get("bytes", 0)))))
        A('<div class="slot"><span class="lab">本地動態 WebP（520w q55）%s</span><img class="zoom" loading="lazy" src="%s" alt="clip_%s webp" data-cap="gifs/clip_%s.webp %s"></div>' % (
            E(kb(wp.get("bytes", 0))), E(rel(wp.get("path", ""))), nid, nid, E(kb(wp.get("bytes", 0)))))
        A('</div></div>')
    A('</section>')

    # ---- tenor ---------------------------------------------------------
    A('<section id="tenor"><h2><span class="num">6</span>Tenor GIF 6 個（使用者提供）＋ 無損動態 WebP</h2>')
    A('<p class="sub">左＝Tenor 原始 GIF（未轉檔）；右＝本地以 ffmpeg libwebp_anim 無損轉出的動態 WebP。全部無文字。</p>')
    for e in off:
        if e["group"] != "tenor":
            continue
        base = os.path.basename(e["path"])[:-4]
        wp = dby["tenor/webp/%s.webp" % base]
        A('<div class="tenorcard"><div class="head"><span class="t">%s</span>%s<span class="badge dim">%s · %s</span>'
          '<span class="meta">GIF %s → WebP %s</span></div>' % (
              E(os.path.basename(e["path"])), badge("無文字"), E("%dx%d" % (e["width"], e["height"])), E(e["note"]),
              E(kb(e["bytes"])), E(kb(wp["bytes"]))))
        A('<div class="row"><div class="slot"><span class="lab">GIF 原檔 %s</span><img class="zoom" loading="lazy" src="%s" alt="%s" data-cap="%s"></div>' % (
            E(kb(e["bytes"])), E(rel(e["path"])), E(os.path.basename(e["path"])), E(e["path"])))
        A('<div class="slot"><span class="lab">無損動態 WebP %s</span><img class="zoom" loading="lazy" src="%s" alt="%s" data-cap="%s"></div></div></div>' % (
            E(kb(wp["bytes"])), E(rel(wp["path"])), E(os.path.basename(wp["path"])), E(wp["path"])))
    A('</section>')

    # ---- workshop + dvg ------------------------------------------------
    ws = by.get("workshop/workshop_3855712186_preview.gif")
    wsw = dby.get("workshop/workshop_3855712186_preview.webp")
    dvg = by.get("web/dvg_ax7kbw880hhfcove_800x450.webp")
    A('<section id="extra"><h2><span class="num">7</span>Steam Workshop 預覽 GIF ＋ dvg.cn WebP（使用者提供連結）</h2>')
    A('<div class="two"><div>')
    if ws:
        A('<div class="tenorcard"><div class="head"><span class="t">workshop_3855712186_preview.gif</span>%s'
          '<span class="badge dim">256x256 · 23 格 · 2.76s · loop</span><span class="meta">GIF %s → WebP %s</span></div>' % (
              badge("無文字（僅 ∞ 符號）"), E(kb(ws["bytes"])), E(kb(wsw["bytes"]) if wsw else "")))
        A('<div class="row"><div class="slot"><span class="lab">GIF 原檔 %s</span><img class="zoom" src="%s" alt="workshop gif" data-cap="workshop_3855712186_preview.gif %s"></div>' % (
            E(kb(ws["bytes"])), E(rel(ws["path"])), E(kb(ws["bytes"]))))
        A('<div class="slot"><span class="lab">無損動態 WebP %s</span><img class="zoom" src="%s" alt="workshop webp" data-cap="workshop_3855712186_preview.webp %s"></div></div></div>' % (
            E(kb(wsw["bytes"]) if wsw else ""), E(rel(wsw["path"]) if wsw else ""), E(kb(wsw["bytes"]) if wsw else "")))
    A('<div class="note pink">Steam 工作坊物品 3855712186，掛在 Wallpaper Engine（App ID 431960），作者 SKYLORD。'
      '<b>第三方作品，非官方素材</b>。本體 45.742 MB 需 Steam 用戶端訂閱下載，本次只取得預覽 GIF。'
      '頁面：<a href="https://steamcommunity.com/sharedfiles/filedetails/?id=3855712186" target="_blank" rel="noopener">steamcommunity.com/sharedfiles/filedetails/?id=3855712186</a>；'
      '頁面快照存在 <code>_meta/workshop_3855712186_page.html</code>。</div>')
    A('</div><div>')
    if dvg:
        A(img_card(dvg))
    A('<div class="note">來源：<a href="https://source2025.dvg.cn/ximg/20261017/ax7kbw880hhfcove.webp" target="_blank" rel="noopener">source2025.dvg.cn/ximg/20261017/ax7kbw880hhfcove.webp</a>。'
      '800x450 靜態 WebP，粉紅女神臉部特寫（一黑眼「+」、一紅眼），無文字；第三方轉載／二次創作，非官方。</div>')
    A('</div></div></section>')

    # ---- trailer thumbs -------------------------------------------------
    A('<section id="trailer"><h2><span class="num">8</span>預告片縮圖（2 張，僅縮圖）</h2>')
    A('<p class="sub">來源：appdetails <code>movies[].thumbnail</code>。兩張都含中文文字卡，避免放網頁；預告片本體是 HLS／DASH 串流，本次未下載。</p><div class="grid">')
    for p in ["clips_posters/trailer_thumb_01_600x337.jpg", "clips_posters/trailer_thumb_02_600x337.jpg"]:
        A(img_card(by[p]))
    A('</div></section>')

    # ---- sigstick -------------------------------------------------------
    A('<section id="sigstick"><h2><span class="num">9</span>Sigstick 貼圖包：未取得</h2>')
    A('<p class="sub">使用者提供的網址 <a href="https://www.sigstick.com/pack/hXHROhEMeNE3QcHB5KZ4" target="_blank" rel="noopener">sigstick.com/pack/hXHROhEMeNE3QcHB5KZ4</a>（酒鬼女神 手…）在本次環境完全無法存取，包內沒有任何 Sigstick 檔案。</p>')
    A('<div class="tblwrap"><table><thead><tr><th>嘗試方式</th><th>結果</th></tr></thead><tbody>')
    for a, b in [("curl 抓 www.sigstick.com 與 pack 頁", "HTTP 403（Cloudflare 託管驗證頁）"),
                 ("WebFetch／r.jina.ai／translate.goog 代理", "403"),
                 ("無頭 Chrome（chrome-devtools）開頁", "卡在「正在執行安全驗證」，等不到內容"),
                 ("Playwright 開頁", "HTTP 403"),
                 ("Wayback Machine 快照", "沒有庫存快照（CDX 回空）"),
                 ("cdn.sigstick.com", "網域無法解析"),
                 ("sigstick.b-cdn.net", "BunnyCDN：Domain suspended or not configured"),
                 ("api.sigstick.com 根路徑", "一度回 Express 404（Cannot GET /），代表 API 主機存在"),
                 ("api.sigstick.com 40 餘條常見路徑（/packs、/api/v1/packs/<id>、/stickers…）", "全部 HTTP 403，Cloudflare 擋下")]:
        A("<tr><td>%s</td><td>%s</td></tr>" % (E(a), E(b)))
    A('</tbody></table></div>')
    A('<div class="note">結論：Cloudflare 對自動化工具的封鎖，不是網址失效。替代做法：使用者用自己的瀏覽器開該頁，'
      '把頁面另存 HTML 或把貼圖檔下載到 <code>theme_assets/</code> 內再交給本機處理。本次不繞過驗證。</div></section>')

    # ---- sheets ---------------------------------------------------------
    A('<section id="sheets"><h2><span class="num">10</span>縮圖總表（8 張 JPG，適合快速掃描）</h2><div class="sheets">')
    for fn, label in [("01_screenshots.jpg", "01 官方商店截圖 7 張"),
                      ("02_capsules_header_en.jpg", "02 英文版膠囊＋頁首 8 張"),
                      ("03_capsules_header_zh.jpg", "03 簡中版膠囊＋頁首 9 張"),
                      ("04_library_background.jpg", "04 收藏庫＋背景＋社群 9 張"),
                      ("05_clips_01-03.jpg", "05 短片 clip 01–03 抽格"),
                      ("05_clips_04-06.jpg", "05 短片 clip 04–06 抽格"),
                      ("05_clips_07-09.jpg", "05 短片 clip 07–09 抽格"),
                      ("06_trailer_thumbs.jpg", "06 預告片縮圖 2 張"),
                      ("07_tenor_gifs.jpg", "07 Tenor GIF 6 個抽格"),
                      ("08_workshop_dvg.jpg", "08 Workshop 預覽＋dvg 圖")]:
        p = os.path.join(HERE, fn)
        if os.path.exists(p):
            A('<a href="%s" target="_blank"><img loading="lazy" src="%s" alt="%s"><span>%s · %s</span></a>' % (E(fn), E(fn), E(label), E(label), E(kb(os.path.getsize(p)))))
    A('</div><p class="sub" style="margin-top:10px">完整文字報告：<a href="../SOURCES.md">../SOURCES.md</a>；機讀清單：<a href="../_meta/manifest.json">../_meta/manifest.json</a>；'
      'URL 對照：<a href="../_meta/urls.tsv">../_meta/urls.tsv</a>；檢驗紀錄：<a href="../_meta/verify_report.txt">../_meta/verify_report.txt</a>。</p></section>')

    # ---- full list ------------------------------------------------------
    A('<section id="all"><h2><span class="num">11</span>完整清單（manifest）</h2>')
    A('<details><summary>來源原始檔 %d 檔（%s）— 展開表格</summary><div class="tblwrap" style="margin-top:10px"><table><thead><tr>'
      '<th>檔案</th><th>分組</th><th>尺寸／大小</th><th>圖上文字</th><th>sha256 前 16</th><th>來源 URL</th><th>說明</th></tr></thead><tbody>' % (len(off), kb(tot_o)))
    for e in off:
        A("<tr><td><code>%s</code></td><td>%s</td><td>%s · %s</td><td>%s</td><td><code>%s</code></td>"
          "<td><a href=\"%s\" target=\"_blank\" rel=\"noopener\" style=\"word-break:break-all;font-size:12px\">%s</a></td><td>%s</td></tr>" % (
              E(e["path"]), E(e["group"]),
              E("%dx%d" % (e["width"], e["height"]) if "width" in e else "-"), E(kb(e["bytes"])),
              badge(flag_of(e)) + " " + E(flag_of(e)), E(e["sha256"][:16]),
              E(e["url"]), E(e["url"][:90] + ("…" if len(e["url"]) > 90 else "")), E(e["note"])))
    A('</tbody></table></div></details>')
    A('<details><summary>本地轉檔 %d 檔（%s）— 展開表格</summary><div class="tblwrap" style="margin-top:10px"><table><thead><tr>'
      '<th>檔案</th><th>來源檔</th><th>大小</th><th>sha256 前 16</th><th>工具</th><th>說明</th></tr></thead><tbody>' % (len(der), kb(tot_d)))
    for e in der:
        A("<tr><td><code>%s</code></td><td><code>%s</code></td><td>%s</td><td><code>%s</code></td><td>%s</td><td>%s</td></tr>" % (
            E(e["path"]), E(e["from"]), E(kb(e["bytes"])), E(e["sha256"][:16]), E(e["tool"]), E(e["note"])))
    A('</tbody></table></div></details>')
    A('<details><summary>檢驗報告 verify_report.txt</summary><pre style="white-space:pre-wrap;font-size:12.5px;color:var(--sub)">%s</pre></details>' % E(
        open(vr, encoding="utf-8").read() if os.path.exists(vr) else "(not run)"))
    A('</section>')

    A('<footer>僅供個人自用複習，不分享、不商用；素材版權屬原開發者與各上傳者，若權利人要求立即刪除。'
      '本頁由 <code>theme_assets/_preview/build_preview.py</code> 產生，無外部資源，離線可用。</footer>')
    A('</main><dialog id="lb"><img alt=""><div class="cap"></div></dialog>')
    A('<script>%s</script></body></html>' % JS)

    out = os.path.join(HERE, "preview.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(parts))
    print("wrote preview.html", os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
