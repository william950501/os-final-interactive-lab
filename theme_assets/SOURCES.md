# 酒鬼女神的酒詭（PUKEY GODDESS SHOT TRICK）主題素材包 — 來源與檢驗報告

本資料夾（`theme_assets/`）把「酒鬼女神的酒詭／Drunken Goddess Reflux」主題目前找得到、下載得到的素材
集中放在一起，供使用者檢查後再決定要內嵌哪些到 `games/final_sprint.html`。

> **2026-12-21 套用進度**：本報告產生時（§1–§8 的統計與 §9 的舊槽位表）兩份 `final_sprint.html` 仍是 1,013,806 bytes。
> 之後已分三批套用：第一批（7 個槽位＋4 個動態元素）、第二批「精簡（推薦）」素材包（final_sprint 加 S6、S4、`clip_04` 吐臉、
> `tenor_04` 頁籤滑入；實驗室首頁 `_ghpages_lab/index.html` 加 hero 橫幅、封面、頁尾標誌、小圖標與角落小幫手），
> 以及第三批「final_sprint 加碼」（只改 final_sprint，不動實驗室首頁）：考卷封面小圖 `hero_capsule_2x`、複習頁主題橫幅 `header_2x`、
> 側欄盒繪 `library_capsule_2x`、頂欄紋理 `page_bg_v6`，小幫手新增三種心情（`tenor_02` 乾杯跳舞、`clip_02` 三杯選一杯、`tenor_06` 燒腦融化），
> 複習頁完成鈕旁加 `tenor_05` 完成搖擺貼紙；`clip_05` 吉祥物再壓縮為 380 寬 q48（210,492 bytes）。
> 第四批「Q 版女神貼圖槽位」（2026-12-21 晚間，只改 final_sprint，不動實驗室首頁）：新增 10 張靜態貼圖與 4 張動態貼圖
> （Tenor 搜尋下載，來源見 §16），配置 25 個貼圖槽位（考卷 E1–E12、複習頁 R2–R14，另把既有側欄探頭與完成搖擺加框）；
> 複習頁（13 題 Topic Review）改為深色酒紅主題；考卷篩選工具列改為可折疊（預設展開，狀態記在 localStorage
> 鍵 `osFinalSprint_epBarCollapsed_v1`）。
> 第五批「e-hentai 畫集素材」（2026-12-22，只改 final_sprint，不動實驗室首頁）：新增 8 張靜態素材與 10 張動態 WebP
> （e-hentai 畫集《[Alliance Arts, WHO YOU] Drunken Goddess Reflux - DIGITAL ARTWORKS》p1–p242，來源見 §17），
> 配置考卷 E13–E21、複習頁 R15–R22 共 17 個新槽位（R21 覆蓋既有 R5 小貼圖），並新增「休息區 Artbook」畫廊
> （頂欄按鈕＋左下浮動鈕，開啟後可看全部 242 張素材，含 73 張動態 WebP；圖檔放 `theme_assets/artbook_web/`，不內嵌）。
> 目前大小：`games/final_sprint.html` 與 `_ghpages_lab/final_sprint.html` 皆 2,977,911 bytes（兩份位元組相同），
> `_ghpages_lab/index.html` 582,693 bytes（第四、五批未動）。實際內嵌素材清單與尺寸見 `_ghpages_lab/README.md`；重建方式見本檔 §15。

- Steam App ID：4150720（Store 頁：https://store.steampowered.com/app/4150720/ ）
- 官方商店資料名稱：酒鬼女神的酒诡（簡中）／PUKEY GODDESS SHOT TRICK（英文頁）
- 商店資料最後更新欄位 last_modified：1797536596
- 報告產生日期：2026-12-21
- 用途聲明：僅供個人自用複習、不分享、不商用。素材版權屬原開發者與各上傳者；若權利人要求，立即刪除。

## 1. 一眼看懂

- 來源原始檔（manifest 的 `official`）：**70 檔、26.85 MB**
- 本地轉檔（manifest 的 `derived`）：**34 檔、34.32 MB**
- 後設資料、快照、腳本與預覽圖（manifest 的 `meta`）：22 檔、4.80 MB
- 來源檢驗：official entries: 70   OK(byte-identical): 70   DIFF: 0   ERROR: 0

| 分組 | 檔數 | 大小 |
|---|---|---|
| background | 2 | 836 KB |
| capsules | 13 | 1.78 MB |
| clips | 18 | 17.03 MB |
| clips_posters | 11 | 328 KB |
| community | 1 | 1 KB |
| header | 4 | 512 KB |
| library | 6 | 2.03 MB |
| screenshots | 7 | 2.07 MB |
| tenor | 6 | 1.85 MB |
| web | 1 | 21 KB |
| workshop | 1 | 447 KB |

資料夾地圖：

```
theme_assets/
├─ _preview/      檢查用：preview.html（本機畫廊）＋ 01–08 號縮圖總表 JPG
├─ _meta/         manifest.json、urls.tsv、verify_report.txt、API 快照、產生腳本
├─ screenshots/   官方商店截圖 7 張（1920x1080）
├─ capsules/      官方膠囊圖：英文版、簡中版、Hero 直式
├─ header/        官方頁首圖 460x215 與 2x 版（英文／簡中）
├─ background/    商店頁背景 page_bg_raw.jpg 與 page_bg_v6.jpg
├─ library/       收藏庫主視覺與直式膠囊（英文／簡中）
├─ community/     社群圖示 32x32
├─ clips/         商店頁循環短片 9 支 × (webm + mp4)
├─ clips_posters/ 官方 AVIF 海報格 9 張 ＋ 轉出的 JPG 海報格 9 張 ＋ 預告片縮圖 2 張
├─ gifs/          由 clips 轉出的 GIF 與動態 WebP 各 9 個（本地轉檔）
├─ tenor/         使用者提供的 Tenor GIF 6 個（原檔）
├─ tenor/webp/    上述 GIF 的無損動態 WebP 6 個（本地轉檔）
├─ workshop/      Steam Workshop 3855712186 預覽 GIF 與其動態 WebP
├─ web/           使用者提供的 dvg.cn 靜態 WebP 1 張
└─ SOURCES.md     本文件
```

## 2. 先看哪裡（建議檢查順序）

1. `_preview/preview.html`：用瀏覽器直接雙擊開啟，可看所有圖片、短片、GIF 與槽位建議。
2. `_preview/01_screenshots.jpg` 到 `08_workshop_dvg.jpg`：八張總表圖，不必開網頁也能快速掃過。
3. `_meta/urls.tsv`：一行一個原始檔，含遠端 URL 與 sha256 前 16 碼。
4. `_meta/manifest.json`：完整機讀清單（含每個檔案 bytes、完整 sha256、尺寸、來源欄位）。
5. `_meta/verify_report.txt`：逐檔重新下載比對的結果。

## 3. 檢驗結果

`_meta/verify_sources.py` 會把 `manifest.json` 裡每個來源 URL 重新下載一次，逐位元組算 sha256，
再與本機檔案比對。2026-12-21 執行的結果：

```
official entries: 70   OK(byte-identical): 70   DIFF: 0   ERROR: 0
```

這代表 62 個 Steam CDN 檔案、6 個 Tenor GIF、Workshop 預覽 GIF、dvg.cn WebP 全部與遠端來源一致，
沒有被中途改檔或轉檔。`derived/` 內的檔案不在比對範圍，因為它們是本地用 ffmpeg／PIL 從來源檔轉出來的。

## 4. 圖片素材（來源原始檔，依分組）

### 4.1 官方商店截圖（1920x1080）

| 檔案 | 尺寸 | 大小 | sha256(前12) | 圖上文字 | 說明 |
|---|---|---|---|---|---|
| `screenshots/screenshot_01_1920x1080.jpg` | 1920x1080 | 347 KB | aa6602969259 | 少量簡中 UI 字（右側面板） | 女神手持粉紅酒瓶＋伸手戲劇性構圖（商店輪播第 1 張） |
| `screenshots/screenshot_02_1920x1080.jpg` | 1920x1080 | 376 KB | 8c99bbdca8ed | 簡中 UI 字（卡牌與按鈕） | 遊戲畫面：卡牌 UI（簡中文字） |
| `screenshots/screenshot_03_1920x1080.jpg` | 1920x1080 | 374 KB | 9243cb58aae6 | 簡中 UI 字（卡牌說明） | 遊戲畫面：深色卡框卡牌 |
| `screenshots/screenshot_04_1920x1080.jpg` | 1920x1080 | 342 KB | c7c5693de2b6 | 簡中 UI 字（對話框） | 女神傾身＋對話框 |
| `screenshots/screenshot_05_1920x1080.jpg` | 1920x1080 | 308 KB | 785d87248d6e | 無文字 | 女神趴桌嘟嘴（mascot 候選） |
| `screenshots/screenshot_06_1920x1080.jpg` | 1920x1080 | 218 KB | 8ca8d8d7d0f3 | 無文字 | 暗色房間與鏡子 |
| `screenshots/screenshot_07_1920x1080.jpg` | 1920x1080 | 154 KB | 14d7cce0f230 | 無文字 | 暗紅走廊場景 |

### 4.2 官方膠囊圖 Capsules

| 檔案 | 尺寸 | 大小 | sha256(前12) | 圖上文字 | 說明 |
|---|---|---|---|---|---|
| `capsules/small_capsule_231x87_schinese.jpg` | 231x87 | 15 KB | 9726e559f72d | 簡中文字 | 小膠囊 231x87（中文標題，= 舊 capsule_231_zh.jpg） |
| `capsules/small_capsule_184x69_schinese.jpg` | 184x69 | 10 KB | 2c539733444a | 簡中文字 | 小膠囊 184x69（中文標題） |
| `capsules/main_capsule_616x353.jpg` | 616x353 | 120 KB | 2dc7ea60d074 | 英文 | 主膠囊圖 616x353（英文標題） |
| `capsules/main_capsule_616x353_2x.jpg` | 1232x706 | 364 KB | 020a47e22d68 | 英文 | 主膠囊圖 2x 1232x706（英文標題） |
| `capsules/small_capsule_231x87.jpg` | 231x87 | 15 KB | 5b5512e3abf9 | 英文 | 小膠囊 231x87（英文） |
| `capsules/small_capsule_231x87_2x.jpg` | 462x174 | 49 KB | 71b926d63fd1 | 英文 | 小膠囊 2x 462x174（英文） |
| `capsules/hero_capsule.jpg` | 374x448 | 88 KB | d35aca3215df | 英文 | Hero 直式膠囊 374x448（英文） |
| `capsules/hero_capsule_2x.jpg` | 748x896 | 275 KB | fd5668797754 | 英文 | Hero 直式膠囊 2x 748x896（英文） |
| `capsules/main_capsule_616x353_schinese.jpg` | 616x353 | 120 KB | 6b29ae4046ae | 簡中文字 | 主膠囊圖 616x353（中文標題，= 舊 capsule_616_zh.jpg） |
| `capsules/main_capsule_616x353_schinese_2x.jpg` | 1232x706 | 362 KB | 4ce30be579ae | 簡中文字 | 主膠囊圖 2x 1232x706（中文標題，最高清 LOGO） |
| `capsules/small_capsule_231x87_schinese_2x.jpg` | 462x174 | 48 KB | 41e3af009bd7 | 簡中文字 | 小膠囊 2x 462x174（中文標題） |
| `capsules/hero_capsule_schinese.jpg` | 374x448 | 87 KB | 4d0ec86e8eac | 簡中文字 | Hero 直式膠囊 374x448（中文標題） |
| `capsules/hero_capsule_schinese_2x.jpg` | 748x896 | 269 KB | ae76bd543248 | 簡中文字 | Hero 直式膠囊 2x 748x896（中文標題） |

