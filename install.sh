#!/usr/bin/env bash
set -euo pipefail

REPO_URL="https://github.com/didi4007/mengdi-zaoqidian.git"
SKILL_NAME="mengdi-zaoqidian"
TARGET_DIR="${HOME}/.agents/skills/${SKILL_NAME}"

echo "==> Installing ${SKILL_NAME} to ${TARGET_DIR} ..."
mkdir -p "$(dirname "${TARGET_DIR}")"

if [ -d "${TARGET_DIR}/.git" ]; then
  echo "==> Existing git installation detected, pulling latest changes..."
  git -C "${TARGET_DIR}" pull --ff-only
else
  if [ -d "${TARGET_DIR}" ]; then
    BACKUP_DIR="${TARGET_DIR}.bak.$(date +%Y%m%d%H%M%S)"
    echo "==> Backing up existing folder to ${BACKUP_DIR}"
    mv "${TARGET_DIR}" "${BACKUP_DIR}"
  fi
  git clone --depth 1 "${REPO_URL}" "${TARGET_DIR}"
fi

chmod +x "${TARGET_DIR}/scripts/render_pixel_cover.py" \
         "${TARGET_DIR}/scripts/render_wechat_article.py" \
         "${TARGET_DIR}/scripts/push_wechat_draft.py" \
         "${TARGET_DIR}/install.sh"

echo ""
echo "==> Linking skill into detected agent directories..."
if [ -d "${HOME}/.claude" ]; then
  mkdir -p "${HOME}/.claude/skills"
  ln -sfn "${TARGET_DIR}" "${HOME}/.claude/skills/${SKILL_NAME}"
  echo "  [LINKED] ${HOME}/.claude/skills/${SKILL_NAME}"
fi

if [ -d "${HOME}/.codex" ]; then
  mkdir -p "${HOME}/.codex/skills"
  ln -sfn "${TARGET_DIR}" "${HOME}/.codex/skills/${SKILL_NAME}"
  echo "  [LINKED] ${HOME}/.codex/skills/${SKILL_NAME}"
fi

echo ""
echo "==> Checking runtime dependencies..."
if command -v python3 >/dev/null 2>&1; then
  echo "  [OK] python3: $(command -v python3) ($(python3 --version 2>&1))"
else
  echo "  [MISSING] python3 (please install Python 3)"
fi

if [ -x "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" ] || command -v google-chrome >/dev/null 2>&1 || command -v chromium >/dev/null 2>&1; then
  echo "  [OK] Chrome/Chromium detected (required for render_pixel_cover.py)"
else
  echo "  [WARN] Chrome/Chromium not found (install Chrome to render 2.35:1 covers)"
fi

echo ""
echo "✅ ${SKILL_NAME} installed successfully at: ${TARGET_DIR}"
