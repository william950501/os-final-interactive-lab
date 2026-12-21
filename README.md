# OS Final Sprint — 作業系統期末考刷題卷（《酒鬼女神的酒詭》主題）

線上版：<https://william950501.github.io/os-final-interactive-lab/final_sprint.html>
實驗室首頁：<https://william950501.github.io/os-final-interactive-lab/>（`index.html`，同一套主題）

單一 HTML 檔、離線可用（CSS / JS / 圖片全部內嵌，不連外部 CDN）。內容為作業系統期末考 61 題刷題卷：段考猜題 38 題、HW 作業 24 題、上課重點 14 題，其中 15 題同時命中兩種以上來源。ch16 簡報 p.27–33 的兩個 RSA 範例皆入卷：Q7-4 簡報例（p=7, q=13, ke=5, M=69 → C=62）與 Q7-5 經典題（p=11, q=13, e=7, m=9 → n=143, φ=120, d=103, c=48）。

## 頁面主題

《酒鬼女神的酒詭》（PUKEY GODDESS SHOT TRICK）— Steam App ID `4150720`。

## 素材來源與使用聲明

頁面使用的圖片與動態圖分成五組，全部不含中文字：

1. **Steam 官方商店頁媒體**（<https://store.steampowered.com/app/4150720/>，Steam CDN `shared.akamai.steamstatic.com` 的 App `4150720` 公開商店媒體，取用日期 2026-12-21）：收藏庫主視覺與直幅封面（`library_hero_2x`、`library_capsule_2x`）、頁首橫幅（`header_2x`）、截圖 05–07、商店頁背景圖（`page_bg_raw`、`page_bg_v6`）、英文標題主膠囊、小膠囊與直幅封面（`main_capsule_616x353_2x`、`small_capsule_231x87_2x`、`hero_capsule_2x`）、社群圖示（`community_icon`），以及商店頁短片 `clip_02`、`clip_04`、`clip_05`。
2. **Tenor 動態 GIF**（使用者提供連結，全部由 femme-soule 上傳）：`tenor_01`（Q 版女神跳舞）、`tenor_02`（Q 版女神張手跳舞，深粉酒櫃底）、`tenor_03`（女神震驚臉）、`tenor_04`（Q 版女神從右側探頭滑入，白底）、`tenor_05`（Q 版女神閉眼左右搖擺，白底）、`tenor_06`（女神融化成一灘粉紅液體，黑底）。
3. **Steam Workshop 3855712186 預覽圖**（<https://steamcommunity.com/sharedfiles/filedetails/?id=3855712186>）：由工作坊作者 SKYLORD 製作的第三方互動桌布預覽，**不是**《酒鬼女神的酒詭》官方素材。
4. **dvg.cn 第三方圖片**（<https://source2025.dvg.cn/ximg/20261017/ax7kbw880hhfcove.webp>，使用者提供連結）：女神臉部特寫（無文字），為第三方網站轉載圖，非官方商店素材。
5. **Tenor 搜尋的 Q 版女神貼圖／動圖**（2026-12-21 晚間依使用者裁決「再上網搜尋 Q 版動圖補足」下載，原始 GIF 存於 `theme_assets/web_2026-12-21/t_*.gif`，採用 13 個；每個檔案的 Tenor 頁面與媒體連結見 `theme_assets/SOURCES.md` §16）：10 張靜態貼圖 `st_*` 與 4 張動態貼圖 `anim_st_*`，皆無中文字。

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
| `gifs/clip_05.webp`（商店頁短片：女神喝酒循環，35 格動態） | `--img-mascot` | 「篩選後沒有題目」空狀態插圖；右下角小幫手「喝一杯」心情 | 380 寬 / 動態 WebP q48，210,492 B |
| `workshop/workshop_3855712186_preview.webp`（23 格動態） | `--img-buddy-idle` | 右下角主題小幫手待機 | 256×256 / 動態 WebP q75，210,966 B |
| `tenor/webp/tenor_01_pukey-goddess-shot-trick.webp`（8 格動態） | `--img-buddy-ok` | 小幫手「答對了」心情 | 320×320 / 原檔無損，174,808 B |
| `tenor/webp/tenor_03_drunken-goddess-reflux.webp`（3 格動態） | `--img-buddy-no` | 小幫手「再檢查」心情 | 498×302 / 原檔無損，95,442 B |
| `web/dvg_ax7kbw880hhfcove_800x450.webp`（dvg.cn 臉部特寫，無文字） | `--img-avatar` | 考場提示框（Instructions）左側圓形頭像；「③ 必背」標籤前小臉徽章 | 240×135 / WebP q72，5,118 B |
| `capsules/small_capsule_231x87_2x.jpg`（英文標題小膠囊） | `--img-badge` | 頁尾右側小徽章 | 300×113 / WebP q82，11,918 B |
| `community/community_icon.jpg`（32×32 社群圖示） | `--img-icon` | 頂欄品牌圓形小圖標 | 32×32 / WebP q90，804 B |
| `gifs/clip_04.webp`（商店頁短片：女神房裡吐粉紅液體、日曆 25/12，34 格動態） | `--img-buddy-spit` | 右下角小幫手「吐一杯」心情 | 360 寬 / 動態 WebP q60，184,876 B |
| `tenor/webp/tenor_04_femme-soule-sliding.webp`（58 格動態，白底） | `--img-slide` | 複習頁（Topic Review）左側欄標題右下角探頭滑入動畫 | 220 寬 / 動態 WebP q70，107,858 B |
| `capsules/hero_capsule_2x.jpg`（英文直幅封面） | `--img-cover` | 考卷（Exam Paper）卷首標題左側的小封面縮圖（略微傾斜，≥641px 才顯示） | 180×216 / WebP q76，10,980 B |
| `header/header_2x.jpg`（英文頁首橫幅） | `--img-hdr` | 複習頁（Topic Review）主題標題右側橫幅，左緣漸淡（≥701px 才顯示） | 640×299 / WebP q70，37,818 B |
| `library/library_capsule_2x.jpg`（英文直幅盒繪） | `--img-capsule` | 複習頁左側欄底部盒繪卡（≥901px 才顯示，目錄可捲動） | 200×300 / WebP q74，13,710 B |
| `background/page_bg_v6.jpg`（素色漸層背景） | `--img-bg2` | 頂欄（Topbar）底色紋理 | 960×541 / WebP q50，3,004 B |
| `tenor/webp/tenor_02_pukey-goddess-shot-trick.webp`（原檔 10 格，深粉酒櫃底） | `--img-buddy-dance` | 小幫手「乾杯」心情（複習頁標記完成時觸發） | 192 寬 / 動態 WebP q40，28,850 B（8 格） |
| `gifs/clip_02.webp`（商店頁短片：女神站在三個粉色酒杯後、頭上有問號，無文字） | `--img-buddy-quiz` | 小幫手「選一杯」心情（打開考卷詳解時觸發） | 176 寬 / 動態 WebP q55，109,826 B（51 格） |
| `tenor/webp/tenor_06_drunken-goddess.webp`（原檔 25 格，黑底） | `--img-buddy-melt` | 小幫手「燒腦融化」心情（手動點臉頰切換） | 200 寬 / 動態 WebP q62，20,288 B（11 格） |
| `tenor/webp/tenor_05_02-zero-two.webp`（原檔 8 格，白底） | `--img-done-sway` | 複習頁完成列：按下「✓ 已完成 Done」後右側出現的搖擺貼紙（≥761px 才顯示） | 170 寬 / 動態 WebP q70，25,458 B（6 格） |
| `web_2026-12-21/st_ok1.webp`（← `t_ok1.gif` Q 版女神探頭，白底） | `--img-st-ok1` | 考卷統計列尾端小卡（E3）；複習頁「下一個主題」鈕後小貼（R12） | 172×109 / WebP q62，2,622 B |
| `web_2026-12-21/st_q3.webp`（← `t_q3.gif` Q 版女神歪頭笑，白底） | `--img-st-q3` | 考場提示框右側（E4）；複習主題卡中文副標前（R4）；概念演練題號前（R13） | 172×88 / WebP q62，2,578 B |
| `web_2026-12-21/st_vomit.webp`（← `t_vomit1.gif` Q 版全身站立，白底） | `--img-st-vomit` | Part II 計算 大題標題前（E6） | 154×172 / WebP q62，4,372 B |
| `web_2026-12-21/st_bunny.webp`（← `t_bunny.gif` 兔耳 Q 版趴酒櫃，深色底） | `--img-st-bunny` | Part III 問答比較 大題標題前（E7）；複習頁含表格區塊右上（R8） | 172×112 / WebP q62，4,630 B |
| `web_2026-12-21/st_q13.webp`（← `t_q13.gif` Q 版雙手比耶，白底） | `--img-st-q13` | 考卷卷首標題右側（E9，≥641px）；複習側欄標題前（R2） | 172×160 / WebP q62，4,526 B |
| `web_2026-12-21/st_q4.webp`（← `t_q4.gif` Q 版從下緣探頭，白底） | `--img-st-q4` | 頁尾品牌文字前（E10）；每題中文注解前（E12）；複習中文注解框右下角（R7） | 172×121 / WebP q62，3,030 B |
| `web_2026-12-21/st_wine.webp`（← `t_wine.gif` 倒拿酒杯倒粉紅酒，白底） | `--img-st-wine` | 小幫手底座左上角（E11）；複習陷阱框右上角（R10） | 132×149 / WebP q62，1,370 B |
| `web_2026-12-21/st_q2.webp`（← `t_q2.gif` Q 版近臉歪頭，白底） | `--img-st-q2` | 每題題號前（E8）；複習每個區塊標題前（R5） | 172×124 / WebP q62，3,504 B |
| `web_2026-12-21/st_q10.webp`（← `t_q10.gif` 深紫底近臉壞笑） | `--img-st-q10` | 複習英文解答卡右上角（R6） | 172×97 / WebP q62，2,198 B |
| `web_2026-12-21/st_q7.webp`（← `t_q7.gif` 三杯問號酒杯＋女神，深色底） | `--img-st-q7` | 複習完成狀態文字前（R11）；Banker 考題框前（R14） | 172×155 / WebP q62，4,932 B |
| `theme_src/anim_st_q2.webp`（← `t_q2.gif`，3 格動態） | `--img-st-q2-anim` | 考卷抬頭右下角動態金框小卡（E1） | 170×104 / 動態 WebP q55 r15，8,124 B（3 格） |
| `theme_src/anim_st_q23.webp`（← `t_q23.gif`，4 格動態） | `--img-st-q23-anim` | 考卷篩選工具列收合鈕圓徽章（E2）；複習目錄選中項尾端（R3） | 170×170 / 動態 WebP q55 r15，5,008 B（4 格） |
| `theme_src/anim_st_q17.webp`（← `t_q17.gif`，8 格動態） | `--img-st-q17-anim` | Part I 名詞解釋 大題標題前動態貼圖（E5） | 170×170 / 動態 WebP q55 r15，33,384 B（8 格） |
| `theme_src/anim_st_q22.webp`（← `t_q22.gif`，4 格動態） | `--img-st-q22-anim` | 複習模擬器標題列左側動態徽章（R9） | 170×158 / 動態 WebP q55 r15，16,228 B（4 格） |

