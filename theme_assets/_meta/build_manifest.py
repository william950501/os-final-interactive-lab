# -*- coding: utf-8 -*-
"""Rebuild theme_assets/_meta/manifest.json and urls.tsv from the cached Steam API snapshots.

Run:  PYTHONIOENCODING=utf-8 python theme_assets/_meta/build_manifest.py
No network access: every official URL is derived from appdetails.json /
storebrowse*.json / the known extras hash list. Check downloads against the
live CDN with verify_sources.py.
"""
import hashlib
import json
import os

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CDN = "https://shared.akamai.steamstatic.com/store_item_assets/"


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def load(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as f:
        return json.load(f)


def browse_item(raw):
    """storebrowse.json is wrapped in {"response": ...}; the localized dumps are bare items."""
    if "response" in raw:
        return raw["response"]["store_items"][0]
    if "store_items" in raw:
        return raw["store_items"][0]
    return raw


def asset_url(item, key):
    fmt = item["assets"]["asset_url_format"]
    return CDN + fmt.replace("${FILENAME}", item["assets"][key])


def image_info(path):
    with Image.open(path) as im:
        return im.width, im.height


def main():
    app = load("appdetails.json")["4150720"]["data"]
    en = browse_item(load("storebrowse.json"))["assets"]
    sc = browse_item(load("storebrowse_schinese.json"))["assets"]
    tc = browse_item(load("storebrowse_tchinese.json"))["assets"]

    # (relative path, url, group, lang, kind, note)
    rows = []

    # --- appdetails: screenshots -------------------------------------
    ss_notes = [
        "女神手持粉紅酒瓶＋伸手戲劇性構圖（商店輪播第 1 張）",
        "遊戲畫面：卡牌 UI（簡中文字）",
        "遊戲畫面：深色卡框卡牌",
        "女神傾身＋對話框",
        "女神趴桌嘟嘴（mascot 候選）",
        "暗色房間與鏡子",
        "暗紅走廊場景",
    ]
    for i, s in enumerate(app["screenshots"]):
        rows.append(("screenshots/screenshot_%02d_1920x1080.jpg" % (i + 1),
                     s["path_full"], "screenshots", "neutral", "appdetails.screenshots[%d].path_full" % i,
                     ss_notes[i] if i < len(ss_notes) else ""))
    rows.append(("capsules/small_capsule_231x87_schinese.jpg", app["capsule_image"], "capsules", "schinese",
                 "appdetails.capsule_image", "小膠囊 231x87（中文標題，= 舊 capsule_231_zh.jpg）"))
    rows.append(("capsules/small_capsule_184x69_schinese.jpg", app["capsule_imagev5"], "capsules", "schinese",
                 "appdetails.capsule_imagev5", "小膠囊 184x69（中文標題）"))
    rows.append(("header/header_schinese.jpg", app["header_image"], "header", "schinese",
                 "appdetails.header_image", "頁首 460x215（簡中標題，= 舊 header_zh.jpg）"))
    rows.append(("background/page_bg_raw.jpg", app["background_raw"], "background", "neutral",
                 "appdetails.background_raw", "商店頁背景原圖 1438x810（= 舊 bg_page.jpg / community.jpg）"))
    tnotes = ["2nd Trailer 縮圖（中文文字卡）", "1st Trailer 縮圖（中文文字卡）"]
    for i, m in enumerate(app["movies"]):
        rows.append(("clips_posters/trailer_thumb_%02d_600x337.jpg" % (i + 1), m["thumbnail"],
                     "clips_posters", "schinese", "appdetails.movies[%d].thumbnail (id %s)" % (i, m["id"]),
                     tnotes[i]))

    # --- storebrowse (english / tchinese / default set) --------------
    en_map = [
        ("main_capsule", "capsules/main_capsule_616x353.jpg", "主膠囊圖 616x353（英文標題）"),
        ("main_capsule_2x", "capsules/main_capsule_616x353_2x.jpg", "主膠囊圖 2x 1232x706（英文標題）"),
        ("small_capsule", "capsules/small_capsule_231x87.jpg", "小膠囊 231x87（英文）"),
        ("small_capsule_2x", "capsules/small_capsule_231x87_2x.jpg", "小膠囊 2x 462x174（英文）"),
        ("header", "header/header.jpg", "頁首 460x215（英文）"),
        ("header_2x", "header/header_2x.jpg", "頁首 2x 920x430（英文）"),
        ("hero_capsule", "capsules/hero_capsule.jpg", "Hero 直式膠囊 374x448（英文）"),
        ("hero_capsule_2x", "capsules/hero_capsule_2x.jpg", "Hero 直式膠囊 2x 748x896（英文）"),
        ("library_capsule", "library/library_capsule.jpg", "收藏庫直式膠囊 300x450（英文）"),
        ("library_capsule_2x", "library/library_capsule_2x.jpg", "收藏庫直式膠囊 2x 600x900（英文）"),
        ("library_hero", "library/library_hero.jpg", "收藏庫主視覺 1920x620（無文字）"),
        ("library_hero_2x", "library/library_hero_2x.jpg", "收藏庫主視覺 2x 3840x1240（無文字，全包最大圖）"),
        ("page_background", "background/page_bg_v6.jpg", "商店頁背景 page_bg_v6（素色藍漸層）"),
    ]
    for key, rel, note in en_map:
        rows.append((rel, asset_url({"assets": en}, key), rel.split("/")[0], "english",
                     "storebrowse(english).assets.%s" % key, note))
    rows.append(("community/community_icon.jpg",
                 "https://shared.akamai.steamstatic.com/community_assets/images/apps/4150720/%s.jpg"
                 % en["community_icon"],
                 "community", "neutral", "storebrowse.assets.community_icon", "社群圖示 32x32（原圖即 32x32）"))

    # --- storebrowse (schinese localized set) ------------------------
    sc_map = [
        ("main_capsule", "capsules/main_capsule_616x353_schinese.jpg", "主膠囊圖 616x353（中文標題，= 舊 capsule_616_zh.jpg）"),
        ("main_capsule_2x", "capsules/main_capsule_616x353_schinese_2x.jpg", "主膠囊圖 2x 1232x706（中文標題，最高清 LOGO）"),
        ("small_capsule", "capsules/small_capsule_231x87_schinese.jpg", "小膠囊 231x87（中文標題）"),
        ("small_capsule_2x", "capsules/small_capsule_231x87_schinese_2x.jpg", "小膠囊 2x 462x174（中文標題）"),
        ("header", "header/header_schinese.jpg", "頁首 460x215（中文標題）"),
        ("header_2x", "header/header_schinese_2x.jpg", "頁首 2x 920x430（中文標題）"),
        ("hero_capsule", "capsules/hero_capsule_schinese.jpg", "Hero 直式膠囊 374x448（中文標題）"),
        ("hero_capsule_2x", "capsules/hero_capsule_schinese_2x.jpg", "Hero 直式膠囊 2x 748x896（中文標題）"),
        ("library_capsule", "library/library_capsule_schinese.jpg", "收藏庫直式膠囊 300x450（中文標題）"),
        ("library_capsule_2x", "library/library_capsule_schinese_2x.jpg", "收藏庫直式膠囊 2x 600x900（中文標題）"),
    ]
    for key, rel, note in sc_map:
        rows.append((rel, asset_url({"assets": sc}, key), rel.split("/")[0], "schinese",
                     "storebrowse(schinese).assets.%s" % key, note))

    # --- extras clips (store page <video> loops) ---------------------
    clips = [
        ("01", "3fce10ae3f59e750eddef5923ec43b88", "extras/01_bacchus_sc", "schinese", "5.90s 10fps",
         "Bacchus 宣傳 PV，簡中字幕（「与你爱到想杀了你的恶魔一起…」）"),
        ("02", "83ede52881245470cf2161866a3b8f9e", "extras/02_3つのグラス_ww", "none", "4.85s 20fps",
         "遊戲畫面：女神在 3 個酒杯後面，無文字"),
        ("03", "7e65b7f45f9de78987f2f8b04d36ffb0", "extras/03_醜聞トリック_sc", "schinese", "3.40s 20fps",
         "Scandal Trick 卡牌演出，卡面簡中文字"),
        ("04", "ce3469e05a50b15a20488149a3c2b30d", "extras/04.ファムが吐く_ww", "none", "3.25s 20fps",
         "女神吐出粉紅液體，無文字"),
        ("05", "4e0302d56709b9f6c595d1bbc2eaa331", "extras/05_ファム_ww", "none", "3.25s 20fps",
         "女神喝酒，無文字"),
        ("06", "b1a1b02a76b59f65a767367378c8d125", "extras/01_bacchus", "english", "5.90s 10fps",
         "Bacchus 宣傳 PV，英文字幕（A demon who loves you to death.）"),
        ("07", "0df7250d592311e528c91f5cdbc41f7f", "extras/03_醜聞トリック", "english", "3.40s 20fps",
         "Scandal Trick 卡牌演出，英文卡面（Drunken Deduction / Reduces intoxication by 3）"),
        ("08", "7374bb5d80404fa7d3af51567e4f6a8f", "extras/01_bacchus_jp", "japanese", "5.90s 10fps",
         "Bacchus 宣傳 PV，日文字幕"),
        ("09", "ae8359e18052831b4e90ce2925c370ff", "extras/03_醜聞トリック_jp", "japanese", "3.55s 20fps",
         "Scandal Trick 卡牌演出，日文卡面"),
    ]
    extras_base = "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4150720/extras/%s?t=1797536596"
    for nid, h, key, lang, spec, note in clips:
        rows.append(("clips/clip_%s.webm" % nid, extras_base % (h + ".webm"), "clips", lang,
                     "store_tc.html extras key %s (vp9)" % key, "%s webm；%s" % (spec, note)))
        rows.append(("clips/clip_%s.mp4" % nid, extras_base % (h + ".mp4"), "clips", lang,
                     "store_tc.html extras key %s (h264)" % key, "%s mp4；%s" % (spec, note)))
        rows.append(("clips_posters/clip_%s.poster.avif" % nid, extras_base % (h + ".poster.avif"),
                     "clips_posters", lang, "store_tc.html extras key %s (poster.avif)" % key,
                     "600x338 AVIF 官方海報格；對應 clip_%s" % nid))

    # --- user-supplied Tenor GIFs ------------------------------------
    tenor = [
        ("tenor_01_pukey-goddess-shot-trick.gif", "https://media1.tenor.com/m/m0JrsJ4ZQXIAAAAC/pukey-goddess-shot-trick-femme-soule.gif",
         "Q 版女神跳舞（深底），320x320"),
        ("tenor_02_pukey-goddess-shot-trick.gif", "https://media1.tenor.com/m/5kav0ZmVHP8AAAAC/pukey-goddess-shot-trick-femme-soule.gif",
         "女神張臂（粉紅酒櫃背景），498x472"),
        ("tenor_03_drunken-goddess-reflux.gif", "https://media1.tenor.com/m/ZnnA8VVbFmIAAAAC/drunken-goddess-reflux-femme-soule.gif",
         "女神震驚臉 3 格動圖（白底），498x302"),
        ("tenor_04_femme-soule-sliding.gif", "https://media1.tenor.com/m/SA5C6HGt29oAAAAC/femme-soule-sliding.gif",
         "女神從右下滑入（白底），300x256，76 格"),
        ("tenor_05_02-zero-two.gif", "https://media1.tenor.com/m/Shqf9rGqznAAAAAC/02-zero-two.gif",
         "Q 版女神閉眼冒汗（白底），400x399"),
        ("tenor_06_drunken-goddess.gif", "https://media1.tenor.com/m/l0IEbcA3vLwAAAAC/drunken-goddess-reflux-drunken-goddess.gif",
         "女神旋轉跌落（黑底），498x498"),
    ]
    for fname, url, note in tenor:
        rows.append(("tenor/" + fname, url, "tenor", "none", "user-supplied Tenor CDN link", note))

    # --- user-supplied Workshop preview GIF + dvg.cn WebP ------------
    ws_url = ("https://images.steamusercontent.com/ugc/18366666763469947258/"
              "BD6128B3D965781E22213B8BBCBD81F7566CEAEA/"
              "?imw=1920&imh=1080&ima=fit&impolicy=Letterbox&imcolor=%23000000&letterbox=false")
    rows.append(("workshop/workshop_3855712186_preview.gif", ws_url, "workshop", "none",
                 "Steam Workshop 3855712186 preview (images.steamusercontent.com)",
                 "256x256 23 格；Wallpaper Engine 第三方互動壁紙預覽 GIF（SKYLORD 製作，非官方；本體需 Steam 用戶端下載）"))
    rows.append(("web/dvg_ax7kbw880hhfcove_800x450.webp",
                 "https://source2025.dvg.cn/ximg/20261017/ax7kbw880hhfcove.webp", "web", "none",
                 "user-supplied dvg.cn image", "800x450 靜態 WebP；粉紅女神臉部特寫（一黑眼一紅眼，非官方）"))

    manifest = {"appid": 4150720, "name": app["name"], "last_modified": tc.get("last_modified"),
                "cdn_base": CDN, "official": [], "derived": [], "meta": []}
    missing = []
    seen = set()
    for rel, url, group, lang, kind, note in rows:
        p = os.path.join(ROOT, rel)
        if not os.path.exists(p):
            missing.append(rel)
            continue
        if rel in seen:  # header_schinese / small_capsule_231x87_schinese appear in appdetails + storebrowse
            continue
        seen.add(rel)
        e = {"path": rel, "group": group, "lang": lang, "source": kind, "url": url,
             "bytes": os.path.getsize(p), "sha256": sha256(p), "note": note}
        if rel.endswith((".jpg", ".avif", ".gif", ".webp")):
            try:
                e["width"], e["height"] = image_info(p)
            except Exception as ex:  # AVIF should work with PIL 13
                e["image_error"] = str(ex)
        manifest["official"].append(e)

    # derived files (generated locally from the official originals above)
    for nid, h, key, lang, spec, note in clips:
        w = os.path.join(ROOT, "clips", "clip_%s.webm" % nid)
        for rel, tool, fmt in [
            ("gifs/clip_%s.gif" % nid, "ffmpeg fps=12 scale=520 palettegen 128 colors", "image/gif"),
            ("gifs/clip_%s.webp" % nid, "ffmpeg libwebp_anim 520w q=55 loop=0", "image/webp"),
            ("clips_posters/clip_%s.poster.jpg" % nid, "PIL: AFIV -> JPEG q92", "image/jpeg"),
        ]:
            p = os.path.join(ROOT, rel)
            if not os.path.exists(p):
                missing.append(rel)
                continue
            if rel.endswith(".poster.jpg"):
                src = "clips_posters/clip_%s.poster.avif" % nid
            else:
                src = "clips/clip_%s.webm" % nid
            manifest["derived"].append({"path": rel, "from": src, "tool": tool, "mime": fmt,
                                        "bytes": os.path.getsize(p), "sha256": sha256(p),
                                        "note": "本地轉檔；內容同 clip_%s（%s）" % (nid, note)})
    for fname, url, note in tenor:
        b = fname[:-4]
        rel = "tenor/webp/%s.webp" % b
        p = os.path.join(ROOT, rel)
        if os.path.exists(p):
            manifest["derived"].append({"path": rel, "from": "tenor/" + fname,
                                        "tool": "ffmpeg libwebp_anim -lossless 1 -compression_level 6 -loop 0",
                                        "mime": "image/webp", "bytes": os.path.getsize(p),
                                        "sha256": sha256(p), "note": "本地轉檔；Tenor GIF 無損動態 WebP"})
        else:
            missing.append(rel)
    rel = "workshop/workshop_3855712186_preview.webp"
    p = os.path.join(ROOT, rel)
    if os.path.exists(p):
        manifest["derived"].append({"path": rel, "from": "workshop/workshop_3855712186_preview.gif",
                                    "tool": "ffmpeg libwebp_anim -lossless 1 -compression_level 6 -loop 0",
                                    "mime": "image/webp", "bytes": os.path.getsize(p),
                                    "sha256": sha256(p), "note": "本地轉檔；Workshop 預覽 GIF 無損動態 WebP"})
    else:
        missing.append(rel)

    for f in sorted(os.listdir(HERE)):
        p = os.path.join(HERE, f)
        if os.path.isfile(p) and f != "manifest.json":
            manifest["meta"].append({"path": "_meta/" + f, "bytes": os.path.getsize(p), "sha256": sha256(p)})
    for f in sorted(os.listdir(os.path.join(ROOT, "_preview"))):
        p = os.path.join(ROOT, "_preview", f)
        if os.path.isfile(p):
            manifest["meta"].append({"path": "_preview/" + f, "bytes": os.path.getsize(p), "sha256": sha256(p)})

    with open(os.path.join(HERE, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=1)

    with open(os.path.join(HERE, "urls.tsv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# path\tgroup\tlang\tbytes\tsha256(first 16)\turl\n")
        for e in manifest["official"]:
            f.write("%s\t%s\t%s\t%d\t%s\t%s\n" % (e["path"], e["group"], e["lang"], e["bytes"],
                                                  e["sha256"][:16], e["url"]))
        for e in manifest["derived"]:
            f.write("%s\tderived:%s\t-\t%d\t%s\t(from %s)\n" % (e["path"], e["from"], e["bytes"],
                                                                e["sha256"][:16], e["from"]))

    tot_o = sum(e["bytes"] for e in manifest["official"])
    tot_d = sum(e["bytes"] for e in manifest["derived"])
    print("official:", len(manifest["official"]), "%.2f MB" % (tot_o / 1048576))
    print("derived :", len(manifest["derived"]), "%.2f MB" % (tot_d / 1048576))
    print("meta    :", len(manifest["meta"]))
    if missing:
        print("MISSING:", missing)
    for g in sorted(set(e["group"] for e in manifest["official"])):
        es = [e for e in manifest["official"] if e["group"] == g]
        print("  %-14s %2d files  %8.2f MB" % (g, len(es), sum(e["bytes"] for e in es) / 1048576))


if __name__ == "__main__":
    main()
