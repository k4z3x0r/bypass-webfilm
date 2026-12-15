"""Đối chiếu tài liệu với tệp công khai. Không thực thi nội dung tải về."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import re
import subprocess
import sys
import shutil
import tempfile

root = Path(__file__).resolve().parents[1]
readme = (root / "README.md").read_text(encoding="utf-8")
base = "https://raw.githubusercontent.com/k4z3x0r/bypass-webfilm/main/scripts/"
files = {p.name: p for p in (root / "scripts").glob("*.user.js")}
links = re.findall(re.escape(base) + r"([\w.-]+\.user\.js)\)", readme)
expected = set(files) - {"tampermonkey.user.js"}
if not expected or set(links) != expected or len(links) != len(expected):
    raise SystemExit(f"Liên kết trùng hoặc sai danh mục: {set(links) ^ expected}")
version = re.search(r"^# .*? v([\d.]+)\)", readme, re.M)[1]
for name, path in files.items():
    source = path.read_text(encoding="utf-8")
    if re.findall(r"^// @version[ \t]+(\S+)", source, re.M) != [version]:
        raise SystemExit(f"Phiên bản khác README: {name}")


    header = source.split("// ==/UserScript==", 1)[0]
    target = "rophim.user.js" if name == "tampermonkey.user.js" else name
    for key, value in {"grant": "none", "updateURL": base + target, "downloadURL": base + target,
                       "homepageURL": "https://github.com/k4z3x0r/bypass-webfilm"}.items():
        if re.findall(r"^//\s*@" + key + r"[ \t]+(\S+)", header, re.M) != [value]:
            raise ValueError((name, key))
    if re.search(r"^//\s*@(require|connect|resource)\b", header, re.M):
        raise ValueError(f"Quyền hoặc tài nguyên bên ngoài chưa duyệt: {name}")


with tempfile.TemporaryDirectory() as tmp:
    folder = Path(tmp)
    shutil.copyfile(root / "build_all_scripts.js", folder / "build_all_scripts.js")
    subprocess.run(["node", "build_all_scripts.js"], cwd=folder, check=True, stdout=subprocess.DEVNULL)
    if set(files) != {p.name for p in (folder / "scripts").glob("*.user.js")}:
        raise ValueError("Danh mục khác bản dựng")
    for path in [*files.values(), root / "src/core.js"]:
        rebuilt = folder / path.relative_to(root)
        if rebuilt.read_text(encoding="utf-8") != path.read_text(encoding="utf-8"):
            raise ValueError(f"Không tái tạo được {path.name}")


def check(name):
    published = subprocess.check_output(["curl", "--fail", "--silent", "--show-error",
        "--retry", "2", "--max-time", "30", "--max-filesize", "5000000", base + name])
    if published.replace(b"\r\n", b"\n") != files[name].read_bytes().replace(b"\r\n", b"\n"):
        raise ValueError(f"Nội dung công khai khác tệp trong kho: {name}")


if "--online" in sys.argv:
    with ThreadPoolExecutor(max_workers=4) as pool:
        list(pool.map(check, links))
print(f"{len(files)} tệp v{version}, {len(links)} liên kết, trực tuyến: {'--online' in sys.argv}")