### 4.3 官方頁首圖 Header

| 檔案 | 尺寸 | 大小 | sha256(前12) | 圖上文字 | 說明 |
|---|---|---|---|---|---|
| `header/header_schinese.jpg` | 460x215 | 63 KB | eec7b56d65d0 | 簡中文字 | 頁首 460x215（簡中標題，= 舊 header_zh.jpg） |
| `header/header.jpg` | 460x215 | 63 KB | 465f672c5fd1 | 英文 | 頁首 460x215（英文） |
| `header/header_2x.jpg` | 920x430 | 192 KB | 45db1b16a467 | 英文 | 頁首 2x 920x430（英文） |
| `header/header_schinese_2x.jpg` | 920x430 | 194 KB | 4c684b7419d1 | 簡中文字 | 頁首 2x 920x430（中文標題） |

### 4.4 商店頁背景

| 檔案 | 尺寸 | 大小 | sha256(前12) | 圖上文字 | 說明 |
|---|---|---|---|---|---|
| `background/page_bg_raw.jpg` | 1438x810 | 707 KB | 7928e0ac8e87 | 無文字 | 商店頁背景原圖 1438x810（= 舊 bg_page.jpg / community.jpg） |
| `background/page_bg_v6.jpg` | 1438x810 | 129 KB | 45b14e3af642 | 無文字 | 商店頁背景 page_bg_v6（素色藍漸層） |

### 4.5 收藏庫素材

| 檔案 | 尺寸 | 大小 | sha256(前12) | 圖上文字 | 說明 |
|---|---|---|---|---|---|
| `library/library_capsule.jpg` | 300x450 | 70 KB | fde39718e299 | 英文 | 收藏庫直式膠囊 300x450（英文） |
| `library/library_capsule_2x.jpg` | 600x900 | 216 KB | 0699a847d7d9 | 英文 | 收藏庫直式膠囊 2x 600x900（英文） |
| `library/library_hero.jpg` | 1920x620 | 396 KB | 9131922b1e7e | 無文字 | 收藏庫主視覺 1920x620（無文字） |
| `library/library_hero_2x.jpg` | 3840x1240 | 1.10 MB | 0c9623565f4b | 無文字 | 收藏庫主視覺 2x 3840x1240（無文字，全包最大圖） |
| `library/library_capsule_schinese.jpg` | 300x450 | 67 KB | 8eba9e0c748b | 簡中文字 | 收藏庫直式膠囊 300x450（中文標題） |
| `library/library_capsule_schinese_2x.jpg` | 600x900 | 206 KB | 14a1028a7387 | 簡中文字 | 收藏庫直式膠囊 2x 600x900（中文標題） |

### 4.6 社群圖示

| 檔案 | 尺寸 | 大小 | sha256(前12) | 圖上文字 | 說明 |
|---|---|---|---|---|---|
| `community/community_icon.jpg` | 32x32 | 1 KB | 5dccb0ef3f20 | 無文字 | 社群圖示 32x32（原圖即 32x32） |

所有 Steam 原圖的 URL 規則：`https://shared.akamai.steamstatic.com/store_item_assets/` 加上
API 回傳的 `asset_url_format`（把 `${FILENAME}` 換成對應欄位）。逐檔完整 URL 見 `_meta/urls.tsv`。

## 5. 循環短片 clips 與其轉檔

商店頁的 `<video>` 素材共 9 支（600x338、無聲、無限循環）。每支有 webm（VP9）與 mp4（H.264）兩種官方格式，
外加一張官方 AVIF 海報格。本地再轉出 GIF（12 fps、520 寬、128 色調色盤）與動態 WebP（520 寬、q=55），
以及把 AVIF 轉成 JPG 海報格（部分舊瀏覽器不支援 AVIF）。

| 編號 | 短片內文字 | 官方 webm | 官方 mp4 | 官方 AVIF 海報 | 本地 GIF | 本地動態 WebP | 本地 JPG 海報 | 說明 |
|---|---|---|---|---|---|---|---|---|
| clip_01 | 簡中文字 | 1.58 MB | 2.07 MB | 20 KB | 4.84 MB | 1.05 MB | 50 KB | 5.90s 10fps webm；Bacchus 宣傳 PV，簡中字幕（「与你爱到想杀了你的恶魔一起…」） |
| clip_02 | 無文字 | 691 KB | 733 KB | 16 KB | 2.85 MB | 549 KB | 38 KB | 4.85s 20fps webm；遊戲畫面：女神在 3 個酒杯後面，無文字 |
| clip_03 | 簡中文字 | 533 KB | 590 KB | 25 KB | 1.98 MB | 409 KB | 55 KB | 3.40s 20fps webm；Scandal Trick 卡牌演出，卡面簡中文字 |
| clip_04 | 無文字 | 300 KB | 349 KB | 17 KB | 1.34 MB | 287 KB | 39 KB | 3.25s 20fps webm；女神吐出粉紅液體，無文字 |
| clip_05 | 無文字 | 467 KB | 507 KB | 22 KB | 1.89 MB | 357 KB | 49 KB | 3.25s 20fps webm；女神喝酒，無文字 |
| clip_06 | 英文 | 1.52 MB | 2.00 MB | 21 KB | 4.79 MB | 1021 KB | 52 KB | 5.90s 10fps webm；Bacchus 宣傳 PV，英文字幕（A demon who loves you to death.） |
| clip_07 | 英文 | 524 KB | 555 KB | 28 KB | 2.03 MB | 440 KB | 59 KB | 3.40s 20fps webm；Scandal Trick 卡牌演出，英文卡面（Drunken Deduction / Reduces intoxication by 3） |
| clip_08 | 日文 | 1.54 MB | 2.07 MB | 19 KB | 4.66 MB | 1014 KB | 50 KB | 5.90s 10fps webm；Bacchus 宣傳 PV，日文字幕 |
| clip_09 | 日文 | 554 KB | 601 KB | 28 KB | 2.03 MB | 586 KB | 59 KB | 3.55s 20fps webm；Scandal Trick 卡牌演出，日文卡面 |

各支短片的 extras 金鑰與雜湊（`https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4150720/extras/<hash>.<ext>?t=1797536596`）：

| 編號 | extras 金鑰 | 語言欄 | 規格 |
|---|---|---|---|
| clip_01 | `extras/01_bacchus_sc` | schinese | 5.90s 10fps webm |
| clip_02 | `extras/02_3つのグラス_ww` | none | 4.85s 20fps webm |
| clip_03 | `extras/03_醜聞トリック_sc` | schinese | 3.40s 20fps webm |
| clip_04 | `extras/04.ファムが吐く_ww` | none | 3.25s 20fps webm |
| clip_05 | `extras/05_ファム_ww` | none | 3.25s 20fps webm |
| clip_06 | `extras/01_bacchus` | english | 5.90s 10fps webm |
| clip_07 | `extras/03_醜聞トリック` | english | 3.40s 20fps webm |
| clip_08 | `extras/01_bacchus_jp` | japanese | 5.90s 10fps webm |
| clip_09 | `extras/03_醜聞トリック_jp` | japanese | 3.55s 20fps webm |

## 6. 使用者提供的 Tenor GIF（原檔 ＋ 無損動態 WebP）

| GIF 原檔 | 尺寸 | GIF 大小 | 無損 WebP 大小 | sha256(前12) | 來源 URL | 說明 |
|---|---|---|---|---|---|---|
| `tenor/tenor_01_pukey-goddess-shot-trick.gif` | 320x320 | 220 KB | 171 KB | fb63b6cb65b1 | https://media1.tenor.com/m/m0JrsJ4ZQXIAAAAC/pukey-goddess-shot-trick-femme-soule.gif | Q 版女神跳舞（深底），320x320 |
| `tenor/tenor_02_pukey-goddess-shot-trick.gif` | 498x472 | 697 KB | 577 KB | f3070065dc51 | https://media1.tenor.com/m/5kav0ZmVHP8AAAAC/pukey-goddess-shot-trick-femme-soule.gif | 女神張臂（粉紅酒櫃背景），498x472 |
| `tenor/tenor_03_drunken-goddess-reflux.gif` | 498x302 | 115 KB | 93 KB | 662b5013e9cf | https://media1.tenor.com/m/ZnnA8VVbFmIAAAAC/drunken-goddess-reflux-femme-soule.gif | 女神震驚臉 3 格動圖（白底），498x302 |
| `tenor/tenor_04_femme-soule-sliding.gif` | 300x256 | 238 KB | 208 KB | 276522d3e3f7 | https://media1.tenor.com/m/SA5C6HGt29oAAAAC/femme-soule-sliding.gif | 女神從右下滑入（白底），300x256，76 格 |
| `tenor/tenor_05_02-zero-two.gif` | 400x399 | 298 KB | 243 KB | 70ff0b01d606 | https://media1.tenor.com/m/Shqf9rGqznAAAAAC/02-zero-two.gif | Q 版女神閉眼冒汗（白底），400x399 |
| `tenor/tenor_06_drunken-goddess.gif` | 498x498 | 323 KB | 244 KB | 29cf10c975f6 | https://media1.tenor.com/m/l0IEbcA3vLwAAAAC/drunken-goddess-reflux-drunken-goddess.gif | 女神旋轉跌落（黑底），498x498 |

Tenor GIF 是使用者直接給的媒體連結，原檔未經轉檔（保留調色盤與 0 延遲影格）。
動態 WebP 是本地用 ffmpeg `libwebp_anim -lossless 1 -compression_level 6 -loop 0` 轉出，畫質無損、檔案較小，
但部分看圖軟體不支援動態 WebP；瀏覽器（Chrome／Edge／Firefox／Safari 16+）皆可播放。

## 7. Workshop 預覽 GIF 與 dvg.cn 圖片

### 7.1 Steam Workshop 3855712186

