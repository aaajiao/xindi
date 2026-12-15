# xindi

**[v1.0.0](https://github.com/aaajiao/xindi/releases/tag/v1.0.0)**　·　[下载技能包](https://github.com/aaajiao/xindi/releases/download/v1.0.0/xindi-v1.0.0.zip)　·　[作品目录](references/index.md)　·　[公开访谈](references/interviews.md)　·　[艺术家网站](https://xindizhou.com/)

一滴水想帮助一个快干了的东西。对方想知道，干了以后，自己有没有骨头。现在该由谁改变方向？

这个问题来自 xindi 的小说[《剩余液体》](references/liquid-pages.md)。用这个 Codex skill 写作时，可以从一个这样的小麻烦出发。让一件作品带来提问，再找另一件会改变提问的作品。写下去，也让材料有机会推翻最初的想法。

## 开始使用

下载 [xindi-v1.0.0.zip](https://github.com/aaajiao/xindi/releases/download/v1.0.0/xindi-v1.0.0.zip)，解压后将整个 `xindi` 文件夹放入 `~/.codex/skills/`。也可以在目标目录不存在时用 Git 安装。

```sh
git clone --branch v1.0.0 --depth 1 https://github.com/aaajiao/xindi.git ~/.codex/skills/xindi
```

在新的 Codex 会话里输入 `$xindi` 和你的问题。

> $xindi 我想做一件新作品，关于公共洗衣房里烘干后没人来拿的衣服。用第一人称写一段中文，再说说怎样调查“早就干了”这句话。

> $xindi 比较《剩余液体》中文第 12 页和合作游戏里的护叶动作。区分小说情节、游戏规则和新的创作提议，给出中英对照。

## 阅读路径

| 想做什么 | 从哪里开始 |
|---|---|
| 第一人称写作与创作提案 | [谁替谁把这句话说完](references/worldview.md) · [声音与文体](references/voice.md) |
| 查作品、版本和合作分工 | [29 个官网项目与个人资料](references/index.md) · [其他作品](references/supplement.md) · [游戏](references/game.md) · [作品卡片核查](references/audit.md) |
| 查本人实际说过什么 | [问答与广播](references/interviews.md) · [署名文章](references/publications.md) · [来源辨析](references/public.md) |
| 写历史与理论论文 | [研究方法](references/thesis.md) · [24 项参考资料](references/bibliography.md) |
| 找到原作 | [原始资料入口](references/library.md) · [小说页码](references/liquid-pages.md) |

## 离线检索

在仓库根目录运行，依赖 Python 3 标准库。搜索范围是研究笔记、项目索引与页码摘要。打开外部原作需联网。

```sh
python3 scripts/find.py "口水"
python3 scripts/find.py --id 23
python3 scripts/find.py --doc interviews 猪吞蛇
python3 scripts/find.py --doc liquid-pages --page 12
```

## 版本与来源

[VERSION](VERSION) 记录技能版本，Git 标签对应每次发布。作品目录依据 2026 年 12 月 15 日读取的官网，含 19 个作品页、4 个合作页、4 个写作页、2 个展览页，以及单列的简介。项目页可包含多件作品。

第一人称练习和研究提问均为拟稿。引用艺术家本人请回到署名原文或可核实的访谈。公开版以链接指向原作，不含私人手稿、原作全文、OCR 或媒体文件。作品、译文与图像的权利归各自权利人。

## English

A Codex skill for first-person drafting, translation and research through the work of [xindi](https://xindizhou.com/). Start with an action, compare how it changes across two works, and ask what evidence could change your reading.

Install the `xindi` folder from the [release](https://github.com/aaajiao/xindi/releases/tag/v1.0.0) under `~/.codex/skills/`. In a new session, try this prompt.

> $xindi Write a short first-person proposal about someone holding a lift door open for footsteps that never arrive. Then suggest a way to study how long “a moment” lasts.

Most notes are in Chinese. The [catalogue](references/index.md) includes English titles. The [page guide](references/liquid-pages.md) maps the Chinese and English editions of *Liquid Left*. Drafts and interpretive questions are editorial exercises. For quotations, consult the linked primary sources.
