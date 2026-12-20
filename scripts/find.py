#!/usr/bin/env python3
"""Read-only search of the installed xindi catalogue, notes and available texts."""
import argparse
import json
from pathlib import Path
import re
import unicodedata


ROOT = Path(__file__).resolve().parents[1]
REF = ROOT / "references"
PORTFOLIO = "portfolio-2026"

# Register sources explicitly. Never walk personal working folders or edit logs.
NOTES = {
    "audit": ("编辑核查", "Editorial fact check"),
    "bibliography": ("研究书目", "Research bibliography"),
    "editions": ("写作版本与署名", "Editions and credits"),
    "field-notes": ("站外资料与编注", "External sources and editorial notes"),
    "game": ("合作署名与编注", "Collaboration credits and editorial notes"),
    "index": ("目录与拟问", "Catalogue and draft questions"),
    "interviews": ("采访与活动索引，原话核对原页", "Interview and event index · verify quotations at source"),
    "languages": ("双语写作方法与练习", "Bilingual writing methods and exercises"),
    "library": ("资料索引", "Source library"),
    "liquid-pages": ("小说索引", "Story index"),
    "liquid-sources": ("小说版本记录", "Story editions"),
    "listening": ("声音资料与听辨说明", "Sound sources and listening notes"),
    "modes": ("使用示例与拟稿", "Example prompts and drafts"),
    PORTFOLIO: ("作品集转录与编注", "Portfolio transcription and editorial notes"),
    "portfolio-notes": ("作品集版本核查", "Portfolio edition check"),
    "practice": ("编辑方法与练习", "Editorial methods and exercises"),
    "public": ("站外资料索引", "External source index"),
    "publications": ("出版与机构记录", "Publications and institutional records"),
    "readings": ("写作全文与版本目录", "Writing transcripts and editions"),
    "supplement": ("补充资料与编注", "Additional sources and editorial notes"),
    "thesis": ("论文研究方法", "Research methods"),
    "voice": ("编辑读法与新拟练习", "Editorial readings and writing exercises"),
    "worldview": ("第一人称拟稿，非本人引语", "First-person draft · do not quote as xindi"),
    "wechat": ("微信刊文对读，核对说话人和页码", "WeChat sources · editorial readings, verify speaker and page"),
    "writing": ("编辑读法与新拟练习", "Editorial readings and writing exercises"),
    "book-reading": ("本地文集笔记", "Local collection notes"),
    "cuddle-notes": ("本地版本笔记", "Local edition notes"),
    "local-reading": ("本地写作笔记", "Local writing notes"),
    "thesis-audit": ("本地研究核查", "Local source check"),
}
WECHAT = {
    "wx-01": {
        "label": "ASE 访谈 · Q 陈雯熠，A xindi，另见图注和机构文字",
        "label_en": "ASE interview · Q Estrela Wenyi Chen, A xindi. Captions and institutional text separate.",
        "rank": 6,
    },
    "wx-02": {
        "label": "展评 · 陈元撰文",
        "label_en": "Exhibition review by Chen Yuan.",
        "rank": 4,
    },
    "wx-03": {
        "label": "多人对谈 · ai 是郭爱，另有 xindi、乐乐、雨桑",
        "label_en": "Edited conversation · ai is Guo Ai. Other speakers include xindi, 乐乐 and 雨桑.",
        "rank": 6,
        "turn_labels": ["xindi", "乐乐", "雨桑", "ai"],
    },
    "wx-04": {
        "label": "展览发布 · 分清图注、第三人称说明与引诗",
        "label_en": "Exhibition post · distinguish captions, third-person copy and quoted verse.",
        "rank": 4,
    },
}
WRITINGS = {
    "liquid-zh": {"label": "小说中文本 · OCR", "label_en": "Chinese fiction · OCR", "rank": 7},
    "green-zh": {"label": "小说中文本", "label_en": "Chinese fiction", "rank": 7},
    "cuddle-zh": {
        "label": "中文工作稿，另核刊本",
        "label_en": "Chinese working draft, check the published version",
        "rank": 7,
    },
    "closeness": {
        "label": "叙事文本与引文",
        "label_en": "Narrative and embedded quotations",
        "rank": 7,
    },
    "theway": {
        "label": "文集内文与编注，分篇核署名",
        "label_en": "Collection with editorial notes, check each byline",
        "rank": 7,
    },
    "mimi": {
        "label": "英文创意原稿，含角色",
        "label_en": "English creative manuscript with fictional speakers",
        "rank": 7,
    },
}
LOCAL = REF / "local-sources.json"
TEXTS = json.loads(LOCAL.read_text(encoding="utf-8")) if LOCAL.is_file() else {}
# Older local installations also listed the bundled texts in their private manifest.
TEXTS.update(WECHAT)
TEXTS.update(WRITINGS)
CATALOGUE_EN = REF / "catalogue.en.json"
ENGLISH = json.loads(CATALOGUE_EN.read_text(encoding="utf-8")) if CATALOGUE_EN.is_file() else {}


