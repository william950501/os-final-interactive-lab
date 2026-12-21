# OS Final Sprint — 作業系統期末考刷題卷（《酒鬼女神的酒詭》主題）

線上版：<https://william950501.github.io/os-final-interactive-lab/final_sprint.html>
實驗室首頁：<https://william950501.github.io/os-final-interactive-lab/>（`index.html`，同一套主題）

單一 HTML 檔、離線可用（CSS / JS / 圖片全部內嵌，不連外部 CDN）。內容為作業系統期末考 61 題刷題卷：段考猜題 38 題、HW 作業 24 題、上課重點 14 題，其中 15 題同時命中兩種以上來源。ch16 簡報 p.27–33 的兩個 RSA 範例皆入卷：Q7-4 簡報例（p=7, q=13, ke=5, M=69 → C=62）與 Q7-5 經典題（p=11, q=13, e=7, m=9 → n=143, φ=120, d=103, c=48）。

## 頁面主題

《酒鬼女神的酒詭》（PUKEY GODDESS SHOT TRICK）— Steam App ID `4150720`。

## 素材來源與使用聲明

頁面使用的圖片與動態圖分成四組，全部不含中文字：

1. **Steam 官方商店頁媒體**（<https://store.steampowered.com/app/4150720/>，Steam CDN `shared.akamai.steamstatic.com` 的 App `4150720` 公開商店媒體，取用日期 2026-12-21）：收藏庫主視覺與直幅封面（`library_hero_2x`、`library_capsule_2x`）、頁首橫幅（`header_2x`）、截圖 05–07、商店頁背景圖、英文標題主膠囊與小膠囊（`main_capsule_616x353_2x`、`small_capsule_231x87_2x`）、社群圖示（`community_icon`），以及商店頁短片 `clip_04`、`clip_05`。
2. **Tenor 動態 GIF**（使用者提供連結，原始上傳者 femme-soule）：`tenor_01`（Q 版女神跳舞）、`tenor_03`（女神震驚臉）、`tenor_04`（Q 版女神從右側探頭滑入，白底）。
3. **Steam Workshop 3855712186 預覽圖**（<https://steamcommunity.com/sharedfiles/filedetails/?id=3855712186>）：由工作坊作者 SKYLORD 製作的第三方互動桌布預覽，**不是**《酒鬼女神的酒詭》官方素材。
4. **dvg.cn 第三方圖片**（<https://source2025.dvg.cn/ximg/20261017/ax7kbw880hhfcove.webp>，使用者提供連結）：女神臉部特寫（無文字），為第三方網站轉載圖，非官方商店素材。

**本頁僅供個人複習自用、非商業用途、不對外分享。遊戲畫面、美術素材與 GIF 版權歸原作者、發行商與上傳者所有；如有侵權，請透過 GitHub Issue 聯絡，將立即刪除相關素材。**

素材經縮圖／轉檔後以 base64 內嵌於 `final_sprint.html`，原始檔與對應位置如下：

