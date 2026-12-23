#!/usr/bin/env python3
"""Composite a polished 2.35:1 (1410x600) WeChat Official Account cover JPG.

Uses headless Chrome/Chromium for crisp CJK typography & radial protective veil,
keeping the title strictly inside the central 600x600 (1:1 share) safe zone.
"""

import argparse
import html
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


DEFAULT_CHROME_CANDIDATES = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "/usr/bin/google-chrome",
    "/usr/bin/chromium",
    "/usr/bin/chromium-browser",
]


def find_chrome(explicit: str = "") -> str:
    if explicit and Path(explicit).exists():
        return explicit
    for c in DEFAULT_CHROME_CANDIDATES:
        if Path(c).exists():
            return c
    for name in ("google-chrome", "chromium", "chromium-browser"):
        hit = shutil.which(name)
        if hit:
            return hit
    raise RuntimeError("No Chrome/Chromium binary found. Pass --chrome /path/to/chrome.")


def convert_png_to_jpg_1410x600(png_path: Path, jpg_path: Path) -> None:
    if shutil.which("sips"):
        subprocess.run(
            ["sips", "-s", "format", "jpeg", "-s", "formatOptions", "94", "-z", "600", "1410", str(png_path), "--out", str(jpg_path)],
            check=True,
            capture_output=True,
        )
        return
    if shutil.which("ffmpeg"):
        subprocess.run(
            ["ffmpeg", "-y", "-i", str(png_path), "-vf", "scale=1410:600:flags=lanczos", "-q:v", "2", str(jpg_path)],
            check=True,
            capture_output=True,
        )
        return
    raise RuntimeError("Neither sips nor ffmpeg is available to convert PNG to JPG.")


def build_html(args, bg_uri: str) -> str:
    sub_html = "<br/>".join(html.escape(s.strip()) for s in args.sub.replace("\\n", "\n").splitlines() if s.strip())
    line2_html = f'<div class="h1-line2">{html.escape(args.line2)}</div>' if args.line2 else ""
    pill_html = f'<div class="pill">{html.escape(args.pill)}</div>' if args.pill else ""
    author_html = f'<div class="author">{html.escape(args.author)}</div>' if args.author else ""
    meta_tl = f'<div class="meta-tl">{html.escape(args.meta_left)}</div>' if args.meta_left else ""
    meta_tr = f'<div class="meta-tr">{html.escape(args.meta_right)}</div>' if args.meta_right else ""

    center_left = 405 + args.offset_x
    veil_x_pct = max(25, min(75, 50 + (args.offset_x / 1410.0) * 100))

    return f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<style>
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{
  width: 1410px;
  height: 600px;
  overflow: hidden;
  position: relative;
  background: #0B1422;
  font-family: 'PingFang SC', 'Hiragino Sans GB', 'SF Pro Display', 'Noto Sans CJK SC', -apple-system, sans-serif;
  -webkit-font-smoothing: antialiased;
}}
.bg-img {{
  position: absolute;
  inset: 0;
  width: 1410px;
  height: 600px;
  object-fit: cover;
  object-position: {html.escape(args.bg_pos)};
}}
.veil {{
  position: absolute;
  inset: 0;
  background:
    radial-gradient(ellipse 400px 235px at {veil_x_pct:.1f}% 44%, rgba(8, 14, 26, 0.54) 0%, rgba(8, 14, 26, 0.18) 64%, rgba(8, 14, 26, 0.0) 100%),
    linear-gradient(180deg, rgba(7, 12, 22, 0.34) 0%, rgba(7, 12, 22, 0.0) 24%, rgba(7, 12, 22, 0.0) 76%, rgba(7, 12, 22, 0.42) 100%);
}}
.frame-border {{
  position: absolute;
  inset: 16px;
  border: 1px solid rgba(235, 192, 116, 0.24);
  border-radius: 10px;
  pointer-events: none;
}}
.meta-tl {{
  position: absolute;
  left: 36px;
  top: 30px;
  font-size: 12px;
  font-weight: 600;
  letter-spacing: 0.24em;
  color: rgba(241, 245, 249, 0.72);
  text-shadow: 0 2px 8px rgba(0, 0, 0, 0.65);
}}
.meta-tr {{
  position: absolute;
  right: 36px;
  top: 30px;
  font-size: 12px;
  font-weight: 600;
  letter-spacing: 0.24em;
  color: rgba(235, 192, 116, 0.85);
  text-shadow: 0 2px 8px rgba(0, 0, 0, 0.65);
}}
.center-wrap {{
  position: absolute;
  left: {center_left}px;
  top: {args.offset_y}px;
  width: 600px;
  height: 580px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  text-align: center;
  padding: 0 18px;
  z-index: 3;
}}
.pill {{
  display: inline-flex;
  align-items: center;
  padding: 5px 18px;
  border-radius: 999px;
  border: 1px solid rgba(235, 192, 116, 0.58);
  background: rgba(11, 20, 34, 0.62);
  color: #F2CC82;
  font-size: 13px;
  font-weight: 600;
  letter-spacing: 0.16em;
  margin-bottom: 20px;
  backdrop-filter: blur(6px);
  box-shadow: 0 6px 18px rgba(0, 0, 0, 0.28);
}}
.h1-line1 {{
  font-size: {args.title_size}px;
  font-weight: 800;
  color: #FFFDF9;
  letter-spacing: 0.04em;
  line-height: 1.2;
  text-shadow: 0 6px 24px rgba(5, 10, 20, 0.85), 0 2px 6px rgba(0, 0, 0, 0.78);
}}
.h1-line2 {{
  font-size: {args.title_size}px;
  font-weight: 800;
  color: #EBC074;
  letter-spacing: 0.04em;
  line-height: 1.22;
  margin-top: 2px;
  text-shadow: 0 6px 24px rgba(5, 10, 20, 0.90), 0 2px 8px rgba(0, 0, 0, 0.82);
}}
.divider {{
  width: 72px;
  height: 2px;
  background: linear-gradient(90deg, rgba(235, 192, 116, 0) 0%, #EBC074 50%, rgba(235, 192, 116, 0) 100%);
  margin: 18px 0 15px 0;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.5);
}}
.sub {{
  font-size: 17px;
  font-weight: 500;
  line-height: 1.55;
  color: rgba(248, 250, 252, 0.95);
  letter-spacing: 0.04em;
  text-shadow: 0 3px 14px rgba(4, 8, 16, 0.95), 0 1px 4px rgba(0, 0, 0, 0.9);
  max-width: 460px;
}}
.author {{
  margin-top: 26px;
  display: inline-flex;
  align-items: center;
  gap: 10px;
  font-size: 14px;
  font-weight: 600;
  color: rgba(235, 192, 116, 0.92);
  letter-spacing: 0.28em;
  text-shadow: 0 2px 10px rgba(0, 0, 0, 0.85);
}}
.author::before, .author::after {{
  content: "";
  width: 18px;
  height: 1px;
  background: rgba(235, 192, 116, 0.55);
}}
</style>
</head>
<body>
  <img class="bg-img" src="{bg_uri}" alt="Cover Artwork" />
  <div class="veil"></div>
  <div class="frame-border"></div>
  {meta_tl}
  {meta_tr}
  <div class="center-wrap">
    {pill_html}
    <div class="h1-line1">{html.escape(args.line1)}</div>
    {line2_html}
    <div class="divider"></div>
    <div class="sub">{sub_html}</div>
    {author_html}
  </div>
