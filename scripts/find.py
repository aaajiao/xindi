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
    "audit": "编辑核查",
    "bibliography": "研究书目",
    "field-notes": "站外资料与编注",
    "game": "合作署名与编注",
    "index": "目录与拟问",
    "interviews": "采访与活动索引，原话核对原页",
    "library": "资料索引",
    "liquid-pages": "小说索引",
    "liquid-sources": "小说版本记录",
    "listening": "声音资料与听辨说明",
    "modes": "使用示例与拟稿",
    PORTFOLIO: "作品集转录与编注",
    "portfolio-notes": "作品集版本核查",
    "practice": "编辑方法与练习",
    "public": "站外资料索引",
    "publications": "出版与机构记录",
    "supplement": "补充资料与编注",
    "thesis": "论文研究方法",
    "voice": "编辑读法与新拟练习",
    "worldview": "第一人称拟稿，非本人引语",
    "writing": "编辑读法与新拟练习",
    "book-reading": "本地文集笔记",
    "cuddle-notes": "本地版本笔记",
    "local-reading": "本地写作笔记",
    "thesis-audit": "本地研究核查",
}
# Only an explicitly provisioned local edition registers manuscript names.
LOCAL = REF / "local-sources.json"
TEXTS = json.loads(LOCAL.read_text(encoding="utf-8")) if LOCAL.is_file() else {}
DOCS = {}
for directory, labels in ((REF, NOTES), (REF / "texts", TEXTS)):
    for name in labels:
        path = directory / f"{name}.md"
        if (re.fullmatch(r"[a-zA-Z0-9_-]+", name) and path.is_file()
                and not path.is_symlink() and path.resolve().parent == directory
                and (directory == REF or name not in NOTES)):
            DOCS[name] = path

# Search aids, never treated as the artist's translations or as quotations.
KEYWORDS = (
    ("亲密", "intimacy"), ("母语", "mother tongue"), ("母亲", "mother"),
    ("哀悼", "mourning"), ("悲伤", "grief"), ("聆听", "listening"),
    ("广播", "radio"), ("黑胶", "vinyl"), ("鹦鹉", "parrot"),
    ("写作", "writing"), ("口吃", "stuttering"), ("耳语", "whisper"),
    ("缝纫", "sewing"), ("刺绣", "embroidery"), ("声音设计", "sound design"),
)
PAGE_ROW = re.compile(r"^\|\s*(\d+)\s*\|\s*([^|]+?)\s*\|\s*(.+?)\s*\|$")
PAGE_HEADING = re.compile(r"^## P(\d{2}) · (.+)$", re.M)
TEXT_HEADING = re.compile(r"^## p\. (\d+)[ \t]*$", re.M)
LINK = re.compile(r"(!?)\[([^\]\n]*)\]\(((?:[^()\n]|\([^()\n]*\))*)\)")
URL = re.compile(r"(?:https?://|www\.)[^\s<>，。；]+", re.I)


def source(path):
    if path.parent == REF / "texts":
        return "仅供本地研究 · " + TEXTS[path.stem]["label"]
    return NOTES[path.stem]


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


def portfolio_hits(path, groups):
    for number, page in pages(read(path), PAGE_HEADING):
        heading, _, body = page.partition("\n")
        title = heading[3:]
        head = norm(plain_text(title))
        line = " ".join(plain_text(body, portfolio=True).split())
        terms = match_terms(groups, head, norm(line))
        if terms:
            key = next((t for t in terms if t not in head), None)
            score = sum(10 if t in head else 6 for t in terms)
            yield score, f"{title} · {portfolio_location(number)} · {source(path)}\n  {excerpt(line, key)}"


def page_label(zh, en):
    english = "无对应英文页" if en in ("—", "-") else f"英文第 {en} 页"
    return f"中文第 {zh} 页 · {english} · 小说索引摘要（非原文）"


def show_summary(body, number, parser):
    rows = {}
    for line in body.splitlines():
        match = PAGE_ROW.fullmatch(line.strip())
        if match:
            zh, en, summary = match.groups()
            rows[int(zh)] = (en, summary)
    if not rows:
        parser.error("未找到《剩余液体》的页码索引")
    if number not in rows:
        parser.error(f"中文 PDF 页码须在 {min(rows)} 至 {max(rows)} 之间")
    en, summary = rows[number]
    print(body.splitlines()[0], page_label(number, en), summary, sep="\n")
    intro = body.split("|", 1)[0]
    for link in re.findall(r"\[[^\]]+\]\(https?://[^)]+\)", intro):
        print(link)


def show_page(path, number, parser):
    body = read(path)
    if path.stem == "liquid-pages":
        return show_summary(body, number, parser)
    portfolio = path.stem == PORTFOLIO
    sections = dict(pages(body, PAGE_HEADING if portfolio else TEXT_HEADING))
    if not sections:
        parser.error("该资料没有文件分页，请按关键词检索")
    if number not in sections:
        parser.error(f"{path.stem} 没有第 {number} 页，页序为 {min(sections)} 至 {max(sections)}")
    if portfolio:
        print(f"{portfolio_location(number)} · {source(path)}", sections[number], sep="\n")
    else:
        page = re.sub(r'<a name="p\d+"></a>\s*', "", sections[number])
        print(body.splitlines()[0], source(path), page[3:], sep="\n")