def documents():
    docs = {}
    for name in NOTES:
        for key in (name, name + ".en"):
            path = REF / f"{key}.md"
            if path.is_file() and not path.is_symlink() and path.resolve().parent == REF:
                docs[key] = path
    for name in TEXTS:
        path = REF / "texts" / f"{name}.md"
        if (re.fullmatch(r"[a-zA-Z0-9_-]+", name) and name not in NOTES
                and path.is_file() and not path.is_symlink() and path.resolve().parent == REF / "texts"):
            docs[name] = path
    return docs


DOCS = documents()

# Editorial search aids. None of these terms establishes a translation credit.
KEYWORDS = (
    ("亲密", "intimacy", "亲密关系"), ("母语", "mother tongue", "native language"),
    ("母亲", "mother", "妈妈", "母女", "motherhood"), ("哀悼", "mourning", "mourn"),
    ("悲伤", "grief", "grieving"), ("聆听", "listening", "倾听"),
    ("广播", "radio", "broadcast"), ("黑胶", "vinyl"),
    ("鹦鹉", "parrot"), ("写作", "writing"), ("口吃", "stuttering", "stammering"),
    ("耳语", "whisper", "私语"), ("缝纫", "sewing", "stitching"),
    ("刺绣", "embroidery"), ("声音设计", "sound design", "音效设计"),
    ("表演", "performance"), ("打孔纸", "punched paper", "punched music paper"),
    ("分类", "taxonomy", "classification"), ("手写", "handwriting", "handwritten"),
    ("滑梯", "slide"), ("场地", "venue", "site"),
    ("合作", "collaboration"), ("游戏", "game"), ("译者", "translator"),
)

PAGE_ROW = re.compile(r"^\|\s*(\d+)\s*\|\s*([^|]+?)\s*\|\s*(.+?)\s*\|$")
PAGE_HEADING = re.compile(r"^## P(\d{2}) · (.+)$", re.M)
TEXT_HEADING = re.compile(r"^## p\. (\d+)[ \t]*$", re.M)
TEXT_FENCE = re.compile(r"^~~~(?:text)?[ \t]*(?:\n|\Z)", re.M)
LINK = re.compile(r"(!?)\[([^\]\n]*)\]\(((?:[^()\n]|\([^()\n]*\))*)\)")
URL = re.compile(r"(?:https?://|www\.)[^\s<>，。；]+", re.I)


def base_name(name):
    return name[:-3] if name.endswith((".en", ".zh")) else name


