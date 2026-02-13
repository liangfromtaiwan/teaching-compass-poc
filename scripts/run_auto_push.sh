#!/bin/bash
# 啟動自動 push 監聽腳本
# 使用方式：./scripts/run_auto_push.sh 或 bash scripts/run_auto_push.sh

cd "$(dirname "$0")/.."
source venv/bin/activate 2>/dev/null || true
python scripts/auto_push.py
