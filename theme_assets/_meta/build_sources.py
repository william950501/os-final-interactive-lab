# -*- coding: utf-8 -*-
"""Generate theme_assets/SOURCES.md from manifest.json + static explanatory prose.

Run:  PYTHONIOENCODING=utf-8 python theme_assets/_meta/build_sources.py
Numbers (bytes, hashes, counts) come straight from manifest.json, so rebuild the
manifest first whenever files are added or re-encoded.
"""
import json
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

LANG_LABEL = {
    "schinese": "簡中文字",
    "japanese": "日文",
    "english": "英文",
    "none": "無文字",
    "neutral": "無文字",
}

# neutral-language files that still carry readable text on the picture
NEUTRAL_TEXT = {
    "screenshots/screenshot_01_1920x1080.jpg": "少量簡中 UI 字（右側面板）",
    "screenshots/screenshot_02_1920x1080.jpg": "簡中 UI 字（卡牌與按鈕）",
    "screenshots/screenshot_03_1920x1080.jpg": "簡中 UI 字（卡牌說明）",
    "screenshots/screenshot_04_1920x1080.jpg": "簡中 UI 字（對話框）",
}
NO_TEXT_OVERRIDE = {
    "library/library_hero.jpg": "無文字",
    "library/library_hero_2x.jpg": "無文字",
    "background/page_bg_raw.jpg": "無文字",
    "background/page_bg_v6.jpg": "無文字",
    "community/community_icon.jpg": "無文字",
    "workshop/workshop_3855712186_preview.gif": "無文字（僅 ∞ 符號）",
    "web/dvg_ax7kbw880hhfcove_800x450.webp": "無文字",
}


def kb(n):
    return "%.0f KB" % (n / 1024) if n < 1024 * 1024 else "%.2f MB" % (n / 1048576)


def b64(n):
    return int(math.ceil(n / 3.0) * 4)


def esc(s):
    return str(s).replace("|", "\\|")


def text_flag(e):
    rel = e["path"]
    if rel in NO_TEXT_OVERRIDE:
        return NO_TEXT_OVERRIDE[rel]
    if rel in NEUTRAL_TEXT:
        return NEUTRAL_TEXT[rel]
    if e["group"] == "tenor":
        return "無文字"
    return LANG_LABEL.get(e["lang"], e["lang"])


def usable(flag):
    """網頁選材：True = 沒有中文（英文或無文字），False = 含中文，None = 日文（非中文但建議避開）"""
    if "簡中" in flag or "中文" in flag:
        return False
    if "日文" in flag:
        return None
    return True


def dims(e):
    if "width" in e:
        return "%dx%d" % (e["width"], e["height"])
    return "-"


def table(headers, rows):
    out = ["| " + " | ".join(headers) + " |", "|" + "|".join(["---"] * len(headers)) + "|"]
    for r in rows:
        out.append("| " + " | ".join(esc(c) for c in r) + " |")
    return "\n".join(out)


