import fontforge, json

# 生成后需运行 localize_names.py 写入完整名称与版权信息
TOP = 880.0           # source y=0 maps here
S = 900.0 / 48.715059352709105  # uniform units per mm, art height -> 900
info = json.load(open('chars/info.json', encoding='utf-8'))

f = fontforge.font()
f.em = 1000
f.ascent = 880
f.descent = 120
f.familyname = "沫若工大行书"
f.fontname = "MoruoGongdaXingshu-Regular"
f.fullname = "沫若工大行书"
f.weight = "Regular"
f.version = "1.2"
f.copyright = "Copyright © 2026 1208nn（字体制作）；书写：郭沫若"
f.os2_vendor = "1208"

glyphs = {}
for ch, d in info.items():
    x0, y0, x1, y1 = d['bbox']
    w, h = x1 - x0, y1 - y0
    k = 1000.0 / max(w, h)          # FontForge normalises each imported SVG to the em box
    a = S / k
    cx = (x0 + x1) / 2
    g = f.createChar(ord(ch), f'uni{ord(ch):04X}')
    glyphs[ch] = g
    g.importOutlines(f'chars/{ch}.svg')
    g.transform((a, 0, 0, a, 500 - cx * S, TOP - f.ascent * a))
    g.width = 1000
    g.correctDirection()
    bb = g.boundingBox()
    print(ch, 'bbox', tuple(round(v, 1) for v in bb), 'width', g.width)

# 繁体字复用同一字形：業、學
for simp, trad in (('业', '業'), ('学', '學')):
    glyphs[simp].altuni = ((ord(trad), -1, 0),)

f.selection.all()
f.removeOverlap()
f.generate('MoruoGongdaXingshu-Regular.ttf', flags=('opentype',))
f.generate('MoruoGongdaXingshu-Regular.otf')
f.save('MoruoGongdaXingshu.sfd')