</body>
</html>
"""


def main():
    ap = argparse.ArgumentParser(description="Composite 2.35:1 (1410x600) WeChat cover JPG from HD-2D artwork.")
    ap.add_argument("--bg", required=True, help="Background artwork path (JPG/PNG/WebP)")
    ap.add_argument("--out", required=True, help="Output cover JPG path")
    ap.add_argument("--line1", required=True, help="Main title line 1")
    ap.add_argument("--line2", default="", help="Main title line 2 (gold highlight)")
    ap.add_argument("--sub", default="", help="Subtitle text (supports \\n line breaks)")
    ap.add_argument("--pill", default="AI 认知拆解", help="Top pill badge label")
    ap.add_argument("--author", default="梦迪早七点", help="Bottom brand signature")
    ap.add_argument("--meta-left", default="AI COGNITION", help="Top-left subtle eyebrow label")
    ap.add_argument("--meta-right", default="DEEP READ", help="Top-right subtle eyebrow label")
    ap.add_argument("--bg-pos", default="center 44%", help="CSS object-position for background image")
    ap.add_argument("--offset-x", type=int, default=0, help="Horizontal offset in px for title block (e.g. -40)")
    ap.add_argument("--offset-y", type=int, default=-10, help="Vertical offset in px for title block")
    ap.add_argument("--title-size", type=int, default=52, help="Main title font size in px")
    ap.add_argument("--chrome", default="", help="Optional path to Chrome/Chromium executable")
    args = ap.parse_args()

    bg_path = Path(args.bg).expanduser().resolve()
    if not bg_path.exists():
        print(f"ERROR: Background image not found: {bg_path}", file=sys.stderr)
        sys.exit(1)

    out_path = Path(args.out).expanduser().resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    chrome = find_chrome(args.chrome)

    with tempfile.TemporaryDirectory(prefix="mdzqd_cover_") as tmp:
        tmp_dir = Path(tmp)
        html_file = tmp_dir / "cover.html"
        png_file = tmp_dir / "cover_2x.png"
        html_file.write_text(build_html(args, bg_path.as_uri()), encoding="utf-8")

        cmd = [
            chrome,
            "--headless=new",
            "--disable-gpu",
            "--hide-scrollbars",
            "--force-device-scale-factor=2",
            "--window-size=1410,600",
            f"--screenshot={png_file}",
            html_file.as_uri(),
        ]
        res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode != 0 or not png_file.exists():
            print(f"ERROR: Headless Chrome failed:\n{res.stderr}", file=sys.stderr)
            sys.exit(2)

        convert_png_to_jpg_1410x600(png_file, out_path)

    print(f"[OK] Cover written: {out_path} ({os.path.getsize(out_path) / 1024:.1f} KB, 1410x600)")


if __name__ == "__main__":
    main()
