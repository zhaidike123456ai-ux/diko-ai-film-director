# Diko AI 影视总导演

给 Diko 一个故事、一份分镜或一张角色图，它会从现有进度开始，按你的委托交付剧本、分镜、美术方案或可复制的视频提示词。

[下载完整 ZIP](https://github.com/zhaidike123456ai-ux/diko-ai-film-director/archive/refs/heads/main.zip) · [安装与升级](#安装与升级) · [查看总导演规则](.agents/skills/diko-ai-film-director/SKILL.md)

## 2026-12-16 更新

本版将总导演和五个专业模块放在同一套目录里。总导演负责跨阶段调度和版本交接，单项任务也可以直接交给对应模块。

| 模块 | 适合交给它的工作 |
| --- | --- |
| [Diko AI 总导演](.agents/skills/diko-ai-film-director/SKILL.md) | 判断起点、管理稿件版本、衔接多个专业 |
| [Diko 编剧](.agents/skills/diko-screenwriter/SKILL.md) | 故事构思、人物关系、分场剧本和对白 |
| [Diko Director](.agents/skills/diko-director/SKILL.md) | 镜头调度、表演、动画、打戏、声画设计与审镜 |
| [Diko 美术资产](.agents/skills/diko-image/SKILL.md) | 角色定妆、标准四格、场景、道具、首帧与资产复核 |
| [Diko Kling](.agents/skills/diko-kling/SKILL.md) | 可灵体系、纯文生或单首帧视频提示词与验稿 |
| [Diko Seedance](.agents/skills/diko-seedance/SKILL.md) | 即梦提示词、参考绑定、Diko V8 五段格式与 A/B 生产卡 |

**默认手动生成。** Diko 交付创作稿，日常写稿不打开生成平台。只有你明确委托执行具体任务并且已接入对应接口时，才实际提交。

**专名改写默认关闭。** 明确要求去掉人物名时，按已定造型描述人物，保留招式和场景名称。其余范围见[专名处理规则](.agents/skills/diko-ai-film-director/references/proper-name-handling.md)。

## 安装与升级

把以下文字发给能够下载仓库并管理本地技能的 Agent。

```text
请从 https://github.com/zhaidike123456ai-ux/diko-ai-film-director 下载 main 分支。
将仓库 .agents/skills/ 下的六个 diko-* 文件夹完整复制到我的技能目录，保持六个文件夹同级，保留各自的子目录、脚本、图片和许可。
如有同名旧版，请先备份到技能目录外，再整体替换对应模块。保留其他技能和项目设置。
安装完成后，检查每个目录的 SKILL.md 以及总导演与五个专业模块之间的相对链接，告诉我安装位置。
```

手动安装时，下载并解压完整 ZIP，在 macOS 的访达中按 **Command + Shift + .** 显示隐藏目录。将 [`.agents/skills/`](.agents/skills/) 下的六个文件夹复制到个人技能目录或项目的 `.agents/skills/`。各目录必须保持同级。

从旧版升级时，请一并更新六个目录。仓库根目录的 [SKILL.md](SKILL.md) 供整仓使用，单独复制它会缺少依赖。用本仓库作为工作目录时，[AGENTS.md](AGENTS.md) 提供项目调度规则。已有项目可保留自己的入口文件。

## 使用示例

```text
Diko，把这段故事改成 60 秒动画短片。先给我分场剧本，等我确认再排镜。
```

```text
Diko，沿用已确认的镜号和人物造型，给我一版可灵纯文生视频提示词，直接发可复制的正文。
```

```text
Diko，检查这一段的动作衔接与声音落点，只列出有问题的时间码，保留原稿。
```

项目整合与维护由 **Diko** 负责。参见[第三方资料说明](THIRD_PARTY_NOTICES.md)，使用问题可在 [GitHub Issues](https://github.com/zhaidike123456ai-ux/diko-ai-film-director/issues) 反馈。
