#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
git pull --rebase --autostash origin main || true
python3 generate_manifest.py
git add -A
if ! git diff --cached --quiet; then
  git commit -m "Update PYQs: $(date '+%Y-%m-%d %H:%M')"
  git push origin main
  echo "✅ Pushed updates to GitHub Pages!"
else
  echo "No new changes to push."
fi
