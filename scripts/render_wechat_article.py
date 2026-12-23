#!/usr/bin/env python3
"""Render '梦迪早七点' teal-gold-ivory 677px WeChat preview HTML and pure inline body HTML.

Zero third-party dependencies (Python 3 stdlib only).
"""

import argparse
import datetime
import html
import json
import re
from pathlib import Path


def parse_markdown(raw: str):
    """Split optional `# 备选标题` header block (separated by `---`) from article body."""
    titles = []
    body = raw
    if "\n---\n" in raw:
        head, rest = raw.split("\n---\n", 1)
        found = []
        for line in head.splitlines():
            m = re.match(r"^\d+\.\s+(.*)$", line.strip())
            if m:
                found.append(m.group(1).strip())
        if found:
            titles = found
            body = rest
    return titles, body


def style_emphasis(text: str, terms) -> str:
    escaped = html.escape(text)
    escaped = re.sub(r"\*\*(.+?)\*\*", r'<strong style="color:#101827;font-weight:700;">\1</strong>', escaped)
    for term in terms:
        e_term = html.escape(term)
        if e_term in escaped:
            escaped = escaped.replace(
                e_term,
                f'<strong style="color:#101827;font-weight:600;">{e_term}</strong>',
                1,
            )
    return escaped


def render_blocks(body: str, cfg: dict):
    callouts = set(cfg.get("callouts", []))
    dividers = cfg.get("dividers", {})  # exact paragraph -> [num, label]
    emphasis_terms = cfg.get("emphasis_terms", [])
    lead_prefixes = tuple(cfg.get("lead_prefixes", []))
    signoff_prefixes = tuple(cfg.get("signoff_prefixes", ["以上，如果这篇文章", "我是梦迪，感谢你的阅读"]))

    blocks = []
    img_count = 0
    char_count = 0
    auto_sec_idx = 0
    signoff_started = False

    for raw_para in re.split(r"\n\s*\n", body.strip()):
        para = raw_para.strip()
        if not para:
            continue

        # Explicit divider before exact matching paragraph
        if para in dividers:
            sec_num, sec_label = dividers[para]
            blocks.append(
                f'''<section style="margin:36px 0 22px 0;text-align:center;">
  <span style="display:inline-block;padding:5px 16px;border-radius:999px;background:#EEF5F3;border:1px solid #BDD6CF;color:#26584F;font-size:12px;font-weight:700;letter-spacing:0.16em;"><span style="color:#B8822E;">{html.escape(sec_num)}</span> &nbsp;·&nbsp; {html.escape(sec_label)}</span>
</section>'''
            )

        # Markdown `##` heading -> teal-gold pill section badge
        if re.match(r"^#{2,3}\s+", para):
            heading = re.sub(r"^#{2,3}\s+", "", para).strip()
            auto_sec_idx += 1
            num_str = f"{auto_sec_idx:02d}"
            blocks.append(
                f'''<section style="margin:36px 0 22px 0;text-align:center;">
  <span style="display:inline-block;padding:5px 16px;border-radius:999px;background:#EEF5F3;border:1px solid #BDD6CF;color:#26584F;font-size:12px;font-weight:700;letter-spacing:0.16em;"><span style="color:#B8822E;">{num_str}</span> &nbsp;·&nbsp; {html.escape(heading)}</span>
</section>'''
            )
            continue

        # Markdown image block
        m_img = re.match(r"^!\[(.*?)\]\((.*?)\)$", para)
        if m_img:
            alt, src = m_img.group(1).strip(), m_img.group(2).strip()
            img_count += 1
            caption_html = (
                f'<p style="margin:10px 0 0 0;font-size:12.5px;line-height:1.55;color:#5D6D6A;letter-spacing:0.04em;text-align:center;"><span style="color:#B8822E;">◆</span>&nbsp; {html.escape(alt)}</p>'
                if alt else ""
            )
            blocks.append(
                f'''<section style="margin:28px 0 32px 0;text-align:center;">
  <section style="padding:6px;background:#FAF8F3;border:1px solid #E2DDD1;border-radius:12px;">
    <img src="{html.escape(src)}" alt="{html.escape(alt)}" style="display:block;width:100%;height:auto;border-radius:8px;" />
  </section>
  {caption_html}
</section>'''
            )
            continue

        # Markdown blockquote (`> ...`) -> teal-bordered ivory pull-quote card
        if para.startswith(">"):
            quote_text = re.sub(r"^>\s*", "", para, flags=re.M).strip()
            char_count += len(quote_text)
            blocks.append(
                f'''<section style="margin:26px 0;padding:18px 22px;background:#FAF7F0;border-left:4px solid #2E665C;border-top:1px solid #ECE4D3;border-right:1px solid #ECE4D3;border-bottom:1px solid #ECE4D3;border-radius:0 12px 12px 0;">
  <p style="margin:0;font-size:15.5px;line-height:1.88;letter-spacing:0.04em;color:#142422;font-weight:600;">{style_emphasis(quote_text, emphasis_terms)}</p>
</section>'''
            )
            continue

        char_count += len(para)

        # Configured pull-quote callout paragraph
        if para in callouts:
            blocks.append(
                f'''<section style="margin:26px 0;padding:18px 22px;background:#FAF7F0;border-left:4px solid #2E665C;border-top:1px solid #ECE4D3;border-right:1px solid #ECE4D3;border-bottom:1px solid #ECE4D3;border-radius:0 12px 12px 0;">
  <p style="margin:0;font-size:15.5px;line-height:1.88;letter-spacing:0.04em;color:#142422;font-weight:600;">{html.escape(para)}</p>
</section>'''
            )
            continue

        # Closing signoff
        if signoff_prefixes and para.startswith(signoff_prefixes):
            if not signoff_started:
                signoff_started = True
                blocks.append('<section style="margin:32px 0 20px 0;border-top:1px solid #EAE6DC;"></section>')
            blocks.append(
                f'<p style="margin:0 0 14px 0;font-size:14.5px;line-height:1.85;letter-spacing:0.04em;color:#646D7A;">{html.escape(para)}</p>'
            )
            continue

        # Habit / point lead-in bold
        if lead_prefixes and para.startswith(lead_prefixes):
            blocks.append(
                f'<p style="margin:26px 0 16px 0;font-size:16px;line-height:1.8;letter-spacing:0.03em;color:#101827;font-weight:700;">{html.escape(para)}</p>'
            )
            continue

        # Short punchy standalone line
        if len(para) <= 16 and not para.endswith("？"):
            blocks.append(
                f'<p style="margin:20px 0 20px 0;font-size:16px;line-height:1.85;letter-spacing:0.05em;color:#101827;font-weight:600;">{style_emphasis(para, emphasis_terms)}</p>'
            )
            continue

        # Standard body paragraph
        blocks.append(
            f'<p style="margin:0 0 18px 0;font-size:15.5px;line-height:1.9;letter-spacing:0.04em;color:#2B303A;text-align:justify;">{style_emphasis(para, emphasis_terms)}</p>'
        )

    return "\n".join(blocks), char_count, img_count