- 檔案：`workshop/workshop_3855712186_preview.gif`（256x256、447 KB、sha256 前 12 碼 `d45c9b2830d5`）
- 本地轉檔：`workshop/workshop_3855712186_preview.webp`（370 KB、無損動態 WebP）
- 來源 URL：https://images.steamusercontent.com/ugc/18366666763469947258/BD6128B3D965781E22213B8BBCBD81F7566CEAEA/?imw=1920&imh=1080&ima=fit&impolicy=Letterbox&imcolor=%23000000&letterbox=false
- 內容：Q 版女神雙手比指、星空放射背景、底部播放器條與 ∞ 符號；256x256、23 格、2.76 秒、無限循環。
- 這是什麼：Steam 工作坊物品 3855712186，掛在 Wallpaper Engine（App ID 431960）底下，
  由工作坊作者 SKYLORD 製作的第三方互動桌布，**不是**《酒鬼女神的酒詭》官方素材。
  頁面資訊：45.742 MB、張貼於 12 月 13 日、更新於 12 月 20 日、標籤 Audio responsive / Customizable / Type: Web，
  說明文字「How many Femmes can you fit on one desktop?」。
- 只取得預覽 GIF：工作坊本體是 Wallpaper Engine 專用封包，需透過 Steam 用戶端訂閱下載，無法用一般 HTTP 取得，
  本次**沒有**下載本體。
- 頁面快照：`_meta/workshop_3855712186_page.html`（97,347 bytes，抓取當時的公開頁面 HTML，供離線核對）。
- 頁面網址：https://steamcommunity.com/sharedfiles/filedetails/?id=3855712186

### 7.2 dvg.cn WebP

- 檔案：`web/dvg_ax7kbw880hhfcove_800x450.webp`（800x450、21 KB、靜態、sha256 前 12 碼 `8091b42877fa`）
- 來源 URL：https://source2025.dvg.cn/ximg/20261017/ax7kbw880hhfcove.webp
- 內容：粉紅頭髮女神的臉部特寫，一隻黑眼帶白色「+」、一隻紅眼，雙頰泛紅；800x450 橫圖，無文字。
- 出處是 dvg.cn 的圖片路徑（20261017 目錄），屬於第三方轉載／二次創作，不是官方商店素材。
- 本機只用 PIL 讀取尺寸與格式；驗證腳本已確認遠端檔案與本機 sha256 一致。

### 7.3 Sigstick 貼圖包：未取得

使用者提供的網址 https://www.sigstick.com/pack/hXHROhEMeNE3QcHB5KZ4 （酒鬼女神 手…）
在本次環境中**完全無法存取**，因此沒有任何檔案進包。實際測試：

| 嘗試 | 結果 |
|---|---|
| `curl` 直接抓 www.sigstick.com 與該 pack 頁 | HTTP 403（Cloudflare 託管驗證頁） |
| WebFetch、r.jina.ai 代理、translate.goog 代理 | 403 |
| 無頭 Chrome（chrome-devtools）開頁 | 卡在「正在執行安全驗證」，等不到內容 |
| Playwright 開頁 | HTTP 403 |
| Wayback Machine 快照 | 沒有庫存快照（CDX 查詢回空） |
| `cdn.sigstick.com` | 網域無法解析 |
| `sigstick.b-cdn.net` | BunnyCDN 回「Domain suspended or not configured」 |
| `api.sigstick.com` 根路徑 | 一度回 Express 404（`Cannot GET /`），代表 API 主機存在 |
| `api.sigstick.com` 常見路徑（`/packs`、`/api/v1/packs/<id>`、`/stickers` 等 40 餘條） | 全部 HTTP 403，Cloudflare 擋下 |

結論：這是 Cloudflare 對自動化工具的封鎖，不是網址失效。可行的替代做法是使用者用自己的瀏覽器打開該頁，
把頁面另存成 HTML（或把貼圖檔案直接下載到 `theme_assets/` 內）再交給本機處理；本次不繞過驗證。

## 8. 新舊素材差異（舊 `notes/_source/theme_src/` 對照）

舊的 `theme_src/` 12 個檔案全部是本次官方素材的子集，sha256 完全相同：

| 舊檔（theme_src/） | 對應新檔（theme_assets/） | 備註 |
|---|---|---|
| bg_page.jpg | background/page_bg_raw.jpg | 相同 |
| community.jpg | background/page_bg_raw.jpg | 與 bg_page.jpg 同一張，只是舊檔名不同 |
| capsule_231_zh.jpg | capsules/small_capsule_231x87_schinese.jpg | 相同 |
| capsule_616_zh.jpg | capsules/main_capsule_616x353_schinese.jpg | 相同 |
| header_zh.jpg | header/header_schinese.jpg | 相同 |
| header_en.jpg | header/header_schinese.jpg | 舊檔名寫 en，內容其實也是簡中版（與 header_zh.jpg 位元組相同） |
| ss1.jpg | screenshots/screenshot_01_1920x1080.jpg | 相同 |
| ss2.jpg | screenshots/screenshot_02_1920x1080.jpg | 相同 |
| ss3.jpg | screenshots/screenshot_03_1920x1080.jpg | 相同 |
| ss4.jpg | screenshots/screenshot_04_1920x1080.jpg | 相同 |
| ss5.jpg | screenshots/screenshot_05_1920x1080.jpg | 相同 |
| ss6.jpg | screenshots/screenshot_06_1920x1080.jpg | 相同 |
| ss7.jpg | screenshots/screenshot_07_1920x1080.jpg | 相同 |

本次新增而舊包沒有的：英文版頁首與膠囊圖（含 2x）、Hero 直式膠囊、收藏庫主視覺 3840x1240、
page_bg_v6、9 支循環短片與其 GIF／動態 WebP、2 張預告片縮圖、6 個 Tenor GIF、Workshop 預覽、dvg.cn 圖片。

## 9. 主題 7 槽位對照與升級建議

> **2026-12-21 已套用**：下面表格是升級前的舊狀態（保留供對照）。新的 7 個槽位與 4 個動態元素已依建議寫進 `games/final_sprint.html` 與 `_ghpages_lab/final_sprint.html`，實際內嵌素材、尺寸與說明見 `_ghpages_lab/README.md`「素材來源與使用聲明」表。本節其餘內容（含 §10、§11 的素材清單與大小預算）仍為當時的評估紀錄。
>
> **第二批「精簡（推薦）」已套用（2026-12-21）**：
>
> - `final_sprint.html`（兩份同步）：S6 `web/dvg_ax7kbw880hhfcove_800x450.webp`（考場提示框小頭像 `--img-avatar`）、S4 `capsules/small_capsule_231x87_2x.jpg`（頁尾徽章 `--img-badge`）＋ `community/community_icon.jpg`（頂欄小圓標 `--img-icon`）、`gifs/clip_04.webp` 轉檔（小幫手「吐一杯」心情 `--img-buddy-spit`）、`tenor_04` 轉檔（複習頁主題側欄滑入 `--img-slide`，只放在白底 `.side-head`）。
> - `_ghpages_lab/index.html`：L1 `header/header_2x.jpg`（首頁 hero 橫幅右側 `--lab-hero`）、L2 `library/library_capsule_2x.jpg`（Final Sprint 卡片封面 `--lab-cover`）、L3 `capsules/main_capsule_616x353_2x.jpg`（頁尾標誌 `--lab-logo`）、L4 `community/community_icon.jpg`＋`small_capsule_231x87_2x.jpg`（小圖標 `--lab-icon`、`--lab-badge`，並以 community_icon 產生 favicon）、L6 `gifs/clip_04.webp` 轉檔（右下角小幫手 `--lab-buddy`）。
> - 精簡包**未包含**：S1 `library_hero_2x`、S2 `header_2x`（final_sprint 內）、S3 `hero/library_capsule_2x`、S5 `page_bg_v6`、`tenor_06`。
> - 動態轉檔規格：`notes/_source/theme_src/anim_buddy_spit_clip04.webp`（360×202、34 格、184,876 B）、`anim_slide_tenor04.webp`（220×188、58 格、107,858 B），由 `D:\AI_Env\ffmpeg\bin\ffmpeg.exe` 以 `libwebp_anim -loop 0 -q:v 60/70 -compression_level 6` 重壓。
> - final_sprint 合計 9 張靜態圖＋6 個動態 WebP，原始 1,280,652 B、base64 約 1,707,548 B，檔體 2,389,727 B。
> - 實驗室首頁合計 5 張靜態圖＋1 個 favicon PNG＋1 個動態 WebP，原始 302,927 B、base64 約 403,908 B，檔體 582,693 B。
> - 建置腳本：final_sprint 用 `notes/_source/build_theme.py`（讀 `theme.css`、`theme_motion.js`）；實驗室首頁用 `notes/_source/build_lab_theme.py`（讀 `lab_theme.css`、`lab_motion.js`）。

現行 `games/final_sprint.html` 的圖片全部內嵌為 CSS 變數（`--img-*`），由 `notes/_source/build_theme.py` 的 SPEC 產生：

| 槽位 | CSS 變數 | 使用位置與顯示方式 | 目前素材（舊 theme_src） | 目前圖上文字 |
|---|---|---|---|---|
| hero | `--img-hero` | `.ep-head-top` 頁首標題帶，min-height 250px，右置 cover，左側疊深色漸層 | `ss4.jpg`（= screenshot_04） | 含簡中 UI 小字 |
| part1 | `--img-part1` | 第一部分標題帶 `.ep-part-head`，min-height 104px，右置 cover，青色框 | `ss1.jpg`（= screenshot_01） | 含少量簡中 UI 字 |
| part2 | `--img-part2` | 第二部分標題帶，同上，粉色框 | `ss2.jpg`（= screenshot_02） | 含簡中 UI 字 |
| part3 | `--img-part3` | 第三部分標題帶，同上，紫色框 | `ss3.jpg`（= screenshot_03） | 含簡中 UI 字 |
| bg | `--img-bg` | body 全頁背景，center top cover fixed，上面疊深色漸層 | `bg_page.jpg`（= page_bg_raw） | 無文字 |
| logo | `--img-logo` | `.ep-foot-brand` 頁尾標誌，150x86 contain（手機 130x74），粉色光暈 | `capsule_616_zh.jpg`（簡中標題） | 中文標題 |
| mascot | `--img-mascot` | `.ep-empty` 空狀態插圖，右置 contain，min-height 180px | `ss5.jpg`（= screenshot_05） | 無文字 |

依「放上網頁的圖片盡量不要出現中文」規則，建議替換如下（皆為本次已下載、可直接用的檔案）：

