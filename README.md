# OS Final Sprint — 作業系統期末考刷題卷（《酒鬼女神的酒詭》主題）

線上版：<https://william950501.github.io/os-final-interactive-lab/final_sprint.html>

單一 HTML 檔、離線可用（CSS / JS / 圖片全部內嵌，不連外部 CDN）。內容為作業系統期末考 60 題刷題卷：段考猜題 37 題、HW 作業 24 題、上課重點 14 題，其中 15 題同時命中兩種以上來源。

## 頁面主題

《酒鬼女神的酒詭》（PUKEY GODDESS SHOT TRICK）— Steam App ID `4150720`。

## 素材來源與使用聲明

頁面使用的遊戲截圖、膠囊圖與商店頁背景圖，皆取自《酒鬼女神的酒詭》Steam 官方商店頁（<https://store.steampowered.com/app/4150720/>，Steam CDN `shared.akamai.steamstatic.com` 的 App `4150720` 公開商店媒體，取用日期 2026-12-21）。

**本頁僅供個人複習自用、非商業用途、不對外分享。遊戲畫面與美術素材版權歸原作者及發行商所有；如有侵權，請透過 GitHub Issue 聯絡，將立即刪除相關素材。**

素材經縮圖、轉成 WebP 後以 base64 內嵌於 `final_sprint.html`，原始檔與對應位置如下：

| 原始素材（商店頁） | 內嵌變數 | 使用位置 | 尺寸 / 品質 |
|---|---|---|---|
| 商店頁截圖 4 `ss4.jpg` | `--img-hero` | 考卷頁首橫幅右側（PC）／淡化背景（手機） | 1280 寬 / WebP q60 |
| 商店頁截圖 1 `ss1.jpg` | `--img-part1` | Part I 名詞解釋 大題橫幅右側 | 960 寬 / WebP q58 |
| 商店頁截圖 2 `ss2.jpg` | `--img-part2` | Part II 計算 大題橫幅右側 | 960 寬 / WebP q58 |
| 商店頁截圖 3 `ss3.jpg` | `--img-part3` | Part III 問答比較 大題橫幅右側 | 960 寬 / WebP q58 |
| 商店頁背景圖 `bg_page.jpg` | `--img-bg` | 整頁固定背景（壓暗漸層之下） | 1280 寬 / WebP q46 |
| 商店頁中文標題圖 `capsule_616_zh.jpg` | `--img-logo` | 頁尾主題標誌 | 616 寬 / WebP q80 |
| 商店頁截圖 5 `ss5.jpg` | `--img-mascot` | 「篩選後沒有題目」空狀態插圖 | 640 寬 / WebP q52 |

合計 7 張圖，原始 WebP 約 277 KB，base64 後約 370 KB。

## 功能

- **中文主答、英文輔助**：每題詳解第一層為中文答案（保留英文術語），英文原答案收在「英文原答案對照（考場可寫英文）」可展開區塊。
- **三色標註**：青色＝術語、金色＝數字／結論、粉色＝陷阱易錯；卷首有圖例。
- **來源統計列**：段考猜題 37、HW 作業 24、上課重點 14、重疊題 15。點統計卡即可篩選該來源，再點一次取消。
- **來源篩選 chips**：全部來源 60／重疊 ≥2 15／段考猜題 37／HW 作業 24／上課重點 14，可與章別、星級、只看待複習疊加；「✕ 清除篩選」一鍵還原。
- **題目徽章**：每題題號旁標出來源徽章，同時命中多個來源時加「重疊 ×2」徽章，並在題目下方列出重疊命中細項。
- **其他**：全部展開／收合詳解、隨機排序、列印空白考卷、列印含詳解（列印時自動轉白底黑字）、主題模式（13 題 Topic Review）維持原淺色卡片。
- 作答狀態、待複習旗標存在瀏覽器 `localStorage`（鍵 `osFinalSprint_v1`），不上傳。

## 本機重新產生

主題 CSS 原稿在 `notes/_source/theme.css`，原始圖在 `notes/_source/theme_src/`，由 `notes/_source/build_theme.py` 轉成 WebP base64 並寫回 `games/final_sprint.html` 的 `/*THEME_IMG_START*/ … /*THEME_CSS_END*/` 區段：

```bash
python notes/_source/build_theme.py
```

改完後把 `games/final_sprint.html` 複製到 `_ghpages_lab/final_sprint.html` 再提交。
