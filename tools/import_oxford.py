"""把牛津树 1-9 级英音音频规整进服务端教材目录。

源：F:\\英语学习资料\\牛津树1-9级 PDF和音频分开放\\【英音】牛津树1-9级\\【英音】级别 (N)\\N-xx Title--英音.mp3
目标：G:\\xiaozhi-server\\data\\lessons\\OxfordTree\\L<N>\\<N>-<xx> <Title>.mp3

名字规范化：去掉 "--英音"、扩展名统一小写、册号补足两位（3-5 → 3-05）。
"""
import os
import re
import glob
import shutil

SRC = r"F:\英语学习资料\牛津树1-9级 PDF和音频分开放\【英音】牛津树1-9级"
DST = r"G:\xiaozhi-server\data\lessons\OxfordTree"

os.makedirs(DST, exist_ok=True)

seen = {}
copied = skipped = 0
for d in sorted(os.listdir(SRC)):
    dpath = os.path.join(SRC, d)
    if not os.path.isdir(dpath):
        continue
    m = re.search(r"\((\d)\)", d)
    if not m:
        continue
    level = int(m.group(1))
    outdir = os.path.join(DST, f"L{level}")
    os.makedirs(outdir, exist_ok=True)

    for f in os.listdir(dpath):
        if not f.lower().endswith(".mp3"):
            continue
        src = os.path.join(dpath, f)
        low = src.lower()
        if low in seen:          # Windows 大小写不敏感，*.mp3 / *.MP3 会重复
            skipped += 1
            continue
        seen[low] = True

        base = re.sub(r"\.mp3$", "", f, flags=re.I)
        base = re.sub(r"-*英音$", "", base).strip()
        mm = re.match(r"(\d+)\s*-\s*(\d+)\s*(.*)$", base)
        if not mm:
            print("  [跳过] 命名无法解析:", f)
            continue
        lv, book, title = int(mm.group(1)), int(mm.group(2)), mm.group(3).strip()
        title = re.sub(r"[\\/:*?\"<>|]", "_", title) or "untitled"
        name = f"{lv}-{book:02d} {title}.mp3"
        shutil.copy2(src, os.path.join(outdir, name))
        copied += 1

print(f"已复制 {copied} 个，跳过重复 {skipped} 个 → {DST}")
