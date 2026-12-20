"""将上游 v1.1.0 中的菜单文本转换为简体中文，输出到新目录。"""
import hashlib
import json
import sys
from pathlib import Path

base = Path(__file__).resolve().parent
if len(sys.argv) != 3:
    sys.exit("用法: python translate.py 上游priority目录 输出目录")
src, dst = map(Path, sys.argv[1:])
strings = json.loads((base / "strings.json").read_text("utf8"))
checks = json.loads((base / "files.json").read_text("utf8"))
results = {}
for name, pairs in strings.items():
    data = (src / name).read_bytes().decode("utf8")
    if hashlib.sha256(data.encode()).hexdigest() != checks[name]:
        sys.exit(f"文件与上游 v1.1.0 不符，停止处理 {name}")
    for key, value in pairs.items():
        token = '"' + key + '"'
        if token not in data or not value or any(c in value for c in '"\\\r\n'):
            sys.exit(f"请检查译文 {name} / {key}")
        data = data.replace(token, '"' + value + '"')
    results[name] = data
dst.mkdir(parents=True, exist_ok=False)
for name, data in results.items():
    path = dst / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data.encode("utf8"))
print(sum(map(len, strings.values())), "条译文已应用")
