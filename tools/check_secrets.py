"""秘密情報の検査: キーのような文字の並びが、ファイルに入っていないかを調べる（練習用の、簡単な検査）"""
import pathlib
import re
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")

# キーのような文字の並び（練習用。sk- で始まり、英数字が8文字以上続くもの）
PATTERN = re.compile(r"sk-[0-9A-Za-z]{8,}")

# Git で管理しているファイルを、1行ずつ調べる
files = subprocess.run(["git", "ls-files"], check=True, capture_output=True, text=True, encoding="utf-8").stdout.split("\n")
found = 0
for name in files:
    if not name:
        continue
    try:
        lines = pathlib.Path(name).read_text(encoding="utf-8").split("\n")
    except (UnicodeDecodeError, OSError):
        continue
    for number, line in enumerate(lines, start=1):
        if PATTERN.search(line):
            print(f"✕ キーのような文字が見つかりました（{name} の {number}行目）")
            found += 1

if found:
    sys.exit(1)
print("キーのような文字は、見つかりませんでした")