def text_hits(path, groups):
    """Retain page context across paragraphs, line breaks and section numbers."""
    heading = ""
    found = set()
    for block in re.split(r"\n{2,}", read(path)):
        block = block.strip()
        if block.startswith("#") and not (heading.startswith("p. ") and block.startswith("###")):
            heading = block.splitlines()[0].lstrip("# ")
        if heading in found:
            continue
        block = re.sub(r"(?m)^~~~(?:text)?$", "", block)
        line = " ".join(plain_text(block).split())
        terms = match_terms(groups, norm(line))
        if terms:
            found.add(heading)
            score = TEXTS[path.stem]["rank"]
            label = f"{path.relative_to(ROOT)} · {heading} · {source(path)}"
            yield score, f"{label}\n  {excerpt(line, terms[0])}"


def document_hits(path, groups):
    if path.stem == PORTFOLIO:
        yield from portfolio_hits(path, groups)
        return
    if path.parent == REF / "texts":
        yield from text_hits(path, groups)
        return
    heading = ""
    for line in read(path).splitlines():
        line = line.strip()
        if line.startswith("#"):
            heading = line.lstrip("# ")
        plain = plain_text(line)
        if not match_terms(groups, norm(plain)):
            continue
        row = PAGE_ROW.fullmatch(line) if path.stem == "liquid-pages" else None
        if row:
            zh, en, summary = row.groups()
            yield 5, f"{path.relative_to(ROOT)} · {page_label(zh, en)}\n  {summary}"
        else:
            label = f"{path.relative_to(ROOT)} · {heading} · {source(path)}"
            if line.startswith("#"):
                yield 5, label
            else:
                yield 4, f"{label}\n  {plain}"


def project_hits(records, groups):
    for record in records:
        head = norm(" ".join(str(record[key]) for key in
                             ("title", "terms", "medium", "year", "group")))
        notes = norm(record["summary"] + " " + record["question"])
        body = re.split(r"^## (?:原页链接|按原页顺序查看图像|目录缩略图|页面链接|图像文件)",
                        read(ROOT / record["path"]), maxsplit=1, flags=re.M)[0]
        terms = match_terms(groups, head, notes, norm(plain_text(body)))
        if terms:
            score = sum(12 if t in head else 6 if t in notes else 2 for t in terms)
            yield score, f"{record['path']} · {record['title']} · 项目索引与拟问\n  {record['summary']}"


def search(records, docs, groups):
    hits = list(project_hits(records, groups))
    for path in docs:
        hits.extend(document_hits(path, groups))
    return hits


def main():
    parser = argparse.ArgumentParser(description="检索 xindi 的作品和现有资料。多词按交集，无参数列出作品。")
    parser.add_argument("terms", nargs="*", help="中文或外文检索词")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--id", type=int, metavar="1..30", help="查看作品编号对应的资料")
    mode.add_argument("--doc", help="阅读或检索文档，可选 " + "、".join(sorted(DOCS)))
    parser.add_argument("--page", type=int, help="按文件页序读取，liquid-pages 按中文页码显示中英对照摘要")
    parser.add_argument("--limit", type=int, default=12, help="关键词命中上限，默认 12")
    parser.add_argument("--exact", action="store_true", help="只查原词，保留大小写和标点归一，不用双语扩展")
    args = parser.parse_args()
    if args.limit < 1:
        parser.error("--limit 须为正数")
    if args.doc is not None and args.doc not in DOCS:
        hint = "可查 --doc publications 的公开书目。" if args.doc == "theway" else "用 --help 查看可用资料。"
        parser.error("当前安装未收录该文档。" + hint)
    if args.page is not None and not args.doc:
        parser.error("--page 需配合 --doc 指定文档")
    if args.terms and (args.id is not None or args.page is not None):
        parser.error("按编号或页码直读时请勿附加检索词")
    terms = [norm(t) for t in args.terms]
    if not all(terms):
        parser.error("检索词须包含文字或数字")

    if args.doc:
        path = DOCS[args.doc]
        if args.page is not None:
            show_page(path, args.page, parser)
            return
        if not terms:
            print(source(path), read(path), sep="\n")
            return
        records, docs = [], [path]
    else:
        records = json.loads(read(REF / "catalogue.json"))
        if args.id is not None:
            record = next((r for r in records if int(r["id"]) == args.id), None)
            if record is None:
                parser.error("没有该编号，请先运行无参数列表查看可用编号")
            print(read(ROOT / record["path"]).split("## 图像文件")[0].rstrip())
            count = record.get("image_count", len(record.get("images", [])))
            print(f"\n→ {record['path']} · 图像链接数（含目录缩略图） {count}")
            return
        if not terms:
            for record in records:
                print(record["id"], record["title"], record["year"], record["path"], sep=" · ")
            return
        docs = [path for key, path in DOCS.items() if key != "index"]

    groups = [[t] for t in terms]
    hits = search(records, docs, groups)
    if not hits and not args.exact:
        suggestions = []
        for term, group in zip(args.terms, groups):
            for zh, en in KEYWORDS:
                if group[0] in (norm(zh), norm(en)):
                    other = en if group[0] == norm(zh) else zh
                    group.append(norm(other))
                    suggestions.append(f"{term} → {other}")
        if suggestions:
            print("原词未命中，以下加查编辑补充的双语检索词（非原文对译）")
            print("、".join(suggestions))
            hits = search(records, docs, groups)
    if not hits:
        print("现有资料中未找到匹配项。可换用中文名、原题或其他拼写。")
    for _, result in sorted(hits, key=lambda hit: -hit[0])[:args.limit]:
        print(result)


if __name__ == "__main__":
    main()