| 槽位 | 建議素材 | 原始大小 | 理由 |
|---|---|---|---|
| hero | `library/library_hero_2x.jpg`（3840x1240） | 1.10 MB | 無文字、官方主視覺、橫幅比例最合 250px 高標題帶；若嫌大用 `library/library_hero.jpg`（1920x620，396 KB） |
| part1 | `screenshots/screenshot_05_1920x1080.jpg` 或 `library/library_hero.jpg` | 308 KB／396 KB | 無文字；screenshot_05 是女神趴桌嘟嘴，右置裁切剛好落在角色身上 |
| part2 | `screenshots/screenshot_06_1920x1080.jpg` 或 `web/dvg_ax7kbw880hhfcove_800x450.webp` | 218 KB／21 KB | 無文字；screenshot_06 是暗色房間與鏡子，粉紅框對比好 |
| part3 | `screenshots/screenshot_07_1920x1080.jpg` 或 `library/library_hero.jpg` | 154 KB／396 KB | 無文字；screenshot_07 是暗紅走廊 |
| bg | 維持 `background/page_bg_raw.jpg`，或改用 `background/page_bg_v6.jpg` | 707 KB／129 KB | 兩張都無文字；page_bg_v6 是素的藍色漸層，較不搶字 |
| logo | `capsules/main_capsule_616x353_2x.jpg`（英文標題 DRUNKEN GODDESS REFLUX） | 364 KB | 英文標題、1232x706 高解析；目前簡中版「酒鬼女神的酒诡」不符無中文規則。備選 `header/header_2x.jpg`（1920→920x430，192 KB） |
| mascot | 維持 `screenshots/screenshot_05_1920x1080.jpg`；或改動態 WebP（見下節） | 308 KB | 目前就是無文字，符合規則 |

## 10. 放上網頁的選材規則：盡量不出現中文

以下依實際檢視總表圖的結果分類（`_preview/01` 到 `08`，以及第 5 節的短片文字欄）：

**可直接放網頁（無中文）：**

| 檔案 | 尺寸 | 大小 | 圖上文字 |
|---|---|---|---|
| `screenshots/screenshot_05_1920x1080.jpg` | 1920x1080 | 308 KB | 無文字 |
| `screenshots/screenshot_06_1920x1080.jpg` | 1920x1080 | 218 KB | 無文字 |
| `screenshots/screenshot_07_1920x1080.jpg` | 1920x1080 | 154 KB | 無文字 |
| `background/page_bg_raw.jpg` | 1438x810 | 707 KB | 無文字 |
| `capsules/main_capsule_616x353.jpg` | 616x353 | 120 KB | 英文 |
| `capsules/main_capsule_616x353_2x.jpg` | 1232x706 | 364 KB | 英文 |
| `capsules/small_capsule_231x87.jpg` | 231x87 | 15 KB | 英文 |
| `capsules/small_capsule_231x87_2x.jpg` | 462x174 | 49 KB | 英文 |
| `header/header.jpg` | 460x215 | 63 KB | 英文 |
| `header/header_2x.jpg` | 920x430 | 192 KB | 英文 |
| `capsules/hero_capsule.jpg` | 374x448 | 88 KB | 英文 |
| `capsules/hero_capsule_2x.jpg` | 748x896 | 275 KB | 英文 |
| `library/library_capsule.jpg` | 300x450 | 70 KB | 英文 |
| `library/library_capsule_2x.jpg` | 600x900 | 216 KB | 英文 |
| `library/library_hero.jpg` | 1920x620 | 396 KB | 無文字 |
| `library/library_hero_2x.jpg` | 3840x1240 | 1.10 MB | 無文字 |
| `background/page_bg_v6.jpg` | 1438x810 | 129 KB | 無文字 |
| `community/community_icon.jpg` | 32x32 | 1 KB | 無文字 |
| `tenor/tenor_01_pukey-goddess-shot-trick.gif` | 320x320 | 220 KB | 無文字 |
| `tenor/tenor_02_pukey-goddess-shot-trick.gif` | 498x472 | 697 KB | 無文字 |
| `tenor/tenor_03_drunken-goddess-reflux.gif` | 498x302 | 115 KB | 無文字 |
| `tenor/tenor_04_femme-soule-sliding.gif` | 300x256 | 238 KB | 無文字 |
| `tenor/tenor_05_02-zero-two.gif` | 400x399 | 298 KB | 無文字 |
| `tenor/tenor_06_drunken-goddess.gif` | 498x498 | 323 KB | 無文字 |
| `workshop/workshop_3855712186_preview.gif` | 256x256 | 447 KB | 無文字（僅 ∞ 符號） |
| `web/dvg_ax7kbw880hhfcove_800x450.webp` | 800x450 | 21 KB | 無文字 |

**短片（clips）可直接用：**

- `clip_02`（3 個酒杯，無文字）、`clip_04`（女神吐出粉紅液體，無文字）、`clip_05`（女神喝酒，無文字）：完全無文字。
- `clip_06`（Bacchus 宣傳 PV 英文字幕）、`clip_07`（卡牌演出英文卡面）：只有英文。
- 動態檔用 `gifs/clip_02.webp`（549 KB）、`gifs/clip_04.webp`（287 KB）、`gifs/clip_05.webp`（357 KB）最省；
  `clip_02`、`clip_04`、`clip_05` 的放大版（含 mp4）在 `clips/`。

**含中文，放網頁時避開：**

- 截圖：`screenshot_01`（少量簡中 UI）、`screenshot_02`、`screenshot_03`、`screenshot_04`。
- 膠囊／頁首／收藏庫：所有 `*_schinese*.jpg`、`small_capsule_184x69_schinese.jpg`、`library_capsule_schinese*.jpg`。
  舊主題的 logo 槽用的正是這批簡中標題圖，所以要換。
- 短片：`clip_01`（簡中字幕 PV）、`clip_03`（簡中卡面）。
- 預告片縮圖：`trailer_thumb_01`、`trailer_thumb_02`（中文文字卡）。
- 由上述檔案轉出的 GIF／動態 WebP／JPG 海報格亦同（`gifs/clip_01.*`、`gifs/clip_03.*`、`clips_posters/clip_01.poster.*`、`clips_posters/clip_03.poster.*`）。

**非中文但含日文（規則未禁止，但視覺上易誤認成中文，建議避開）：**

- `clip_08`、`clip_09`（日文 PV／日文卡面）及其轉檔。

> **2026-12-21 使用者裁決**：網頁用圖以不出現中文為原則；日文現在**允許**（若素材不夠放，也可再上網找圖或動圖）。
> 目前內嵌的素材仍全部無中文、也無日文，上述避開清單只是評估紀錄。本節清單中已實際內嵌的檔案：
> `screenshots/screenshot_05–07`、`page_bg_raw.jpg`、`page_bg_v6.jpg`、`library_hero_2x.jpg`、`main_capsule_616x353_2x.jpg`、`small_capsule_231x87_2x.jpg`、
> `community_icon.jpg`、`header_2x.jpg`、`hero_capsule_2x.jpg`、`library_capsule_2x.jpg`、`dvg_ax7kbw880hhfcove_800x450.webp`、
> `tenor_01`、`tenor_02`、`tenor_03`、`tenor_04`、`tenor_05`、`tenor_06`、`gifs/clip_02.webp`、`gifs/clip_04.webp`、`gifs/clip_05.webp`、
> `workshop_3855712186_preview.webp`（以上 final_sprint，2026-12-21 第三批加碼後）；
> `header_2x.jpg`、`library_capsule_2x.jpg`、`main_capsule_616x353_2x.jpg`、`community_icon.jpg`、`small_capsule_231x87_2x.jpg`、`gifs/clip_04.webp`（實驗室首頁）。
> 其餘仍為候補，未內嵌。

**Tenor、Workshop、dvg 素材：** 全部沒有中文字，可直接用（Tenor 為使用者提供；Workshop 預覽僅 ∞ 符號）。

## 11. 若要把動態素材內嵌進單檔 HTML 的大小預算

`games/final_sprint.html` 目前 1,013,806 bytes（約 0.97 MiB）。內嵌成 base64 data URI 會膨脹約 33%：

| 檔案 | 原始大小 | base64 後約 | 用途 |
|---|---|---|---|
| `web/dvg_ax7kbw880hhfcove_800x450.webp` | 21 KB | 約 27 KB | 靜態特寫，可當小徽章或提示卡插圖 |
| `tenor/webp/tenor_03_drunken-goddess-reflux.webp` | 93 KB | 約 124 KB | 震驚臉，白底 3 格，最小動態 GIF 替代 |
| `tenor/webp/tenor_01_pukey-goddess-shot-trick.webp` | 171 KB | 約 228 KB | Q 版跳舞，深底 |
| `tenor/webp/tenor_04_femme-soule-sliding.webp` | 208 KB | 約 277 KB | 從右下滑入，白底 |
| `tenor/webp/tenor_05_02-zero-two.webp` | 243 KB | 約 324 KB | Q 版閉眼冒汗，白底 |
| `tenor/webp/tenor_06_drunken-goddess.webp` | 244 KB | 約 326 KB | 旋轉跌落，黑底 |
| `workshop/workshop_3855712186_preview.webp` | 370 KB | 約 493 KB | 星空底 Q 版雙手比指，Workshop 預覽 |
| `tenor/webp/tenor_02_pukey-goddess-shot-trick.webp` | 577 KB | 約 770 KB | 張臂粉紅酒櫃背景，最大 |
| `gifs/clip_04.webp` | 287 KB | 約 383 KB | 無文字短片轉檔，最小 |
| `gifs/clip_05.webp` | 357 KB | 約 476 KB | 無文字短片轉檔 |
| `gifs/clip_02.webp` | 549 KB | 約 731 KB | 無文字短片轉檔 |
| `gifs/clip_06.webp` | 1021 KB | 約 1.33 MB | 英文字幕 PV 轉檔（約 1 MB） |
| `library/library_hero.jpg` | 396 KB | 約 529 KB | 靜態主視覺，hero 候選（非動態） |
| `capsules/main_capsule_616x353_2x.jpg` | 364 KB | 約 486 KB | 英文標題 logo 候選（非動態） |

經驗值：單檔 HTML 若從 1.0 MB 加到 2.5 MB 以內，本機雙擊開啟仍然很快；超過 4 MB 時首次載入與 GitHub Pages 傳輸會明顯變慢。
純用動態 WebP 而非 GIF 可省下數倍體積（例：clip_04 GIF 1.34 MB vs WebP 287 KB）。