合計 23 張靜態圖＋14 個動態 WebP，原始大小合計 1,564,890 B（約 1.49 MiB），base64 後約 2,086,556 B，內嵌後 `final_sprint.html` 為 2,819,945 B（約 2.69 MiB）。貼圖槽位的完整清單（E1–E12、R2–R14）、每張貼圖的 Tenor 頁面連結與響應式／列印／減少動態規則見 `theme_assets/SOURCES.md` §16。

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
- **可折疊篩選工具列**：章別／主題 chips、來源 chips 與動作按鈕整條收進 `#epBarBody`，按上方「收合篩選工具列」可整條收起；收起後只留一行摘要（顯示 N / 61 題・目前篩選的主題／來源／章別／星級／只看待複習／隨機排序）。預設展開，狀態記在 `localStorage` 鍵 `osFinalSprint_epBarCollapsed_v1`，重新整理後保持；收起狀態下改篩選，摘要即時更新。
- **其他**：全部展開／收合詳解、隨機排序、列印空白考卷、列印含詳解（列印時自動轉白底黑字）、主題模式（13 題 Topic Review）改為深色酒紅主題（見下）。
- **主題動態元素（以不干擾閱讀為原則）**：
  - 頁尾主題標誌有緩慢的粉金光暈呼吸動畫；「篩選後沒有題目」空狀態插圖為女神喝酒循環動畫。
  - 右下角「主題小幫手」：待機時為動態頭像；批改出現 **答對**（配對全對、填空全對、Need 全對、安全序列正確、模擬器 SAFE／GRANT 等）時切成跳舞臉並彈跳、顯示「答對了！」約 2.6 秒；出現 **答錯**（✘、不是安全序列、模擬器錯誤）時切成震驚臉並搖晃、顯示「再檢查一次！」約 2.6 秒，之後自動回待機。未作答／填不完整的提示（例如「還有 N 題尚未選擇」「先排完整 5 個執行緒」）與警告、資訊訊息不觸發反應。
  - 複習頁按鈕反應：在主題模式（Topic Review）按「✓ 已完成 Done」標記完成時，小幫手切成乾杯跳舞臉並彈跳、顯示「乾杯！這章收工，手感正好，繼續下一章」，同時完成列右側出現 Q 版女神搖擺貼紙（取消完成即消失）；在考卷按下「看詳解」打開詳解時，小幫手切成三杯選一杯臉顯示「三杯選一杯～先自己想清楚，再打開解析對答案」（兩者間隔 0.7 秒內只觸發一次）。
  - 點小幫手臉頰可手動切換心情：答對了 → 再檢查 → 吐一杯（`clip_04` 房間吐粉紅液體循環）→ 喝一杯（喝酒循環）→ 乾杯（`tenor_02` 張手跳舞）→ 選一杯（`clip_02` 三杯問號）→ 燒腦融化（`tenor_06` 融成一灘）→ 待機；右上角「×」可收合，收合狀態記在 `localStorage`（鍵 `epBuddyHidden`），收合後只留右下角「小幫手」小按鈕可再展開。
  - **Q 版女神貼圖槽位（25 處新配置＋2 處既有槽位加框，全部 `pointer-events:none` 不擋操作）**：考卷頁 12 處（E1 抬頭右下動態小卡、E2 工具列收合鈕圓徽章、E3 統計列尾端、E4 考場提示框右側、E5–E7 三大 Part 標題前、E8 每題題號前、E9 卷首標題右側 ≥641px、E10 頁尾品牌前、E11 小幫手底座左上角、E12 每題中文注解前）；複習頁 13 處（R2 側欄標題前、R3 目錄選中項尾端、R4 主題卡中文副標前、R5 區塊標題前、R6 英文解答卡右上、R7 中文注解框右下、R8 含表格區塊右上、R9 模擬器標題列左側、R10 陷阱框右上、R11 完成狀態文字前、R12「下一個主題」鈕後、R13 概念演練題號前、R14 Banker 考題框前）。其中動態貼圖 5 處（E1、E2、E5、R3、R9），連同既有側欄探頭、完成搖擺、小幫手共 8 個動態位置；其餘為靜態貼圖。貼圖皆為金框小卡、白底或深底貼紙。
  - **複習頁深色酒紅主題**：13 題 Topic Review 全部改為深色（底 `#120814`、字 `#F4E9EC`、金 `#F5C451`、桃紅 `#FF5C8A`、薄荷 `#3FE0D0`），側欄目錄、主題卡、深色表格、解答卡／中文注解框、隨堂練習（Concept Drill、Banker 題）與全部互動模擬器（Banker、Address Translation、EAT、Working-Set、RSA、頁面置換）按鈕與訊息一體套用；列印時自動還原成白底淺色卡片。
  - 考場提示框左側有女神臉部特寫圓形頭像、「③ 必背」標籤前有同款小臉徽章；頂欄品牌前有社群圖示小圓標；頁尾右側有小膠囊徽章。
  - 考卷卷首標題左側有英文直幅封面小圖（傾斜擺放、金框粉光，標題保持置中；≤640px 隱藏）。頂欄加素色漸層紋理底。
  - 主題模式（Topic Review）左側欄標題右下角有 Q 版女神定時探頭滑入動畫（白底貼齊白卡，不遮文字）；主題標題右側有英文頁首橫幅（左緣漸淡，≥701px 顯示）；桌面寬度（≥901px）時左側欄底部另有一張盒繪卡，目錄區改為在側欄內捲動、側欄標題與盒繪固定不動。系統開啟「減少動態」時探頭動畫與搖擺貼紙隱藏。
  - 列印時與系統開啟「減少動態（prefers-reduced-motion）」時，小幫手與光暈動畫自動停用／隱藏；列印時新增的封面小圖、主題橫幅、側欄盒繪、完成貼紙、全部 25 處貼圖一律隱藏並還原標題內距，複習頁還原淺色；系統開啟「減少動態」時 5 個動態貼圖（E1、E2、E5、R3、R9）與側欄探頭動畫隱藏、側欄標題還原留白；手機寬度（≤600px）時小幫手縮小為 68px，E1／E3／E4／R4–R8／R10／R12 共 10 處易擠壓的貼圖隱藏並還原內距，R9 縮為 30px、E2 縮為 18px，其餘新裝飾依上述斷點自動收起。
  - 動態元素只透過 CSS 與獨立的觀察器腳本運作，不改動題目、詳解或模擬器本身的邏輯。
