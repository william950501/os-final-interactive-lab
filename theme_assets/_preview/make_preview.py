# -*- coding: utf-8 -*-
"""Generate contact sheets + local preview.html for theme_assets.

Run from anywhere:  PYTHONIOENCODING=utf-8 python theme_assets/_preview/make_preview.py
Outputs go to theme_assets/_preview/.
"""
import json
import os
import shutil
import subprocess

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "_preview")
TMP = os.path.join(OUT, "_tmp")
FF = r"D:\AI_Env\ffmpeg\bin\ffmpeg.exe"
FFPROBE = r"D:\AI_Env\ffmpeg\bin\ffprobe.exe"
FONT = r"C:\Windows\Fonts\msjh.ttc"
FONTB = r"C:\Windows\Fonts\msjhbd.ttc"

BG = (18, 8, 20)
CARD = (34, 16, 36)
FG = (244, 233, 236)
ACC = (255, 196, 84)
SUB = (196, 170, 180)
BORDER = (96, 60, 84)

CLIPS = [
    ("01", "3fce10ae3f59e750eddef5923ec43b88", "extras/01_bacchus_sc"),
    ("02", "83ede52881245470cf2161866a3b8f9e", "extras/02_3つのグラス_ww"),
    ("03", "7e65b7f45f9de78987f2f8b04d36ffb0", "extras/03_醜聞トリック_sc"),
    ("04", "ce3469e05a50b15a20488149a3c2b30d", "extras/04.ファムが吐く_ww"),
    ("05", "4e0302d56709b9f6c595d1bbc2eaa331", "extras/05_ファム_ww"),
    ("06", "b1a1b02a76b59f65a767367378c8d125", "extras/01_bacchus"),
    ("07", "0df7250d592311e528c91f5cdbc41f7f", "extras/03_醜聞トリック"),
    ("08", "7374bb5d80404fa7d3af51567e4f6a8f", "extras/01_bacchus_jp"),
    ("09", "ae8359e18052831b4e90ce2925c370ff", "extras/03_醜聞トリック_jp"),
]


TENOR = [
    ("tenor_01_pukey-goddess-shot-trick.gif", "pukey-goddess-shot-trick-femme-soule (m0JrsJ4ZQXIAAAAC)"),
    ("tenor_02_pukey-goddess-shot-trick.gif", "pukey-goddess-shot-trick-femme-soule (5kav0ZmVHP8AAAAC)"),
    ("tenor_03_drunken-goddess-reflux.gif", "drunken-goddess-reflux-femme-soule (ZnnA8VVbFmIAAAAC)"),
    ("tenor_04_femme-soule-sliding.gif", "femme-soule-sliding (SA5C6HGt29oAAAAC)"),
    ("tenor_05_02-zero-two.gif", "02-zero-two (Shqf9rGqznAAAAAC)"),
    ("tenor_06_drunken-goddess.gif", "drunken-goddess-reflux-drunken-goddess (l0IEbcA3vLwAAAAC)"),
]


def font(size, bold=False):
    return ImageFont.truetype(FONTB if bold else FONT, size)


def fit(im, box_w, box_h):
    w, h = im.size
    s = min(box_w / w, box_h / h)
    return im.resize((max(1, int(w * s)), max(1, int(h * s))), Image.LANCZOS)


def probe(path):
    r = subprocess.run(
        [FFPROBE, "-v", "error", "-select_streams", "v:0",
         "-show_entries", "stream=codec_name,width,height,r_frame_rate:format=duration,size",
         "-of", "json", path], capture_output=True, text=True)
    j = json.loads(r.stdout)
    st = j["streams"][0]
    num, den = st["r_frame_rate"].split("/")
    return {
        "codec": st["codec_name"], "w": int(st["width"]), "h": int(st["height"]),
        "fps": round(float(num) / float(den), 2), "dur": round(float(j["format"]["duration"]), 2),
        "bytes": os.path.getsize(path),
    }


def kb(n):
    return "%.0f KB" % (n / 1024) if n < 1024 * 1024 else "%.2f MB" % (n / 1048576)


