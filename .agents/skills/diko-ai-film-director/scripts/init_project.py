"""Create requested Diko project folders without rewriting an existing record."""
from __future__ import annotations

from argparse import ArgumentParser
from pathlib import Path

STAGES = {
    "project": ("00_项目总览",),
    "script": ("01_剧本",),
    "boards": ("02_导演分镜",),
    "assets": ("03_视觉风格", "04_角色资产", "05_场景资产", "06_道具资产"),
    "video": ("07_视频提示词",),
    "delivery": ("08_生成素材", "09_成片"),
}
FOLDERS = tuple(folder for names in STAGES.values() for folder in names)
# A text-only project uses the visual development folder for the asset plans.
LIGHT_STAGES = {"project", "script", "boards", "video"}

BASE_RECORD = """# {name}｜制作进度

## 当前工作

- 本次委托范围与停止条件
- 当前阶段、工作版本与正文位置（并行版本分别记）
- 最后完成位置、待决项或暂停原因
- 下一步从哪里接、是否需先确认
- 已明确委托的后续、启动条件与暂停项
- 仅供考虑的建议与远期意向（不自动执行）

## 项目资料与版本

| 资料或作品 | 稿次与来源 | 相对路径或原文位置 | 状态与确认依据 | 适用范围 |
| --- | --- | --- | --- | --- |
"""

SCRIPT_RECORD = """
## 剧本开发

| 稿次 | 格式与步骤 | 集场或段落 | 已定内容与知情范围 | 待回收线索 | 停点或检查点位置 |
| --- | --- | --- | --- | --- | --- |
"""

SHOT_RECORD = """
## 制作设定

- 媒介、影调、表演尺度与物理规则
- 画幅、时长及声音要求
- 当前分镜工作版、已替换镜号与相邻接点复核结果

## 分镜记录

有局部变化时，在原镜号的动作栏注明镜内触发、对象或图层、变化、退出或延续条件，以及留下的结果。

| 场次／原 Shot ID | 分镜稿次 | 关键动作与声画切点 | 估时或硬同步 | 已选资产全名与版本 |
| --- | --- | --- | --- | --- |
"""

VIDEO_RECORD = """
## 视频稿与批次

每个版本每批一行，映射回原镜号。模型含已定版本，纯文生不填引用素材。已有审批明细时，验稿状态直接指向该条记录。

| 目标模型 | 输入方式 | 视频稿次 | 批次／段内镜号 | 分镜稿次／原 Shot ID | 实际引用素材与版本 | 验稿状态 |
| --- | --- | --- | --- | --- | --- | --- |
"""

ASSET_RECORD = """
## 资产开发与选用

- 人物编号（如 F01小王正面脸模、C01A小王深蓝丝绒晚礼服、C01B小王米色长风衣）。同人同数字，字母分造型，版本另记。已有定名照录。
- 人物板按造型选用。开发用脸模只在用户明确指定用于视频时才记入该段视频引用。
- 资产名逐字沿用。拟名在开发栏注明，下载副本名只记入位置栏。仅填本次需要的内容。

| UID | 资产全名 | 版本 | 用途与状态变化 | 开发进度与缺口 | 保存位置与路径 | 审图结论与限制 | 选用状态、依据与生效场次或镜号 |
| --- | --- | --- | --- | --- | --- | --- | --- |
"""

REVIEW_RECORD = """
## 审批记录

| 对象与阶段 | 稿次 | 镜号／UID／批次 | 审阅分工 | 结论与依据 | 必改项 | 复核版本与结果 |
| --- | --- | --- | --- | --- | --- | --- |

## 用户定稿与选用

| 对象与版本 | 适用范围 | 用户决定与依据 |
| --- | --- | --- |
"""

HANDOFF_RECORD = """
## 跨段交接

| 段落或镜号／采用版本 | 分镜预设／实际尾帧 | 画外已知 | 待核实 | 未揭晓线索 | 下一镜起点 | 后期声桥与留声区间 |
| --- | --- | --- | --- | --- | --- | --- |
"""

CHANGE_RECORD = """
## 变更

| 稿次 | 变更原因 | 影响范围 | 未完成工作 |
| --- | --- | --- | --- |
"""


def record_text(name: str, stages: set[str]) -> str:
    parts = [BASE_RECORD.format(name=name)]
    if "script" in stages:
        parts.append(SCRIPT_RECORD)
    production = stages & {"boards", "video", "delivery"}
    if production:
        parts.append(SHOT_RECORD)
    if stages & {"video", "delivery"}:
        parts.append(VIDEO_RECORD)
    if stages & {"assets", "video", "delivery"}:
        parts.append(ASSET_RECORD)
    if production or "assets" in stages:
        parts.append(REVIEW_RECORD)
    if production:
        parts.append(HANDOFF_RECORD)
    parts.append(CHANGE_RECORD)
    return "".join(parts)


def init_project(root: Path, stages: list[str] | None = None) -> list[str]:
    requested = set(stages or ["full"])
    unknown = requested - STAGES.keys() - {"full", "light"}
    if unknown:
        raise ValueError(f"不支持的阶段 {sorted(unknown)}")
    selected = set(STAGES) if "full" in requested else requested | {"project"}
    if "light" in selected:
        selected.remove("light")
        selected.update(LIGHT_STAGES)
    root = root.expanduser().resolve()
    record = root / "制作进度.md"
    needed = {folder for key in selected for folder in STAGES[key]}
    if "light" in requested:
        needed.add(STAGES["assets"][0])
    names = (folder for folder in FOLDERS if folder in needed)
    folders = [root / name for name in names]
    for path in folders + [record]:
        if path.is_symlink() or (path.exists() and not (
            path.is_file() if path == record else path.is_dir()
        )):
            raise FileExistsError(f"项目内路径类型冲突，请先核对 {path}")
    root.mkdir(parents=True, exist_ok=True)
    created = []
    for path in folders:
        if not path.exists():
            path.mkdir()
            created.append(path.name)
    if not record.exists():
        with record.open("x", encoding="utf-8") as output:
            output.write(record_text(root.name, selected))
        created.append(record.name)
    return created


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("--stage", action="append", choices=[*STAGES, "light", "full"],
                        help="按阶段建目录，可重复。light 只建文字资料目录和索引，省略时建完整目录。已有进度不改写。")
    args = parser.parse_args()
    print("新增项目文件或目录", init_project(args.project, args.stage))
