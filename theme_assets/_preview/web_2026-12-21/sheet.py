import sys, os, glob
from PIL import Image, ImageDraw
src = sys.argv[1]; out = sys.argv[2]
files = sorted(f for f in glob.glob(os.path.join(src, 't_*.gif')))
cols, tw, th, lab = 6, 190, 170, 18
rows = (len(files)+cols-1)//cols
sheet = Image.new('RGB', (cols*tw, rows*(th+lab)), (30,30,30))
d = ImageDraw.Draw(sheet)
for i, f in enumerate(files):
    try:
        im = Image.open(f)
        n = getattr(im, 'n_frames', 1)
        im.seek(min(n-1, max(0, int(n*0.35))))
        fr = im.convert('RGBA')
        fr.thumbnail((tw-6, th-6))
        bg = Image.new('RGBA', fr.size, (60,60,60,255))
        bg.alpha_composite(fr)
        x = (i%cols)*tw; y = (i//cols)*(th+lab)
        sheet.paste(bg.convert('RGB'), (x+3, y+3))
        d.text((x+4, y+th), f"{os.path.basename(f)} n={n}", fill=(255,220,120))
    except Exception as e:
        print('ERR', f, e)
sheet.save(out, quality=80)
print('ok', len(files), sheet.size)
