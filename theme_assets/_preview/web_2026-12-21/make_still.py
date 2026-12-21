"""Build static sticker WebPs from downloaded Tenor GIFs (one chosen mid frame).
Usage: python -I make_still.py <web_dir> <out_dir> <preview_jpg> [maxdim]
"""
import sys, io
from PIL import Image, ImageDraw

web_dir, out_dir, prev_path = sys.argv[1], sys.argv[2], sys.argv[3]
maxdim = int(sys.argv[4]) if len(sys.argv) > 4 else 140

ITEMS = [
    ("t_ok1.gif",   "st_ok1.webp",   None),
    ("t_q3.gif",    "st_q3.webp",    None),
    ("t_vomit1.gif","st_vomit.webp", None),
    ("t_bunny.gif", "st_bunny.webp", None),
    ("t_q13.gif",   "st_q13.webp",   None),
    ("t_q4.gif",    "st_q4.webp",    None),
    ("t_wine.gif",  "st_wine.webp",  None),
    ("t_q2.gif",    "st_q2.webp",    None),
    ("t_q10.gif",   "st_q10.webp",   None),
    ("t_q7.gif",    "st_q7.webp",    None),
]

def content_crop(im, thr=232, pad=8):
    """Trim flat white/near-white margins so the sticker fills its tile."""
    rgb = im.convert("RGB")
    w, h = rgb.size
    small = rgb.resize((max(1, w // 4), max(1, h // 4)))
    px = small.load()
    sw, sh = small.size
    xs, ys = [], []
    for y in range(sh):
        for x in range(sw):
            r, g, b = px[x, y]
            if r < thr or g < thr or b < thr:
                xs.append(x); ys.append(y)
    if not xs:
        return rgb
    sx = w / sw; sy = h / sh
    l = max(0, int(min(xs) * sx) - pad * 4)
    t = max(0, int(min(ys) * sy) - pad * 4)
    r = min(w, int((max(xs) + 1) * sx) + pad * 4)
    b2 = min(h, int((max(ys) + 1) * sy) + pad * 4)
    if r - l < w * 0.25 or b2 - t < h * 0.25:
        return rgb
    return rgb.crop((l, t, r, b2))

tiles = []
total = 0
for src, dst, frame in ITEMS:
    im = Image.open(f"{web_dir}/{src}")
    n = getattr(im, "n_frames", 1)
    idx = frame if frame is not None else n // 2
    im.seek(min(idx, n - 1))
    fr = im.convert("RGB")
    fr = content_crop(fr)
    w, h = fr.size
    if max(w, h) > maxdim:
        s = maxdim / max(w, h)
        fr = fr.resize((max(1, round(w * s)), max(1, round(h * s))), Image.LANCZOS)
    buf = io.BytesIO()
    fr.save(buf, "WEBP", quality=62, method=6)
    data = buf.getvalue()
    with open(f"{out_dir}/{dst}", "wb") as f:
        f.write(data)
    total += len(data)
    print(f"{dst:16s} {fr.size[0]}x{fr.size[1]} {len(data):7d} B  (frame {idx}/{n})")
    tiles.append((dst, Image.open(io.BytesIO(data)).convert("RGB")))

print("TOTAL", total)
# preview sheet on dark wine bg with framed tiles
cols = 5
cw, ch = 190, 190
rows = (len(tiles) + cols - 1) // cols
sheet = Image.new("RGB", (cols * cw, rows * (ch + 24)), (20, 8, 22))
d = ImageDraw.Draw(sheet)
for i, (name, t) in enumerate(tiles):
    cx, cy = (i % cols) * cw + cw // 2, (i // cols) * (ch + 24)
    tw, th = t.size
    s = min(150 / tw, 150 / th)
    tt = t.resize((max(1, int(tw * s)), max(1, int(th * s))), Image.LANCZOS)
    x = cx - tt.size[0] // 2
    y = cy + 12 + (166 - tt.size[1]) // 2
    d.rounded_rectangle((x - 5, y - 5, x + tt.size[0] + 5, y + tt.size[1] + 5), radius=14, fill=(245, 196, 81))
    sheet.paste(tt, (x, y))
    d.text(((i % cols) * cw + 8, cy + 172), name, fill=(244, 233, 236))
sheet.save(prev_path, "JPEG", quality=82)
print("preview ->", prev_path)