> **2026-12-21 實際結果（第二批套用後）**：`final_sprint.html` 由 1,013,806 B 增至 2,389,727 B（＋1,375,921 B），
> 仍在 2.5 MB 以內；`_ghpages_lab/index.html` 為 582,693 B（約 0.56 MiB）。本節表格是套用前的原始檔案大小預算，
> 實際內嵌的是再壓縮後的版本（見 `_ghpages_lab/README.md`）：
> `final_sprint` 的 `--img-avatar` 240×135 q72 5,118 B、`--img-badge` 300×113 q82 11,918 B、`--img-icon` 32×32 q90 804 B、
> `--img-buddy-spit` 360 寬 q60 184,876 B、`--img-slide` 220 寬 q70 107,858 B；
> 首頁的 `--lab-hero` 920×430 q72 66,944 B、`--lab-cover` 300×450 q74 25,350 B、`--lab-logo` 280×160 q78 14,654 B、
> `--lab-badge` 220×83 q80 7,110 B、`--lab-icon` 32×32 q90 804 B、favicon PNG 32×32 3,189 B、`--lab-buddy` 360 寬 q60 184,876 B。
>
> **2026-12-21 第三批加碼（只改 final_sprint）**：由 2,389,727 B 增至 2,646,757 B（＋257,030 B），合計 13 張靜態圖＋10 個動態 WebP，
> 原始 1,468,384 B、base64 1,957,864 B（曾預估的上限為 2.5 MB，已略超過，仍遠低於 4 MB 門檻）。
> 新增靜態：`--img-hdr` 640×299 q70 37,818 B、`--img-cover` 180×216 q76 10,980 B、`--img-capsule` 200×300 q74 13,710 B、`--img-bg2` 960×541 q50 3,004 B；
> 新增動態：`--img-buddy-dance` 192 寬 q40 28,850 B（8 格）、`--img-buddy-quiz` 176 寬 q55 109,826 B（51 格）、`--img-buddy-melt` 200 寬 q62 20,288 B（11 格）、
> `--img-done-sway` 170 寬 q70 25,458 B（6 格）；`--img-mascot` 由 440 寬 q55 272,694 B 改為 380 寬 q48 210,492 B（−62,202 B）。

## 12. 沒有下載或無法取得的項目

- 兩支預告片（movies）本體：Steam 以 HLS／DASH 串流提供，沒有單一可直接存檔的檔案；只下載了 2 張官方縮圖。
- 日文版商店膠囊／頁首：StoreBrowse 的 japanese 語系回傳與英文同一組，官方沒有另出日文圖。
- 繁體中文（tchinese）商店圖：API 回傳與英文同一組，沒有繁中標題圖。
- Workshop 3855712186 桌布本體（45.742 MB）：需 Steam 用戶端訂閱，未下載。
- Sigstick 貼圖包：Cloudflare 封鎖，全部未取得（詳見 7.3）。
- 酒鬼女神其他社群平台（X／Pixiv 等）之作品：未在使用者指定範圍內，本次沒有另外抓取。

## 13. 來源連結

- Steam 商店頁（英文）：https://store.steampowered.com/app/4150720/
- Steam 商店頁（繁中）：https://store.steampowered.com/app/4150720/?l=tchinese
- Steam appdetails API：https://store.steampowered.com/api/appdetails?appids=4150720&cc=tw&l=schinese
- Steam IStoreBrowseService（GetItems/v1）回應快照：`_meta/storebrowse.json`、`_meta/storebrowse_schinese.json`、`_meta/storebrowse_tchinese.json`
- Steam CDN 根路徑：https://shared.akamai.steamstatic.com/store_item_assets/
- Steam 社群圖示路徑：https://shared.akamai.steamstatic.com/community_assets/images/apps/4150720/
- Steam 商店頁 HTML 快照：`_meta/store_tc.html`
- Steam Workshop 3855712186：https://steamcommunity.com/sharedfiles/filedetails/?id=3855712186
- Workshop 預覽 GIF 原始 URL：https://images.steamusercontent.com/ugc/18366666763469947258/BD6128B3D965781E22213B8BBCBD81F7566CEAEA/?imw=1920&imh=1080&ima=fit&impolicy=Letterbox&imcolor=%23000000&letterbox=false
- Tenor（使用者提供之 6 個媒體連結）：見第 6 節表格與 `_meta/urls.tsv`
- dvg.cn 圖片：https://source2025.dvg.cn/ximg/20261017/ax7kbw880hhfcove.webp
- Sigstick 貼圖包（未取得）：https://www.sigstick.com/pack/hXHROhEMeNE3QcHB5KZ4

## 14. 個人使用聲明

本素材包僅供使用者個人複習專案自用，不分享、不公開發布、不作商業用途。
其中官方商店素材版權屬遊戲開發者與發行商；Tenor GIF、Workshop 預覽、dvg.cn 圖片分別屬各原上傳者與創作者；
Workshop 桌布為第三方（SKYLORD）作品，非遊戲官方出品。若任何權利人認為使用不當，將立即刪除相關檔案與內嵌內容。

## 15. 重建方式

```bash
# 1. 重畫縮圖總表（需要 _preview/ 外的素材齊全；使用 D 槽 ffmpeg）
PYTHONIOENCODING=utf-8 python theme_assets/_preview/make_preview.py
# 2. 重建 manifest.json 與 urls.tsv（離線，只用 _meta/ 快照）
PYTHONIOENCODING=utf-8 python theme_assets/_meta/build_manifest.py
# 3. 重新下載比對所有來源 URL（需要網路）
PYTHONIOENCODING=utf-8 python theme_assets/_meta/verify_sources.py
# 4. 重建預覽網頁與本文件
PYTHONIOENCODING=utf-8 python theme_assets/_preview/build_preview.py
PYTHONIOENCODING=utf-8 python theme_assets/_meta/build_sources.py
PYTHONIOENCODING=utf-8 python theme_assets/_meta/build_manifest.py
```

### 15.1 主題內嵌（2026-12-21 起）

上面的 1–4 步只重建素材清單與本報告。主題內嵌另由兩支可重複執行（idempotent）的腳本負責：

```bash
# final_sprint：兩份同步重建（games/final_sprint.html 與 _ghpages_lab/final_sprint.html）
PYTHONIOENCODING=utf-8 python notes/_source/build_theme.py
# 實驗室首頁：重建 _ghpages_lab/index.html 的 CSS 變數、favicon 與小幫手
PYTHONIOENCODING=utf-8 python notes/_source/build_lab_theme.py
```

- `build_theme.py`：讀 `theme_assets/` 的靜態原圖（Pillow → WebP）與 `notes/_source/theme_src/` 的動態 WebP（`anim_mascot_clip05.webp`、`anim_buddy_idle_workshop.webp`、`anim_buddy_ok_tenor01.webp`、`anim_buddy_no_tenor03.webp`、`anim_buddy_spit_clip04.webp`、`anim_slide_tenor04.webp`、`anim_buddy_dance_tenor02.webp`、`anim_buddy_quiz_clip02.webp`、`anim_buddy_melt_tenor06.webp`、`anim_done_sway_tenor05.webp`，以及第四批的 `anim_st_q2.webp`、`anim_st_q23.webp`、`anim_st_q17.webp`、`anim_st_q22.webp`），把 `notes/_source/theme.css` 與 `theme_motion.js` 內嵌到 `<style>`／`<script id="epThemeMotion">`。靜態原圖另含 `theme_assets/web_2026-12-21/st_*.webp` 10 張貼圖。
- `build_lab_theme.py`：讀 `notes/_source/lab_theme.css`、`lab_motion.js`，把產生的 CSS 放在 `/*LAB_THEME_START*/` 與 `/*LAB_THEME_END*/` 之間、JS 放在 `<script id="labMotion">` 的 `/*LAB_JS_START*/` 與 `/*LAB_JS_END*/` 之間，並更新 `<link id="labFavicon">`。
- 改素材、尺寸或樣式後，重跑對應腳本即可；不要手改 HTML 內的 base64 區塊（下次重建會被覆蓋）。改完要把 `_ghpages_lab/final_sprint.html` 與 `_ghpages_lab/index.html` 一起提交推送。

## 16. 第四批：Q 版女神貼圖槽位（2026-12-21 晚間，Tenor 搜尋）

### 16.1 來源與授權

- 依使用者 2026-12-21 裁決「現有素材＋再上網搜尋 Q 版動圖補足」，以 Tenor 搜尋關鍵字（`pukey goddess shot trick`、`drunken goddess reflux`、`femme soule`）挑選《酒鬼女神的酒詭》相關的 Q 版動圖；全部畫面不含中文字。
- 候選原始 GIF 共 30 個，下載保存在 `theme_assets/web_2026-12-21/t_*.gif`（未採用的不內嵌）；實際採用 13 個：`t_ok1`、`t_q3`、`t_vomit1`、`t_bunny`、`t_q13`、`t_q4`、`t_wine`、`t_q2`、`t_q10`、`t_q7`、`t_q23`、`t_q17`、`t_q22`（其中 `t_q2` 同時供靜態與動態）。
- 靜態貼圖：由 `theme_assets/_preview/web_2026-12-21/make_still.py` 從 GIF 抽一格並縮成 172 寬（保留比例）存成 `web_2026-12-21/st_*.webp`；`build_theme.py` 再依 SPEC 轉成內嵌用 WebP。
- 動態貼圖：ffmpeg 縮到 170 寬、r 15、q55、壓縮等級 6，輸出到 `notes/_source/theme_src/anim_st_*.webp`（指令寫在 `build_theme.py` 的 ANIM 註解）。
- 授權同 §14：僅供使用者個人複習自用、不分享、不商用、不對外發布；版權屬各原上傳者（多為 Tenor 帳號 femme-soule 上傳）。若任何權利人認為使用不當，將立即刪除相關檔案與內嵌內容。

### 16.2 靜態貼圖（10 張，內嵌變數 `--img-st-*`）

