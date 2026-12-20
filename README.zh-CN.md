# xindi

[English](README.md) · **中文**

**[v1.4.0](https://github.com/aaajiao/xindi/releases/tag/v1.4.0)**　·　[下载技能包](https://github.com/aaajiao/xindi/releases/download/v1.4.0/xindi-v1.4.0.zip)　·　[2026 作品集](references/portfolio-2026.md)　·　[作品目录](references/index.md)　·　[公开访谈](references/interviews.md)　·　[写作全文](references/readings.md)　·　[微信四篇](references/wechat-pages.md)　·　[艺术家网站](https://xindizhou.com/)

这是一个面向 AI agent 的双语 [Agent Skill](https://agentskills.io/specification)。从艺术家与写作者 [xindi](https://xindizhou.com/) 的作品出发，用于创作、翻译、表演和研究。入口是 [SKILL.md](SKILL.md)，也可直接读[中文指引](SKILL.zh-CN.md)。

一滴水想帮助一个快干了的东西。对方想知道，干了以后，自己有没有骨头。现在该由谁改变方向？

这个问题来自 xindi 的小说[《剩余液体》](references/texts/liquid-zh.md#p12)。写作时，可以从一个这样的小麻烦出发。先读手头的文字、图像或场地条件。需要时，再找一件作品来改变最初的提问。

## 安装

### 一条命令安装

准备好 Node.js、npm 和 Git，在项目目录运行下面的命令，即可为 [Skills CLI 支持的 agent](https://github.com/vercel-labs/skills/blob/main/docs/agents.md) 安装 xindi。`--all` 会选择全部目标并跳过提示。若某个客户端因缺少项目目录被跳过，可用下面的 `-a` 单独指定。

```sh
npx skills add aaajiao/xindi --all
```

想在安装时选择客户端，运行 `npx skills add aaajiao/xindi`。也可以从下面选一条，只装到指定客户端。

```sh
npx skills add aaajiao/xindi -a claude-code
npx skills add aaajiao/xindi -a codex
npx skills add aaajiao/xindi -a cursor
npx skills add aaajiao/xindi -a openclaw
```

### 全局安装、验证与更新

想在不同项目中使用，可加 `-g` 做用户级安装。选择一种安装范围即可，避免同一个 agent 读到多份 xindi。已有自定义版本时，先备份另加的文件。

```sh
npx skills add aaajiao/xindi --all -g
```

根据安装范围，在终端运行对应的 [Skills CLI 命令](https://github.com/vercel-labs/skills/blob/main/docs/commands.md)。

| 安装范围 | 确认安装 | 只更新 xindi |
|---|---|---|
| 当前项目 | `npx skills list` | `npx skills update xindi -p` |
| 当前用户 | `npx skills list -g` | `npx skills update xindi -g` |

### 手动安装或直接阅读

- **下载 ZIP**　把 [xindi-v1.4.0.zip](https://github.com/aaajiao/xindi/releases/download/v1.4.0/xindi-v1.4.0.zip) 解压到所用 agent 的技能目录。确认入口为 `xindi/SKILL.md`，同级保留 `references/`、`scripts/`、`tools/`。手动安装的公开版用新版文件夹替换即可。
- **没有技能安装器**　把解压后的完整文件夹交给 agent，请它先读 [SKILL.md](SKILL.md)。支持读取网址的 agent 也可以直接使用下面这段提示。

```text
请读取 https://raw.githubusercontent.com/aaajiao/xindi/main/SKILL.md
按每个文件所在的网址解析其中的相对链接。
用 xindi 技能对读《剩余液体》的中文单行本和文集版，标出版本和页码。
```

根据客户端需要重新加载技能或新开会话。试着问“用 xindi 技能找出《口水》第 32、33 页之间被书脊拆开的句子。读到哪里需要改变阅读顺序？”回答应能找到[这组跨页](references/texts/theway.md#p32)，分清原页文字与编者合读。

## 一个入口，两种语言

中英文共用同一个技能。可以指定想要的语言，也可以沿用提问的语言。需要两篇互相对应时选**中英对照翻译**。希望两篇各有自己的第一句、节奏和结尾时选**中英文独立创作**。

> 请用 xindi 技能写作。站台的屏幕上，末班车只剩下一个闪烁的冒号。请分别独立写一篇中文和一篇英文短作。

> 请用 xindi 技能，把刚才的中文短作逐行译成英文，中英并排。

[中文工作指引](SKILL.zh-CN.md) · [English instructions](SKILL.md) · [双语写作](references/languages.md) · [版本与署名](references/editions.md)

## 九种工作方法

直接说“用 xindi 帮我改写这段话”即可。支持 `$xindi` 的客户端也可输入 `$xindi rewrite`。这些词用来提示写作方式，可以省略或组合。下载后在浏览器打开 [tools/cards.html](tools/cards.html)，选一张卡，换成自己的材料，再复制到会话里。页面离线运行，不上传或保存输入。可以切换中英文界面，每张卡都可以单独选择英文、中文、中英对照翻译或中英文独立创作。

| 构思与写作 | 合作与现场 | 研究与核查 |
|---|---|---|
| `create` 构思作品 | `interview` 核对原话或拟答 | `research` 历史与理论 |
| `voice` 第一人称拟稿 | `performance` 排练声音谱 | `archive` 编排档案 |
| `rewrite` 修改原稿 | `translate` 翻译与朗读 | `counter-read` 反向阅读 |

> 请用 xindi 技能，从滑梯的制造地点出发，读一遍《猪吞蛇》。把它理解为寓言，能解释什么，又漏了什么？

> 房间里放了一支麦克风和一张空白歌单。请用 xindi 技能写一份两分钟的声音谱。观众不选歌时，演出也能继续。

[九个完整示例](references/modes.md)　·　[从旧站作品、展场文字和声音合作读起](references/field-notes.md)　·　[声音档案](references/listening.md)　·　[版本实验和改稿记录](references/practice.md)

改稿反馈与听辨片段只在明确要求保存时写入本机的 `~/.local/share/xindi/notes/`。记录按编号分开，采用明文存储。普通检索不会读它们。升级时保留这个目录。若已有带私有手稿的完整版，请勿用公开包覆盖。

## 读作品集

从[《音音》第 20 页](references/portfolio-2026.md#p20)开始。父亲为一只鸟写了诗，xindi 沿着打孔纸上的孔写下这首诗。把纸翻过来，那些孔成了鸟脸上的腮红。

[作品集](references/portfolio-2026.md)依原册顺序保留 52 页、50 张图版和英文说明。各页可跳回[项目记录](references/index.md)，也可以追踪[媒体和尺寸的差异](references/portfolio-notes.md)。[写作与版本](references/writing.md)从小说、文集与声音作品里找出同一动作的不同写法。

## 试一试

> 请用 xindi 技能帮我构思一件新作品，关于公共洗衣房里烘干后没人来拿的衣服。用第一人称写一段中文，再说说怎样调查“早就干了”这句话。

> 请用 xindi 技能，比较《剩余液体》中文第 12 页和合作游戏里的护叶动作。区分小说情节、游戏规则和新的创作提议，给出中英对照。

> 请用 xindi 技能，为一个替迟迟没到的脚步声按住电梯开门键的人，写一段第一人称提案。再想想怎样研究“一会儿”到底有多长。

## 阅读路径

[六份写作全文与版本目录](references/readings.md)收录《剩余液体》《绿舌头》《像花卷一样拥抱》《无限接近你的我》《口水》和 *Mimi Radio* 创意篇，共 207 页。可从[文集三辑十八项](references/readings.md#collection)进入两篇小说的中英文对页。图中文字仅录可辨部分，另附 16 张图版。

[两次对谈与两份展览记录](references/wechat.md)补入 ASE 的五组问答、从艺的多人导览、陈元展评和 Project Lai 现场稿。可从口语改稿、双语题名、声音编排与发言人核对进入。打开[逐页目录](references/wechat-pages.md)可直达四篇 Markdown 转写中的任一页，共 49 页。

[ASE 对话](references/texts/wx-01.md) · [陈元展评](references/texts/wx-02.md) · [从艺多人导览](references/texts/wx-03.md) · [Project Lai 现场稿](references/texts/wx-04.md)

中英文目录共用 29 个项目和一份艺术家简介。每项都有中英文介绍、检索词和创作提问。其中 8 个中文检索名标明为编辑描述。保留原始资料的语言、署名与引文。详尽的作品页及部分背景笔记仍以中文为主。

| 想做什么 | 从哪里开始 |
|---|---|
| 作品集与版本 | [逐页阅读](references/portfolio-2026.md) · [作品集对读](references/portfolio-notes.md) · [写作](references/writing.md) |
| 第一人称写作与创作提案 | [谁替谁把这句话说完](references/worldview.md) · [声音与文体](references/voice.md) |
| 查作品、版本和合作分工 | [29 个官网项目与个人资料](references/index.md) · [其他作品](references/supplement.md) · [游戏](references/game.md) · [作品卡片核查](references/audit.md) |
| 查本人实际说过什么 | [问答与广播](references/interviews.md) · [署名文章](references/publications.md) · [来源辨析](references/public.md) |
| 写历史与理论论文 | [研究方法](references/thesis.md) · [24 项参考资料](references/bibliography.md) |
| 找到原作 | [原始资料入口](references/library.md) · [小说页码](references/liquid-pages.md) |

## 离线检索

阅读 Markdown 无需运行脚本。可选的检索与笔记工具使用 Python 3 标准库，在技能根目录运行。作品集和图版可离线阅读。P20 是作品集页码，项目 20 是 Planet AB。原网站和视听链接需要联网。

```sh
python3 scripts/find.py --doc portfolio-2026 --page 20
python3 scripts/find.py --doc portfolio-2026 亲密
python3 scripts/find.py --doc wechat 睫毛
python3 scripts/find.py --doc wx-03 睫毛上的晴天
python3 scripts/find.py --doc wx-01 --page 3
python3 scripts/find.py --doc field-notes Puzzle
python3 scripts/find.py --lang en --doc editions "ghost cascade"
python3 scripts/find.py --doc modes.en counter-read
python3 scripts/find.py --doc writing 亲密 缝纫
python3 scripts/find.py "口水"
python3 scripts/find.py --id 23
python3 scripts/find.py --doc interviews 猪吞蛇
python3 scripts/find.py --doc readings
python3 scripts/find.py --doc liquid-zh --page 12
python3 scripts/find.py --doc liquid-pages --page 12
python3 scripts/find.py --doc theway --page 33
```

检索与笔记工具默认中文。`--lang en` 切到英文，`--lang zh` 选中文。双语文档可用 `--doc modes.en` 或 `--doc modes.zh` 指定版本。用 `python3 scripts/notes.py --lang en template edit` 预览英文改稿模板，不会创建记录。

原词无结果时会尝试 24 组中英检索词中的对应项和目录题名，并标明编辑补词。可用 `--exact` 关闭。输出区分拟稿、书目、作品集编注和页码摘要。需要引语时回到署名原件。开发者可运行 `python3 -B -m unittest discover -s tests` 检查检索和本地记录。

## 版本与来源

[VERSION](VERSION) 记录技能版本，Git 标签对应每次发布。作品目录依据 2026 年 12 月 15 日读取的官网，含 19 个作品页、4 个合作页、4 个写作页、2 个展览页，以及单列的简介。项目页可包含多件作品。

第一人称练习和研究提问均为拟稿。引用艺术家本人请回到署名原文或可核实的访谈。公开版收录六份写作、作品集和四篇微信文章的 Markdown 转录及选定图版。原始 PDF、Pages 文件、协作研究草稿和个人笔记留在本地。作品、译文与图像的权利归各自权利人。