class Interface:
    """Select labels and published reading guides. Source documents keep their own wording."""

    def __init__(self, language):
        self.english = language == "en"

    def __call__(self, zh, en):
        return en if self.english else zh

    def source(self, path, page=None):
        if path.parent == REF / "texts":
            item = TEXTS[path.stem]
            label = self(item["label"], item.get("label_en", item["label"]))
            if path.stem in WECHAT:
                return self("微信刊文逐页转写", "WeChat article · page-by-page transcript") + " · " + label
            if path.stem in WRITINGS:
                # The two stories alternate languages in opposite orders in this edition.
                if path.stem == "theway" and (page in range(53, 72, 2) or page in range(96, 123, 2)):
                    label += self(" · 英译 ghost cascade", " · English translation by ghost cascade")
                if path.stem == "closeness" and page == 7:
                    label += self(" · 引诗署名海子", " · Quoted poem credited to Hai Zi")
                return self("写作转录", "Writing transcript") + " · " + label
            return self("仅供本地研究", "Local research only") + " · " + label
        return self(*NOTES[base_name(path.stem)])

    def doc(self, name):
        if name.endswith(".zh"):
            return DOCS.get(base_name(name)) if base_name(name) in NOTES else None
        if self.english and name + ".en" in DOCS:
            return DOCS[name + ".en"]
        return DOCS.get(name)

    def page_label(self, zh, en):
        if en in ("—", "-"):
            english = self("无对应英文页", "No corresponding English page")
        else:
            english = self(f"英文第 {en} 页", f"English PDF {en}")
        return self(f"中文第 {zh} 页 · {english} · 小说索引摘要（非原文）",
                    f"Chinese PDF {zh} · {english} · Editorial summary of the story")

    def project(self, record):
        return ENGLISH.get(record["id"], record) if self.english else record


def plain_text(text, *, portfolio=False):
    """Keep captions and visible prose, ignoring URLs and navigation labels."""
    def visible(match):
        image, label, target = match.groups()
        if not image and (PORTFOLIO in target or
                          (portfolio and (target.startswith("#") or
                                          re.search(r"(?:^|/)projects/\d+\.md", target)))):
            return ""
        return label

    text = re.sub(r'<a (?:name|id)="p\d+"></a>', "", text)
    return URL.sub("", LINK.sub(visible, text))


def norm(text):
    return re.sub(r"[\W_]+", "", unicodedata.normalize("NFKC", text).casefold())


def read(path):
    return path.read_text(encoding="utf-8").strip()


def match_terms(groups, *fields):
    """Require one match per input term. Prefer the original over a search aid."""
    matched = []
    for group in groups:
        match = next((t for t in group if any(t in f for f in fields)), None)
        if match is None:
            return []
        matched.append(match)
    return matched


def expand_terms(terms, groups):
    """Add known variants only on a second pass. Keep ambiguous titles separate in results."""
    titles = [(item["title"], item["title_zh"]) for item in ENGLISH.values()
              if item.get("title_zh")]
    suggestions = []
    for term, group in zip(terms, groups):
        added = []
        for variants in (*KEYWORDS, *titles):
            if group[0] in map(norm, variants):
                for candidate in variants:
                    key = norm(candidate)
                    if key and key not in group:
                        group.append(key)
                        added.append(candidate)
        if added:
            suggestions.append(f"{term} → " + " / ".join(added))
    return suggestions


def excerpt(line, key):
    start = 0
    if key:
        offset = norm(line).index(key)
        for i, char in enumerate(line):
            offset -= len(norm(char))
            if offset < 0:
                start = max(0, i - 55)
                break
    return ("…" if start else "") + line[start:start+180] + ("…" if start+180 < len(line) else "")


def pages(body, pattern):
    headings = list(pattern.finditer(body))
    for index, match in enumerate(headings):
        end = headings[index + 1].start() if index + 1 < len(headings) else len(body)
        yield int(match[1]), body[match.start():end].rstrip()


def portfolio_location(number):
    image = REF / PORTFOLIO / f"p{number:02d}.jpg"
    location = f"references/{PORTFOLIO}.md"
    return f"{location} · {image.relative_to(ROOT)}" if image.is_file() else location