| 輸出檔 | 輸出尺寸 | 內嵌 bytes | 原圖（本機） | Tenor 頁面 | 畫面內容 |
|---|---|---|---|---|---|
| `st_ok1.webp` | 172×109 | 2,622 | `t_ok1.gif`（2,047,066 B） | https://tenor.com/view/drunken-goddess-reflux-femme-pukey-goddess-shot-trick-femme-soule-transparent-gif-7310854522807434163 | Q 版女神探頭（白底） |
| `st_q3.webp` | 172×88 | 2,578 | `t_q3.gif`（2,215,576 B） | https://tenor.com/view/pukey-goddess-shot-trick-gif-2853934383835848246 ／ https://media.tenor.com/J5s2M4jPHjYAAAAC/pukey-goddess-shot-trick.gif | Q 版女神歪頭笑（白底） |
| `st_vomit.webp` | 154×172 | 4,372 | `t_vomit1.gif`（596,189 B） | https://tenor.com/view/vomiting-vomit-femme-femme-soule-pukey-goddess-shot-trick-gif-7734943426141300754 ／ https://media.tenor.com/a1gKEIjlKBIAAAAC/vomiting-vomit.gif | Q 版全身站立（白底） |
| `st_bunny.webp` | 172×112 | 4,630 | `t_bunny.gif`（7,562,128 B） | 媒體 https://media.tenor.com/RASwg0KQXZ0AAAAC/pukey-goddess-shot-trick-drunken-goddess-reflux.gif（Tenor ID 4901236372289904029；頁面 slug 未記錄） | 兔耳 Q 版趴酒櫃（深色底） |
| `st_q13.webp` | 172×160 | 4,526 | `t_q13.gif`（350,616 B） | https://tenor.com/view/pukey-goddess-shot-trick-gif-3495862269422879749 ／ https://media.tenor.com/MIPMNlCkRAUAAAAC/pukey-goddess-shot-trick.gif | Q 版雙手比耶（白底） |
| `st_q4.webp` | 172×121 | 3,030 | `t_q4.gif`（53,816 B） | https://tenor.com/view/pukey-goddess-shot-trick-gif-13225482291544525378 ／ https://media.tenor.com/t4paEpK7CkIAAAAC/pukey-goddess-shot-trick.gif | Q 版從下緣探頭（白底） |
| `st_wine.webp` | 132×149 | 1,370 | `t_wine.gif`（1,155,744 B） | https://tenor.com/view/pukey-goddess-shot-trick-gif-13023350073566986468 ／ https://media.tenor.com/tLw75CiEgOQAAAAC/pukey-goddess-shot-trick.gif | 倒拿酒杯倒粉紅酒（白底） |
| `st_q2.webp` | 172×124 | 3,504 | `t_q2.gif`（117,476 B） | https://tenor.com/view/drunken-goddess-reflux-femme-soule-pukey-goddess-shot-trick-game-demon-girl-gif-7384145206802323042 ／ https://media.tenor.com/ZnnA8VVbFmIAAAAC/drunken-goddess-reflux-femme-soule.gif | Q 版近臉歪頭（白底） |
| `st_q10.webp` | 172×97 | 2,198 | `t_q10.gif`（1,417,229 B） | https://tenor.com/view/femme-soule-pukey-goddess-shot-trick-gif-11388684271938022172 ／ https://media.tenor.com/ngy8AWfxqxwAAAAC/femme-soule-pukey-goddess-shot-trick.gif | 深紫底近臉壞笑 |
| `st_q7.webp` | 172×155 | 4,932 | `t_q7.gif`（5,234,621 B） | https://tenor.com/view/femme-soule-femme-soule-pukey-goddess-drunken-goddess-gif-10759863098364385765 ／ https://media.tenor.com/lVK2etHX2eUAAAAC/femme-soule.gif | 三杯問號酒杯＋女神（深色底） |

靜態 10 張內嵌 raw 合計 33,762 B。

### 16.3 動態貼圖（4 張，內嵌變數 `--img-*-anim`）

| 輸出檔 | 輸出尺寸 | 格數 | 內嵌 bytes | 原圖（本機） | Tenor 頁面 | 畫面內容 |
|---|---|---|---|---|---|---|
| `anim_st_q2.webp` | 170×104 | 3 | 8,124 | `t_q2.gif` | https://tenor.com/view/drunken-goddess-reflux-femme-soule-pukey-goddess-shot-trick-game-demon-girl-gif-7384145206802323042 | Q 版女神歪頭探頭（白底） |
| `anim_st_q23.webp` | 170×170 | 4 | 5,008 | `t_q23.gif`（64,159 B） | https://tenor.com/view/pink-hair-demon-girl-anime-girl-demon-girl-pink-hair-anime-gif-18243142355371489364 ／ https://media.tenor.com/_SypUN7M-FQAAAAC/pink-hair-demon-girl-anime-girl.gif | Q 版女神微笑特寫（白底） |
| `anim_st_q17.webp` | 170×170 | 8 | 33,384 | `t_q17.gif`（225,402 B） | https://tenor.com/view/pukey-goddess-shot-trick-femme-soule-drunken-goddess-reflux-game-demon-girl-gif-11187622830652604786 ／ https://media.tenor.com/m0JrsJ4ZQXIAAAAC/pukey-goddess-shot-trick-femme-soule.gif | Q 版女神雙手歡呼跳動（白底） |
| `anim_st_q22.webp` | 170×158 | 4 | 16,228 | `t_q22.gif`（213,298 B） | https://tenor.com/view/femme-femme-soule-pukey-goddess-shot-trick-gif-18186728462711817969 ／ https://media.tenor.com/_GQ9Le5shvEAAAAC/femme-femme-soule.gif | Q 版女神拿酒杯比耶（白底） |

動態 4 張內嵌 raw 合計 62,744 B。新增素材合計 raw 96,506 B、base64 128,692 B；`final_sprint.html` 內嵌圖總計 **23 張靜態＋14 個動態 WebP**，raw 合計 1,564,890 B、base64 2,086,556 B，HTML 大小 2,819,945 B。

### 16.4 貼圖槽位（25 處新配置＋2 處既有槽位加框）

全部是 CSS `::before`／`::after` 裝飾層：`pointer-events:none`（不擋點擊）、列印一律隱藏、寬度 ≤600px 時部分隱藏或縮小、系統開啟「減少動態」時 5 個動態貼圖隱藏。

| 編號 | 位置（CSS 選擇器） | 貼圖 | 顯示尺寸（px） | 顯示條件 |
|---|---|---|---|---|
| E1 | `#viewExam .ep-head-top::after` | `st-q2-anim`（動態） | 98×72 金框小卡 | 全部；減少動態時隱藏 |
| E2 | `#viewExam .ep-bar-toggle::before` | `st-q23-anim`（動態） | 22×22 圓徽章（≤600px 18×18） | 全部；減少動態時隱藏 |
| E3 | `#viewExam .ep-stats::after` | `st-ok1` | 68×44 | ≤600px 隱藏 |
| E4 | `#viewExam .ep-instr::after` | `st-q3` | 72×38 | ≤600px 隱藏 |
| E5 | `#viewExam .ep-part[data-part="1"] .ep-part-head h3::before` | `st-q17-anim`（動態） | 48×44 | 全部；減少動態時隱藏 |
| E6 | `#viewExam .ep-part[data-part="2"] .ep-part-head h3::before` | `st-vomit` | 38×42 | 全部 |
| E7 | `#viewExam .ep-part[data-part="3"] .ep-part-head h3::before` | `st-bunny` | 50×34 | 全部 |
| E8 | `#viewExam .ep-qno::before` | `st-q2` | 28×21（每題題號前） | 全部 |
| E9 | `#viewExam .ep-paper-head::after` | `st-q13` | 66×62 | ≥641px 才顯示 |
| E10 | `#viewExam .ep-foot-txt strong::before` | `st-q4` | 28×20 | 全部 |
| E11 | `.ep-buddy-dock::before` | `st-wine` | 36×41（小幫手底座左上角） | 全部 |
| E12 | `#viewExam .ep-zh::before` | `st-q4` | 26×19（每題中文注解前） | 全部 |
| R2 | `#viewReview .side-head h2::before` | `st-q13` | 26×25 | 全部 |
| R3 | `#viewReview .toc button.active::after` | `st-q23-anim`（動態） | 22×22 | 選中的目錄項；減少動態時隱藏 |
| R4 | `#viewReview .topic-head .tzh::before` | `st-q3` | 34×18 | ≤600px 隱藏 |
| R5 | `#viewReview .tsec-title::before` | `st-q2` | 28×21（每個區塊標題前） | ≤600px 隱藏 |
| R6 | `#viewReview .answer-card::after` | `st-q10` | 58×34 | ≤600px 隱藏 |
| R7 | `#viewReview .zh-box::after` | `st-q4` | 46×32 | ≤600px 隱藏 |
| R8 | `#viewReview .tsec:has(.table-wrap)::after` | `st-bunny` | 54×36（含表格區塊右上，標題列預留 66px） | ≤600px 隱藏 |
| R9 | `#viewReview .sim-head::before` | `st-q22-anim`（動態） | 38×38（≤600px 30×30） | 模擬器標題列；減少動態時隱藏 |
| R10 | `#viewReview .trap::before` | `st-wine` | 38×44 | ≤600px 隱藏 |
| R11 | `#viewReview .done-state::before` | `st-q7` | 26×24 | 全部 |
| R12 | `#viewReview #topicNext::after` | `st-ok1` | 24×16 | ≤600px 隱藏 |
| R13 | `#viewReview .cd-q::before` | `st-q3` | 30×16 | 有概念演練（Concept Drill）的章節 |
| R14 | `#viewReview .bk-q::before` | `st-q7` | 30×28 | Banker 章節考題框 |
| R1（加框） | `#viewReview .side-head::after` | `slide`（既有 `tenor_04`） | 88×74 金框小卡、圓角、rotate 2.4deg | ≥761px 級桌機側欄；減少動態時隱藏 |
| 完成搖擺（加框） | `@media screen and (min-width:761px) #viewReview .done-bar:has(.done-btn.is-done)::after` | `done-sway`（既有 `tenor_05`） | 86×86 金框 | 按下完成後顯示 |

動態位置共 8 處：新 5 處（E1、E2、E5、R3、R9）＋既有 3 處（側欄探頭 `slide`、完成搖擺 `done-sway`、小幫手待機／空狀態 `mascot`）。

### 16.5 同批其他改動（`notes/_source/theme.css` 尾端、`games/final_sprint.html`）

- **考卷篩選工具列可折疊**：章別／主題 chips、來源 chips 與動作按鈕收進 `#epBarBody`，上方加 `.ep-bar-toggle` 按鈕（含 E2 貼圖）；可整條收合，收合後顯示一行摘要（「顯示 N / 61 題 · 篩選：…」）。預設展開，狀態記在 localStorage 鍵 `osFinalSprint_epBarCollapsed_v1`（`"1"` 收合／`"0"` 展開）。
- **複習頁深色酒紅主題**：`#viewReview` 全面改深色（底色 `#120814`、字 `#F4E9EC`、金 `#F5C451`、桃紅 `#FF5C8A`、薄荷 `#3FE0D0`、綠 `#4FE0A0`），側欄、主題卡、解答卡、中文注解框、表格、所有模擬器（Banker、Address Translation、EAT、Working-Set、RSA、Concept Drill、Page Replacement）與按鈕一併套用；列印時還原為淺色白底。
- 第四批只改 `games/final_sprint.html` 與 `_ghpages_lab/final_sprint.html`（兩份位元組相同），未動 `_ghpages_lab/index.html`。
- 重建：改完 `theme.css` 或 `build_theme.py` 後執行 `PYTHONIOENCODING=utf-8 python notes/_source/build_theme.py`；注意此腳本只覆寫兩份 HTML 的 `/*THEME_IMG_START*/`–`/*THEME_JS_END*/` 區段，不會同步區段以外的 HTML／JS，若另一份檔案的內文有落差需手動複製整份。

## 17. 第五批：e-hentai 畫集素材（2026-12-22）

### 17.1 來源與授權

