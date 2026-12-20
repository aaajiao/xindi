#!/usr/bin/env python3
"""Read-only search of the public xindi catalogue and reference notes."""
import argparse
import json
from pathlib import Path
import re
import unicodedata


ROOT = Path(__file__).resolve().parents[1]
REF = ROOT / "references"
DOCS = {p.stem: p for p in sorted(REF.glob("*.md"))}
PAGE_ROW = re.compile(r"^\|\s*(\d+)\s*\|\s*([^|]+?)\s*\|\s*(.+?)\s*\|$")


PORTFOLIO = "portfolio-2026"
PAGE_HEADING = re.compile(r"^## P(\d{2}) · (.+)$", re.M)
LINK = re.compile(r"(!?)\[([^\]\n]*)\]\(((?:[^()\n]|\([^()\n]*\))*)\)")
URL = re.compile(r"(?:https?://|www\.)[^\s<>，。；]+", re.I)


def plain_text(text, *, portfolio=False):
    """Keep captions and visible prose, ignoring URLs and navigation labels."""
    def visible(match):
        image, label, target = match.groups()
        if not image and (PORTFOLIO in target or
                          (portfolio and (target.startswith("#") or
                                          re.search(r"(?:^|/)projects/\d+\.md", target)))):
            return ""
        return label

    text = re.sub(r'<a (?:name|id)="p\d{2}"></a>', "", text)
    return URL.sub("", LINK.sub(visible, text))


def portfolio_pages(path):
    body = path.read_text(encoding="utf-8")
    headings = list(PAGE_HEADING.finditer(body))
    for index, match in enumerate(headings):
        end = headings[index + 1].start() if index + 1 < len(headings) else len(body)
        yield int(match[1]), body[match.start():end].rstrip()


def portfolio_location(number):
    image = REF / PORTFOLIO / f"p{number:02d}.jpg"
    source = f"references/{PORTFOLIO}.md"
    return f"{source} · {image.relative_to(ROOT)}" if image.is_file() else source


def show_portfolio_page(path, number, parser):
    pages = dict(portfolio_pages(path))
    if not pages:
        parser.error("未找到作品集页码")
    if number not in pages:
        parser.error(f"作品集没有第 {number} 页，页序为 {min(pages)} 至 {max(pages)}")
    print(portfolio_location(number), pages[number], sep="\n")


def portfolio_hits(path, terms):
    for number, page in portfolio_pages(path):
        heading, _, body = page.partition("\n")
        title = heading[3:]
        head = norm(plain_text(title))
        line = " ".join(plain_text(body, portfolio=True).split())
        text = norm(line)
        if not all(t in head or t in text for t in terms):
            continue
        # Centre the excerpt on the first body term not already in the title.
        key = next((t for t in terms if t not in head), None)
        start = 0
        if key:
            offset = text.index(key)
            for i, char in enumerate(line):
                offset -= len(norm(char))
                if offset < 0:
                    start = max(0, i - 55)
                    break
        snippet = ("…" if start else "") + line[start:start+180]
        if start + 180 < len(line):
            snippet += "…"
        score = sum(10 if t in head else 6 for t in terms)
        yield score, f"{title} · {portfolio_location(number)}\n  {snippet}"


def norm(text):
    return re.sub(r"[\W_]+", "", unicodedata.normalize("NFKC", text).casefold())


def read(path):
    return path.read_text(encoding="utf-8").strip()


def page_label(zh, en):
    english = "无对应英文页" if en in ("—", "-") else f"英文第 {en} 页"
    return f"中文第 {zh} 页 · {english} · 索引摘要（非原文）"


def show_page(body, number, parser):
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


def document_hits(path, terms):
    if path.stem == PORTFOLIO:
        yield from portfolio_hits(path, terms)
        return
    heading = ""
    for line in read(path).splitlines():
        line = line.strip()
        if line.startswith("#"):
            heading = line.lstrip("# ")
        plain = plain_text(line)
        content = norm(plain)
        if not all(t in content for t in terms):
            continue
        row = PAGE_ROW.fullmatch(line) if path.stem == "liquid-pages" else None
        if row:
            zh, en, summary = row.groups()
            yield 5, f"{path.relative_to(ROOT)} · {page_label(zh, en)}\n  {summary}"
        elif line.startswith("#"):
            yield 5, f"{path.relative_to(ROOT)} · {heading}"
        else:
            yield 4, f"{path.relative_to(ROOT)} · {heading}\n  {plain}"


def project_hits(records, terms):
    for record in records:
        head = norm(" ".join(str(record[key]) for key in
                             ("title", "terms", "medium", "year", "group")))
        notes = norm(record["summary"] + " " + record["question"])
        body = re.split(r"^## (?:原页链接|按原页顺序查看图像|目录缩略图)",
                        read(ROOT / record["path"]), maxsplit=1, flags=re.M)[0]
        text = norm(plain_text(body))
        if all(t in head or t in notes or t in text for t in terms):
            score = sum(12 if t in head else 6 if t in notes else 2 for t in terms)
            yield score, f"{record['path']} · {record['title']}\n  {record['summary']}"


def main():
    parser = argparse.ArgumentParser(description="检索 xindi 的公开作品和资料。多词按交集，无参数列出作品。")
    parser.add_argument("terms", nargs="*", help="中文或外文检索词")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--id", type=int, metavar="1..30", help="查看作品编号对应的资料")
    mode.add_argument("--doc", choices=sorted(DOCS), help="阅读或检索指定文档")
    parser.add_argument("--page", type=int, help="按 PDF 页序读取 portfolio-2026 原页资料或 liquid-pages 中文页摘要")
    parser.add_argument("--limit", type=int, default=12, help="关键词命中上限，默认 12")
    args = parser.parse_args()
    if args.limit < 1:
        parser.error("--limit 须为正数")
    if args.page is not None and args.doc not in ("liquid-pages", PORTFOLIO):
        parser.error("--page 需配合 --doc liquid-pages 或 --doc portfolio-2026")
    if args.terms and (args.id is not None or args.page is not None):
        parser.error("按编号或页码直读时请勿附加检索词")
    terms = [norm(t) for t in args.terms]
    if not all(terms):
        parser.error("检索词须包含文字或数字")

    if args.doc:
        docs = [DOCS[args.doc]]
        if args.page is not None:
            if args.doc == PORTFOLIO:
                show_portfolio_page(docs[0], args.page, parser)
            else:
                show_page(read(docs[0]), args.page, parser)
            return
        if not terms:
            print(read(docs[0]))
            return
        hits = []
    else:
        records = json.loads(read(REF / "catalogue.json"))
        if args.id is not None:
            record = next((r for r in records if int(r["id"]) == args.id), None)
            if record is None:
                parser.error("没有该编号，请先运行无参数列表查看可用编号")
            print(read(ROOT / record["path"]))
            print(f"\n→ {record['path']} · 图像链接数（含目录缩略图） {record['image_count']}")
            return
        if not terms:
            for record in records:
                print(record["id"], record["title"], record["year"], record["path"], sep=" · ")
            return
        hits = list(project_hits(records, terms))
        docs = [path for key, path in DOCS.items() if key != "index"]

    for path in docs:
        hits.extend(document_hits(path, terms))
    if not hits:
        print("公开资料中未找到匹配项。可换用中文名、原题或其他拼写。")
    for _, result in sorted(hits, key=lambda hit: -hit[0])[:args.limit]:
        print(result)


if __name__ == "__main__":
    main()