def portfolio_hits(path, groups, ui):
    for number, page in pages(read(path), PAGE_HEADING):
        heading, _, body = page.partition("\n")
        title = heading[3:]
        head = norm(plain_text(title))
        line = " ".join(plain_text(body, portfolio=True).split())
        terms = match_terms(groups, head, norm(line))
        if terms:
            key = next((t for t in terms if t not in head), None)
            score = sum(10 if t in head else 6 for t in terms)
            yield score, f"{title} · {portfolio_location(number)} · {ui.source(path)}\n  {excerpt(line, key)}"


def show_summary(body, number, parser, ui):
    rows = {}
    for line in body.splitlines():
        match = PAGE_ROW.fullmatch(line.strip())
        if match:
            zh, en, summary = match.groups()
            rows[int(zh)] = (en, summary)
    if not rows:
        parser.error(ui("未找到《剩余液体》的页码索引", "The Liquid Left page guide is unavailable"))
    if number not in rows:
        parser.error(ui(f"中文 PDF 页码须在 {min(rows)} 至 {max(rows)} 之间",
                        f"Choose a Chinese PDF page from {min(rows)} to {max(rows)}"))
    en, summary = rows[number]
    print(body.splitlines()[0], ui.page_label(number, en), summary, sep="\n")
    intro = body.split("|", 1)[0]
    for link in re.findall(r"\[[^\]]+\]\(https?://[^)]+\)", intro):
        print(link)


def show_page(path, number, parser, ui):
    body = read(path)
    if base_name(path.stem) == "liquid-pages":
        return show_summary(body, number, parser, ui)
    portfolio = path.stem == PORTFOLIO
    sections = dict(pages(body, PAGE_HEADING if portfolio else TEXT_HEADING))
    if not sections:
        parser.error(ui("该资料没有文件分页，请按关键词检索", "This document has no page numbers. Search by keyword."))
    if number not in sections:
        parser.error(ui(f"{path.stem} 没有第 {number} 页，页序为 {min(sections)} 至 {max(sections)}",
                        f"Page {number} is unavailable in {path.stem}. Choose {min(sections)} to {max(sections)}."))
    if portfolio:
        print(f"{portfolio_location(number)} · {ui.source(path)}", sections[number], sep="\n")
    else:
        page = re.sub(r'<a (?:name|id)="p\d+"></a>\n*', "", sections[number])
        print(body.splitlines()[0], ui.source(path, number), TEXT_FENCE.sub("", page[3:]).rstrip(), sep="\n")


def text_hits(path, groups, ui):
    """Retain page context across paragraphs, line breaks and section numbers."""
    heading = ""
    page = None
    found = set()
    turns = TEXTS[path.stem].get("turn_labels", [])
    speaker = ""
    for block in re.split(r"\n{2,}", read(path)):
        block = block.strip()
        if block.startswith("#") and not (heading.startswith("p. ") and block.startswith("###")):
            first = block.splitlines()[0]
            heading = first.lstrip("# ")
            marker = TEXT_HEADING.fullmatch(first)
            page = int(marker[1]) if marker else None
        # Keep a visible byline even when a long paragraph is excerpted mid-sentence.
        # Across page breaks the latest printed label is context, never a new attribution.
        if turns:
            for name in turns:
                if block.startswith((name + "：", name + ":")):
                    speaker = name
                    break
        result_key = (heading, speaker)
        if result_key in found:
            continue
        block = TEXT_FENCE.sub("", block)
        line = " ".join(plain_text(block).split())
        terms = match_terms(groups, norm(line))
        if terms:
            found.add(result_key)
            score = TEXTS[path.stem]["rank"]
            label = f"{path.relative_to(ROOT)} · {heading} · {ui.source(path, page)}"
            if speaker:
                label += ui(" · 最近的发言标记 ", " · Latest speaker label ") + speaker
            yield score, f"{label}\n  {excerpt(line, terms[0])}"