- 畫集：**`[Alliance Arts, WHO YOU] Drunken Goddess Reflux - DIGITAL ARTWORKS`**，來源頁 <https://e-hentai.org/g/4391111/8f447f1524/>，2026-12-22 下載，共 242 頁（p1–p169 靜態、p170–p242 動態 APNG）。
- 下載方式：未登入的匿名下載，e-hentai 提供的是畫廊顯示尺寸（1280 寬或頁面顯示尺寸）；原始全尺寸 PNG 需登入 e-hentai 才能取得，本批**沒有**取得原始全尺寸檔。
- 原始檔保存在專案根目錄 `ehentai_4391111_Drunken_Goddess_Reflux/`（未修改）：`_info.txt`、`page_001.png`–`page_242.png`（全部 1280×720；169 張靜態 PNG＋73 張動態 APNG）、`_originals/`（73 個 GIF、39 個 PNG、130 個 WebP），合計約 745 MB。另有一份備份在使用者 C 槽圖片區 `C:\Users\willi\Pictures\ehentai_4391111_Drunken_Goddess_Reflux\`，不進 git。
- 依使用者 2026-12-22 裁決：畫集素材放進期末考刷題卷（`games/final_sprint.html`）做兩用途——(1) 精選 18 張（8 靜態＋10 動態）內嵌到考卷／複習頁的裝飾槽位；(2) 新增「休息區 Artbook」畫廊，讀累了就點開看全部 242 張（含 73 張動態）。使用者並裁決「兩份同步」、「不限制大小」、「直接上傳 GitHub」。
- 授權與用途：僅個人複習自用、非商業用途；版權歸原作者（Alliance Arts、WHO YOU）與原畫集製作方所有；若任何權利人認為使用不當，將立即刪除相關檔案、內嵌內容與線上頁面中的素材（`_ghpages_lab/README.md` 附 GitHub Issue 聯絡方式）。
- 畫廊保留畫集原頁內容，未另行合成中文字；內嵌的 18 張素材皆取自無中文字畫面（像素圖示、Q 版表情、手勢動畫）。

### 17.2 畫廊圖（242 張，不內嵌，放 `theme_assets/artbook_web/`）

- 輸出：`theme_assets/artbook_web/p001.webp`–`p242.webp`，共 242 檔、合計 **10,730,164 B**（約 10.23 MiB）。`_ghpages_lab/theme_assets/artbook_web/` 是給 GitHub Pages 用的相同副本（242 檔、位元組相同），因為線上 `final_sprint.html` 用相對路徑讀圖，圖檔必須跟著上傳。
- 靜態 169 頁（p1–p169）：合計 7,041,446 B，單檔 278 B（p144）～712,262 B（p102）。轉檔規則：帶透明／調色盤的 RGBA 圖且寬 ≤1080、寬度為 256 或 1080 者 → 無損 WebP（method=6）；其餘靜態頁縮到最寬 800（LANCZOS）→ WebP q68（method=6）。
- 動態 73 頁（p170–p242）：合計 3,688,718 B，單檔 7,314 B（p215）～273,710 B（p208）。轉檔指令（本機 FFmpeg）：
  ```bash
  ffmpeg -y -loglevel error -i page_NNN.png -vf "scale=480:-2:flags=lanczos,fps=12" \
    -c:v libwebp_anim -loop 0 -q:v 50 -compression_level 4 -an pNNN.webp
  ```
  即 480 寬動態 WebP、12 fps、無限循環、無音軌。
- 畫廊圖片**沒有**用 base64 內嵌進 HTML（242 張全內嵌會多出約 14 MB）；卡片用 `<img loading="lazy" decoding="async">`，開啟畫廊後才依捲動位置延遲載入。依路徑自動選基底：`games/final_sprint.html` 用 `../theme_assets/artbook_web/`，`_ghpages_lab/final_sprint.html` 用 `theme_assets/artbook_web/`；載入失敗自動試另一個基底，再失敗卡片顯示「找不到圖片（artbook_web）」。

### 17.3 靜態素材（8 張，內嵌變數 `--img-px-*`／`--img-ch-*`）

原檔在 `theme_assets/artbook_2026-12-22/`（8 檔、合計 33,320 B）；`build_theme.py` 的 SPEC 以指定寬度＋品質重新編碼成內嵌用 WebP（method=6），內嵌 bytes 如下表。

| 輸出檔 | 來源頁 | 畫面內容 | 原檔尺寸 | 原檔 bytes | 內嵌尺寸／品質 | 內嵌 bytes | 內嵌變數 |
|---|---|---|---|---|---|---|---|
| `px_art_potion.webp` | p133（`page_133.png`） | 像素粉紅藥水瓶 | 256×256 | 346 | 256×256 / q92 | 916 | `--img-px-potion` |
| `px_art_cat.webp` | p143（`page_143.png`） | 像素灰貓 | 256×256 | 500 | 256×256 / q92 | 1,366 | `--img-px-cat` |
| `px_art_key.webp` | p141（`page_141.png`） | 像素金色日輪鑰匙 | 256×256 | 428 | 256×256 / q92 | 1,400 | `--img-px-key` |
| `px_art_cocktail.webp` | p139（`page_139.png`） | 像素「99」雞尾酒杯 | 256×256 | 368 | 256×256 / q92 | 1,238 | `--img-px-cocktail` |
| `px_art_chalice.webp` | p128（`page_128.png`） | 像素粉紅聖杯 | 256×256 | 430 | 256×256 / q92 | 1,126 | `--img-px-chalice` |
| `st_art_worried.webp` | p14（`page_014.png` 第 1 格，左上） | Q 版無奈表情（白底，自動裁掉周圍白邊） | 240×240 | 10,484 | 240×240 / q84 | 10,280 | `--img-ch-worried` |
| `st_art_shock.webp` | p15（`page_015.png` 第 2 格，中上） | Q 版震驚表情（白底） | 240×240 | 10,418 | 240×240 / q84 | 10,264 | `--img-ch-shock` |
| `st_art_smile.webp` | p15（`page_015.png` 第 3 格，右上） | Q 版閉眼笑（白底） | 240×240 | 10,346 | 240×240 / q84 | 10,156 | `--img-ch-smile` |

- 5 張 `px_art_*` 是從 p128／p133／p139／p141／p143 的像素道具頁面直接取出的 256×256 方圖（原檔 RGB 無損 WebP）。
- 3 張 `st_art_*` 是從 p14、p15 的 Q 版表情格自動偵測白底網格切格、裁掉外圍空白後貼到 240×240 白底方圖。
- 靜態 8 張內嵌 raw 合計 **36,746 B**，base64 約 49,012 B。

### 17.4 動態素材（10 張，內嵌變數 `--img-art-*`）

原始頁 `ehentai_4391111_Drunken_Goddess_Reflux/page_NNN.png`（動態 APNG，1280×720）→ 本機 FFmpeg 轉成 `notes/_source/theme_src/art_*.webp`，`build_theme.py` 的 ANIM 原樣以 base64 內嵌。轉檔指令（10 張相同）：

```bash
ffmpeg -y -loglevel error -i page_NNN.png -vf "scale=170:-2:flags=lanczos,fps=15" \
  -c:v libwebp_anim -loop 0 -q:v 55 -compression_level 6 -an art_XXX.webp
```

| 輸出檔（`notes/_source/theme_src/`） | 來源頁 | 畫面內容 | 尺寸 | 格數 | 內嵌 bytes | 內嵌變數 |
|---|---|---|---|---|---|---|
| `art_toast.webp` | p170（`page_170.png`） | 戴手套的手舉粉紅酒杯 | 170×96 | 7 | 5,554 | `--img-art-toast` |
| `art_finger.webp` | p171（`page_171.png`） | 手指指向左上的手勢 | 170×96 | 10 | 8,012 | `--img-art-finger` |
| `art_cheer.webp` | p199（`page_199.png`） | Q 版女神近臉微笑 | 170×96 | 5 | 8,680 | `--img-art-cheer` |
| `art_present.webp` | p202（`page_202.png`） | Q 版女神側身展示手勢 | 170×96 | 4 | 7,488 | `--img-art-present` |
| `art_flip.webp` | p238（`page_238.png`） | Q 版女神轉身背對 | 170×96 | 3 | 4,548 | `--img-art-flip` |
| `art_peek.webp` | p236（`page_236.png`） | Q 版女神從下緣探頭 | 170×96 | 3 | 3,742 | `--img-art-peek` |
| `art_point.webp` | p239（`page_239.png`） | 手指向上指、旁有星形閃光 | 170×96 | 8 | 4,226 | `--img-art-point` |
| `art_spark.webp` | p240（`page_240.png`） | 手指向上指、旁有粉紅光點 | 170×96 | 7 | 3,350 | `--img-art-spark` |
| `art_melt.webp` | p241（`page_241.png`） | Q 版女神融化成一灘 | 170×96 | 8 | 5,448 | `--img-art-melt` |
| `art_tada.webp` | p242（`page_242.png`） | Q 版女神張開雙手歡呼 | 170×96 | 4 | 8,694 | `--img-art-tada` |

動態 10 張內嵌 raw 合計 **59,742 B**，base64 約 79,668 B；新增 18 張合計 raw 96,488 B、base64 128,680 B。`final_sprint.html` 內嵌圖總計 **31 張靜態＋24 個動態 WebP**（55 個 `--img-*` 變數），raw 合計 1,661,378 B、base64 約 2,215,236 B，HTML 大小 2,977,911 B（兩份相同）。

### 17.5 第五批槽位（17 處新配置：考卷 E13–E21、複習 R15–R22；R21 覆蓋既有 R5）

全部是 CSS `::before`／`::after` 裝飾層：`pointer-events:none`（不擋點擊）、列印一律隱藏、動態素材在系統開啟「減少動態」時隱藏；部分在寬度 ≤600px 時縮小。像素圖示（`px-*`）加 `image-rendering:pixelated` 保持銳利；動態圖示放在白底圓角小卡或金框小卡內。

| 編號 | 位置（CSS 選擇器） | 素材（動態與否） | 顯示尺寸（px） | 顯示條件 |
|---|---|---|---|---|
| E13 | `#viewExam .ep-legend::before` | `px-potion` | 24×24 像素 | 考卷圖例列開頭；列印隱藏 |
| E14 | `#viewExam .ep-legend::after` | `px-cat` | 24×24 像素 | 考卷圖例列尾端（`margin-left:auto`）；列印隱藏 |
| E15 | `#viewExam .ep-actions::before` | `art-finger`（動態） | 64×36（≤600px 46×28） | 作答區動作列左側；列印與減少動態時隱藏 |
| E16 | `#viewExam .ep-q-head::after` | `art-peek`（動態） | 54×38 金框白底（≤600px 42×30） | 每題題目列右端；列印與減少動態時隱藏 |
| E17 | `#viewExam .ep-ans-alt>summary::after` | `px-key` | 20×20 像素 | 英文解答摺疊列尾端；列印隱藏 |
| E18 | `#viewExam .ep-empty::before` | `art-melt`（動態） | 76×62 金框白底（≤600px 54×44） | 「篩選後沒有題目」空狀態左側；列印與減少動態時隱藏 |
| E19 | `#viewExam .ep-toggle::before` | `art-point`（動態） | 28×20 白底圓角 | 「顯示詳解」按鈕文字前；列印與減少動態時隱藏 |
| E20 | `#viewExam .ep-instr strong::before` | `ch-shock` | 24×24 金框白底 | 考場提示框 Instructions 標題文字前；列印隱藏 |
| E21 | `#viewExam .ep-foot::before` | `art-toast`（動態） | 64×46 金框白底（≤600px 52×38） | 頁尾品牌列開頭；列印與減少動態時隱藏 |
| R15 | `#viewReview .side .prog::before` | `px-cocktail` | 20×20 像素 | 複習側欄進度文字前；列印隱藏 |
| R16 | `#viewReview .topic-head h2::before` | `art-tada`（動態） | 42×34 金框白底（≤600px 32×26） | 複習主題標題前；列印與減少動態時隱藏 |
| R17 | `#viewReview .sim-head::after` | `art-present`（動態） | 40×30 白底圓角（≤600px 30×24） | 模擬器標題列右端；列印與減少動態時隱藏 |
| R18 | `#viewReview .done-bar .btn-row:first-child::before` | `px-chalice` | 24×24 像素 | 複習完成列按鈕組前；列印隱藏 |
| R19 | `#viewReview .bk-res.ok::after` ／ `.bk-res.no::after` | `art-spark`（動態，ok）／ `ch-worried`（no） | 48×38 綠框白底／42×40 紅框白底 | Banker 模擬器判定結果列尾端，JS 依判定切換 `.bk-res` 的 `ok`／`no` 類別；列印兩者都隱藏，減少動態時只隱藏 `ok` 分支（`no` 為靜態，保留） |
| R20 | `#viewReview .done-state::after` | `art-flip`（動態） | 26×22 金框白底 | 複習完成狀態文字後；列印與減少動態時隱藏 |
| R21（覆蓋 R5） | `#viewReview .topic-body>.tsec:nth-of-type(2) .tsec-title::before` | `ch-smile`（靜態，覆蓋 R5 的 `st-q2`） | 沿用 R5：28×21 金框白底（≤600px 隱藏） | 「標準解答」區塊標題；該區塊以外的區塊標題仍用 R5；列印隱藏 |
| R22 | `#viewReview .sim-head .tag::before` | `art-cheer`（動態） | 20×18 白底圓角 | 模擬器標籤文字前；列印與減少動態時隱藏 |

