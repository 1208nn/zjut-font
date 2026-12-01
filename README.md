# 沫若工大行书

“浙江工业大学”六字书法字标字体。含 `業`（U+696D）、`學`（U+5B78）两个繁体码位，复用简体字形。

- `MoruoGongdaXingshu-Regular.ttf` / `.otf`：成品字体
- `zjut-font.svg`：原始字标
- `sample.png`：效果预览

## 构建

需要 FontForge（提供 `ffpython`）和 [uv](https://docs.astral.sh/uv/)：

```sh
uv run --with fonttools python make_chars.py
ffpython build_font.py
uv run --with fonttools python localize_names.py
uv run --with pillow python render_sample.py
```

`chars/` 和 `*.sfd` 是构建中间产物，已被 `.gitignore` 忽略。

## 字体信息

- 字体名：沫若工大行书
- 版本：1.2
- 书写：郭沫若；制作：1208nn
