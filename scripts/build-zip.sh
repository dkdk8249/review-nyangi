#!/usr/bin/env bash
# Build dist/review-nyangi.zip for uploading to Claude (Customize > Skills > Upload a skill).
# The ZIP must contain the skill folder itself at the top level: review-nyangi/SKILL.md
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
mkdir -p "$ROOT/dist"
rm -f "$ROOT/dist/review-nyangi.zip"
cd "$ROOT/skills"
zip -r -X "$ROOT/dist/review-nyangi.zip" review-nyangi -x '*/.DS_Store' '*/__pycache__/*' > /dev/null
echo "Built dist/review-nyangi.zip"
unzip -l "$ROOT/dist/review-nyangi.zip" | tail -n +4 | head -n -2
