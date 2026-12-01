# 沫若工大行书

浙江工业大学六字书法字标字体，字形取自 [`zjut-font.svg`](zjut-font.svg)，校徽取自 [`zjut-logo.svg`](zjut-logo.svg)。

![效果预览](sample.png)

## 字体信息

| 项目 | 值 |
| --- | --- |
| 字体名 | 沫若工大行书 |
| PostScript 名 | MoruoGongdaXingshu-Regular |
| 版本 | 1.6 |
| 字重 | Regular |
| 成品 | `MoruoGongdaXingshu-Regular.ttf` / `.otf` |
| 书写 | 郭沫若 |
| 制作 | 1208nn |

## 字符

| 字符 | 码位 | 说明 |
| --- | --- | --- |
| 浙 | U+6D59 | 原有字形 |
| 江 | U+6C5F | 原有字形 |
| 工 | U+5DE5 | 原有字形 |
| 业 / 業 | U+4E1A / U+696D | 共用「业」字形 |
| 大 | U+5927 | 原有字形 |
| 学 / 學 | U+5B66 / U+5B78 | 共用「学」字形 |
| 空格 / 不断行空格 / 全角空格 | U+0020 / U+00A0 / U+3000 | 无轮廓，宽度 500 / 500 / 1000 |
| 校徽 | U+F8FF | 私用区，与苹果 logo 相同码位 |

7 个有码位的字形、3 个空白字符，共 12 个码位；另有 1 个未编码的连字字形（横版标志）。`業`、`學` 目前复用简体轮廓，不包含繁体字形本身。

U+F8FF 是苹果系统用于显示 Apple logo 的私用区码位；本字体在该位置放的是校徽，只有使用本字体时才会显示校徽，其他字体仍可能显示苹果 logo 或方框。

## 连字

输入「浙江工业大学」会通过 `liga` 替换为 [`badge.svg`](badge.svg) 的完整横版标志（校徽 + 中文 + 英文）。

![横版标志](badge.svg)

Word 中需启用标准连字（默认关闭）：**字体 → 高级 → 连字 → 标准**。未启用时显示普通文字。

注意：U+F8FF 属于 Common 脚本，浏览器和 Word 会把它与汉字拆成不同的 shaping run，因此 **`U+F8FF + 浙江工业大学` 不能触发跨 run 连字**。单独输入 U+F8FF 仍显示校徽；要横版标志请直接输入「浙江工业大学」。

[`test.html`](test.html) 提供了一个浏览器测试页。

字体只包含这些字形和空白字符，不含拉丁字母、数字和标点；缺字时请设置回退字体。

## 安装

- **Windows**：双击 TTF，或右键选择“安装”。
- **macOS**：双击后用“字体册”安装。
- **Linux**：

  ```sh
  mkdir -p ~/.local/share/fonts
  cp MoruoGongdaXingshu-Regular.ttf ~/.local/share/fonts/
  fc-cache -f
  ```

网页中使用：

```css
@font-face {
  font-family: "沫若工大行书";
  src: url("MoruoGongdaXingshu-Regular.ttf") format("truetype");
}

.logo {
  font-family: "沫若工大行书", sans-serif;
}
```

## 从源码构建

依赖 [FontForge](https://fontforge.org/)（提供 `ffpython`）和 [uv](https://docs.astral.sh/uv/)（会自动安装 fontTools、Pillow）：

```sh
uv run --with fonttools python make_chars.py
uv run --with fonttools python prepare_logo.py
ffpython build_font.py
uv run --with fonttools python localize_names.py
uv run --with fonttools python add_liga.py
uv run --with pillow python render_sample.py
```

Windows 下 `ffpython` 通常位于 FontForge 安装目录的 `bin` 文件夹。`chars/` 和 `*.sfd` 是构建中间产物，已被 `.gitignore` 忽略。

## 版权

- 书写：郭沫若
- 字体制作：Copyright © 2026 1208nn
- 书法作品与字体文件的权利归属不同，公开分发前请确认相关授权。
