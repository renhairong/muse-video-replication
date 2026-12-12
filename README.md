# Muse Video Replication

一个面向 Meta Muse Video 的视频复刻 Skill：先从参考片取证，再写可直接复制的生成提示词；拿到 Muse 成片后，按原片与成片的逐帧差异定向修订。

## 功能

- 用 `ffprobe` / `ffmpeg` 检查画幅、时长、帧率、音轨和候选切镜点；导出首帧 PNG、每秒 2 帧接触表、带 10% 坐标刻度的关键帧网格及 16 kHz 单声道 WAV。
- 逐帧核对动作、构图、字幕/水印、光线和音频证据；不根据猜测补动作或音效。
- 按视频类型生成 I2V 首帧驱动提示词和 T2V 纯文提示词：近景自拍用「微生理档」，全身舞、多镜快切和分段片用「强动词档」。
- 对比原片和 Muse 成片时，按相同时间点生成左右帧对照图，默认每行 5 组；定位偏差后只改相关的 1–2 段提示词。
- 细化人物外貌、可观察的恒定锚点、动作先后顺序，以及观众视角画面方向和人物自身左右手的对应关系。

Skill 负责分析和提示词，不会替你在 Meta Muse 发起生成。视频生成后，把原片和 Muse 成片都提供给 Codex、WorkBuddy 或 Claude Code，即可进行差异分析和提示词返修。

## 安装和使用

先克隆仓库：

```bash
git clone https://github.com/renhairong/muse-video-replication.git
cd muse-video-replication
```

### Codex

将 Skill 文件夹复制到用户级 Skills 目录。Codex 可从 `$CODEX_HOME/skills`（默认 `~/.codex/skills`）以及 `~/.agents/skills` 加载；下面示例使用默认目录：

```bash
CODEX_SKILLS="${CODEX_HOME:-$HOME/.codex}/skills"
mkdir -p "$CODEX_SKILLS/muse-video-replication"
cp SKILL.md "$CODEX_SKILLS/muse-video-replication/"
cp -R references scripts "$CODEX_SKILLS/muse-video-replication/"
```

然后在 Codex 对话里描述任务，或输入 `$` 搜索并选择 `muse-video-replication`。如果新 Skill 没出现，重启 Codex。

### WorkBuddy

下载 [WorkBuddy 技能包 ZIP](dist/muse-video-replication.zip)。在 WorkBuddy 的「技能」页面选择「添加技能 / 上传 Skill」，上传 ZIP 并完成页面提示的安全检查。安装后直接描述视频复刻任务即可。

### Claude Code

在仓库根目录执行：

```bash
mkdir -p "$HOME/.claude/skills/muse-video-replication"
cp SKILL.md "$HOME/.claude/skills/muse-video-replication/"
cp -R references scripts "$HOME/.claude/skills/muse-video-replication/"
```

重新打开 Claude Code 会话，然后运行 `/skills` 查看；可输入 `/muse-video-replication` 明确调用。也可以将同一 Skill 文件夹放入项目的 `.claude/skills/`，仅供该项目使用。

## Muse 中使用提示

- I2V 首帧驱动：先上传提示词包指定的首帧图，再粘贴对应提示词，也就是“图在前，文在后”。
- T2V 纯文直出：直接粘贴纯文提示词；若需要原创脸，按提示词中的原创人物设定生成。
- 分段视频：每段单独生成，使用该段对应的首帧和提示词；后续段沿用锁定的人物、穿搭、发型、场景与光线描述。

## 使用示例

拆解参考视频并生成 Muse 提示词：

```text
请用 muse-video-replication 技能拆解并复刻这个视频：/path/to/reference.mp4
```

比较生成结果并定向修订：

```text
请用 muse-video-replication 技能对比原片 /path/to/original.mp4 和 Muse 成片 /path/to/muse.mp4，重点检查人物抬手方向；给我逐帧对照图、偏差结论和只改相关段落后的完整提示词。
```

可提供本地视频路径或可访问的公开链接。提示词默认中文；需要使用其他语言时，在任务里说明。对比图默认每 0.5 秒取样、原片在左、Muse 在右、每行 5 组，并在每帧上用 ASCII 标注 `ORIG` / `MUSE`。

## 运行要求

- 视频取证：本机需有 `ffmpeg` 和 `ffprobe`，并确保可从命令行调用。macOS 可用 `brew install ffmpeg`。
- 对比帧脚本：Python 3，以及 OpenCV 和 Pillow。需要运行时可安装：

```bash
python3 -m pip install opencv-python pillow
python3 scripts/make_pair_sheet.py original.mp4 muse.mp4 -o comparison.jpg
```

- 音频分类和 BPM 只在工具确实能播放/测量音频时报告；不能直接听到时会明确说明限制。

## 参考案例：原片与 Muse 左右对照

本案例是原片与 Muse 成片的并排对比视频，规格为 10 秒、1440 × 1280、24 fps；画面左侧为原片，右侧为 Muse 成片。它展示了如何在同一时间点检查人物构图、眼部细节、动作变化和整体连续性。此案例用于演示对照方法，不代表定量相似度结论。

https://github.com/user-attachments/assets/caa19250-de29-45c5-b0dd-2e9c12ae1306

### 逐帧对比图参考

示例按同一时间点将原片与 Muse 画面左右配对，帧头标注 `ORIG` / `MUSE` 和时间，红线分隔两侧。此图每行展示 4 组；常规对比图默认每行 5 组，可按显示宽度调整。

![逐帧原片与 Muse 对比网格示例](https://github.com/user-attachments/assets/3aceb6dd-cc67-46aa-99b2-80593b770b10)

仓库内提示词结构详见 [`references/prompt-templates.md`](references/prompt-templates.md)；差异诊断流程详见 [`references/targeted-revision.md`](references/targeted-revision.md)。

## 平台文档

- [Codex Skills 文档](https://learn.chatgpt.com/docs/build-skills?translationFallback=zh-Hans)
- [WorkBuddy Skills 文档](https://indonesia.tencentcloud.com/document/product/1316/84503)
- [Claude Code Skills 文档](https://code.claude.com/docs/en/skills)

## 致谢

感谢 Eric 大佬分享 Muse 视频 1:1 复刻方法论：[X 原文](https://x.com/LiEvancool/status/2129942885785325971?s=20)