def main():
    ap = argparse.ArgumentParser(description="Render teal-gold-ivory WeChat preview HTML and pure body HTML.")
    ap.add_argument("--markdown", required=True, help="Input Markdown file")
    ap.add_argument("--out-dir", required=True, help="Output directory for HTML files")
    ap.add_argument("--cover", default="cover_235x100.jpg", help="Cover image path/name relative to out-dir")
    ap.add_argument("--account", default="梦迪早七点", help="Official account display name")
    ap.add_argument("--title", default="", help="Fallback title if markdown has no candidate title header")
    ap.add_argument("--date", default="", help="Display date string (defaults to today YYYY年MM月DD日)")
    ap.add_argument("--callouts", default="", help="Optional JSON config for callouts, dividers, emphasis_terms, lead_prefixes")
    args = ap.parse_args()

    md_path = Path(args.markdown).expanduser().resolve()
    out_dir = Path(args.out_dir).expanduser().resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    cfg = {}
    if args.callouts:
        cfg = json.loads(Path(args.callouts).expanduser().read_text(encoding="utf-8"))

    raw = md_path.read_text(encoding="utf-8")
    titles, body = parse_markdown(raw)
    if not titles:
        titles = [args.title or md_path.stem]

    date_str = args.date or datetime.date.today().strftime("%Y年%m月%d日")
    inner_html, char_count, img_count = render_blocks(body, cfg)

    pure_body = (
        '<section style="font-family:-apple-system,BlinkMacSystemFont,\'PingFang SC\',\'Hiragino Sans GB\',\'Helvetica Neue\',sans-serif;'
        'color:#2B303A;font-size:15.5px;line-height:1.9;">\n'
        f"{inner_html}\n</section>\n"
    )
    pure_path = out_dir / "wechat_body_pure.html"
    pure_path.write_text(pure_body, encoding="utf-8")

    title_chips = "\n".join(
        f'<button class="title-chip{" active" if i == 0 else ""}" data-title="{html.escape(t)}">备选 {i+1}</button>'
        for i, t in enumerate(titles)
    )
    switcher_html = (
        f'<div class="title-switcher"><span class="ts-label">切换标题预览</span>{title_chips}</div>'
        if len(titles) > 1 else ""
    )

    preview_html = f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>公众号排版预览 · {html.escape(titles[0])}</title>
