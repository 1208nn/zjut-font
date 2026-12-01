import json
import xml.etree.ElementTree as ET

import fontforge

from meta import COPYRIGHT, FAMILY, PS_NAME, SFD, TTF, OTF, VENDOR, VERSION

TOP = 880.0                        # 源图 y=0 对应的字体坐标
S = 900.0 / 48.715059352709105     # 统一缩放：原图高度映射到 900 units
info = json.load(open('chars/info.json', encoding='utf-8'))

f = fontforge.font()
f.em = 1000
f.ascent = 880
f.descent = 120
f.familyname = FAMILY
f.fontname = PS_NAME
f.fullname = FAMILY
f.weight = "Regular"
f.version = VERSION
f.copyright = COPYRIGHT
f.os2_vendor = VENDOR

glyphs = {}
for ch, (x0, y0, x1, y1) in info.items():
    k = 1000.0 / max(x1 - x0, y1 - y0)   # FontForge 会把单个 SVG 缩放到 em 框
    a = S / k
    g = f.createChar(ord(ch), f'uni{ord(ch):04X}')
    glyphs[ch] = g
    g.importOutlines(f'chars/{ch}.svg')
    g.transform((a, 0, 0, a, 500 - (x0 + x1) / 2 * S, TOP - f.ascent * a))
    g.width = 1000
    g.correctDirection()

# 繁体字复用同一字形：業、學
for simp, trad in (('业', '業'), ('学', '學')):
    glyphs[simp].altuni = ((ord(trad), -1, 0),)

f.selection.all()
f.removeOverlap()

# 校徽放在苹果 logo 使用的私用区码位 U+F8FF；轮廓方向由 prepare_logo.py 修正
logo = f.createChar(0xF8FF, 'uniF8FF')
logo.importOutlines('chars/logo.svg')
logo.transform((0.9, 0, 0, 0.9, 50, 88))  # 900x900，顶部 880、底部 -20
logo.width = 1000

# 横版标志（校徽 + 中英文），作为 liga 的输出字形，不单独编码
root = ET.parse('chars/badge.svg').getroot()
bw = float(root.get('width').replace('mm', ''))
bh = float(root.get('height').replace('mm', ''))
badge = f.createChar(-1, 'badge')
badge.importOutlines('chars/badge.svg')
a = (900.0 / bh) / (1000.0 / max(bw, bh))
badge.transform((a, 0, 0, a, 0, TOP - f.ascent * a))
badge.width = round(bw * 900.0 / bh)

# 空白字符没有轮廓，只需要字宽：半角、不断行、全角
for code, width, name in ((0x20, 500, 'space'), (0xA0, 500, 'uni00A0'), (0x3000, 1000, 'uni3000')):
    f.createChar(code, name).width = width

f.generate(TTF)
f.generate(OTF)
f.save(SFD)
