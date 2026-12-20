# 声音档案　谁在第几秒改变了什么

**中文** · [English](listening.en.md)

## 同题作品的三只钟

以 [We Still Need to Talk](projects/13.md) 为例。一场表演的标称时长、一条上传的音轨和一个多人节目的全长，各有自己的零点。下面是版本登记，尚无听辨结论。

| 版本 | 已核到的时间信息 | 仍待核实 |
|---|---|---|
| [现场作品说明](https://xindizhou.com/We-Still-Need-to-Talk)与[作品集 P38](portfolio-2026.md#p38) | 官网标称 14 分钟。[白湖展览记录](field-notes.md)有现场图像。 | 每场的实际时长、停顿与目光如何配合。照片没有声轨。 |
| [个人上传的广播版](https://soundcloud.com/lowercasedxindi/we-still-need-to-talk-refuge-worldwide-version) | 12:44。上传时间与节目日期分列于[广播索引](interviews.md)。 | 待听辨。不能用时长差定位删去的段落。 |
| [Refuge Worldwide 的节目](https://refugeworldwide.com/radio/listening-into-hope-spatial-strategies-09-jul-2024)与[整期录音](https://soundcloud.com/refugeworldwide/listening-into-hope-spatial) | 2024 年 7 月 9 日的多人节目，整期录音 2:58:20。 | 尚未定位个人版在整期中的起止点和版本关系。 |

若要比较广播与现场，先锁定两个来源各自可辨的一次转折。为两个版本独立写下时码，听转折之前和之后发生的事。现场若只有照片，能比较的是麦克风和视线的位置，声音剪辑一栏保持空白。没有授权的私人声音不要带入公开档案。

## 待听的两个开头

[Puzzle 与 Garden of Nowhere](field-notes.md#sound-design)有声音设计合作署名。前者的旁白另有署名，后者的影片和音轨时长相差一秒。先分开记录片头第一声与第一个可见动作，再看两者相遇时有没有改变对动作终点的判断。当前仅查到发布资料。播放器要求登录、静音或播放失败时标记为“待听辨”，不能把没有取得的信号记为作品中的静默。

## 记一段声音

一条记录只写一个能回放的版本和一个连续片段。用播放器显示的时钟，写成 `HH:MM:SS`。先写能复听的动作和变化，再记角色归属及依据。听不清的地方标明范围。猜测写在解释栏。若多次复听互相抵触，保留两个判断和各自条件。新作排练谱的计时从演出开始，另存于提案，勿混入实录。

| 字段 | 记什么 |
|---|---|
| 版本、出处、听辨日期 | 作品与轨名、发布者、网址或可复核的本地编号。注明现场、单轨、广播或剪辑。 |
| 起止、可听事件 | 同一播放器里的两个时刻，依次记录进入、重合、停下、再次出现。只描述实际听到的片段。 |
| 声音归属、疑点、解释 | 署名或片中证据能确认谁？角色与发声者分列。无法辨认就留在疑点中。 |
| 二次核对 | 重听时检查起止点和说话人。公开引述前核实可引用范围，注明轨名、版本及时间。 |

如需保留听辨，用[本地工具](../scripts/notes.py)读写。只在得到保存指示时写入。未取得片段时只做版本登记，不生成假时码。记录默认只供本地使用，受[私人记录规则](practice.md)约束。

```sh
python3 scripts/notes.py template listening
python3 scripts/notes.py add listening --key track-01 < /path/to/listened-segment.json
python3 scripts/notes.py show listening --key track-01
```

[微信材料对读](wechat.md)　从艺第 3、18–21 页可用来比较一段声音被录到、被放大和在展厅里被听见的不同条件。采访只有文字，不能补录音时码。
