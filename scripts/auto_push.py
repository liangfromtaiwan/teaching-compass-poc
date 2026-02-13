#!/usr/bin/env python3
"""
檔案監聽腳本：偵測專案變更後自動 git add、commit、push
使用方式：python scripts/auto_push.py 或 python -m scripts.auto_push
"""

import sys
import subprocess
import time
from pathlib import Path
from typing import Tuple

# 專案根目錄
ROOT = Path(__file__).resolve().parent.parent

# 忽略的目錄（不會觸發 commit）
IGNORE_DIRS = {".git", "venv", "env", "__pycache__", "node_modules", ".venv"}

# 變更後等待幾秒再 commit（避免頻繁儲存造成大量 commit）
DEBOUNCE_SECONDS = 5


def run_git(*args: str) -> Tuple[bool, str]:
    """執行 git 指令，回傳 (成功與否, 輸出)"""
    try:
        result = subprocess.run(
            ["git", *args],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )
        return result.returncode == 0, (result.stdout or result.stderr or "").strip()
    except Exception as e:
        return False, str(e)


def auto_push():
    """執行 git add、commit、push"""
    ok, _ = run_git("status")
    if not ok:
        print("❌ 此目錄不是 Git repository，請先執行 git init")
        return

    # 檢查是否有變更
    ok, out = run_git("diff", "--quiet")
    if ok:
        ok2, out2 = run_git("diff", "--cached", "--quiet")
        if ok2:
            print("⏭️  沒有變更，略過")
            return

    # git add
    run_git("add", "-A")
    timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
    msg = f"Auto-save: {timestamp}"

    # git commit
    ok, out = run_git("commit", "-m", msg)
    if not ok and "nothing to commit" in out.lower():
        print("⏭️  沒有可 commit 的變更")
        return
    if not ok:
        print(f"❌ git commit 失敗: {out}")
        return

    # git push
    ok, out = run_git("push")
    if ok:
        print(f"✅ 已自動 push: {msg}")
    else:
        print(f"❌ git push 失敗: {out}")
        print("   請確認已設定 remote 並有 push 權限")


def should_ignore(path: Path) -> bool:
    """檢查路徑是否應忽略"""
    try:
        rel = path.relative_to(ROOT)
    except ValueError:
        return True
    return any(p in IGNORE_DIRS for p in rel.parts)


class AutoPushHandler:
    """監聽檔案變更的 handler"""
    last_change = 0.0
    debounce_timer = None

    def __init__(self):
        self.last_change = 0.0

    def on_change(self, path: str):
        if should_ignore(Path(path)):
            return
        self.last_change = time.time()

    def check_and_push(self):
        if time.time() - self.last_change >= DEBOUNCE_SECONDS and self.last_change > 0:
            self.last_change = 0
            print("\n📁 偵測到變更，執行自動 push...")
            auto_push()


def main():
    try:
        from watchdog.observers import Observer
        from watchdog.events import FileSystemEventHandler
    except ImportError:
        print("請先安裝 watchdog: pip install watchdog")
        sys.exit(1)

    class Handler(FileSystemEventHandler, AutoPushHandler):
        def on_modified(self, event):
            if event.is_directory:
                return
            self.on_change(event.src_path)

        def on_created(self, event):
            if event.is_directory:
                return
            self.on_change(event.src_path)

    handler = Handler()
    observer = Observer()

    # 過濾要監聽的目錄
    watch_dirs = []
    for item in ROOT.iterdir():
        if item.is_dir() and item.name not in IGNORE_DIRS:
            watch_dirs.append(str(item))
    watch_dirs.append(str(ROOT))  # 也監聽根目錄的檔案

    for watch_dir in watch_dirs:
        if Path(watch_dir).exists():
            observer.schedule(handler, watch_dir, recursive=True)

    observer.start()
    print(f"👀 開始監聽 {ROOT}")
    print(f"   變更後 {DEBOUNCE_SECONDS} 秒內無新變更會自動 push")
    print("   按 Ctrl+C 停止\n")

    try:
        while True:
            handler.check_and_push()
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()


if __name__ == "__main__":
    main()
