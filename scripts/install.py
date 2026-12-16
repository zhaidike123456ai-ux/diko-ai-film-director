"""Install or verify the six Diko skills from a local checkout, without network access."""
import argparse
from pathlib import Path
import shutil
import sys
import tempfile

SOURCE = Path(__file__).resolve().parents[1] / ".agents" / "skills"
NAMES = ("diko-ai-film-director", "diko-screenwriter", "diko-director",
         "diko-image", "diko-kling", "diko-seedance")


def validate_source():
    for name in NAMES:
        root = SOURCE / name
        if root.is_symlink() or any(p.is_symlink() for p in root.rglob("*")):
            raise ValueError(f"源目录含符号链接，请重新下载完整仓库：{root}")
        if (f"name: {name}" not in (root / "SKILL.md").read_text(encoding="utf-8").splitlines()
                or not (root / "agents/openai.yaml").is_file()
                or not any((root / "references").glob("*.md"))):
            raise ValueError(f"模块不完整：{root}")
    for rel in ("diko-ai-film-director/scripts/init_project.py",
                "diko-seedance/scripts/check_asset_names.py", "diko-screenwriter/LICENSE"):
        if not (SOURCE / rel).is_file():
            raise ValueError(f"缺少文件：{rel}")
    for name in ("diko-ai-film-director", "diko-image"):
        for filename in ("layout-1.jpg", "layout-2.png", "layout-3.png"):
            if not (SOURCE / name / "assets/character-layouts" / filename).is_file():
                raise ValueError(f"缺少图片：{name}/{filename}")


def matches(src, dst):
    if dst.is_symlink() or not dst.is_dir():
        return False
    for item in src.iterdir():
        other = dst / item.name
        if item.is_dir():
            if not matches(item, other):
                return False
        elif other.is_symlink() or not other.is_file() or item.read_bytes() != other.read_bytes():
            return False
    return True


def install(dest, changes, update):
    if SOURCE in dest.parents or any(dest / n in SOURCE.parents for n in NAMES):
        raise ValueError("安装目录与源文件重叠，请换用独立目录。")
    if any((dest / n).is_symlink() for n in changes):
        raise ValueError("目标模块为符号链接，请先检查实际安装位置。")
    old = [n for n in changes if (dest / n).exists()]
    if old and not update:
        raise ValueError("已有不同版本：" + ", ".join(old) + "。确认要备份并升级后加 --update。")
    dest.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".diko-stage-", dir=dest.parent) as tmp:
        stage = Path(tmp)
        for name in changes:
            shutil.copytree(SOURCE / name, stage / name)
        if old:
            backup = Path(tempfile.mkdtemp(prefix="diko-backup-", dir=dest.parent))
            print(f"旧版备份：{backup}")
        moved, added = [], []
        try:
            for name in changes:
                if name in old:
                    (dest / name).rename(backup / name)
                    moved.append(name)
                (stage / name).rename(dest / name)
                added.append(name)
            if not all(matches(SOURCE / n, dest / n) for n in NAMES):
                raise ValueError("安装校验失败。")
        except BaseException:
            for name in reversed(added):
                (dest / name).rename(stage / name)
            for name in reversed(moved):
                (backup / name).rename(dest / name)
            raise


def main():
    parser = argparse.ArgumentParser(description="安装或检查 Diko 六个技能")
    parser.add_argument("--dest", required=True, type=Path, help="六个技能所在的父目录")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="只检查，不写入")
    mode.add_argument("--update", action="store_true", help="备份并替换有差异的模块")
    args = parser.parse_args()
    dest = args.dest.expanduser().resolve()
    validate_source()
    changes = [n for n in NAMES if not matches(SOURCE / n, dest / n)]
    if changes and args.check:
        raise ValueError("缺失或与当前仓库不同：" + ", ".join(changes))
    if changes:
        install(dest, changes, args.update)
    print(f"校验通过 6/6，位置：{dest}")
    print(", ".join(NAMES))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as exc:
        sys.exit(str(exc))
