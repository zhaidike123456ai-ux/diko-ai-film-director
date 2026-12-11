# diko 影视总导演

**diko-ai-film-director** 是 diko 的 AI 影视导演技能。给它一个故事、一版剧本或一份分镜，它可以帮你做分场改编、视觉资产设计、导演级分镜和逐幕视频生成提示词。适合短剧、漫剧、真人风格短片、TVC 广告和 MV。

[让 Agent 安装](#让-agent-安装) · [下载 ZIP](https://github.com/zhaidike123456ai-ux/diko-ai-film-director/archive/refs/heads/main.zip) · [查看技能说明](SKILL.md)

## 可以交付什么

| 你给 Agent 的素材 | 可以拿到的交付 |
| --- | --- |
| 故事梗概或剧本 | 分场剧本、视觉方向和分幕方案 |
| 人物、场景或参考图 | 人物、场景和道具的资产提示词，以及需要补做的角度或状态 |
| 已确认的剧本或镜头表 | 导演级分镜，包含机位、焦距、运镜、表演、声音和剪辑关系 |
| 已确认的分镜和参考资产 | A 区导演生产信息、B 区可复制的视频生成提示词，以及跨幕尾帧交接 |

可以从故事一路做到生产卡，也可以只做分镜、资产或提示词。视频提示词默认用《资产名》引用参考，按镜头顺序组织。需要逐镜时间码时，在任务里明确提出即可。

## 让 Agent 安装

把下面整段复制给支持 `SKILL.md`、且能访问网络和写入本地技能目录的 Agent。

```text
请从这个公开 GitHub 仓库下载 main 分支，并实际安装「diko 影视总导演」技能。

https://github.com/zhaidike123456ai-ux/diko-ai-film-director

请把 SKILL.md、agents、references 和 assets 一起放到你所在平台的个人技能目录下，文件夹命名为 diko-ai-film-director，并保留原有目录结构。
如果已有同名技能，先备份原版本再更新。安装后核对 SKILL.md 位于该文件夹第一层，并确认平台可以发现技能。完成后告诉我安装路径和使用方法。
```

**手动安装**也可以。下载 ZIP 并解压，把解压后的技能文件夹改名为 `diko-ai-film-director`，移到平台的个人技能目录。Codex 文档列出的个人技能目录是 `~/.agents/skills`。安装后若没出现，重启 Codex 再检查。[Codex 技能文档](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills)

## 使用示例

完整制作可以这样开场。

```text
请使用 diko 影视总导演，把我的故事做成一支 60 秒、9:16 的真人风格短片。
先给我分场剧本和三套视觉方向，等我选定后再设计人物、场景和分镜。
```

手上已有分镜时，可以直接要生产卡。

```text
请使用 diko 影视总导演，把下面的分镜整理成可用于 Seedance 的 A/B 生产卡。
参考资产用《资产名》引用，逐镜写清机位、表演、声音和下一镜的接点。
```

## 仓库结构

- [`SKILL.md`](SKILL.md) 是技能入口，说明工作流程和交付标准。
- [`agents/openai.yaml`](agents/openai.yaml) 配置 Codex 中的展示名称和示例提示词。
- [`references/`](references/) 包含[导演级分镜 V2](references/storyboard-v2.md)、[镜头语言](references/camera-language.md)和[生产卡模板](references/production-handoff.md)。
- [`assets/`](assets/) 收录[人物版式参考](references/character-layouts.md)使用的图片。

## 作者与反馈

创作者 **diko**。安装或使用中遇到问题，可以在 [GitHub Issues](https://github.com/zhaidike123456ai-ux/diko-ai-film-director/issues) 反馈。
