from fontTools.ttLib import TTFont

FAMILY = "沫若工大行书"
VERSION = "1.2"
COPYRIGHT = "Copyright © 2026 1208nn（字体制作）；书写：郭沫若"
DESIGNER = "郭沫若（书写）、1208nn（制作）"
MANUFACTURER = "1208nn"
PS_NAME = "MoruoGongdaXingshu-Regular"
FILES = ["MoruoGongdaXingshu-Regular.ttf", "MoruoGongdaXingshu-Regular.otf"]

for fn in FILES:
    f = TTFont(fn)
    name = f["name"]
    # 去掉 FontForge 生成的旧 Macintosh 名称，避免残留旧字体名
    name.names = [n for n in name.names if n.platformID != 1]
    for lang in (0x0409, 0x0804):          # English (US), Chinese (PRC)
        for nid, value in (
            (1, FAMILY), (4, FAMILY), (16, FAMILY),
            (2, "Regular"), (17, "Regular"),
            (0, COPYRIGHT), (3, f"{PS_NAME}; {VERSION}; 1208nn"),
            (5, f"Version {VERSION}"), (6, PS_NAME),
            (8, MANUFACTURER), (9, DESIGNER),
        ):
            name.setName(value, nid, 3, 1, lang)
    f["head"].fontRevision = float(VERSION)
    f["OS/2"].achVendID = "1208"
    f.save(fn)
    print(fn, "ok")
