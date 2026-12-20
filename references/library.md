# 原始资料入口

[写作全文与版本目录 / Writings and editions](readings.md)

[四篇微信资料](wechat.md) · [English](wechat.en.md)。用 `--doc wechat` 查中文笔记，`--lang en --doc wechat` 查英文笔记。读[四篇逐页全文](wechat-pages.md)用 `--doc wx-01` 至 `--doc wx-04`，加 `--page` 指定页码。

[2026 作品集 · P01–52](portfolio-2026.md)　·　[版本核对](portfolio-notes.md)　·　[写作的入口](writing.md)

查询[补充来源](field-notes.md)、[声音版本](listening.md)和[写作实验](practice.md)，分别用 `--doc field-notes`、`--doc listening` 和 `--doc practice`。输入 `--help` 查看本包可用文档。加 `--lang en` 查英文版，双语资料可用 `--doc modes.zh` 或 `--doc modes.en` 选定版本。原作语言不变。关键词先按原词归一检索。无结果时用 24 组编辑整理的中英词与目录题名辅助查找，屏幕会列出扩展词。`--exact` 关闭扩展，仍归一大小写和标点。私人修改记录独立保存在安装目录外，不进入搜索。

使用 `python3 scripts/find.py --doc portfolio-2026 --page 20` 打开一页。作品集有 50 张离线图版。图像描述是检索辅助，拟作事实引述请回到对应文字或可见画面。

本页链接到艺术家或出版机构提供的公开版本。核实题名、文字、版面及署名时请打开对应版本。图片可从每件[项目](index.md)的编号链接查看，拍摄者信息以原页标注为准。播放器和游戏保留原始入口。

| 资料 | 原件 | 辅助索引 |
|---|---|---|
| 《剩余液体》 | [中文 23 页](https://files.cargocollective.com/712547/-.pdf) · [ghost cascade 英译 24 页](https://files.cargocollective.com/712547/Liquid-Left.pdf) | [逐页摘要](liquid-pages.md) · [出版及版本](liquid-sources.md) · [游戏改编](game.md) |
| 《绿舌头》 | [中文 6 页](https://files.cargocollective.com/712547/--final.pdf) · [ghost cascade 英译 9 页](https://files.cargocollective.com/712547/The-Green-Tongue-.pdf) | [作品](projects/27.md) · [《巫读娃娃》](publications.md) |
| 《像花卷一样拥抱》 | [ghost cascade 英译 PDF](https://files.cargocollective.com/712547/cuddle-like-steamed-rolls.pdf) | [刊方中英文网页](publications.md) |
| White Gold, Rubber Fever | [分署名笔记 DOCX](https://files.cargocollective.com/712547/artist-notes-White-gold-rubber-fever.docx) | [分工](projects/24.md)。三段分别归各自署名人，xindi 的文字在中段。 |
| The Way We Talk, The Way We Melt | [目录照片](https://payload.cargocollective.com/1/22/712547/14594891/DSC00253-2_o.jpg) | [书影](projects/26.md)与[三辑目录](publications.md)。[文集内文](texts/theway.md)保留 136 页页序，图中文字按可辨部分转录。 |
| 履历 | [官网简介](https://xindizhou.com/What-is-xindi) · [CV 2026](https://files.cargocollective.com/712547/xindi---cv-2026.pdf) | [站外资料](public.md) · [冲突与核查](audit.md) |

[结构化目录](catalogue.json)以官网页面为单位，含题名、时间、媒介、检索词、摘要、新拟问题、相关项目编号、原始网址与播放器。编号 22、23 仅有目录缩略图，编号 30 为简介。相关编号用于对读，不推定改编关系。

## 查一页

从仓库根目录运行 `python3 scripts/find.py --doc liquid-pages --page 12`。输出按中文 PDF 的文件页序，给出英译对应页、检索摘要与原件链接。封面为第 1 页。作品集另用 portfolio-2026 作为文档名。

## 其他查法

不带参数列出所有条目。`--id 23` 直读合作游戏条目，`--doc publications` 阅读出版记录。关键词用空格分开，例如 `python3 scripts/find.py 母亲 泰语`。多词需同时见于同一项目、同一作品集页面或其他文档中的同一行。中文找不到时换原题、英文、相邻动作或其他拼写。新材料应注明署名、创作年、版本、来源及尚无法证实的地方。
