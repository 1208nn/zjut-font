from fontTools.ttLib import TTFont

from meta import COPYRIGHT, DESIGNER, FAMILY, MANUFACTURER, OTF, PS_NAME, TTF, VENDOR, VERSION

for fn in (TTF, OTF):
    f = TTFont(fn)
    name = f['name']
    # FontForge 会写旧 Macintosh 名称；统一改由 Windows Unicode 记录承载中文名
    name.names = [n for n in name.names if n.platformID != 1]
    for lang in (0x0409, 0x0804):          # English (US), Chinese (PRC)
        for nid, value in (
            (1, FAMILY), (4, FAMILY), (16, FAMILY),
            (2, "Regular"), (17, "Regular"),
            (0, COPYRIGHT), (3, f"{PS_NAME}; {VERSION}; {MANUFACTURER}"),
            (5, f"Version {VERSION}"), (6, PS_NAME),
            (8, MANUFACTURER), (9, DESIGNER),
        ):
            name.setName(value, nid, 3, 1, lang)
    f['head'].fontRevision = float(VERSION)
    o = f['OS/2']
    o.achVendID = VENDOR
    # Word 依据代码页范围判断字体能否作为中文（东亚）字体：936 简体 / 950 繁体
    o.ulCodePageRange1 |= (1 << 18) | (1 << 20)
    o.fsSelection |= 0x40  # REGULAR
    f.save(fn)
