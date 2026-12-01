import os
import xml.etree.ElementTree as ET

from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.reverseContourPen import ReverseContourPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.svgLib.path import parse_path

SVG = 'http://www.w3.org/2000/svg'
os.makedirs('chars', exist_ok=True)
ET.register_namespace('', SVG)
ET.register_namespace('inkscape', 'http://www.inkscape.org/namespaces/inkscape')
ET.register_namespace('sodipodi', 'http://sodipodi.sourceforge.net/DTD/sodipodi-0.dtd')

def contours(d):
    pen = RecordingPen()
    parse_path(d, pen)
    out, cur = [], []
    for op, args in pen.value:
        if op == 'moveTo':
            if cur:
                out.append(cur)
            cur = [(op, args)]
        elif op == 'closePath':
            cur.append((op, args))
            out.append(cur)
            cur = []
        else:
            cur.append((op, args))
    if cur:
        out.append(cur)
    return out

def bbox(ops):
    pts = [p for _, args in ops for p in args if isinstance(p, tuple)]
    return (min(p[0] for p in pts), min(p[1] for p in pts),
            max(p[0] for p in pts), max(p[1] for p in pts))

def reverse(ops):
    src = RecordingPen()
    for op, args in ops:
        getattr(src, op)(*args)
    dst = RecordingPen()
    src.replay(ReverseContourPen(dst))
    return dst.value

def to_path(conts):
    pen = SVGPathPen(None)
    for ops in conts:
        for op, args in ops:
            getattr(pen, op)(*args)
    return pen.getCommands()

def fix_evenodd(d):
    """evenodd 轮廓按嵌套深度反转奇数层，转成 nonzero 后 FontForge 才不会填实圆环。"""
    conts = contours(d)
    boxes = [bbox(c) for c in conts]
    fixed = []
    for i, (ops, box) in enumerate(zip(conts, boxes)):
        depth = sum(
            1 for j, other in enumerate(boxes)
            if j != i and other[0] <= box[0] and other[1] <= box[1]
            and other[2] >= box[2] and other[3] >= box[3]
            and other != box
        )
        fixed.append(reverse(ops) if depth % 2 else ops)
    return to_path(fixed)

def prepare(src, dst):
    tree = ET.parse(src)
    for path in tree.getroot().iter(f'{{{SVG}}}path'):
        style = path.get('style', '')
        if 'fill-rule:evenodd' in style:
            path.set('d', fix_evenodd(path.get('d')))
            path.set('style', style.replace('fill-rule:evenodd', 'fill-rule:nonzero'))
    tree.write(dst, encoding='utf-8', xml_declaration=True)

prepare('zjut-logo.svg', 'chars/logo.svg')
prepare('badge.svg', 'chars/badge.svg')
