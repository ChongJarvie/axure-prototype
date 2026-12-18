"""首次检测、批量生成静态页、准备原生导入队列。不会启动编辑器。"""
import argparse
import hashlib
import json
import os
import tempfile
from pathlib import Path
import shutil
import sys
import zipfile

import detect_axure
from layout import load_layout

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_VERSION = 9


def start():
    if sys.version_info < (3, 9):
        raise ValueError("需要 Python 3.9 或以上版本")
    for version, script in ((9, "build_rp9"), (11, "build_rp")):
        if not (ROOT / "scripts" / (script + ".py")).is_file():
            raise ValueError("缺少生成器，请恢复完整技能目录")
        with zipfile.ZipFile(ROOT / "assets" / f"rp{version}.zip") as archive:
            if archive.testzip() or archive.read("prefix")[:4] != bytes((172, 239, version, 0)):
                raise ValueError(f"RP {version} 模板异常")
    versions = detect_axure.installed()
    print(json.dumps(versions, ensure_ascii=True))
    print(f"新建默认 RP {DEFAULT_VERSION}，按 references/native.md 写布局并执行 batch。"
          "指定 RP 11 时加 --version 11。已有工程沿用原版本，合并先执行 merge。")
    if versions.keys() & {9, 11}:
        print("绘制完成先交付文件，有可用编辑器且能操作桌面时询问是否验收，仅在用户同意后验收。")
    else:
        print("未检测到支持的 Axure，继续生成文件，自动跳过编辑器验收，无需询问。")


def digest(path):
    result = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1048576), b""):
            result.update(chunk)
    return result.hexdigest()


def inspect(path):
    with path.open("rb") as stream:
        header = stream.read(8)
    if (path.suffix.lower() != ".rp" or header[:4] not in (b"\xac\xef\x09\x00", b"\xac\xef\x0b\x00")
            or len(header) != 8 or not 0 < int.from_bytes(header[4:], "little") < path.stat().st_size - 8):
        raise ValueError(f"无法识别或文件不完整，请单独核实 {path}")
    return dict(path=str(path), version=header[2], sha256=digest(path))


def save(folder, data):
    with (folder / "queue.json").open("x", encoding="utf-8") as stream:
        json.dump(data, stream, ensure_ascii=False, indent=2)


def batch(folder, paths, version):
    if version == 9:
        from build_rp9 import build
    else:
        from build_rp import build
    for path in paths:
        load_layout(path, version)
    folder.mkdir()
    for i, path in enumerate(paths, 1):
        target = folder / f"{i:03d}-{path.stem}.rp"
        build(path, target)
        if inspect(target)["version"] != version:
            raise ValueError(f"输出版本不符，请检查 {target}")
    if len(paths) > 1:
        print("已生成独立页面。若要求一个工程，请继续执行 merge，尚未合并。")
    else:
        print("文件已生成。若绘制已完成，先交付，再按 start 的提示处理可选验收。")


def merge(folder, paths):
    if len(paths) < 2:
        raise ValueError("至少指定一个基准工程和一个来源")
    rows = [inspect(path) for path in paths]
    if len({row["version"] for row in rows}) != 1:
        raise ValueError("版本不同，先确认转换方案，仅转换副本")
    if len({row["sha256"] for row in rows}) != len(rows):
        raise ValueError("存在内容相同的文件，请确认后移除重复项或单独处理")
    if paths[0].stat().st_dev != folder.parent.stat().st_dev:
        raise ValueError("请将新目录放在基准工程所在磁盘")
    folder.mkdir()
    for name in ("backup.rp", "working.rp"):
        target = folder / name
        shutil.copyfile(paths[0], target)
        if digest(target) != rows[0]["sha256"]:
            raise ValueError("基准工程发生变化或复制失败，停止导入")
    for i, row in enumerate(rows[1:], 1):
        row.update(order=i, status="待导入", pages=[], conflicts=[])
    save(folder, dict(base=rows[0], sources=rows[1:]))
    print(f"已准备 {len(rows)-1} 个来源。只打开 working.rp，按 queue.json 整批导入。尚未合并。")


def resume(folder, mark=None):
    queue = json.loads((folder / "queue.json").read_text(encoding="utf-8"))
    if digest(folder / "backup.rp") != queue["base"]["sha256"]:
        raise ValueError("备份校验失败")
    if inspect(folder / "working.rp")["version"] != queue["base"]["version"]:
        raise ValueError("工作稿版本发生变化")
    for row in [queue["base"], *queue["sources"]]:
        if digest(Path(row["path"])) != row["sha256"]:
            raise ValueError("文件发生变化，先核对 " + row["path"])
    current = digest(folder / "working.rp")
    last = queue.get("checkpoint", queue["base"]["sha256"])
    if mark is None and current != last:
        raise ValueError("工作稿与上次记录不一致，先核对页面树和保存状态，禁止直接重复导入")
    for row in queue["sources"]:
        if row["status"] != "已核对" or not row["pages"]:
            if mark is not None:
                if row["order"] != mark.order or current == last:
                    raise ValueError("顺序不符或工作稿未变化，先确认本批已保存")
                row.update(status="已核对", pages=mark.pages, conflicts=mark.conflict)
                queue["checkpoint"] = current
                with tempfile.NamedTemporaryFile("w", dir=folder, delete=False, encoding="utf-8") as stream:
                    json.dump(queue, stream, ensure_ascii=False, indent=2)
                os.replace(stream.name, folder / "queue.json")
                print("已记录批次", row["order"])
                return
            print("先核对工作稿中是否已导入，再处理", row["order"], row["path"])
            return
    if mark is not None:
        raise ValueError("没有待记录的批次")
    print("清单已核对。保存工作稿，按主指南交付并处理可选验收。")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    commands.add_parser("start")
    mark = commands.add_parser("mark")
    mark.add_argument("folder", type=Path)
    mark.add_argument("order", type=int)
    mark.add_argument("pages", nargs="+")
    mark.add_argument("--conflict", action="append", default=[])
    for name in ("batch", "merge", "resume"):
        command = commands.add_parser(name)
        command.add_argument("folder", type=Path)
        if name != "resume":
            command.add_argument("files", nargs="+", type=Path)
        if name == "batch":
            command.add_argument("--version", type=int, choices=(9, 11), default=DEFAULT_VERSION, help="新建工程版本，默认 RP 9")
    args = parser.parse_args()
    if args.action == "start":
        return start()
    folder = args.folder.resolve()
    if args.action == "mark":
        return resume(folder, args)
    if args.action == "resume":
        return resume(folder)
    paths = [path.resolve(strict=True) for path in args.files]
    if args.action == "batch":
        return batch(folder, paths, args.version)
    merge(folder, paths)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, zipfile.BadZipFile) as error:
        sys.exit(str(error))
