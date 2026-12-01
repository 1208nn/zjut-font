import re, json, xml.etree.ElementTree as ET
from fontTools.pens.boundsPen import BoundsPen
from fontTools.svgLib.path import parse_path

svg = open('zjut-font.svg', encoding='utf-8').read()
root = ET.fromstring(svg)
NS = '{http://www.w3.org/2000/svg}'
g = root.find(f'{NS}g')
TX, TY = 31.485435, -44.45

chars = [
    ('浙', ['path214', 'path215']),
    ('江', ['path203', 'path204']),
    ('工', ['path205']),
    ('业', ['path206', 'path207', 'path208', 'path209']),
    ('大', ['path210', 'path211']),
    ('学', ['path212', 'path213']),
]
paths = {p.get('id'): p for p in g.findall(f'{NS}path')}

def bbox_of(el):
    bp = BoundsPen(None)
    parse_path(el.get('d'), bp)
    x0, y0, x1, y1 = bp.bounds
    return x0 + TX, y0 + TY, x1 + TX, y1 + TY

info = {}
for ch, ids in chars:
    bx = [bbox_of(paths[i]) for i in ids]
    x0 = min(b[0] for b in bx); y0 = min(b[1] for b in bx)
    x1 = max(b[2] for b in bx); y1 = max(b[3] for b in bx)
    info[ch] = dict(ids=ids, bbox=[x0, y0, x1, y1])
    inner = '\n'.join(
        '    <path id="%s" d="%s" style="%s" />' % (i, paths[i].get('d'), paths[i].get('style'))
        for i in ids)
    out = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{x1-x0:.4f}mm" height="{y1-y0:.4f}mm" viewBox="{x0:.4f} {y0:.4f} {x1-x0:.4f} {y1-y0:.4f}">
  <g transform="translate({TX}, {TY})">
{inner}
  </g>
</svg>
'''
    open(f'chars/{ch}.svg', 'w', encoding='utf-8').write(out)

json.dump(info, open('chars/info.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print(json.dumps(info, ensure_ascii=False, indent=1))
