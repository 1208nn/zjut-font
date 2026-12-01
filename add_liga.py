from fontTools.feaLib.builder import addOpenTypeFeatures
from fontTools.ttLib import TTFont

from meta import OTF, TTF

for fn in (TTF, OTF):
    font = TTFont(fn)
    if 'GSUB' not in font:
        addOpenTypeFeatures(font, 'badge.fea')
        font.save(fn)
