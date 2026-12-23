# 「梦迪早七点」视觉令牌与像素形象设计手册

本手册配套 [SKILL.md](../SKILL.md) 使用，用于保证「梦迪早七点」每期公众号文章在保持鲜明个人辨识度的同时，呈现丰富多变、华丽克制的视觉体验。

---

## 一、品牌视觉色板令牌

| 用途 | 色值 | 适用场景 |
| :--- | :--- | :--- |
| 松石青黛（主标志色） | `#4A7C73` / `#2E665C` | 像素女主核心服饰锚点、金句卡左侧竖边、章节徽章文字 |
| 浅青黛微透底 | `#EEF5F3` | 章节药丸徽章背景 |
| 青黛细描边 | `#BDD6CF` | 章节徽章描边 |
| 鎏金（高光强调色） | `#C99242` / `#EBC074` | 封面副行标题、边框细线、章节序号、图注菱形装饰 |
| 深靛蓝夜空 | `#0B1422` / `#101827` | 封面夜景主基调、信息卡重点模块 |
| 暖米宣纸 | `#FAF7F0` / `#F8F6F1` | 金句引用卡片底色、画框衬底、商业信息卡底色 |
| 深炭正文 | `#2B303A` | 公众号正文文字，阅读柔和不刺眼 |
| 灰青辅助 | `#5D6D6A` | 图片居中说明文字 |

---

## 二、像素形象：核心锚点 vs 灵活重设计

标准参考图：[../assets/persona_pixel_ref.jpg](../assets/persona_pixel_ref.jpg)

| 维度 | 必须保留（锁定辨识度） | 必须随主题重设计（拒绝生硬套用） |
| :--- | :--- | :--- |
| 面部与五官 | 温暖灵动的东亚年轻女性脸型、大眼暖棕眸、红润气色、亲和眉眼 | 表情随剧情切换（洞悉微笑、扶额无奈、专注校对、眺望沉思） |
| 发型与发色 | 深棕色头发、侧分刘海、高挽发髻/丸子头 | 头饰灵活变化（青绿丝带发带、青绿贝雷帽、细金簪） |
| 色彩签名 | 标志性松石青绿（`#4A7C73`）在穿搭或随身道具中自然呼应 | 具体服饰形制全面贴合题材时空与氛围 |
| 画风精度 | 细腻柔和的 32-bit HD-2D 高精像素笔触与精致光影 | 场景构图、镜头景别、天气光效与配角道具 |
| 动作与构图 | 自然舒展、有叙事张力 | 绝不反复套用原图的温酒托碗正面半身姿势 |

---

## 三、多题材服饰与场景灵活重设计库

- **AI / 科技 / 认知拆解类**
  - 穿搭：青绿与暗金滚边星海旅人长披风、或新中式松石青绿立领风衣配细金边圆眼镜
  - 道具：发光青铜星象提灯、悬浮全息书卷、清澈放大镜、鎏金校对笔
  - 场景：晨曦云海悬崖高原、古典赛博镜像大厅、早七点丁达尔光束云端书房
- **历史 / 心理 / 经典故事类**
  - 穿搭：英伦复古松石青绿格纹侦探斗篷配同色贝雷帽、或青绿油纸伞雨夜行者装束
  - 道具：皮面笔记本与羽毛笔、青铜放大镜、古旧卷宗
  - 场景：1995 年暖金大理石复古银行大厅、雷雨迷雾峡谷、灯火阑珊长街
- **职场 / 商业 / 洞察方法论类**
  - 穿搭：利落青黛修身西装外套内搭米白衬衫、暖金几何胸针
  - 道具：温润青瓷茶盏、秩序井然的蓝金节点看板
  - 场景：采光通透的现代东方书斋、高空观景策展大厅
- **生活 / 节气 / 品牌文化类**
  - 穿搭：雅致松石青绿盘扣现代针织衫或改良茶服
  - 彩蛋：书架或窗边可低调点缀一两只小巧复古酒坛与绿植，轻巧呼应品牌基因

---

## 四、HD-2D 高精像素 Prompt 黄金结构模板

每次调用生图工具时，按以下 6 段结构组织英文 Prompt，并附上参考图 `assets/persona_pixel_ref.jpg`：

1. **Style Lock（画风锁定）**
   `Ultra-gorgeous, high-detail 32-bit HD-2D pixel art illustration (Octopath Traveler / boutique cinematic East Asian fantasy pixel CG quality, rich volumetric lighting, fine dithering, atmospheric particles, NOT rough 8-bit blocks, NOT stick figures or flat doodles).`
2. **Aspect & Shot（画幅与景别）**
   `16:9 wide cinematic landscape, high resolution, rich multi-layered depth.`
3. **Likeness Anchor（形象锁定但拒绝照搬）**
   `Preserve the exact facial likeness from the reference image (bright expressive large warm-brown eyes, rosy cheeks, side-parted dark brown bangs, neat updo) and signature teal-green (#4A7C73) color anchor, but DO NOT copy the original tavern wine-warming pose or outfit verbatim — flexibly redesign her into [当期新造型与道具].`
4. **Scene & Storytelling（具体场景与光影叙事）**
   明确前景、中景、远景、光源方向、空气粒子与情绪对比（如「左暗右暖」「表象金碧辉煌 vs 幕后电线乱飞」）。
5. **Typography Safe Space（如为封面）**
   `Keep the CENTER and UPPER-CENTER area open, calm deep indigo starry night sky with faint mist (no bright busy objects crossing the center), so centered title typography sits cleanly over it.`
6. **Zero Text Guardrail（零乱码铁律）**
   `Strict constraint: ZERO text, ZERO Chinese characters, ZERO English letters, ZERO numbers, ZERO watermarks, ZERO borders/frames anywhere in the image.`

---

## 五、反面禁用清单

- 禁用简笔画、火柴人、圆圈笑脸小人、单色粗描边扁平卡通
- 禁用粗糙大颗粒 8-bit 方块马赛克
- 禁用高饱和红绿荧光色块堆砌
- 禁用在 AI 生图中直接写大段中文标题或数据表格
- 禁用直接抠图或死板复制原图温酒动作到无关场景
