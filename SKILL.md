---
name: mengdi-zaoqidian
description: >-
  「梦迪早七点」微信公众号华丽高审美视觉创作、HD-2D 高精像素人物配图灵活重设计、2.35:1 封面精准合成、青黛鎏金 677px 全内联排版与微信草稿箱安全直推技能。适用于为「梦迪早七点」或同调性公众号撰写图文、制作华丽像素插画、生成公众号封面、升级高审美微信排版及推送草稿箱；永久禁用简笔画。
---

# 梦迪早七点（mengdi-zaoqidian）

面向「梦迪早七点」微信公众号的端到端高审美内容与视觉生产技能。以 **32-bit HD-2D 华丽像素叙事插画 + 青黛鎏金出版物级信息卡 + 677px 全内联微信排版 + 安全草稿箱直推** 为核心流水线。

**动笔前先过十二条。** 读[图文、口播与封面的注意力指南](./references/attention-first.md)，从本期材料找出读者手上的一件事、发生的变化、能证实它的一句话或画面。先把题眼、第一句、紧随的证据和封面的主动作想在一起，再拟题、列提纲、写文或构图。首段推进标题，摘要补条件，图注教人怎么看，结尾给可验证的收获。只写标题、只改一段或只换封面也适用，已确认的部分保持原样。全程内部判断，除非要求复盘，不交评分表。

## 一、审美铁律（永久红线）

1. **永久禁用简笔画**：严禁使用简笔画、火柴人、粗糙圆脸线条小人、低精度 8-bit 方块拼贴或高饱和花字。
2. **华丽高审美标准**：叙事配图统一采用《八方旅人》/ 精品日系与东方新国风 32-bit HD-2D 像素 CG 质感（丰富体积光影、精致网点过渡、电影级构图）；干货拆解配图采用「深靛蓝 × 暖米宣纸 × 鎏金 × 松石青黛」商业期刊信息卡风格，动静结合、克制华丽。
3. **零乱码文字铁律**：AI 生图原画内**严禁出现中文正文、英文单词、数字或水印**（Prompt 中必须明确要求 `ZERO text, ZERO letters, ZERO numbers, ZERO watermarks`）；封面大字、副标题与图注一律由前端 HTML/Chrome 高精度渲染合成。
4. **审片闭环**：封面、每张像素插画与 677px 整页排版交付前必须逐张目视核验，确认人物神韵一致、无多余肢体穿帮、文字无重叠或擦边、1:1 转发安全区完整。

## 二、像素形象灵活设计规范

内置唯一标准参考图：[assets/persona_pixel_ref.jpg](./assets/persona_pixel_ref.jpg)。

- **必须锁定的核心锚点**：温暖灵动的东亚年轻女性面容、明亮大眼暖棕眸、红润气色、侧分深棕刘海、高挽发髻、标志性松石青绿（`#4A7C73`）配色呼应，以及细腻柔和的 32-bit 像素笔触。
- **必须灵活重设计的维度**：**严禁死板套用原图温酒姿势与衣着**。每次生成前须依据当期主题重构服饰（如青绿鎏金旅人披风、英伦复古侦探斗篷与贝雷帽、新中式立领风衣配金边圆镜、早七点青绿盘扣针织开衫）、道具、光影时空与互动表演。
- 详细色板令牌、多题材变装词库与 HD-2D Prompt 黄金模板见：[references/visual-and-persona-guide.md](./references/visual-and-persona-guide.md)。

## 三、标准五步端到端工作流

### Step 1：文稿与图文节奏规划
- **钩子与留存设计**：拟题、写开篇、规划中段衔接与封面/插画错位构图时，参考 [references/hook-and-attention-guide.md](./references/hook-and-attention-guide.md)（含 3C 校准、15 套常青标题骨架、自然 3P 开篇、顺势衔接、5 种视觉构图及发前 5 选 1 筛查；用户已定标题或仅做局部修改时尊重既有边界）。
- 行文自然真挚、短段留白、有画面感与信息密度；避免「首先 / 其次 / 最后 / 综上所述 / 值得注意的是 / 说白了 / 本质上 / 换句话说」等套话。
- 标点克制整洁（正文推荐少用或不用冒号、破折号、弯双引号，引用强调改用 `「」`）。
- 顶部可放 `# 备选标题` 编号列表与 `---` 分隔线，供排版脚本自动生成标题切换按钮。
- 图文节奏建议采用 **1 张 2.35:1 华丽像素封面 + 2～4 张 HD-2D 像素叙事大片 + 2～3 张精品信息卡** 交替编排。