- 作答狀態、待複習旗標存在瀏覽器 `localStorage`（鍵 `osFinalSprint_v1`），不上傳。

## 本機重新產生

主題 CSS 原稿在 `notes/_source/theme.css`，小幫手腳本在 `notes/_source/theme_motion.js`，要內嵌的原始圖在 `notes/_source/theme_src/`（14 個動態 WebP：`anim_mascot_clip05.webp`、`anim_buddy_idle_workshop.webp`、`anim_buddy_ok_tenor01.webp`、`anim_buddy_no_tenor03.webp`、`anim_buddy_spit_clip04.webp`、`anim_slide_tenor04.webp`、`anim_buddy_dance_tenor02.webp`、`anim_buddy_quiz_clip02.webp`、`anim_buddy_melt_tenor06.webp`、`anim_done_sway_tenor05.webp`、`anim_st_q2.webp`、`anim_st_q23.webp`、`anim_st_q17.webp`、`anim_st_q22.webp`；靜態圖直接讀 `theme_assets/`，含 10 張 `web_2026-12-21/st_*.webp` 貼圖；動態檔的重新產生指令寫在 `build_theme.py` 的 `ANIM` 註解裡）。`notes/_source/build_theme.py` 會把靜態圖縮圖轉成 WebP、把動態 WebP 原樣內嵌成 base64，寫進 HTML 的 `/*THEME_IMG_START*/ … /*THEME_CSS_END*/` 區段與 `<script id="epThemeMotion">…</script>`（`/*THEME_JS_START*/ … /*THEME_JS_END*/`）區段，並**同時**更新 `games/final_sprint.html` 與 `_ghpages_lab/final_sprint.html` 兩個檔案（重複執行結果相同）：

```bash
python notes/_source/build_theme.py
```

實驗室首頁 `index.html` 走另一支同樣冪等的腳本：原稿在 `notes/_source/lab_theme.css` 與 `notes/_source/lab_motion.js`（動態小幫手沿用 `theme_src/anim_buddy_spit_clip04.webp`），寫進 `/*LAB_THEME_START*/ … /*LAB_THEME_END*/`、`<link id="labFavicon">` 與 `<script id="labMotion">…</script>`（`/*LAB_JS_START*/ … /*LAB_JS_END*/`）區段：

```bash
python notes/_source/build_lab_theme.py
```

執行完直接提交 `_ghpages_lab/final_sprint.html` 與 `_ghpages_lab/index.html` 即可，不需要手動複製。
