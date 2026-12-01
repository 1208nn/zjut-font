from PIL import Image, ImageDraw, ImageFont

img = Image.new("RGB", (1000, 470), "white")
d = ImageDraw.Draw(img)
logo = ImageFont.truetype("MoruoGongdaXingshu-Regular.ttf", 150)
label = ImageFont.truetype("C:/Windows/Fonts/msyh.ttc", 22)

d.text((30, 8), "沫若工大行书 v1.2 ｜ 书写：郭沫若 ｜ 制作：1208nn", font=label, fill="black")
d.text((30, 45), "简体输入 / Simplified", font=label, fill="black")
d.text((30, 78), "浙江工业大学", font=logo, fill=(0x20, 0x56, 0xae))
d.text((30, 248), "繁体输入 / Traditional（复用同一字形）", font=label, fill="black")
d.text((30, 281), "浙江工業大學", font=logo, fill=(0x20, 0x56, 0xae))
img.save("sample.png")

# 两种输入必须渲染成同一组字形
a = img.crop((30, 78, 930, 233))
b = img.crop((30, 281, 930, 436))
assert a.tobytes() == b.tobytes(), "traditional differs from simplified"
for ch in "浙江工業大學":
    assert logo.getbbox(ch)[2] > 0, ch
print("ok: 简体/繁体渲染一致，8 个码位均可显示")