| 原始素材 | 內嵌變數 | 使用位置 | 尺寸 / 品質 |
|---|---|---|---|
| `library/library_hero_2x.jpg`（官方主視覺） | `--img-hero` | 考卷頁首橫幅右側（PC）／淡化背景（手機） | 1280 寬 / WebP q60 |
| `screenshots/screenshot_05_1920x1080.jpg` | `--img-part1` | Part I 名詞解釋 大題橫幅右側 | 960 寬 / WebP q58 |
| `screenshots/screenshot_06_1920x1080.jpg` | `--img-part2` | Part II 計算 大題橫幅右側 | 960 寬 / WebP q58 |
| `screenshots/screenshot_07_1920x1080.jpg` | `--img-part3` | Part III 問答比較 大題橫幅右側 | 960 寬 / WebP q58 |
| `background/page_bg_raw.jpg` | `--img-bg` | 整頁固定背景（壓暗漸層之下） | 1280 寬 / WebP q46 |
| `capsules/main_capsule_616x353_2x.jpg`（英文標題 DRUNKEN GODDESS REFLUX） | `--img-logo` | 頁尾主題標誌（含緩慢粉金光暈） | 616 寬 / WebP q80 |
| `gifs/clip_05.webp`（商店頁短片：女神喝酒循環，35 格動態） | `--img-mascot` | 「篩選後沒有題目」空狀態插圖；右下角小幫手「喝一杯」心情 | 440 寬 / 動態 WebP q55，272,694 B |
| `workshop/workshop_3855712186_preview.webp`（23 格動態） | `--img-buddy-idle` | 右下角主題小幫手待機 | 256×256 / 動態 WebP q75，210,966 B |
| `tenor/webp/tenor_01_pukey-goddess-shot-trick.webp`（8 格動態） | `--img-buddy-ok` | 小幫手「答對了」心情 | 320×320 / 原檔無損，174,808 B |
| `tenor/webp/tenor_03_drunken-goddess-reflux.webp`（3 格動態） | `--img-buddy-no` | 小幫手「再檢查」心情 | 498×302 / 原檔無損，95,442 B |
| `web/dvg_ax7kbw880hhfcove_800x450.webp`（dvg.cn 臉部特寫，無文字） | `--img-avatar` | 考場提示框（Instructions）左側圓形頭像；「③ 必背」標籤前小臉徽章 | 240×135 / WebP q72，5,118 B |
| `capsules/small_capsule_231x87_2x.jpg`（英文標題小膠囊） | `--img-badge` | 頁尾右側小徽章 | 300×113 / WebP q82，11,918 B |
| `community/community_icon.jpg`（32×32 社群圖示） | `--img-icon` | 頂欄品牌圓形小圖標 | 32×32 / WebP q90，804 B |
| `gifs/clip_04.webp`（商店頁短片：女神房裡吐粉紅液體、日曆 25/12，34 格動態） | `--img-buddy-spit` | 右下角小幫手「吐一杯」心情 | 360 寬 / 動態 WebP q60，184,876 B |
| `tenor/webp/tenor_04_femme-soule-sliding.webp`（58 格動態，白底） | `--img-slide` | 複習頁（Topic Review）左側欄標題右下角探頭滑入動畫 | 220 寬 / 動態 WebP q70，107,858 B |

合計 9 張靜態圖＋6 個動態 WebP，原始大小合計 1,280,652 B（約 1.22 MiB），base64 後約 1,707,548 B，內嵌後 `final_sprint.html` 為 2,389,727 B（約 2.28 MiB）。

## 實驗室首頁（`index.html`）主題素材

| 原始素材 | 內嵌變數 | 使用位置 | 尺寸 / 品質 |
|---|---|---|---|
| `header/header_2x.jpg`（官方頁首橫幅） | `--lab-hero` | 頁首右側主視覺橫幅（≤860px 堆到文字下方） | 920×430 / WebP q72，66,944 B |
| `library/library_capsule_2x.jpg`（直幅封面） | `--lab-cover` | 「進入 OS Final Sprint 全範圍衝刺」入口卡右側封面 | 300×450 / WebP q74，25,350 B |
| `capsules/main_capsule_616x353_2x.jpg` | `--lab-logo` | 頁尾左側主題標誌（慢速柔光呼吸） | 280×160 / WebP q78，14,654 B |
| `capsules/small_capsule_231x87_2x.jpg` | `--lab-badge` | 頁尾右側小徽章 | 220×83 / WebP q80，7,110 B |
| `community/community_icon.jpg` | `--lab-icon` | 側欄提示框標題前小圖標；另轉 32×32 PNG 作為 favicon（`<link id="labFavicon">`） | 32×32 / WebP q90，804 B；PNG 3,189 B |
| `gifs/clip_04.webp`（34 格動態） | `--lab-buddy` | 右下角動態小幫手（點臉頰換考場提示） | 360 寬 / 動態 WebP q60，184,876 B |

合計 5 張靜態圖＋1 個 favicon PNG＋1 個動態 WebP，原始大小合計 302,927 B，base64 後約 403,908 B，內嵌後 `index.html` 為 582,693 B（約 0.56 MiB）。

首頁右下角小幫手行為：載入時顯示問候氣泡約 8 秒後淡出；點臉頰依序換 6 句考場提示（每句顯示約 6.5 秒）；右上角「×」收起（記在 `localStorage` 鍵 `labBuddyHidden`），只留「小幫手」小按鈕可再打開；捲到頁尾時自動往上抬，不蓋住頁尾標誌與徽章；系統開啟「減少動態」或列印時不出現。頁尾附主題與素材來源聲明（自用、非商業、侵權即刪）。

## 功能