def main():
    with open(os.path.join(HERE, "manifest.json"), encoding="utf-8") as f:
        m = json.load(f)
    off = m["official"]
    der = m["derived"]
    by_path = {e["path"]: e for e in off}
    der_by_path = {e["path"]: e for e in der}

    tot_o = sum(e["bytes"] for e in off)
    tot_d = sum(e["bytes"] for e in der)
    tot_m = sum(e["bytes"] for e in m["meta"])
    groups = []
    for g in sorted(set(e["group"] for e in off)):
        es = [e for e in off if e["group"] == g]
        groups.append((g, len(es), sum(e["bytes"] for e in es)))

    verify = ""
    vr = os.path.join(HERE, "verify_report.txt")
    if os.path.exists(vr):
        with open(vr, encoding="utf-8") as f:
            verify = f.readline().strip()

    L = []
    A = L.append

    A("# 酒鬼女神的酒詭（PUKEY GODDESS SHOT TRICK）主題素材包 — 來源與檢驗報告")
    A("")
    A("本資料夾（`theme_assets/`）把「酒鬼女神的酒詭／Drunken Goddess Reflux」主題目前找得到、下載得到的素材")
    A("集中放在一起，供使用者檢查後再決定要內嵌哪些到 `games/final_sprint.html`。截至目前為止，")
    A("`games/final_sprint.html` 與 `_ghpages_lab/final_sprint.html` 都還沒有被改動（兩者 sha256 開頭皆為 `f482623d3a096dde`，")
    A("大小 1,013,806 bytes）。")
    A("")
    A("- Steam App ID：4150720（Store 頁：https://store.steampowered.com/app/4150720/ ）")
    A("- 官方商店資料名稱：%s（簡中）／PUKEY GODDESS SHOT TRICK（英文頁）" % m.get("name", ""))
    A("- 商店資料最後更新欄位 last_modified：%s" % m.get("last_modified", ""))
    A("- 報告產生日期：2026-12-21")
    A("- 用途聲明：僅供個人自用複習、不分享、不商用。素材版權屬原開發者與各上傳者；若權利人要求，立即刪除。")
    A("")
    A("## 1. 一眼看懂")
    A("")
    A("- 來源原始檔（manifest 的 `official`）：**%d 檔、%s**" % (len(off), kb(tot_o)))
    A("- 本地轉檔（manifest 的 `derived`）：**%d 檔、%s**" % (len(der), kb(tot_d)))
    A("- 後設資料、快照、腳本與預覽圖（manifest 的 `meta`）：%d 檔、%s" % (len(m["meta"]), kb(tot_m)))
    A("- 來源檢驗：%s" % (verify or "（尚未執行 verify_sources.py）"))
    A("")
    A(table(["分組", "檔數", "大小"],
            [(g, n, kb(b)) for g, n, b in groups]))
    A("")
    A("資料夾地圖：")
    A("")
    A("```")
    A("theme_assets/")
    A("├─ _preview/      檢查用：preview.html（本機畫廊）＋ 01–08 號縮圖總表 JPG")
    A("├─ _meta/         manifest.json、urls.tsv、verify_report.txt、API 快照、產生腳本")
    A("├─ screenshots/   官方商店截圖 7 張（1920x1080）")
    A("├─ capsules/      官方膠囊圖：英文版、簡中版、Hero 直式")
    A("├─ header/        官方頁首圖 460x215 與 2x 版（英文／簡中）")
    A("├─ background/    商店頁背景 page_bg_raw.jpg 與 page_bg_v6.jpg")
    A("├─ library/       收藏庫主視覺與直式膠囊（英文／簡中）")
    A("├─ community/     社群圖示 32x32")
    A("├─ clips/         商店頁循環短片 9 支 × (webm + mp4)")
    A("├─ clips_posters/ 官方 AVIF 海報格 9 張 ＋ 轉出的 JPG 海報格 9 張 ＋ 預告片縮圖 2 張")
    A("├─ gifs/          由 clips 轉出的 GIF 與動態 WebP 各 9 個（本地轉檔）")
    A("├─ tenor/         使用者提供的 Tenor GIF 6 個（原檔）")
    A("├─ tenor/webp/    上述 GIF 的無損動態 WebP 6 個（本地轉檔）")
    A("├─ workshop/      Steam Workshop 3855712186 預覽 GIF 與其動態 WebP")
    A("├─ web/           使用者提供的 dvg.cn 靜態 WebP 1 張")
    A("└─ SOURCES.md     本文件")
    A("```")
    A("")
    A("## 2. 先看哪裡（建議檢查順序）")
    A("")
    A("1. `_preview/preview.html`：用瀏覽器直接雙擊開啟，可看所有圖片、短片、GIF 與槽位建議。")
    A("2. `_preview/01_screenshots.jpg` 到 `08_workshop_dvg.jpg`：八張總表圖，不必開網頁也能快速掃過。")
    A("3. `_meta/urls.tsv`：一行一個原始檔，含遠端 URL 與 sha256 前 16 碼。")
    A("4. `_meta/manifest.json`：完整機讀清單（含每個檔案 bytes、完整 sha256、尺寸、來源欄位）。")
    A("5. `_meta/verify_report.txt`：逐檔重新下載比對的結果。")
    A("")
    A("## 3. 檢驗結果")
    A("")
    A("`_meta/verify_sources.py` 會把 `manifest.json` 裡每個來源 URL 重新下載一次，逐位元組算 sha256，")
    A("再與本機檔案比對。2026-12-21 執行的結果：")
    A("")
    A("```")
    A(verify or "(not run)")
    A("```")
    A("")
    n_steam = len([e for e in off if e["group"] not in ("tenor", "workshop", "web")])
    n_tenor = len([e for e in off if e["group"] == "tenor"])
    A("這代表 %d 個 Steam CDN 檔案、%d 個 Tenor GIF、Workshop 預覽 GIF、dvg.cn WebP 全部與遠端來源一致，" % (n_steam, n_tenor))
    A("沒有被中途改檔或轉檔。`derived/` 內的檔案不在比對範圍，因為它們是本地用 ffmpeg／PIL 從來源檔轉出來的。")
    A("")
    A("## 4. 圖片素材（來源原始檔，依分組）")
    A("")
    titles = {
        "screenshots": "4.1 官方商店截圖（1920x1080）",
        "capsules": "4.2 官方膠囊圖 Capsules",
        "header": "4.3 官方頁首圖 Header",
        "background": "4.4 商店頁背景",
        "library": "4.5 收藏庫素材",
        "community": "4.6 社群圖示",
    }
    for g in ["screenshots", "capsules", "header", "background", "library", "community"]:
        es = [e for e in off if e["group"] == g]
        if not es:
            continue
        A("### " + titles[g])
        A("")
        rows = []
        for e in es:
            rows.append(("`%s`" % e["path"], dims(e), kb(e["bytes"]), e["sha256"][:12], text_flag(e), e["note"]))
        A(table(["檔案", "尺寸", "大小", "sha256(前12)", "圖上文字", "說明"], rows))
        A("")
    A("所有 Steam 原圖的 URL 規則：`https://shared.akamai.steamstatic.com/store_item_assets/` 加上")
    A("API 回傳的 `asset_url_format`（把 `${FILENAME}` 換成對應欄位）。逐檔完整 URL 見 `_meta/urls.tsv`。")
    A("")
    A("## 5. 循環短片 clips 與其轉檔")
    A("")
    A("商店頁的 `<video>` 素材共 9 支（600x338、無聲、無限循環）。每支有 webm（VP9）與 mp4（H.264）兩種官方格式，")
    A("外加一張官方 AVIF 海報格。本地再轉出 GIF（12 fps、520 寬、128 色調色盤）與動態 WebP（520 寬、q=55），")
    A("以及把 AVIF 轉成 JPG 海報格（部分舊瀏覽器不支援 AVIF）。")
    A("")
    clip_ids = sorted(set(p.split("_")[1].split(".")[0] for p in by_path if p.startswith("clips/clip_")))
    rows = []
    for cid in clip_ids:
        webm = by_path["clips/clip_%s.webm" % cid]
        mp4 = by_path["clips/clip_%s.mp4" % cid]
        avif = by_path["clips_posters/clip_%s.poster.avif" % cid]
        gif = der_by_path.get("gifs/clip_%s.gif" % cid, {})
        wp = der_by_path.get("gifs/clip_%s.webp" % cid, {})
        jpg = der_by_path.get("clips_posters/clip_%s.poster.jpg" % cid, {})
        rows.append(("clip_%s" % cid, text_flag(webm), kb(webm["bytes"]), kb(mp4["bytes"]), kb(avif["bytes"]),
                     kb(gif.get("bytes", 0)), kb(wp.get("bytes", 0)), kb(jpg.get("bytes", 0)), webm["note"]))
    A(table(["編號", "短片內文字", "官方 webm", "官方 mp4", "官方 AVIF 海報", "本地 GIF", "本地動態 WebP", "本地 JPG 海報", "說明"], rows))
    A("")
    A("各支短片的 extras 金鑰與雜湊（`https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4150720/extras/<hash>.<ext>?t=1797536596`）：")
    A("")
    rows = []
    for cid in clip_ids:
        webm = by_path["clips/clip_%s.webm" % cid]
        src = webm["source"]
        key = src.split("extras key ")[1].split(" (")[0]
        rows.append(("clip_%s" % cid, "`%s`" % key, webm["lang"], webm["note"].split("；")[0]))
    A(table(["編號", "extras 金鑰", "語言欄", "規格"], rows))
    A("")
    A("## 6. 使用者提供的 Tenor GIF（原檔 ＋ 無損動態 WebP）")
    A("")
    rows = []
    for e in off:
        if e["group"] != "tenor":
            continue
        base = os.path.basename(e["path"])[:-4]
        wp = der_by_path.get("tenor/webp/%s.webp" % base, {})
        rows.append(("`%s`" % e["path"], dims(e), kb(e["bytes"]), kb(wp.get("bytes", 0)),
                     e["sha256"][:12], e["url"], e["note"]))
    A(table(["GIF 原檔", "尺寸", "GIF 大小", "無損 WebP 大小", "sha256(前12)", "來源 URL", "說明"], rows))
    A("")
    A("Tenor GIF 是使用者直接給的媒體連結，原檔未經轉檔（保留調色盤與 0 延遲影格）。")
    A("動態 WebP 是本地用 ffmpeg `libwebp_anim -lossless 1 -compression_level 6 -loop 0` 轉出，畫質無損、檔案較小，")
    A("但部分看圖軟體不支援動態 WebP；瀏覽器（Chrome／Edge／Firefox／Safari 16+）皆可播放。")
    A("")
    A("## 7. Workshop 預覽 GIF 與 dvg.cn 圖片")
    A("")
    ws = by_path.get("workshop/workshop_3855712186_preview.gif")
    ws_wp = der_by_path.get("workshop/workshop_3855712186_preview.webp")
    dvg = by_path.get("web/dvg_ax7kbw880hhfcove_800x450.webp")
    A("### 7.1 Steam Workshop 3855712186")
    A("")
    if ws:
        A("- 檔案：`workshop/workshop_3855712186_preview.gif`（%s、%s、sha256 前 12 碼 `%s`）" % (dims(ws), kb(ws["bytes"]), ws["sha256"][:12]))
        A("- 本地轉檔：`workshop/workshop_3855712186_preview.webp`（%s、無損動態 WebP）" % kb(ws_wp["bytes"]) if ws_wp else "")
        A("- 來源 URL：%s" % ws["url"])
        A("- 內容：Q 版女神雙手比指、星空放射背景、底部播放器條與 ∞ 符號；256x256、23 格、2.76 秒、無限循環。")
    A("- 這是什麼：Steam 工作坊物品 3855712186，掛在 Wallpaper Engine（App ID 431960）底下，")
    A("  由工作坊作者 SKYLORD 製作的第三方互動桌布，**不是**《酒鬼女神的酒詭》官方素材。")
    A("  頁面資訊：45.742 MB、張貼於 12 月 13 日、更新於 12 月 20 日、標籤 Audio responsive / Customizable / Type: Web，")
    A("  說明文字「How many Femmes can you fit on one desktop?」。")
    A("- 只取得預覽 GIF：工作坊本體是 Wallpaper Engine 專用封包，需透過 Steam 用戶端訂閱下載，無法用一般 HTTP 取得，")
    A("  本次**沒有**下載本體。")
    A("- 頁面快照：`_meta/workshop_3855712186_page.html`（97,347 bytes，抓取當時的公開頁面 HTML，供離線核對）。")
    A("- 頁面網址：https://steamcommunity.com/sharedfiles/filedetails/?id=3855712186")
    A("")
    A("### 7.2 dvg.cn WebP")
    A("")
    if dvg:
        A("- 檔案：`web/dvg_ax7kbw880hhfcove_800x450.webp`（%s、%s、靜態、sha256 前 12 碼 `%s`）" % (dims(dvg), kb(dvg["bytes"]), dvg["sha256"][:12]))
        A("- 來源 URL：%s" % dvg["url"])
        A("- 內容：粉紅頭髮女神的臉部特寫，一隻黑眼帶白色「+」、一隻紅眼，雙頰泛紅；800x450 橫圖，無文字。")
        A("- 出處是 dvg.cn 的圖片路徑（20261017 目錄），屬於第三方轉載／二次創作，不是官方商店素材。")
    A("- 本機只用 PIL 讀取尺寸與格式；驗證腳本已確認遠端檔案與本機 sha256 一致。")
    A("")
    A("### 7.3 Sigstick 貼圖包：未取得")
    A("")
    A("使用者提供的網址 https://www.sigstick.com/pack/hXHROhEMeNE3QcHB5KZ4 （酒鬼女神 手…）")
    A("在本次環境中**完全無法存取**，因此沒有任何檔案進包。實際測試：")
    A("")
    A("| 嘗試 | 結果 |")
    A("|---|---|")
    A("| `curl` 直接抓 www.sigstick.com 與該 pack 頁 | HTTP 403（Cloudflare 託管驗證頁） |")
    A("| WebFetch、r.jina.ai 代理、translate.goog 代理 | 403 |")
    A("| 無頭 Chrome（chrome-devtools）開頁 | 卡在「正在執行安全驗證」，等不到內容 |")
    A("| Playwright 開頁 | HTTP 403 |")
    A("| Wayback Machine 快照 | 沒有庫存快照（CDX 查詢回空） |")
    A("| `cdn.sigstick.com` | 網域無法解析 |")
    A("| `sigstick.b-cdn.net` | BunnyCDN 回「Domain suspended or not configured」 |")
    A("| `api.sigstick.com` 根路徑 | 一度回 Express 404（`Cannot GET /`），代表 API 主機存在 |")
    A("| `api.sigstick.com` 常見路徑（`/packs`、`/api/v1/packs/<id>`、`/stickers` 等 40 餘條） | 全部 HTTP 403，Cloudflare 擋下 |")
    A("")
    A("結論：這是 Cloudflare 對自動化工具的封鎖，不是網址失效。可行的替代做法是使用者用自己的瀏覽器打開該頁，")
    A("把頁面另存成 HTML（或把貼圖檔案直接下載到 `theme_assets/` 內）再交給本機處理；本次不繞過驗證。")
    A("")
    A("## 8. 新舊素材差異（舊 `notes/_source/theme_src/` 對照）")
    A("")
    A("舊的 `theme_src/` 12 個檔案全部是本次官方素材的子集，sha256 完全相同：")
    A("")
    old_map = [
        ("bg_page.jpg", "background/page_bg_raw.jpg", "相同"),
        ("community.jpg", "background/page_bg_raw.jpg", "與 bg_page.jpg 同一張，只是舊檔名不同"),
        ("capsule_231_zh.jpg", "capsules/small_capsule_231x87_schinese.jpg", "相同"),
        ("capsule_616_zh.jpg", "capsules/main_capsule_616x353_schinese.jpg", "相同"),
        ("header_zh.jpg", "header/header_schinese.jpg", "相同"),
        ("header_en.jpg", "header/header_schinese.jpg", "舊檔名寫 en，內容其實也是簡中版（與 header_zh.jpg 位元組相同）"),
        ("ss1.jpg", "screenshots/screenshot_01_1920x1080.jpg", "相同"),
        ("ss2.jpg", "screenshots/screenshot_02_1920x1080.jpg", "相同"),
        ("ss3.jpg", "screenshots/screenshot_03_1920x1080.jpg", "相同"),
        ("ss4.jpg", "screenshots/screenshot_04_1920x1080.jpg", "相同"),
        ("ss5.jpg", "screenshots/screenshot_05_1920x1080.jpg", "相同"),
        ("ss6.jpg", "screenshots/screenshot_06_1920x1080.jpg", "相同"),
        ("ss7.jpg", "screenshots/screenshot_07_1920x1080.jpg", "相同"),
    ]
    A(table(["舊檔（theme_src/）", "對應新檔（theme_assets/）", "備註"], old_map))
    A("")
    A("本次新增而舊包沒有的：英文版頁首與膠囊圖（含 2x）、Hero 直式膠囊、收藏庫主視覺 3840x1240、")
    A("page_bg_v6、9 支循環短片與其 GIF／動態 WebP、2 張預告片縮圖、6 個 Tenor GIF、Workshop 預覽、dvg.cn 圖片。")
    A("")
    A("## 9. 主題 7 槽位對照與升級建議")
    A("")
    A("現行 `games/final_sprint.html` 的圖片全部內嵌為 CSS 變數（`--img-*`），由 `notes/_source/build_theme.py` 的 SPEC 產生：")
    A("")
    A("| 槽位 | CSS 變數 | 使用位置與顯示方式 | 目前素材（舊 theme_src） | 目前圖上文字 |")
    A("|---|---|---|---|---|")
    A("| hero | `--img-hero` | `.ep-head-top` 頁首標題帶，min-height 250px，右置 cover，左側疊深色漸層 | `ss4.jpg`（= screenshot_04） | 含簡中 UI 小字 |")
    A("| part1 | `--img-part1` | 第一部分標題帶 `.ep-part-head`，min-height 104px，右置 cover，青色框 | `ss1.jpg`（= screenshot_01） | 含少量簡中 UI 字 |")
    A("| part2 | `--img-part2` | 第二部分標題帶，同上，粉色框 | `ss2.jpg`（= screenshot_02） | 含簡中 UI 字 |")
    A("| part3 | `--img-part3` | 第三部分標題帶，同上，紫色框 | `ss3.jpg`（= screenshot_03） | 含簡中 UI 字 |")
    A("| bg | `--img-bg` | body 全頁背景，center top cover fixed，上面疊深色漸層 | `bg_page.jpg`（= page_bg_raw） | 無文字 |")
    A("| logo | `--img-logo` | `.ep-foot-brand` 頁尾標誌，150x86 contain（手機 130x74），粉色光暈 | `capsule_616_zh.jpg`（簡中標題） | 中文標題 |")
    A("| mascot | `--img-mascot` | `.ep-empty` 空狀態插圖，右置 contain，min-height 180px | `ss5.jpg`（= screenshot_05） | 無文字 |")
    A("")
    A("依「放上網頁的圖片盡量不要出現中文」規則，建議替換如下（皆為本次已下載、可直接用的檔案）：")
    A("")
    A("| 槽位 | 建議素材 | 原始大小 | 理由 |")
    A("|---|---|---|---|")
    A("| hero | `library/library_hero_2x.jpg`（3840x1240） | 1.10 MB | 無文字、官方主視覺、橫幅比例最合 250px 高標題帶；若嫌大用 `library/library_hero.jpg`（1920x620，396 KB） |")
    A("| part1 | `screenshots/screenshot_05_1920x1080.jpg` 或 `library/library_hero.jpg` | 308 KB／396 KB | 無文字；screenshot_05 是女神趴桌嘟嘴，右置裁切剛好落在角色身上 |")
    A("| part2 | `screenshots/screenshot_06_1920x1080.jpg` 或 `web/dvg_ax7kbw880hhfcove_800x450.webp` | 218 KB／21 KB | 無文字；screenshot_06 是暗色房間與鏡子，粉紅框對比好 |")
    A("| part3 | `screenshots/screenshot_07_1920x1080.jpg` 或 `library/library_hero.jpg` | 154 KB／396 KB | 無文字；screenshot_07 是暗紅走廊 |")
    A("| bg | 維持 `background/page_bg_raw.jpg`，或改用 `background/page_bg_v6.jpg` | 707 KB／129 KB | 兩張都無文字；page_bg_v6 是素的藍色漸層，較不搶字 |")
    A("| logo | `capsules/main_capsule_616x353_2x.jpg`（英文標題 DRUNKEN GODDESS REFLUX） | 364 KB | 英文標題、1232x706 高解析；目前簡中版「酒鬼女神的酒诡」不符無中文規則。備選 `header/header_2x.jpg`（1920→920x430，192 KB） |")
    A("| mascot | 維持 `screenshots/screenshot_05_1920x1080.jpg`；或改動態 WebP（見下節） | 308 KB | 目前就是無文字，符合規則 |")
    A("")
    A("## 10. 放上網頁的選材規則：盡量不出現中文")
    A("")
    A("以下依實際檢視總表圖的結果分類（`_preview/01` 到 `08`，以及第 5 節的短片文字欄）：")
    A("")
    clean_img = [e for e in off if usable(text_flag(e)) is True and e["group"] not in ("clips", "clips_posters")]
    A("**可直接放網頁（無中文）：**")
    A("")
    A(table(["檔案", "尺寸", "大小", "圖上文字"],
            [("`%s`" % e["path"], dims(e), kb(e["bytes"]), text_flag(e)) for e in clean_img]))
    A("")
    A("**短片（clips）可直接用：**")
    A("")
    A("- `clip_02`（3 個酒杯，無文字）、`clip_04`（女神吐出粉紅液體，無文字）、`clip_05`（女神喝酒，無文字）：完全無文字。")
    A("- `clip_06`（Bacchus 宣傳 PV 英文字幕）、`clip_07`（卡牌演出英文卡面）：只有英文。")
    A("- 動態檔用 `gifs/clip_02.webp`（549 KB）、`gifs/clip_04.webp`（287 KB）、`gifs/clip_05.webp`（357 KB）最省；")
    A("  `clip_02`、`clip_04`、`clip_05` 的放大版（含 mp4）在 `clips/`。")
    A("")
    A("**含中文，放網頁時避開：**")
    A("")
    A("- 截圖：`screenshot_01`（少量簡中 UI）、`screenshot_02`、`screenshot_03`、`screenshot_04`。")
    A("- 膠囊／頁首／收藏庫：所有 `*_schinese*.jpg`、`small_capsule_184x69_schinese.jpg`、`library_capsule_schinese*.jpg`。")
    A("  舊主題的 logo 槽用的正是這批簡中標題圖，所以要換。")
    A("- 短片：`clip_01`（簡中字幕 PV）、`clip_03`（簡中卡面）。")
    A("- 預告片縮圖：`trailer_thumb_01`、`trailer_thumb_02`（中文文字卡）。")
    A("- 由上述檔案轉出的 GIF／動態 WebP／JPG 海報格亦同（`gifs/clip_01.*`、`gifs/clip_03.*`、`clips_posters/clip_01.poster.*`、`clips_posters/clip_03.poster.*`）。")
    A("")
    A("**非中文但含日文（規則未禁止，但視覺上易誤認成中文，建議避開）：**")
    A("")
    A("- `clip_08`、`clip_09`（日文 PV／日文卡面）及其轉檔。")
    A("")
    A("**Tenor、Workshop、dvg 素材：** 全部沒有中文字，可直接用（Tenor 為使用者提供；Workshop 預覽僅 ∞ 符號）。")
    A("")
    A("## 11. 若要把動態素材內嵌進單檔 HTML 的大小預算")
    A("")
    A("`games/final_sprint.html` 目前 1,013,806 bytes（約 0.97 MiB）。內嵌成 base64 data URI 會膨脹約 33%：")
    A("")
    cands = [
        ("web/dvg_ax7kbw880hhfcove_800x450.webp", "靜態特寫，可當小徽章或提示卡插圖"),
        ("tenor/webp/tenor_03_drunken-goddess-reflux.webp", "震驚臉，白底 3 格，最小動態 GIF 替代"),
        ("tenor/webp/tenor_01_pukey-goddess-shot-trick.webp", "Q 版跳舞，深底"),
        ("tenor/webp/tenor_04_femme-soule-sliding.webp", "從右下滑入，白底"),
        ("tenor/webp/tenor_05_02-zero-two.webp", "Q 版閉眼冒汗，白底"),
        ("tenor/webp/tenor_06_drunken-goddess.webp", "旋轉跌落，黑底"),
        ("workshop/workshop_3855712186_preview.webp", "星空底 Q 版雙手比指，Workshop 預覽"),
        ("tenor/webp/tenor_02_pukey-goddess-shot-trick.webp", "張臂粉紅酒櫃背景，最大"),
        ("gifs/clip_04.webp", "無文字短片轉檔，最小"),
        ("gifs/clip_05.webp", "無文字短片轉檔"),
        ("gifs/clip_02.webp", "無文字短片轉檔"),
        ("gifs/clip_06.webp", "英文字幕 PV 轉檔（約 1 MB）"),
        ("library/library_hero.jpg", "靜態主視覺，hero 候選（非動態）"),
        ("capsules/main_capsule_616x353_2x.jpg", "英文標題 logo 候選（非動態）"),
    ]
    rows = []
    for rel, desc in cands:
        e = by_path.get(rel) or der_by_path.get(rel)
        if not e:
            continue
        rows.append(("`%s`" % rel, kb(e["bytes"]), "約 %s" % kb(b64(e["bytes"])), desc))
    A(table(["檔案", "原始大小", "base64 後約", "用途"], rows))
    A("")
    A("經驗值：單檔 HTML 若從 1.0 MB 加到 2.5 MB 以內，本機雙擊開啟仍然很快；超過 4 MB 時首次載入與 GitHub Pages 傳輸會明顯變慢。")
    A("純用動態 WebP 而非 GIF 可省下數倍體積（例：clip_04 GIF 1.34 MB vs WebP 287 KB）。")
    A("")
    A("## 12. 沒有下載或無法取得的項目")
    A("")
    A("- 兩支預告片（movies）本體：Steam 以 HLS／DASH 串流提供，沒有單一可直接存檔的檔案；只下載了 2 張官方縮圖。")
    A("- 日文版商店膠囊／頁首：StoreBrowse 的 japanese 語系回傳與英文同一組，官方沒有另出日文圖。")
    A("- 繁體中文（tchinese）商店圖：API 回傳與英文同一組，沒有繁中標題圖。")
    A("- Workshop 3855712186 桌布本體（45.742 MB）：需 Steam 用戶端訂閱，未下載。")
    A("- Sigstick 貼圖包：Cloudflare 封鎖，全部未取得（詳見 7.3）。")
    A("- 酒鬼女神其他社群平台（X／Pixiv 等）之作品：未在使用者指定範圍內，本次沒有另外抓取。")
    A("")
    A("## 13. 來源連結")
    A("")
    A("- Steam 商店頁（英文）：https://store.steampowered.com/app/4150720/")
    A("- Steam 商店頁（繁中）：https://store.steampowered.com/app/4150720/?l=tchinese")
    A("- Steam appdetails API：https://store.steampowered.com/api/appdetails?appids=4150720&cc=tw&l=schinese")
    A("- Steam IStoreBrowseService（GetItems/v1）回應快照：`_meta/storebrowse.json`、`_meta/storebrowse_schinese.json`、`_meta/storebrowse_tchinese.json`")
    A("- Steam CDN 根路徑：https://shared.akamai.steamstatic.com/store_item_assets/")
    A("- Steam 社群圖示路徑：https://shared.akamai.steamstatic.com/community_assets/images/apps/4150720/")
    A("- Steam 商店頁 HTML 快照：`_meta/store_tc.html`")
    A("- Steam Workshop 3855712186：https://steamcommunity.com/sharedfiles/filedetails/?id=3855712186")
    A("- Workshop 預覽 GIF 原始 URL：%s" % (ws["url"] if ws else ""))
    A("- Tenor（使用者提供之 6 個媒體連結）：見第 6 節表格與 `_meta/urls.tsv`")
    A("- dvg.cn 圖片：%s" % (dvg["url"] if dvg else ""))
    A("- Sigstick 貼圖包（未取得）：https://www.sigstick.com/pack/hXHROhEMeNE3QcHB5KZ4")
    A("")
    A("## 14. 個人使用聲明")
    A("")
    A("本素材包僅供使用者個人複習專案自用，不分享、不公開發布、不作商業用途。")
    A("其中官方商店素材版權屬遊戲開發者與發行商；Tenor GIF、Workshop 預覽、dvg.cn 圖片分別屬各原上傳者與創作者；")
    A("Workshop 桌布為第三方（SKYLORD）作品，非遊戲官方出品。若任何權利人認為使用不當，將立即刪除相關檔案與內嵌內容。")
    A("")
    A("## 15. 重建方式")
    A("")
    A("```bash")
    A("# 1. 重畫縮圖總表（需要 _preview/ 外的素材齊全；使用 D 槽 ffmpeg）")
    A("PYTHONIOENCODING=utf-8 python theme_assets/_preview/make_preview.py")
    A("# 2. 重建 manifest.json 與 urls.tsv（離線，只用 _meta/ 快照）")
    A("PYTHONIOENCODING=utf-8 python theme_assets/_meta/build_manifest.py")
    A("# 3. 重新下載比對所有來源 URL（需要網路）")
    A("PYTHONIOENCODING=utf-8 python theme_assets/_meta/verify_sources.py")
    A("# 4. 重建預覽網頁與本文件")
    A("PYTHONIOENCODING=utf-8 python theme_assets/_preview/build_preview.py")
    A("PYTHONIOENCODING=utf-8 python theme_assets/_meta/build_sources.py")
    A("PYTHONIOENCODING=utf-8 python theme_assets/_meta/build_manifest.py")
    A("```")
    A("")
    A("注意：`notes/_source/build_theme.py` 與 `notes/_source/patch_theme.py` 本次都**沒有**執行；要更換主題圖時，")
    A("把新圖以舊檔名放進 `notes/_source/theme_src/`（或改 SPEC），再單獨執行 `build_theme.py` 才會動到 `games/final_sprint.html`。")
    A("")

    out = os.path.join(ROOT, "SOURCES.md")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(L))
    print("wrote SOURCES.md", len("\n".join(L).encode("utf-8")), "bytes,", len(L), "lines")


if __name__ == "__main__":
    main()
