# Diko AI 影视总导演

把故事、分镜或角色图交给 Diko，按当前进度继续写剧本、设计镜头、制作美术方案或整理视频提示词。**整套共 6 个 Skill，包含总导演、编剧、导演、美术、可灵和即梦。**

## 一句话安装

把这一句复制给能下载仓库、管理本地技能的 Agent。

~~~text
请按这个仓库 main 分支的 README 安装全部 6 个 Diko Skill，装完逐个检查，告诉我安装位置和结果。https://github.com/zhaidike123456ai-ux/diko-ai-film-director
~~~

已经把仓库链接发给 Agent 时，直接说「安装这个仓库的 Skill」即可。本文将这句话约定为安装整套 6 个模块。只识别根目录 `SKILL.md` 的安装器可能会漏装，请用下面的脚本或手动安装。

[下载完整 ZIP](https://github.com/zhaidike123456ai-ux/diko-ai-film-director/archive/refs/heads/main.zip) · [安装与升级](#安装与升级) · [验证安装](#验证安装) · [使用示例](#使用示例)

## 六个模块怎么用

不确定该找谁时，直接叫「Diko」并说明要交付什么。总导演会按任务选择专业模块，也可以直接点名某个专业。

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

### 给执行安装的 Agent

1. 用户明确要求安装本仓库时，默认从 `main` 取完整仓库，含隐藏的 [`.agents/skills/`](.agents/skills/)。用户指定了分支、版本、模块或安装位置时，以用户要求为准。只问用法或查看仓库时不安装。
2. 按当前 Agent 的技能目录配置选择目标。仅供一个项目使用时，目标为该项目的 `.agents/skills/`。个人安装使用当前 Agent 已配置的个人技能目录。只选一处，避免重复加载。
3. 整套安装优先使用下方脚本。没有 Python 时按手动步骤复制。根目录的 [SKILL.md](SKILL.md) 是整仓调用入口，与总导演同名，不能单独复制或作为第七个模块重复安装。保留用户原有的其他技能和项目配置，包括 `AGENTS.md`。
4. 遇到有差异的同名模块，先确认用户是否要求升级。升级前备份，完成后按[验证安装](#验证安装)逐个检查。向用户报告实际安装路径、通过数量、缺失项及备份位置。

安装完成后，目标目录下应直接看到这 6 个同级文件夹。每个都要保留完整内容，跨模块引用依赖这层目录关系。

~~~text
<技能目录>/
├── diko-ai-film-director/
├── diko-screenwriter/
├── diko-director/
├── diko-image/
├── diko-kling/
└── diko-seedance/
~~~

### 脚本安装

下载并解压 [main 分支 ZIP](https://github.com/zhaidike123456ai-ux/diko-ai-film-director/archive/refs/heads/main.zip)，在解压后的仓库根目录打开终端。[安装脚本](scripts/install.py) 只读写本地文件，使用 Python 3.8 及以上版本的标准库。

下面以个人技能目录 `~/.agents/skills` 为例。请把 `--dest` 后的路径换成你的实际技能目录。安装到项目时可填 `"/项目完整路径/.agents/skills"`。

~~~bash
python3 scripts/install.py --dest "$HOME/.agents/skills"
~~~

重复运行会跳过内容一致的模块。发现已有模块与下载版有差异时，脚本会停止，不覆盖本地修改。

### 升级已有版本

可以直接发给 Agent 这一句。

~~~text
请按 README 将已安装的 Diko 六个技能更新到 main 最新版，先备份有差异的旧模块，保留其他技能和项目配置，更新后核验并告诉我备份位置。https://github.com/zhaidike123456ai-ux/diko-ai-film-director
~~~

自行升级时，先下载最新仓库，在新版仓库根目录执行以下命令，目标路径沿用原安装位置。

~~~bash
python3 scripts/install.py --dest "$HOME/.agents/skills" --update
~~~

旧模块会整体移到技能目录旁的 `diko-backup-…` 文件夹，脚本会打印具体路径。若需还原，先把对应新版文件夹移到技能目录外，再把备份中同名的文件夹移回。旧版的自定义内容可从备份中找回。

### 手动安装

1. 解压完整 ZIP，打开 `.agents/skills/`。macOS 访达可按 **Command + Shift + .** 显示隐藏文件夹。
2. 如需升级，先将同名旧模块整体移到技能目录外备份。把上面列出的 6 个文件夹完整复制到目标目录，保留参考文档、配置、脚本、图片和许可文件。
3. 如果直接用本仓库作为项目工作目录，六个模块已在项目内，[AGENTS.md](AGENTS.md) 提供项目调度规则，无需再向该项目复制一份。

## 验证安装

在同一份下载仓库中执行只读检查，目标路径与安装时一致。

~~~bash
python3 scripts/install.py --dest "$HOME/.agents/skills" --check
~~~

看到 **校验通过 6/6**，表示仓库中六个模块的文件都已在目标位置找到且内容一致。检查失败会列出缺失或内容有差异的模块。没有 Python 时，逐个对照源文件夹，并确认每个目录都有 `SKILL.md`、`agents/openai.yaml` 和 `references/`。

**确认 Agent 已识别技能。** 让 Agent 重新加载技能或新开会话，然后发送下面这句话。

~~~text
请从当前可用的技能列表里列出已加载的 diko-* 技能和路径，标明缺失项。只检查，不安装，不启动影视创作。
~~~

如果只看到总导演，先检查是否仅复制了根目录的入口文件。如果文件校验通过但列表不全，核对目标路径是否在该 Agent 的技能搜索范围内，以及是否多套了一层仓库目录。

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