def sheet(items, cols, cell_w, box_h, out_name, title, sub=""):
    """items: list of (label, pil_image, caption)"""
    pad, lab_h, cap_h = 22, 40, 34
    rows = (len(items) + cols - 1) // cols
    top = 104
    cell_h = box_h + lab_h + cap_h
    W = cols * cell_w + (cols + 1) * pad
    H = top + rows * cell_h + (rows + 1) * pad
    cv = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(cv)
    d.text((pad, 20), title, font=font(36, True), fill=ACC)
    if sub:
        d.text((pad, 66), sub, font=font(20), fill=SUB)
    for i, (label, im, cap) in enumerate(items):
        r, c = divmod(i, cols)
        x = pad + c * (cell_w + pad)
        y = top + pad + r * (cell_h + pad)
        d.rounded_rectangle([x, y, x + cell_w, y + cell_h], 12, fill=CARD, outline=BORDER, width=2)
        t = fit(im.convert("RGB"), cell_w - 16, box_h - 12)
        cv.paste(t, (x + (cell_w - t.width) // 2, y + (box_h - t.height) // 2))
        d.text((x + 14, y + box_h + 2), label, font=font(21, True), fill=FG)
        d.text((x + 14, y + box_h + lab_h - 4), cap, font=font(17), fill=SUB)
    p = os.path.join(OUT, out_name)
    cv.save(p, quality=88, optimize=True)
    print("wrote", out_name, cv.size, os.path.getsize(p))


def main():
    os.makedirs(TMP, exist_ok=True)

    # ---- 1. screenshots -------------------------------------------------
    items = []
    for i in range(1, 8):
        p = os.path.join(ROOT, "screenshots", "screenshot_%02d_1920x1080.jpg" % i)
        im = Image.open(p)
        items.append(("screenshot_%02d.jpg" % i, im,
                      "%dx%d  %s" % (im.width, im.height, kb(os.path.getsize(p)))))
    sheet(items, 3, 620, 349, "01_screenshots.jpg",
          "官方商店截圖 7 張（1920x1080 原圖）",
          "Steam store appdetails screenshots.path_full；順序 = 商店頁輪播順序")

    # ---- 2. capsules + header ------------------------------------------
    def cap_sheet(files, out_name, title, sub, cols=3):
        items = []
        for rel, desc in files:
            p = os.path.join(ROOT, rel)
            im = Image.open(p)
            items.append((os.path.basename(rel), im,
                          "%dx%d  %s  %s" % (im.width, im.height, kb(os.path.getsize(p)), desc)))
        sheet(items, cols, 620, 349, out_name, title, sub)

    cap_en = [
        ("capsules/main_capsule_616x353.jpg", "主膠囊圖 616x353（英文標題）"),
        ("capsules/main_capsule_616x353_2x.jpg", "主膠囊圖 2x 1232x706（英文標題）"),
        ("header/header.jpg", "頁首 460x215（英文）"),
        ("header/header_2x.jpg", "頁首 2x 920x430（英文）"),
        ("capsules/small_capsule_231x87.jpg", "小膠囊 231x87（英文）"),
        ("capsules/small_capsule_231x87_2x.jpg", "小膠囊 2x 462x174（英文）"),
        ("capsules/hero_capsule.jpg", "Hero 膠囊 374x448（英文）"),
        ("capsules/hero_capsule_2x.jpg", "Hero 膠囊 2x 748x896（英文）"),
    ]
    cap_sheet(cap_en, "02_capsules_header_en.jpg",
              "英文版膠囊圖 Capsules ＋ 頁首 Header（8 張）",
              "Steam StoreBrowse assets（language = english / tchinese / 預設）")

    cap_zh = [
        ("capsules/main_capsule_616x353_schinese.jpg", "主膠囊圖 616x353（中文標題，= 舊 capsule_616_zh.jpg）"),
        ("capsules/main_capsule_616x353_schinese_2x.jpg", "主膠囊圖 2x 1232x706（中文標題，最高清LOGO）"),
        ("header/header_schinese.jpg", "頁首 460x215（簡中，= 舊 header_zh.jpg）"),
        ("header/header_schinese_2x.jpg", "頁首 2x 920x430（簡中）"),
        ("capsules/small_capsule_231x87_schinese.jpg", "小膠囊 231x87（簡中，= 舊 capsule_231_zh.jpg）"),
        ("capsules/small_capsule_231x87_schinese_2x.jpg", "小膠囊 2x 462x174（簡中）"),
        ("capsules/small_capsule_184x69_schinese.jpg", "小膠囊 184x69（簡中）"),
        ("capsules/hero_capsule_schinese.jpg", "Hero 膠囊 374x448（簡中）"),
        ("capsules/hero_capsule_schinese_2x.jpg", "Hero 膠囊 2x 748x896（簡中）"),
    ]
    cap_sheet(cap_zh, "03_capsules_header_zh.jpg",
              "中文版膠囊圖 Capsules ＋ 頁首 Header（9 張，保留中文標題 LOGO）",
              "Steam StoreBrowse assets（language = schinese）；繁體頁面（tchinese）官方只給英文版")

    # ---- 3. library + background + community ---------------------------
    lb_files = [
        ("library/library_hero.jpg", "收藏庫主視覺 1920x620"),
        ("library/library_hero_2x.jpg", "收藏庫主視覺 2x 3840x1240（全包最大圖）"),
        ("library/library_capsule.jpg", "收藏庫直式膠囊 300x450（英文）"),
        ("library/library_capsule_2x.jpg", "收藏庫直式膠囊 2x 600x900（英文）"),
        ("library/library_capsule_schinese.jpg", "收藏庫直式膠囊 300x450（簡中）"),
        ("library/library_capsule_schinese_2x.jpg", "收藏庫直式膠囊 2x 600x900（簡中）"),
        ("background/page_bg_v6.jpg", "商店頁背景 page_bg_v6"),
        ("background/page_bg_raw.jpg", "商店頁背景原圖 page_bg_raw（= 舊 bg_page.jpg）"),
        ("community/community_icon.jpg", "社群圖示 32x32"),
    ]
    items = []
    for rel, desc in lb_files:
        p = os.path.join(ROOT, rel)
        im = Image.open(p)
        if im.width < 64:
            im = im.resize((im.width * 8, im.height * 8), Image.NEAREST)
        items.append((os.path.basename(rel), im,
                      "%dx%d  %s  %s" % (Image.open(p).width, Image.open(p).height,
                                         kb(os.path.getsize(p)), desc)))
    sheet(items, 3, 620, 400, "04_library_background.jpg",
          "收藏庫素材 ＋ 商店背景 ＋ 社群圖示（9 張）",
          "community_icon 原圖僅 32x32，此處放大 8 倍顯示")

    # ---- 4. clips: sampled frames --------------------------------------
    for c in CLIPS:
        nid, h, key = c
        webm = os.path.join(ROOT, "clips", "clip_%s.webm" % nid)
        info = probe(webm)
        for k, frac in enumerate((0.04, 0.36, 0.68, 0.96)):
            t = info["dur"] * frac
            out = os.path.join(TMP, "clip_%s_f%d.jpg" % (nid, k))
            subprocess.run([FF, "-y", "-v", "error", "-ss", "%.3f" % t, "-i", webm,
                            "-frames:v", "1", "-q:v", "2", out], check=True)

    for gi, group in enumerate([CLIPS[0:3], CLIPS[3:6], CLIPS[6:9]]):
        rows_items = []
        # custom layout: each clip = label line + 4 frames
        fw, fh = 480, 270
        pad, lab_h = 22, 50
        top = 104
        W = 4 * fw + 5 * pad
        H = top + len(group) * (lab_h + fh + pad) + pad
        cv = Image.new("RGB", (W, H), BG)
        d = ImageDraw.Draw(cv)
        d.text((pad, 20), "商店頁循環動圖 clips %s–%s（各抽 4 格）" % (group[0][0], group[-1][0]),
               font=font(36, True), fill=ACC)
        d.text((pad, 66), "來源：Steam appdetails about_the_game / 商店頁 extras 的 <video> 素材（600x338 無聲循環短片）",
               font=font(20), fill=SUB)
        y = top
        for nid, h, key in group:
            webm = os.path.join(ROOT, "clips", "clip_%s.webm" % nid)
            info = probe(webm)
            gw = os.path.join(ROOT, "gifs", "clip_%s.gif" % nid)
            wp = os.path.join(ROOT, "gifs", "clip_%s.webp" % nid)
            d.rounded_rectangle([pad, y + 4, pad + 500, y + 44], 10, fill=CARD, outline=BORDER, width=2)
            d.text((pad + 14, y + 8), "clip_%s  %s…  %.2fs  %sfps  %dx%d" % (
                nid, h[:8], info["dur"], ("%g" % info["fps"]), info["w"], info["h"]),
                font=font(21, True), fill=FG)
            d.text((pad + 520, y + 12), "%s   |   GIF %s   |   動態 WebP %s   |   key: %s" % (
                kb(info["bytes"]), kb(os.path.getsize(gw)), kb(os.path.getsize(wp)), key),
                font=font(19), fill=ACC)
            for k in range(4):
                im = Image.open(os.path.join(TMP, "clip_%s_f%d.jpg" % (nid, k)))
                t = fit(im, fw, fh)
                x = pad + k * (fw + pad)
                cv.paste(t, (x + (fw - t.width) // 2, y + lab_h))
                d.text((x + 6, y + lab_h + fh - 24), "t=%.2fs" % (info["dur"] * (0.04, 0.36, 0.68, 0.96)[k]),
                       font=font(17), fill=(255, 255, 255))
            y += lab_h + fh + pad
        name = "05_clips_%s-%s.jpg" % (group[0][0], group[-1][0])
        cv.save(os.path.join(OUT, name), quality=86, optimize=True)
        print("wrote", name, cv.size, os.path.getsize(os.path.join(OUT, name)))

    # trailer thumbs
    items = []
    for f, desc in [("trailer_thumb_01_600x337.jpg", "2nd Trailer 縮圖（movies[0], 257475343）"),
                    ("trailer_thumb_02_600x337.jpg", "1st Trailer 縮圖（movies[1], 257326382）")]:
        p = os.path.join(ROOT, "clips_posters", f)
        im = Image.open(p)
        items.append((f, im, "%dx%d  %s  %s" % (im.width, im.height, kb(os.path.getsize(p)), desc)))
    sheet(items, 2, 800, 450, "06_trailer_thumbs.jpg",
          "預告片縮圖（2 張，僅縮圖；預告片本體為串流，未下載）",
          "來源：appdetails movies[].thumbnail；trailer 本體是 HLS / DASH 串流，不在本次素材包內")

    # ---- 5. tenor GIFs (user supplied) ---------------------------------
    fw, fh = 384, 270
    pad, lab_h = 22, 86
    top = 104
    W = 4 * fw + 5 * pad
    H = top + len(TENOR) * (lab_h + fh + pad) + pad
    cv = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(cv)
    d.text((pad, 20), "Tenor GIF 6 個（使用者提供連結，各抽 4 格）", font=font(36, True), fill=ACC)
    d.text((pad, 66), "來源：media1.tenor.com 直連；原始 GIF 未經轉檔，同尺寸 4 格取樣自各 GIF 時間軸",
           font=font(20), fill=SUB)
    y = top
    for fname, desc in TENOR:
        p = os.path.join(ROOT, "tenor", fname)
        gif = Image.open(p)
        n = getattr(gif, "n_frames", 1)
        durs = []
        for i in range(n):
            gif.seek(i)
            durs.append(gif.info.get("duration", 0) or 0)
        total = sum(durs) or 1
        d.rounded_rectangle([pad, y + 2, W - pad, y + 74], 10, fill=CARD, outline=BORDER, width=2)
        d.text((pad + 14, y + 8),
               "%s  %dx%d  %d frames  %.2fs  avg %.0fms  loop=%s  %s" % (
                   fname, gif.width, gif.height, n, total / 1000.0,
                   float(total) / n, gif.info.get("loop", "-"), kb(os.path.getsize(p))),
               font=font(21, True), fill=FG)
        d.text((pad + 14, y + 42), desc.split(" (")[0] + "   (Tenor media id " + desc.split(" (")[1],
               font=font(18), fill=ACC)
        # cumulative time for sample points 5%, 35%, 65%, 95%
        acc = []
        s = 0
        for v in durs:
            acc.append(s)
            s += v
        for k, frac in enumerate((0.05, 0.35, 0.65, 0.95)):
            target = frac * total
            idx = 0
            for i in range(n):
                if acc[i] <= target:
                    idx = i
            gif.seek(idx)
            im = gif.convert("RGB")
            t = fit(im, fw, fh)
            x = pad + k * (fw + pad)
            cv.paste(t, (x + (fw - t.width) // 2, y + lab_h + (fh - t.height) // 2))
            tag = "frame %d  t=%.2fs" % (idx, acc[idx] / 1000.0)
            tw = d.textlength(tag, font=font(17))
            d.rounded_rectangle([x + 4, y + lab_h + fh - 28, x + 16 + tw, y + lab_h + fh - 2], 6, fill=(12, 6, 14))
            d.text((x + 10, y + lab_h + fh - 27), tag, font=font(17), fill=(255, 255, 255))
        y += lab_h + fh + pad
    p = os.path.join(OUT, "07_tenor_gifs.jpg")
    cv.save(p, quality=86, optimize=True)
    print("wrote", "07_tenor_gifs.jpg", cv.size, os.path.getsize(p))

    # ---- 6. Workshop preview GIF + dvg.cn WebP --------------------------
    fw, fh = 384, 270
    pad, lab_h = 22, 86
    top = 104
    W = 4 * fw + 5 * pad
    H = top + 2 * (lab_h + fh + pad) + pad
    cv = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(cv)
    d.text((pad, 20), "Steam Workshop 預覽 GIF ＋ dvg.cn WebP（使用者提供連結）", font=font(36, True), fill=ACC)
    d.text((pad, 66), "上：Workshop 3855712186 預覽 GIF 抽 4 格；下：dvg.cn 靜態圖。兩者皆非官方商店素材",
           font=font(20), fill=SUB)
    y = top
    ws = Image.open(os.path.join(ROOT, "workshop", "workshop_3855712186_preview.gif"))
    wn = getattr(ws, "n_frames", 1)
    wdurs = []
    for i in range(wn):
        ws.seek(i)
        wdurs.append(ws.info.get("duration", 0) or 0)
    wtotal = sum(wdurs) or 1
    wacc, s = [], 0
    for v in wdurs:
        wacc.append(s)
        s += v
    d.rounded_rectangle([pad, y + 2, W - pad, y + 74], 10, fill=CARD, outline=BORDER, width=2)
    d.text((pad + 14, y + 8),
           "workshop_3855712186_preview.gif  %dx%d  %d frames  %.2fs  avg %.0fms  loop=%s  %s" % (
               ws.width, ws.height, wn, wtotal / 1000.0, float(wtotal) / wn,
               ws.info.get("loop", "-"), kb(os.path.getsize(ws.filename))),
           font=font(21, True), fill=FG)
    d.text((pad + 14, y + 42),
           "Wallpaper Engine item 3855712186（SKYLORD 製作，第三方）Q 版女神雙手比指＋星空爆閃底＋底部 ∞ 條",
           font=font(18), fill=ACC)
    for k, frac in enumerate((0.05, 0.35, 0.65, 0.95)):
        target = frac * wtotal
        idx = 0
        for i in range(wn):
            if wacc[i] <= target:
                idx = i
        ws.seek(idx)
        im = ws.convert("RGB")
        t = fit(im, fw, fh)
        x = pad + k * (fw + pad)
        cv.paste(t, (x + (fw - t.width) // 2, y + lab_h + (fh - t.height) // 2))
        tag = "frame %d  t=%.2fs" % (idx, wacc[idx] / 1000.0)
        tw = d.textlength(tag, font=font(17))
        d.rounded_rectangle([x + 4, y + lab_h + fh - 28, x + 16 + tw, y + lab_h + fh - 2], 6, fill=(12, 6, 14))
        d.text((x + 10, y + lab_h + fh - 27), tag, font=font(17), fill=(255, 255, 255))
    y += lab_h + fh + pad
    dp = os.path.join(ROOT, "web", "dvg_ax7kbw880hhfcove_800x450.webp")
    dvg = Image.open(dp).convert("RGB")
    d.rounded_rectangle([pad, y + 2, W - pad, y + 74], 10, fill=CARD, outline=BORDER, width=2)
    d.text((pad + 14, y + 8),
           "dvg_ax7kbw880hhfcove_800x450.webp  %dx%d  static WebP  %s" % (
               dvg.width, dvg.height, kb(os.path.getsize(dp))),
           font=font(21, True), fill=FG)
    d.text((pad + 14, y + 42),
           "source2025.dvg.cn/ximg/20261017/ax7kbw880hhfcove.webp：粉紅女神臉部特寫（一黑眼「+」、一紅眼、臉紅）",
           font=font(18), fill=ACC)
    t = fit(dvg, 800, 450)
    cv.paste(t, ((W - t.width) // 2, y + lab_h))
    p = os.path.join(OUT, "08_workshop_dvg.jpg")
    cv.save(p, quality=86, optimize=True)
    print("wrote", "08_workshop_dvg.jpg", cv.size, os.path.getsize(p))

    shutil.rmtree(TMP, ignore_errors=True)
    for old in ("02_capsules_header.jpg", "03_library_background.jpg",
                "04_clips_01-03.jpg", "04_clips_04-06.jpg", "04_clips_07-09.jpg", "05_trailer_thumbs.jpg"):
        op = os.path.join(OUT, old)
        if os.path.exists(op):
            os.remove(op)


if __name__ == "__main__":
    main()
