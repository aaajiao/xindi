# xindi

**[v1.2.0](https://github.com/aaajiao/xindi/releases/tag/v1.2.0)**　·　[下载技能包](https://github.com/aaajiao/xindi/releases/download/v1.2.0/xindi-v1.2.0.zip)　·　[2026 作品集](references/portfolio-2026.md)　·　[作品目录](references/index.md)　·　[公开访谈](references/interviews.md)　·　[艺术家网站](https://xindizhou.com/)

一滴水想帮助一个快干了的东西。对方想知道，干了以后，自己有没有骨头。现在该由谁改变方向？

这个问题来自 xindi 的小说[《剩余液体》](references/liquid-pages.md)。用这个 Codex skill 写作时，可以从一个这样的小麻烦出发。先读手头的文字、图像或场地条件。需要时，再找一件作品来改变最初的提问。

## 九种工作方法

在新会话中输入 `$xindi` 和你的问题。也可以点明任务，例如 `$xindi rewrite`。这些词用来提示写作方式，可以省略或组合。下载后在浏览器打开 [tools/cards.html](tools/cards.html)，选一张卡，换成自己的材料，再复制到会话里。页面离线运行，不上传或保存输入。

| 构思与写作 | 合作与现场 | 研究与核查 |
|---|---|---|
| `create` 构思作品 | `interview` 核对原话或拟答 | `research` 历史与理论 |
| `voice` 第一人称拟稿 | `performance` 排练声音谱 | `archive` 编排档案 |
| `rewrite` 修改原稿 | `translate` 翻译与朗读 | `counter-read` 反向阅读 |

> $xindi counter-read 从滑梯的制造地点出发，读一遍《猪吞蛇》。把它理解为寓言，能解释什么，又漏了什么？

> $xindi performance 房间里放了一支麦克风和一张空白歌单。写一份两分钟的声音谱。观众不选歌时，演出也能继续。

[九个完整示例](references/modes.md)　·　[从旧站作品、展场文字和声音合作读起](references/field-notes.md)　·　[声音档案](references/listening.md)　·　[版本实验和改稿记录](references/practice.md)

改稿反馈与听辨片段只在明确要求保存时写入本机的 `~/.local/share/xindi/notes/`。记录按编号分开，采用明文存储。普通检索不会读它们。升级时保留这个目录。若已有带私有手稿的完整版，请勿用公开包覆盖。

## 读作品集

从[《音音》第 20 页](references/portfolio-2026.md#p20)开始。父亲为一只鸟写了诗，xindi 沿着打孔纸上的孔写下这首诗。把纸翻过来，那些孔成了鸟脸上的腮红。

[作品集](references/portfolio-2026.md)依原册顺序保留 52 页、50 张图版和英文说明。各页可跳回[项目记录](references/index.md)，也可以追踪[媒体和尺寸的差异](references/portfolio-notes.md)。[写作与版本](references/writing.md)从小说、文集与声音作品里找出同一动作的不同写法。

## 开始使用

下载 [xindi-v1.2.0.zip](https://github.com/aaajiao/xindi/releases/download/v1.2.0/xindi-v1.2.0.zip)，解压后将整个 `xindi` 文件夹放入 `~/.codex/skills/`。也可以在目标目录不存在时用 Git 安装。

```sh
git clone --branch v1.2.0 --depth 1 https://github.com/aaajiao/xindi.git ~/.codex/skills/xindi
```

安装后在新的 Codex 会话中试写。

> $xindi 我想做一件新作品，关于公共洗衣房里烘干后没人来拿的衣服。用第一人称写一段中文，再说说怎样调查“早就干了”这句话。

> $xindi 比较《剩余液体》中文第 12 页和合作游戏里的护叶动作。区分小说情节、游戏规则和新的创作提议，给出中英对照。

## 阅读路径

| 想做什么 | 从哪里开始 |
|---|---|
| 作品集与版本 | [逐页阅读](references/portfolio-2026.md) · [作品集对读](references/portfolio-notes.md) · [写作](references/writing.md) |
| 第一人称写作与创作提案 | [谁替谁把这句话说完](references/worldview.md) · [声音与文体](references/voice.md) |
| 查作品、版本和合作分工 | [29 个官网项目与个人资料](references/index.md) · [其他作品](references/supplement.md) · [游戏](references/game.md) · [作品卡片核查](references/audit.md) |
| 查本人实际说过什么 | [问答与广播](references/interviews.md) · [署名文章](references/publications.md) · [来源辨析](references/public.md) |
| 写历史与理论论文 | [研究方法](references/thesis.md) · [24 项参考资料](references/bibliography.md) |
| 找到原作 | [原始资料入口](references/library.md) · [小说页码](references/liquid-pages.md) |

## 离线检索

在仓库根目录运行，依赖 Python 3 标准库。作品集和图版可离线阅读。P20 是作品集页码，项目 20 是 Planet AB。原网站和视听链接需要联网。

```sh
python3 scripts/find.py --doc portfolio-2026 --page 20
python3 scripts/find.py --doc portfolio-2026 亲密
python3 scripts/find.py --doc field-notes Puzzle
python3 scripts/find.py --doc writing 亲密 缝纫
python3 scripts/find.py "口水"
python3 scripts/find.py --id 23
python3 scripts/find.py --doc interviews 猪吞蛇
python3 scripts/find.py --doc liquid-pages --page 12
```

原词无结果时会尝试 15 组中英检索词中的对应项，并标明编辑补词。可用 `--exact` 关闭。输出区分拟稿、书目、作品集编注和页码摘要。需要引语时回到署名原件。开发者可运行 `python3 -B -m unittest discover -s tests` 检查检索和本地记录。

## 版本与来源

[VERSION](VERSION) 记录技能版本，Git 标签对应每次发布。作品目录依据 2026 年 12 月 15 日读取的官网，含 19 个作品页、4 个合作页、4 个写作页、2 个展览页，以及单列的简介。项目页可包含多件作品。

第一人称练习和研究提问均为拟稿。引用艺术家本人请回到署名原文或可核实的访谈。公开版收录作品集的 Markdown 转录与图版预览。其他原作以公开来源链接提供，未收录私人手稿、文集全文或原始 PDF。作品、译文与图像的权利归各自权利人。

## English

A Codex skill for first-person drafting, translation and research through the work of [xindi](https://xindizhou.com/). Begin with the source or the situation at hand. Ask what could change your reading. Choose a [working method](references/modes.md) or describe the task in your own words. Open `tools/cards.html` locally for nine editable prompts. Artist feedback and listening notes are stored only on request, outside the installation folder.

Install the `xindi` folder from the [release](https://github.com/aaajiao/xindi/releases/tag/v1.2.0) under `~/.codex/skills/`. In a new session, try this prompt.

> $xindi create Write a short first-person proposal about someone holding a lift door open for footsteps that never arrive. Then suggest a way to study how long “a moment” lasts.

Read the [2026 portfolio](references/portfolio-2026.md) in English, with 52 numbered pages and 50 offline plates. The [editorial notes](references/portfolio-notes.md) distinguish the portfolio from website and player records. Most notes are in Chinese. The [catalogue](references/index.md) includes English titles. The [page guide](references/liquid-pages.md) maps the Chinese and English editions of *Liquid Left*. Drafts and interpretive questions are editorial exercises. For quotations, consult the linked primary sources.
