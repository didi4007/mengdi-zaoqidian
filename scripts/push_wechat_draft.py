#!/usr/bin/env python3
"""Safely push a styled WeChat HTML article + cover + local images to Official Account Draft Box.

Security:
- Reads AppID and AppSecret strictly in memory from --creds file.
- Never prints AppID, AppSecret, or access_token to stdout/stderr.
- Only creates a draft via cgi-bin/draft/add (never publishes/broadcasts).
"""

import argparse
import json
import mimetypes
import os
import re
import sys
import urllib.request
import uuid
from pathlib import Path


def parse_credentials(path: str):
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        raw = f.read()
    appid_m = re.search(r"(wx[0-9a-fA-F]{16})", raw)
    secrets = re.findall(r"(?<![0-9a-fA-F])([0-9a-fA-F]{32})(?![0-9a-fA-F])", raw)
    if not appid_m or not secrets:
        print("ERROR: Could not parse AppID (wx + 16 hex) or 32-char hex AppSecret.", file=sys.stderr)
        sys.exit(1)
    return appid_m.group(1), secrets[0]


def post_json(url: str, payload: dict) -> dict:
    data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(
        url, data=data, headers={"Content-Type": "application/json; charset=utf-8"}
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def upload_multipart(url: str, field_name: str, file_path: Path, content_type: str) -> dict:
    boundary = "----WeChatBoundary" + uuid.uuid4().hex
    body = b"".join([
        f"--{boundary}\r\n".encode("utf-8"),
        f'Content-Disposition: form-data; name="{field_name}"; filename="{file_path.name}"\r\n'.encode("utf-8"),
        f"Content-Type: {content_type}\r\n\r\n".encode("utf-8"),
        file_path.read_bytes(),
        f"\r\n--{boundary}--\r\n".encode("utf-8"),
    ])
    req = urllib.request.Request(
        url, data=body, headers={"Content-Type": f"multipart/form-data; boundary={boundary}"}
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        return json.loads(resp.read().decode("utf-8"))


def get_access_token(appid: str, secret: str) -> str:
    res = post_json("https://api.weixin.qq.com/cgi-bin/stable_token", {
        "grant_type": "client_credential",
        "appid": appid,
        "secret": secret,
        "force_refresh": False,
    })
    if "access_token" in res:
        return res["access_token"]
    print(f"TOKEN_ERROR: errcode={res.get('errcode')} errmsg={res.get('errmsg')}", file=sys.stderr)
    sys.exit(2)


def upload_permanent_image(token: str, file_path: Path):
    mime, _ = mimetypes.guess_type(str(file_path))
    if not mime:
        ext = file_path.suffix.lower()
        mime = {".png": "image/png", ".gif": "image/gif", ".webp": "image/webp"}.get(ext, "image/jpeg")
    url = f"https://api.weixin.qq.com/cgi-bin/material/add_material?access_token={token}&type=image"
    res = upload_multipart(url, "media", file_path, mime)
    if "media_id" not in res:
        print(f"UPLOAD_ERROR ({file_path.name}): errcode={res.get('errcode')} errmsg={res.get('errmsg')}", file=sys.stderr)
        sys.exit(3)
    return res["media_id"], res.get("url", "")


def extract_wechat_section(html_raw: str) -> str:
    m = re.search(r'(<section id="wechat-content"[\s\S]*?</section>)\s*</div>\s*</article>', html_raw)
    content = m.group(1) if m else html_raw
    content = content.replace(' id="wechat-content"', "")
    content = re.sub(r"box-shadow:[^;\"]+;?", "", content)
    return content.strip()


def auto_digest(html_content: str, limit: int = 54) -> str:
    plain = re.sub(r"<[^>]+>", "", html_content)
    plain = re.sub(r"\s+", " ", plain).strip()
    return plain[:limit]


def main():
    ap = argparse.ArgumentParser(description="Push styled HTML + cover + local images to WeChat Draft Box.")
    ap.add_argument("--creds", required=True, help="Local credentials file containing AppID and AppSecret")
    ap.add_argument("--title", required=True, help="Article title")
    ap.add_argument("--author", default="梦迪", help="Author name")
    ap.add_argument("--digest", default="", help="Optional summary (auto-trimmed from text if omitted)")
    ap.add_argument("--cover", required=True, help="Path to 2.35:1 cover image")
    ap.add_argument("--html", required=True, help="Path to wechat_body_pure.html or wechat_preview.html")
    ap.add_argument("--base-dir", default="", help="Base directory for relative image paths")
    ap.add_argument("--no-comment", action="store_true", help="Disable comments")
    args = ap.parse_args()

    html_path = Path(args.html).expanduser().resolve()
    cover_path = Path(args.cover).expanduser().resolve()
    base_dir = Path(args.base_dir).expanduser().resolve() if args.base_dir else html_path.parent

    if not html_path.exists():
        print(f"ERROR: HTML file not found: {html_path}", file=sys.stderr)
        sys.exit(1)
    if not cover_path.exists():
        print(f"ERROR: Cover image not found: {cover_path}", file=sys.stderr)
        sys.exit(1)

    appid, secret = parse_credentials(args.creds)
    print("Credentials loaded in memory (never printed).")

    token = get_access_token(appid, secret)
    print("Access token acquired.")

    thumb_media_id, _ = upload_permanent_image(token, cover_path)
    print(f"Cover uploaded: {cover_path.name}")

    content_html = extract_wechat_section(html_path.read_text(encoding="utf-8"))

    # Find local image sources (skip remote http/https/data URLs)
    local_srcs = []
    for src in re.findall(r'<img[^>]+src="([^"]+)"', content_html):
        if src.startswith(("http://", "https://", "data:")):
            continue
        if src not in local_srcs:
            local_srcs.append(src)

    for idx, src in enumerate(local_srcs, 1):
        img_file = Path(src) if os.path.isabs(src) else (base_dir / src).resolve()
        if not img_file.exists():
            print(f"ERROR: Embedded image not found: {img_file}", file=sys.stderr)
            sys.exit(4)
        _, wx_url = upload_permanent_image(token, img_file)
        if not wx_url:
            print(f"ERROR: Empty URL returned for {img_file.name}", file=sys.stderr)
            sys.exit(5)
        content_html = content_html.replace(f'src="{src}"', f'src="{wx_url}"')
        print(f"Uploaded inline image #{idx}: {img_file.name}")

    digest = args.digest or auto_digest(content_html)
    payload = {
        "articles": [
            {
                "title": args.title,
                "author": args.author,
                "digest": digest,
                "content": content_html,
                "thumb_media_id": thumb_media_id,
                "need_open_comment": 0 if args.no_comment else 1,
                "only_fans_can_comment": 0,
            }
        ]
    }
    res = post_json(f"https://api.weixin.qq.com/cgi-bin/draft/add?access_token={token}", payload)
    if "media_id" in res:
        print(f"DRAFT_SUCCESS: draft_media_id={res['media_id']}")
    else:
        print(f"DRAFT_ERROR: errcode={res.get('errcode')} errmsg={res.get('errmsg')}", file=sys.stderr)
        sys.exit(6)


if __name__ == "__main__":
    main()