- 第五批動態位置共 10 處：考卷 E15、E16、E18、E19、E21；複習 R16、R17、R19（答對分支 `art-spark`）、R20、R22。連同前四批的 8 個動態位置（E1、E2、E5、R3、R9、側欄探頭 `slide`、完成搖擺 `done-sway`、小幫手 `mascot`）共 18 個動態位置。
- R21 以相同特異度但較晚出現的規則覆蓋 R5 的 `background`，只改「標準解答」那一個區塊標題的圖，不動 R5 本身。
- ≤600px 時縮小的 6 處：E15、E16、E18、E21（考卷 4 處）與 R16、R17（複習 2 處），其餘新槽位尺寸不變（E13、E14、E17、E19、E20、R15、R18、R19、R20、R22）；新槽位沒有在 ≤600px 整塊隱藏的（R21 例外，沿用 R5 的 `display:none` 在 ≤600px 隱藏）。

### 17.6 休息區 Artbook 畫廊（`notes/_source/theme_motion.js` 內嵌）

使用者需求：「設立一區，如果我讀累了就點開，那裡看到所有素材，包括 GIF」。實作在 `notes/_source/theme_motion.js` 最前面的獨立 IIFE（`window.__epBreakInit` 防重複初始化），放在小幫手 `prefers-reduced-motion` 早退之前，因此系統開啟「減少動態」時**仍可**開啟休息區。`build_theme.py` 的 `build_js_inner()` 會檢查不得含 `</script`（實際 JS 內文 19,595 字元）。

- **兩個入口**：
  - 頂欄按鈕 `#epBreakBtn`（文字「休息區」＋18×18 像素雞尾酒杯 `--img-px-cocktail`，插在 `#zhToggle` 之前，樣式沿用 `.tool-btn`，加 `.ep-break-btn` 與 `.no-print`）。
  - 左下角固定浮動鈕 `#epBreakFab.ep-break-fab`（金框深酒紅膠囊、20×20 像素雞尾酒杯，`left:14px; bottom:14px; z-index:46`，`no-print`；≤600px 縮成 `left:10px; bottom:10px`、12px 字）。
- **原生 `<dialog>` 畫廊** `#epBreakDialog.ep-break-dialog.no-print`：第一次點擊才建立 DOM（`buildDialog()`）並 `showModal()`（不支援時退回 `open` 屬性），`aria-labelledby="epBreakTitle"`。外觀：金框 `#F5C451`、圓角 14px、`width:min(1180px,96vw)`、`height:min(88vh,900px)`、深色漸層底 `#1B0A14`→`#12060E`、`::backdrop` 深色模糊（`rgba(8,2,10,.84)`＋blur 3px）；≤600px 時 `width:96vw; height:90vh`。
  - 頂部 `.ep-break-top`：小標「DRUNKEN GODDESS REFLUX · DIGITAL ARTWORKS」、標題 `<h2 id="epBreakTitle">休息區 Artbook</h2>`、說明「讀累了就點開這裡。全部 242 張素材（169 張靜態＋73 張動態 GIF），點縮圖可放大看動畫。」、右上關閉鈕 `#epBreakX`（✕，38×38）。
  - 分類列 `.ep-break-filters#epBreakFilters`：9 個 chip（`data-f`、`aria-pressed`、選中加 `.is-on` 金色漸層）＋右側即時計數 `#epBreakCount`（`aria-live="polite"`，≤600px 換行至整列）。
  - 縮圖格 `.ep-break-grid#epBreakGrid`：`display:grid; grid-template-columns:repeat(auto-fill,minmax(128px,1fr)); grid-auto-rows:max-content; gap:10px`（≤600px `minmax(104px,1fr)`、gap 8px），格內捲動、`align-content:start`、`overscroll-behavior:contain`；桌機 1920 寬實測每列 8 張、卡片約 131×131px，手機 390 寬每列 3 張。每張卡是 `<button class="ep-break-card" data-page="N">`：`<img loading="lazy" decoding="async" width="400" height="300" alt="酒鬼女神畫集 第 N 頁（動態）">`（`aspect-ratio:4/3; object-fit:contain; height:auto`）＋底部 `.ep-break-cap`（`#NNN` 頁號＋徽章「動態 GIF」粉紅框／「靜態」金框）。載入失敗先換另一個基底再試一次，仍失敗加 `.is-missing` 顯示「找不到圖片（artbook_web）」。
  - 頁尾 `.ep-break-foot`：素材來源連結 <https://e-hentai.org/g/4391111/8f447f1524/>（新分頁開啟、`rel="noopener noreferrer"`）＋「[Alliance Arts, WHO YOU] Drunken Goddess Reflux - DIGITAL ARTWORKS」＋「僅個人複習自用、非商業用途；版權歸原作者所有，如有侵權立即刪除。」
  - 放大檢視器 `.ep-break-viewer#epBreakViewer.on`（覆蓋 dialog 內部 `position:absolute; inset:0`、`rgba(10,3,9,.975)` 底）：頂列 `#epBreakViewerCap`（例如「第 187 頁 · 動態 GIF · 1 / 56」，序號是**目前篩選結果內**的序號）、`#epBreakPrev`「← 上一張」、`#epBreakNext`「下一張 →」（到頭／到尾 `disabled`）、`#epBreakBack`「返回畫廊」；中央 `.ep-break-stage` 放 `#epBreakViewerImg`（`max-width:100%; max-height:100%; object-fit:contain`，金框圓角，動態 WebP 直接播放）；底部提示「← → 換張　·　Esc 返回畫廊　·　再按 Esc 或點右上角關閉回考卷」。
- **操作**：點任一縮圖 → 在目前篩選清單中開啟檢視器；`←`／`→` 鍵換張（檢視器開啟時）；`Esc` 第一次返回畫廊、第二次關閉 dialog；點右上 ✕ 或點 dialog 外背景關閉（檢視器開啟時點背景只返回畫廊）；關閉後焦點回到剛才的卡片（`lastPage`）。原生 `<dialog>` 的 `cancel` 事件被攔截做兩段式返回。
- **篩選分類（互斥，合計剛好涵蓋 242 頁）**：

| chip（`data-f`） | 顯示文字 | 頁數 | 頁碼規則（`catOf`） |
|---|---|---|---|
| `all` | 全部 | 242 | p1–p242 |
| `animall` | 動態 GIF | 73 | p170–p242（`ANIM_FROM=170`） |
| `static` | 靜態 | 169 | p1–p169 |
| `chibi` | 貼圖・表情 | 21 | p8–p27（20 頁）＋p150（1 頁） |
| `char` | 角色設定 | 21 | p1–p7、p40–p45、p58–p60、p66–p70 |
| `cg` | CG・插畫 | 40 | p28–p39、p61–p65、p146–p149、p151–p169 |
| `items` | 道具・像素 | 87 | p46–p57、p71–p145 |
| `hands` | 手勢動畫 | 17 | p170–p186 |
| `anim` | Q 版動畫 | 56 | p187–p242 |

  （`static` 169 = chibi 21＋char 21＋cg 40＋items 87；`animall` 73 = hands 17＋anim 56。）
- 畫廊 CSS 全部在 `notes/_source/theme.css` 尾端第五批區塊（`#epBreakBtn`、`.ep-break-fab`、`#epBreakDialog` 開頭）；`@media print` 隱藏 `#epBreakDialog,#epBreakBtn,#epBreakFab` 與全部第五批槽位；`@media (prefers-reduced-motion:reduce)` 只隱藏 10 個新動態槽位並停用 dialog 內過場，**不隱藏**休息區入口與畫廊。
- 重建：畫廊圖改動時重跑 FFmpeg／PIL 轉檔寫入 `theme_assets/artbook_web/`，再整份複製到 `_ghpages_lab/theme_assets/artbook_web/`；選用素材改動時更新 `theme_assets/artbook_2026-12-22/` 與 `notes/_source/theme_src/art_*.webp`，改 `build_theme.py` 的 SPEC／ANIM，再跑 `PYTHONIOENCODING=utf-8 python notes/_source/build_theme.py`（一次同步兩份 `final_sprint.html`）。