### Step 2：灵活重设计 HD-2D 高精像素原画
- 构图先选正文能证明的那个动作。把它放到缩略图里也认得出的位置，再安排人物、留白和装饰。封面标题、短字与图像各补一层信息。
- 每张原画使用 `16:9` 横版高清规格，并显式传入 `./assets/persona_pixel_ref.jpg` 作为人物参考。
- 封面原画须在中央/中上区域预留开阔深邃的负空间，方便后续叠加白金双色标题。
- 每次生成后立即用看图工具逐张审片：如出现乱码文字、五官失真或与场景不协调，单独返工重绘该张。

### Step 3：合成 2.35:1（1410×600）华丽像素封面
只换封面也先对照[十二条的封面栏](./references/attention-first.md)。先缩看头条和方形转发图，主体、关键动作和必要条件都应留下，再放大查字。
使用 [`scripts/render_pixel_cover.py`](./scripts/render_pixel_cover.py) 将原画与精准排版标题合成为微信头条封面（文字严格居中落入中央 `600×600` 的 1:1 转发安全区）：

```bash
python3 scripts/render_pixel_cover.py \
  --bg /path/to/cover_art_raw.jpg \
  --out /path/to/article_dir/cover_235x100.jpg \
  --pill "AI 认知拆解 · 专题" \
  --line1 "主标题第一行" \
  --line2 "主标题第二行" \
  --sub "副标题第一行\n副标题第二行" \
  --author "梦迪早七点" \
  --meta-left "AI COGNITION · 2026" \
  --meta-right "DEEP READ"
```

- 如人物主体位于右侧或左侧，可通过 `--offset-x -60` 或 `--title-size 48` 微调标题位置与字号，确保文字与人物轮廓留出充裕呼吸空间。
- 合成后必须亲眼查看生成的 `cover_235x100.jpg`。

### Step 4：生成青黛鎏金 677px 全内联微信排版页
使用 [`scripts/render_wechat_article.py`](./scripts/render_wechat_article.py) 同时产出双视口预览页 `wechat_preview.html` 与纯内联正文片段 `wechat_body_pure.html`：

```bash
python3 scripts/render_wechat_article.py \
  --markdown /path/to/article_dir/article_publish.md \
  --out-dir /path/to/article_dir \
  --cover cover_235x100.jpg \
  --account "梦迪早七点"
```

- `## 章节名` 自动渲染为松石青黛药丸章节标；`> 金句` 自动渲染为暖米宣纸青黛左框引用卡；`![图注](相对路径)` 自动套用细框画布与居中鎏金菱形图注。
- 也可通过 `--callouts rules.json` 精细指定普通段落升级为金句卡或前置章节徽章。
- 输出后需用无头或真实浏览器检查桌面 `677px` 与手机 `390px` 视图，确认全部配图加载完整、无横向溢出。

### Step 5：安全直推微信公众号草稿箱
> **安全红线**：绝不在终端日志、脚本输出或聊天回复中打印 AppID、AppSecret 或 `access_token`。凭证文件仅由脚本在内存中读取解析。

使用 [`scripts/push_wechat_draft.py`](./scripts/push_wechat_draft.py) 直推草稿箱（仅存草稿，绝不触发群发）：

```bash
python3 scripts/push_wechat_draft.py \
  --creds /path/to/wechat_credentials.txt \
  --title "最终选定的文章标题" \
  --author "梦迪" \
  --digest "不超过 54 字的精彩摘要" \
  --cover /path/to/article_dir/cover_235x100.jpg \
  --html /path/to/article_dir/wechat_body_pure.html \
  --base-dir /path/to/article_dir
```

## 四、常见问题与底线处理

- **`errcode=40164`（invalid ip）**：提示用户将报错中的本机公网 IP 加入公众号后台「设置与开发 → 基本配置 → IP 白名单」后重试。
- **`errcode=40006`（invalid media size）**：单张图片超过微信 10MB 上限，先压缩或调整宽度至 `1344–1440px` 再推送。
- **生图接口限流（HTTP `429 RESOURCE_EXHAUSTED`）**：如实告知哪些场景已完成、哪些因额度受限暂未生成；严禁用简笔画或粗糙图敷衍替代。