def document_hits(path, groups, ui):
    if path.stem == PORTFOLIO:
        yield from portfolio_hits(path, groups, ui)
        return
    if path.parent == REF / "texts":
        yield from text_hits(path, groups, ui)
        return
    heading = ""
    for line in read(path).splitlines():
        line = line.strip()
        if line.startswith("#"):
            heading = line.lstrip("# ")
        plain = plain_text(line)
        if not match_terms(groups, norm(plain)):
            continue
        row = PAGE_ROW.fullmatch(line) if base_name(path.stem) == "liquid-pages" else None
        if row:
            zh, en, summary = row.groups()
            yield 5, f"{path.relative_to(ROOT)} · {ui.page_label(zh, en)}\n  {summary}"
        else:
            label = f"{path.relative_to(ROOT)} · {heading} · {ui.source(path)}"
            if line.startswith("#"):
                yield 5, label
            else:
                yield 4, f"{label}\n  {plain}"


def show_project(record, ui):
    project = ui.project(record)
    if ui.english and project is not record:
        print(f"# {record['id']} · {project['title']}")
        print(project["group"], project["year"], project["medium"], sep=" · ")
        if project.get("title_zh"):
            label = "Chinese search label (editorial)" if project["zh_editorial"] else "Chinese title"
            print(label, project["title_zh"], sep=" · ")
        print("Keywords", project["terms"], sep=" · ")
        print("\nEditorial summary", project["summary"], sep="\n")
        print("\nDraft question · do not quote as xindi", project["question"], sep="\n")
        if record.get("url"):
            print("\nSource", record["url"], sep=" · ")
        if record.get("related"):
            print("Related entries", ", ".join(record["related"]), sep=" · ")
    else:
        print(read(ROOT / record["path"]).split("## 图像文件")[0].rstrip())
    count = record.get("image_count", len(record.get("images", [])))
    label = ui("图像链接数（含目录缩略图）", "Image links including thumbnails")
    print(f"\n→ {record['path']} · {label} {count}")


def project_hits(records, groups, ui):
    for record in records:
        # Match either language regardless of the interface. Exact titles outrank similar works.
        en = ENGLISH.get(record["id"], {})
        titles = {norm(record["title"]), norm(en.get("title", "")), norm(en.get("title_zh", ""))}
        headings = ("title", "title_zh", "terms", "medium", "year", "group")
        head = norm(" ".join(str(item.get(key, "")) for item in (record, en) for key in headings))
        notes = norm(" ".join(item.get(key, "") for item in (record, en) for key in ("summary", "question")))
        body = re.split(r"^## (?:原页链接|按原页顺序查看图像|目录缩略图|页面链接|图像文件)",
                        read(ROOT / record["path"]), maxsplit=1, flags=re.M)[0]
        terms = match_terms(groups, head, notes, norm(plain_text(body)))
        if terms:
            score = sum(18 if t in titles else 12 if t in head else 6 if t in notes else 2 for t in terms)
            project = ui.project(record)
            label = ui("项目索引与拟问", "Project index · editorial summary")
            yield score, f"{record['path']} · {project['title']} · {label}\n  {project['summary']}"


def search(records, docs, groups, ui):
    hits = list(project_hits(records, groups, ui))
    for path in docs:
        hits.extend(document_hits(path, groups, ui))
    return hits


