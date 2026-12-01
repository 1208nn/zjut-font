from PIL import Image, ImageDraw, ImageFont

from meta import TTF, VERSION

img = Image.new("RGB", (1000, 620), "white")
d = ImageDraw.Draw(img)
logo = ImageFont.truetype(TTF, 150)
label = ImageFont.load_default(size=20)

d.text((30, 8), f"Moruo Gongda Xingshu v{VERSION}  |  calligraphy: Guo Moruo  |  production: 1208nn",
       font=label, fill="black")
d.text((30, 45), "Simplified input", font=label, fill="black")
d.text((30, 75), "浙江工业大学", font=logo, fill=(0x20, 0x56, 0xae))
d.text((30, 245), "Traditional input (same outlines)", font=label, fill="black")
d.text((30, 275), "浙江工業大學", font=logo, fill=(0x20, 0x56, 0xae))
d.text((30, 440), "School badge  U+F8FF", font=label, fill="black")
d.text((30, 475), "\uf8ff", font=logo, fill=(0x20, 0x56, 0xae))
img.save("sample.png")

# 两种输入必须渲染成同一组字形
a = img.crop((30, 75, 930, 230))
b = img.crop((30, 275, 930, 430))
assert a.tobytes() == b.tobytes(), "traditional differs from simplified"
for ch in "浙江工業大學" + "\uf8ff":
    assert logo.getbbox(ch)[2] > 0, ch