<style>
  :root {{
    --bg: #F3F1EC;
    --paper: #FFFFFF;
    --ink: #101827;
    --teal: #2E665C;
    --muted: #64748B;
    --gold: #C2862C;
    --border: #E5E0D6;
    --ease: cubic-bezier(0.22, 1, 0.36, 1);
  }}
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0;
    background: var(--bg);
    color: var(--ink);
    font-family: 'PingFang SC', 'Hiragino Sans GB', -apple-system, BlinkMacSystemFont, 'Helvetica Neue', sans-serif;
    -webkit-font-smoothing: antialiased;
    padding-bottom: 72px;
  }}
  .toolbar {{
    position: sticky;
    top: 0;
    z-index: 20;
    background: rgba(255, 255, 255, 0.88);
    backdrop-filter: blur(14px);
    -webkit-backdrop-filter: blur(14px);
    border-bottom: 1px solid var(--border);
    padding: 12px 24px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 16px;
    flex-wrap: wrap;
  }}
  .tb-left {{ display: flex; align-items: center; gap: 12px; }}
  .brand-dot {{ width: 9px; height: 9px; border-radius: 50%; background: var(--teal); }}
  .tb-title {{ font-size: 14px; font-weight: 600; color: var(--ink); }}
  .tb-meta {{ font-size: 12.5px; color: var(--muted); }}
  .tb-actions {{ display: flex; align-items: center; gap: 10px; flex-wrap: wrap; }}
  .seg {{ display: inline-flex; background: #EFECE5; padding: 3px; border-radius: 9px; gap: 2px; }}
  .seg button {{
    border: 0; background: transparent; padding: 6px 12px; border-radius: 7px;
    font-size: 12.5px; font-weight: 500; color: #525B69; cursor: pointer;
    transition: background 180ms var(--ease), color 180ms var(--ease);
  }}
  .seg button.active {{ background: #FFFFFF; color: var(--ink); box-shadow: 0 1px 3px rgba(16,24,39,0.08); }}
  .btn-copy {{
    border: 0; background: var(--ink); color: #F8FAFC; font-size: 13px; font-weight: 600;
    padding: 8px 16px; border-radius: 9px; cursor: pointer;
    transition: transform 140ms var(--ease), background 200ms var(--ease);
  }}
  .btn-copy:hover {{ background: #1E293B; }}
  .btn-copy:active {{ transform: scale(0.97); }}
  .btn-copy.copied {{ background: var(--teal); }}
  .title-switcher {{
    max-width: 725px; margin: 22px auto 14px auto; padding: 0 24px;
    display: flex; align-items: center; gap: 8px; flex-wrap: wrap;
  }}
  .ts-label {{ font-size: 12px; color: var(--muted); margin-right: 4px; }}
  .title-chip {{
    border: 1px solid var(--border); background: #FFFFFF; color: #475569;
    font-size: 12px; padding: 5px 11px; border-radius: 999px; cursor: pointer;
    transition: all 180ms var(--ease);
  }}
  .title-chip:hover {{ border-color: var(--gold); color: var(--ink); }}
  .title-chip.active {{ background: var(--ink); border-color: var(--ink); color: #EBC074; font-weight: 600; }}
  .stage {{ display: flex; justify-content: center; padding: 0 16px; }}
  .wechat-shell {{
    width: 677px; max-width: 100%; background: var(--paper); border: 1px solid var(--border);
    border-radius: 16px; box-shadow: 0 12px 40px rgba(16, 24, 39, 0.06); overflow: hidden;
    transition: width 260ms var(--ease);
  }}
  .wechat-shell.mobile {{ width: 390px; }}
  .cover-wrap img {{ display: block; width: 100%; height: auto; border-bottom: 1px solid #EFECE5; }}
  .article-head {{ padding: 28px 34px 12px 34px; }}
  .wechat-shell.mobile .article-head {{ padding: 22px 20px 10px 20px; }}
  .art-title {{ margin: 0 0 14px 0; font-size: 22px; font-weight: 700; line-height: 1.42; color: #111827; }}
  .art-meta {{
    display: flex; align-items: center; gap: 10px; font-size: 13.5px; color: #8C939F;
    padding-bottom: 18px; border-bottom: 1px solid #F0EDE6;
  }}
  .art-account {{ color: #576B95; font-weight: 500; }}
  .article-body-wrap {{ padding: 20px 34px 40px 34px; }}
  .wechat-shell.mobile .article-body-wrap {{ padding: 16px 20px 32px 20px; }}
  .helper-note {{
    max-width: 677px; margin: 16px auto 0 auto; padding: 12px 18px; border-radius: 10px;
    background: rgba(255,255,255,0.72); border: 1px solid var(--border);
    font-size: 12.5px; color: var(--muted); line-height: 1.65;
  }}
  @media (prefers-reduced-motion: reduce) {{
    *, *::before, *::after {{ transition: none !important; }}
  }}
</style>
</head>
<body>
  <header class="toolbar">
    <div class="tb-left">
      <span class="brand-dot"></span>
      <span class="tb-title">{html.escape(args.account)} · 排版预览</span>
      <span class="tb-meta">约 {char_count} 字 · 1 封面 + {img_count} 张配图</span>
    </div>
    <div class="tb-actions">
      <div class="seg" role="group" aria-label="视口切换">
        <button id="btnDesktop" class="active" type="button">677px 微信正文</button>
        <button id="btnMobile" type="button">390px 手机端</button>
      </div>
      <button id="btnCopy" class="btn-copy" type="button">复制公众号富文本</button>
    </div>
  </header>
  {switcher_html}
  <main class="stage">
    <article id="wechatShell" class="wechat-shell">
      <div class="cover-wrap"><img src="{html.escape(args.cover)}" alt="公众号 2.35:1 封面图" /></div>
      <div class="article-head">
        <h1 id="artTitle" class="art-title">{html.escape(titles[0])}</h1>
        <div class="art-meta">
          <span class="art-account">{html.escape(args.account)}</span>
          <span>{html.escape(date_str)}</span>
          <span>原创</span>
        </div>
      </div>
      <div class="article-body-wrap">
        <section id="wechat-content" style="font-family:-apple-system,BlinkMacSystemFont,'PingFang SC','Hiragino Sans GB','Helvetica Neue',sans-serif;color:#2B303A;font-size:15.5px;line-height:1.9;">
{inner_html}
        </section>
      </div>
    </article>
  </main>
  <div class="helper-note">
    <strong>发布提示：</strong>点击右上角「复制公众号富文本」可粘贴至公众号后台保留青黛鎏金样式，亦可使用 <code>scripts/push_wechat_draft.py</code> 将同目录 <code>wechat_body_pure.html</code> 与全部高清配图安全直推至微信草稿箱。
  </div>
<script>
  const shell = document.getElementById('wechatShell');
  const btnDesktop = document.getElementById('btnDesktop');
  const btnMobile = document.getElementById('btnMobile');
  const btnCopy = document.getElementById('btnCopy');
  const artTitle = document.getElementById('artTitle');

  btnDesktop.addEventListener('click', () => {{
    shell.classList.remove('mobile');
    btnDesktop.classList.add('active');
    btnMobile.classList.remove('active');
  }});
  btnMobile.addEventListener('click', () => {{
    shell.classList.add('mobile');
    btnMobile.classList.add('active');
    btnDesktop.classList.remove('active');
  }});
  document.querySelectorAll('.title-chip').forEach((chip) => {{
    chip.addEventListener('click', () => {{
      document.querySelectorAll('.title-chip').forEach(c => c.classList.remove('active'));
      chip.classList.add('active');
      artTitle.textContent = chip.dataset.title;
    }});
  }});
  let copyTimer = null;
  btnCopy.addEventListener('click', async () => {{
    const target = document.getElementById('wechat-content');
    let ok = false;
    try {{
      if (navigator.clipboard && window.ClipboardItem) {{
        await navigator.clipboard.write([new ClipboardItem({{
          'text/html': new Blob([target.outerHTML], {{ type: 'text/html' }}),
          'text/plain': new Blob([target.innerText], {{ type: 'text/plain' }}),
        }})]);
        ok = true;
      }}
    }} catch (e) {{ ok = false; }}
    if (!ok) {{
      const range = document.createRange();
      range.selectNodeContents(target);
      const sel = window.getSelection();
      sel.removeAllRanges();
      sel.addRange(range);
      ok = document.execCommand('copy');
      sel.removeAllRanges();
    }}
    if (ok) {{
      btnCopy.classList.add('copied');
      btnCopy.textContent = '已复制富文本，可粘贴至微信后台';
      clearTimeout(copyTimer);
      copyTimer = setTimeout(() => {{
        btnCopy.classList.remove('copied');
        btnCopy.textContent = '复制公众号富文本';
      }}, 2600);
    }}
  }});
</script>
</body>
</html>
"""
    preview_path = out_dir / "wechat_preview.html"
    preview_path.write_text(preview_html, encoding="utf-8")
    print(f"[OK] Built {preview_path.name} & {pure_path.name} | chars={char_count}, images={img_count}")


if __name__ == "__main__":
    main()