def parse_arguments():
    # Resolve language before rendering help, including when --lang follows --help.
    selector = argparse.ArgumentParser(add_help=False, allow_abbrev=False)
    option = selector.add_argument("--lang", choices=("zh", "zh-CN", "en"), default="zh")
    options, _ = selector.parse_known_args()
    ui = Interface(options.lang)
    option.help = ui("界面及双语笔记语言。默认中文，原始资料保持原文。另有英文帮助 --lang en --help",
                     "Interface and bilingual guides. Default zh. Primary sources retain their language.")
    parser = argparse.ArgumentParser(
        parents=[selector], allow_abbrev=False,
        description=ui("检索 xindi 的作品和现有资料。多词按交集，无参数列出作品。",
                       "Search xindi’s works and references. All terms must match. Omit terms to list works."))
    parser.add_argument("terms", nargs="*", help=ui("中文或外文检索词", "Keywords in either language"))
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--id", type=int, metavar="1..30",
                      help=ui("查看作品编号对应的资料", "Read a catalogue entry by number"))
    mode.add_argument("--doc", help=ui("选择文档。双语版可加 .en 或 .zh 指定版本。可选 ",
                                       "Read or search a guide. Append .en or .zh to select an edition. Available ") +
                      ui("、", ", ").join(sorted(DOCS)))
    parser.add_argument("--page", type=int, help=ui("按文件页序读取，liquid-pages 按中文页码显示中英对照摘要",
                                                   "Read a file page. For liquid-pages use the Chinese PDF page."))
    parser.add_argument("--limit", type=int, default=12, help=ui("关键词命中上限，默认 12", "Maximum results, default 12"))
    parser.add_argument("--exact", action="store_true",
                        help=ui("只查原词，保留大小写和标点归一，不用双语扩展",
                                "Skip search aids. Case and punctuation are still normalized."))
    args = parser.parse_args()
    if args.limit < 1:
        parser.error(ui("--limit 须为正数", "--limit must be positive"))
    if args.doc is not None and not ui.doc(args.doc):
        hint = ui("用 --help 查看可用资料。", "See --help for available documents.")
        if args.doc == "theway":
            hint = ui("可查 --doc publications 的公开书目。", "Consult --doc publications for the public bibliography.")
        parser.error(ui("当前安装未收录该文档。", "Document unavailable in this installation. ") + hint)
    if args.page is not None and not args.doc:
        parser.error(ui("--page 需配合 --doc 指定文档", "--page requires --doc"))
    if args.terms and (args.id is not None or args.page is not None):
        parser.error(ui("按编号或页码直读时请勿附加检索词", "Omit search terms when reading an entry or a page."))
    if not all(norm(t) for t in args.terms):
        parser.error(ui("检索词须包含文字或数字", "Each search term needs at least one letter or digit."))
    return args, parser, ui


def main():
    args, parser, ui = parse_arguments()
    if args.doc:
        path = ui.doc(args.doc)
        if args.page is not None:
            return show_page(path, args.page, parser, ui)
        if not args.terms:
            print(ui.source(path), read(path), sep="\n")
            return
        records, docs = [], [path]
    else:
        records = json.loads(read(REF / "catalogue.json"))
        if args.id is not None:
            record = next((r for r in records if int(r["id"]) == args.id), None)
            if record is None:
                parser.error(ui("没有该编号，请先运行无参数列表查看可用编号",
                                "Unknown entry. Omit --id to see the catalogue."))
            return show_project(record, ui)
        if not args.terms:
            for record in records:
                project = ui.project(record)
                print(record["id"], project["title"], project["year"], record["path"], sep=" · ")
            return
        docs = [path for key, path in DOCS.items() if base_name(key) != "index"]
        # Stable tie-break for parallel editions. Keep searchable passages in either language.
        docs.sort(key=lambda path: path != ui.doc(base_name(path.stem)))

    groups = [[norm(t)] for t in args.terms]
    hits = search(records, docs, groups, ui)
    if not hits and not args.exact:
        suggestions = expand_terms(args.terms, groups)
        if suggestions:
            print(ui("原词未命中，以下加查编辑补充的双语检索词（非原文对译）",
                     "No initial matches. Trying editorial search aids. Verify translations at source."))
            print(ui("、", ", ").join(suggestions))
            hits = search(records, docs, groups, ui)
    if not hits:
        print(ui("现有资料中未找到匹配项。可换用中文名、原题或其他拼写。",
                 "No matches. Try the original title, the Chinese name or another spelling."))
    for _, result in sorted(hits, key=lambda hit: -hit[0])[:args.limit]:
        print(result)


if __name__ == "__main__":
    main()
