from PIL import Image, ImageFilter, ImageEnhance
import glob, sys
bg = Image.open('keyframes/test_c03.png').convert('RGB').resize((1920,1080))
blur = ImageEnhance.Brightness(bg.filter(ImageFilter.GaussianBlur(14))).enhance(.85).convert('RGBA')
tag = sys.argv[1] if len(sys.argv) > 1 else 'end'
fs = sorted(glob.glob(f'graficos/stills2/s*_{tag}.png'))
tiles=[]
for f in fs:
    b = blur.copy(); b.alpha_composite(Image.open(f).convert('RGBA')); tiles.append(b.convert('RGB').resize((640,360)))
for k in range(0, len(tiles), 6):
    sheet = Image.new('RGB', (1280, 1080))
    for i, t in enumerate(tiles[k:k+6]): sheet.paste(t, ((i%2)*640, (i//2)*360))
    sheet.save(f'graficos/stills2/sheet_{tag}_{k//6}.jpg', quality=85)
print(len(tiles), [f.split('/')[-1] for f in fs])
