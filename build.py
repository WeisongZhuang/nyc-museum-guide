"""把 src/ 里的界面和数据合成根目录的 index.html。不需要安装任何东西。
Combine src/ into index.html. No dependencies.   python3 build.py"""
from pathlib import Path

root = Path(__file__).parent
src = root / "src"
data = "".join((src / name).read_text(encoding="utf-8") for name in ("zh.js", "en.js", "data.js"))
page = (src / "template.html").read_text(encoding="utf-8")
assert page.count("/*DATA*/") == 1
(root / "index.html").write_text(page.replace("/*DATA*/", data), encoding="utf-8")
print("index.html", (root / "index.html").stat().st_size, "bytes")
