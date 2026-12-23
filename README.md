# mengdi-zaoqidian

「梦迪早七点」微信公众号专属的**华丽高审美 HD-2D 像素视觉创作、2.35:1 封面精准合成、青黛鎏金 677px 全内联排版与微信草稿箱安全直推**跨 Agent 技能包。可直接供 **Antigravity、Claude Code、Codex、Cursor** 等支持 Markdown 技能与 Python 3 的 Agent 复用。

## 核心特点

- **审美铁律（永久禁用简笔画）**：彻底杜绝简笔画、火柴人、粗糙线条小人与低精度 8-bit 方块；坚持 32-bit HD-2D 电影级像素艺术与深靛蓝/暖米宣纸/鎏金/松石青黛商业期刊信息卡混搭。
- **专属像素形象灵活重设计**：内置标准形象锚点 [assets/persona_pixel_ref.jpg](./assets/persona_pixel_ref.jpg)，锁定五官神韵与松石青绿（`#4A7C73`）主色锚点，随每期题材灵活重设计服饰、道具与时空场景，绝不死板套用原图温酒姿势。
- **零乱码文字合成管线**：AI 原画严格不生成中文正文文字，由 `render_pixel_cover.py` 基于无头 Chrome 精准合成 `1410×600`（2.35:1）封面，标题严控在中央 `600×600` 1:1 转发安全区。
- **青黛鎏金 677px 全内联微信排版**：`render_wechat_article.py` 一键输出双视口预览页 `wechat_preview.html`（桌面 677px / 手机 390px / 备选标题切换 / 一键复制富文本）与纯内联 `wechat_body_pure.html`。
- **安全直推微信草稿箱**：`push_wechat_draft.py` 仅在内存中读取本地凭证文件（绝不打印 AppID / AppSecret / `access_token`），自动上传封面与内嵌配图至微信永久素材库，仅存草稿绝不触发群发。
- **零第三方 Python 依赖**：全部脚本仅依赖 Python 3 标准库（封面合成需本机 Chrome/Chromium 与 macOS `sips` 或 `ffmpeg`）。

## 一键安装

```bash
curl -fsSL https://raw.githubusercontent.com/didi4007/mengdi-zaoqidian/main/install.sh | bash
```

或手动克隆：

```bash
git clone https://github.com/didi4007/mengdi-zaoqidian.git ~/.agents/skills/mengdi-zaoqidian
```

## CLI 快速使用

### 1. 合成 2.35:1（1410×600）华丽像素封面

```bash
python3 "$HOME/.agents/skills/mengdi-zaoqidian/scripts/render_pixel_cover.py" \
  --bg /path/to/cover_art_raw.jpg \
  --out /path/to/article_dir/cover_235x100.jpg \
  --pill "AI 认知拆解 · 达克效应" \
  --line1 "用 AI 大模型看懂" \
  --line2 "什么叫达克效应" \
  --sub "为什么越刚上手的人越敢下判断\n真正的高手反而最克制" \
  --author "梦迪早七点"
```

### 2. 生成青黛鎏金 677px 预览页与纯内联正文

```bash
python3 "$HOME/.agents/skills/mengdi-zaoqidian/scripts/render_wechat_article.py" \
  --markdown /path/to/article_dir/article_publish.md \
  --out-dir /path/to/article_dir \
  --cover cover_235x100.jpg \
  --account "梦迪早七点"
```

### 3. 安全推送至微信公众号草稿箱

```bash
python3 "$HOME/.agents/skills/mengdi-zaoqidian/scripts/push_wechat_draft.py" \
  --creds /path/to/wechat_credentials.txt \
  --title "文章标题" \
  --author "梦迪" \
  --digest "文章摘要" \
  --cover /path/to/article_dir/cover_235x100.jpg \
  --html /path/to/article_dir/wechat_body_pure.html \
  --base-dir /path/to/article_dir
```

## 规范文档

- 完整工作流与红线说明：[SKILL.md](./SKILL.md)
- 色板令牌、形象锚点与 HD-2D Prompt 模板：[references/visual-and-persona-guide.md](./references/visual-and-persona-guide.md)