- **中文主答、英文輔助**：每題詳解第一層為中文答案（保留英文術語），英文原答案收在「英文原答案對照（考場可寫英文）」可展開區塊。
- **三色標註**：青色＝術語、金色＝數字／結論、粉色＝陷阱易錯；卷首有圖例。
- **來源統計列**：段考猜題 38、HW 作業 24、上課重點 14、重疊題 15。點統計卡即可篩選該來源，再點一次取消。
- **來源篩選 chips**：全部來源 61／重疊 ≥2 15／段考猜題 38／HW 作業 24／上課重點 14，可與章別、星級、只看待複習疊加；「✕ 清除篩選」一鍵還原。
- **題目徽章**：每題題號旁標出來源徽章，同時命中多個來源時加「重疊 ×2」徽章，並在題目下方列出重疊命中細項。
- **其他**：全部展開／收合詳解、隨機排序、列印空白考卷、列印含詳解（列印時自動轉白底黑字）、主題模式（13 題 Topic Review）維持原淺色卡片。
- **主題動態元素（以不干擾閱讀為原則）**：
  - 頁尾主題標誌有緩慢的粉金光暈呼吸動畫；「篩選後沒有題目」空狀態插圖為女神喝酒循環動畫。
  - 右下角「主題小幫手」：待機時為動態頭像；批改出現 **答對**（配對全對、填空全對、Need 全對、安全序列正確、模擬器 SAFE／GRANT 等）時切成跳舞臉並彈跳、顯示「答對了！」約 2.6 秒；出現 **答錯**（✘、不是安全序列、模擬器錯誤）時切成震驚臉並搖晃、顯示「再檢查一次！」約 2.6 秒，之後自動回待機。未作答／填不完整的提示（例如「還有 N 題尚未選擇」「先排完整 5 個執行緒」）與警告、資訊訊息不觸發反應。
  - 點小幫手臉頰可手動切換心情：答對了 → 再檢查 → 吐一杯（`clip_04` 房間吐粉紅液體循環）→ 喝一杯（喝酒循環）→ 待機；右上角「×」可收合，收合狀態記在 `localStorage`（鍵 `epBuddyHidden`），收合後只留右下角「小幫手」小按鈕可再展開。
  - 考場提示框左側有女神臉部特寫圓形頭像、「③ 必背」標籤前有同款小臉徽章；頂欄品牌前有社群圖示小圓標；頁尾右側有小膠囊徽章。
  - 主題模式（Topic Review）左側欄標題右下角有 Q 版女神定時探頭滑入動畫（白底貼齊白卡，不遮文字）；系統開啟「減少動態」時此動畫隱藏。
  - 列印時與系統開啟「減少動態（prefers-reduced-motion）」時，小幫手與光暈動畫自動停用／隱藏；手機寬度（≤600px）時縮小為 68px。
  - 動態元素只透過 CSS 與獨立的觀察器腳本運作，不改動題目、詳解或模擬器本身的邏輯。
- 作答狀態、待複習旗標存在瀏覽器 `localStorage`（鍵 `osFinalSprint_v1`），不上傳。

## 本機重新產生

主題 CSS 原稿在 `notes/_source/theme.css`，小幫手腳本在 `notes/_source/theme_motion.js`，要內嵌的原始圖在 `notes/_source/theme_src/`（6 個動態 WebP：`anim_mascot_clip05.webp`、`anim_buddy_idle_workshop.webp`、`anim_buddy_ok_tenor01.webp`、`anim_buddy_no_tenor03.webp`、`anim_buddy_spit_clip04.webp`、`anim_slide_tenor04.webp`；靜態圖直接讀 `theme_assets/`；動態檔的重新產生指令寫在 `build_theme.py` 的 `ANIM` 註解裡）。`notes/_source/build_theme.py` 會把靜態圖縮圖轉成 WebP、把動態 WebP 原樣內嵌成 base64，寫進 HTML 的 `/*THEME_IMG_START*/ … /*THEME_CSS_END*/` 區段與 `<script id="epThemeMotion">…</script>`（`/*THEME_JS_START*/ … /*THEME_JS_END*/`）區段，並**同時**更新 `games/final_sprint.html` 與 `_ghpages_lab/final_sprint.html` 兩個檔案（重複執行結果相同）：

```bash
python notes/_source/build_theme.py
```

實驗室首頁 `index.html` 走另一支同樣冪等的腳本：原稿在 `notes/_source/lab_theme.css` 與 `notes/_source/lab_motion.js`（動態小幫手沿用 `theme_src/anim_buddy_spit_clip04.webp`），寫進 `/*LAB_THEME_START*/ … /*LAB_THEME_END*/`、`<link id="labFavicon">` 與 `<script id="labMotion">…</script>`（`/*LAB_JS_START*/ … /*LAB_JS_END*/`）區段：

```bash
python notes/_source/build_lab_theme.py
```

執行完直接提交 `_ghpages_lab/final_sprint.html` 與 `_ghpages_lab/index.html` 即可，不需要手動複製。
