"""Offline CLI regression checks. Run with python3 -m unittest discover -s tests."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "find.py"


def find(*args, script=SCRIPT, status=0):
    result = subprocess.run([sys.executable, str(script), *args], capture_output=True,
                            encoding="utf-8")
    if result.returncode != status:
        raise AssertionError(f"{args} returned {result.returncode}: {result.stderr}")
    return result.stderr if status else result.stdout


class SearchTests(unittest.TestCase):
    def test_project_and_page_numbers_are_independent(self):
        self.assertIn("Planet AB", find("--id", "20"))
        self.assertIn("Yin Yin", find("--doc", "portfolio-2026", "--page", "20"))
        self.assertEqual(len(find().splitlines()), 30)

    def test_sources_and_drafts(self):
        interview = find("--doc", "interviews", "猪头蛇")
        self.assertIn("猪吞蛇", interview)
        self.assertIn("采访", interview)
        self.assertIn("拟稿", find("--doc", "worldview", "唱"))
        self.assertIn("书脊", find("--doc", "writing", "书脊"))
        page = find("--doc", "liquid-pages", "--page", "12")
        self.assertIn("英文第 12–13 页", page)
        self.assertIn("摘要", page)
        self.assertIn("无对应英文页", find("--doc", "liquid-pages", "--page", "23"))

    def test_fallback_is_labelled_and_preserves_intersection(self):
        args = ("--doc", "portfolio-2026")
        self.assertNotIn("编辑补充", find(*args, "intimacy"))
        self.assertNotIn("P39", find(*args, "--exact", "亲密"))
        self.assertIn("P39", find(*args, "亲密", "--limit", "1"))
        self.assertNotIn("P42", find(*args, "亲密", "--limit", "1"))
        both = find(*args, "亲密", "pollen")
        self.assertIn("编辑补充", both)
        self.assertIn("intimacy", both)
        self.assertIn("P39", both)
        self.assertNotIn("P42", both)

    def test_supplement_and_section_locator(self):
        self.assertIn("LEAP 中文刊本第 2 节", find("亲密", "缝纫"))
        self.assertIn("施向宇", find("--doc", "field-notes", "Puzzle"))
        self.assertIn("12:44", find("--doc", "listening", "12:44"))
        self.assertIn("反向阅读", find("--doc", "modes", "制造"))

    def test_captured_sources_and_catalogue_names(self):
        zh = find("--doc", "wechat", "睫毛上的晴天")
        self.assertIn("第 3 页", zh)
        self.assertIn("blink", find("--lang", "en", "--doc", "wechat", "blink").lower())
        self.assertIn("10.md", find("她的热带日记，留下了叶子", "--limit", "1"))
        self.assertIn("22.md", find("没有打电话，没有维生素D", "--limit", "1"))
        for key in ["10", "22"]:
            self.assertIn("Chinese title", find("--lang", "en", "--id", key))
        self.assertIn("optional", find("--lang", "en", "--id", "11"))

    def test_wechat_transcript_pages_and_credits(self):
        for doc, count, credit in [("wx-01", 9, "陈雯熠"), ("wx-02", 3, "陈元"),
                                   ("wx-03", 25, "郭爱"), ("wx-04", 12, "展览发布")]:
            with self.subTest(doc=doc):
                whole = find("--doc", doc)
                self.assertIn("微信刊文逐页转写", whole.splitlines()[0])
                self.assertIn(credit, whole.splitlines()[0])
                self.assertNotIn("仅供本地研究", whole.splitlines()[0])
                headings = [line for line in whole.splitlines() if line.startswith("## p. ")]
                self.assertEqual(headings, [f"## p. {n}" for n in range(1, count + 1)])
                page = find("--doc", doc, "--page", str(count))
                self.assertIn(f"p. {count}", page.splitlines())
                find("--doc", doc, "--page", str(count + 1), status=2)

    def test_wechat_speaker_and_source_language(self):
        args = ("--doc", "wx-03", "睫毛上的晴天")
        hit = find(*args)
        self.assertIn("references/texts/wx-03.md · p. 3", hit)
        self.assertIn("最近的发言标记 xindi", hit)
        english = find("--lang", "en", *args)
        self.assertIn("page-by-page transcript", english)
        self.assertIn("Latest speaker label xindi", english)
        self.assertIn("睫毛上的晴天", english)
        self.assertNotIn("Local research only", english)

    def test_writing_transcripts_and_page_boundaries(self):
        for doc, count, label in [
                ("liquid-zh", 23, "OCR"), ("green-zh", 6, "Chinese fiction"),
                ("cuddle-zh", 5, "working draft"), ("closeness", 9, "embedded quotations"),
                ("theway", 136, "each byline"), ("mimi", 28, "fictional speakers")]:
            with self.subTest(doc=doc):
                whole = find("--doc", doc, "--lang", "en").splitlines()
                self.assertIn("Writing transcript", whole[0])
                self.assertIn(label, whole[0])
                self.assertEqual([line for line in whole if line.startswith("## p. ")],
                                 [f"## p. {n}" for n in range(1, count + 1)])
                page = find("--doc", doc, "--page", str(count))
                self.assertIn(f"p. {count}", page.splitlines())
                self.assertNotIn("<a name=", page)
                find("--doc", doc, "--page", str(count + 1), status=2)
        self.assertIn("写作全文与版本目录", find("--doc", "readings").splitlines()[0])
        self.assertIn("Writing transcripts and editions", find("--lang", "en", "--doc", "readings"))

    def test_text_search_and_editorial_summaries(self):
        for doc, term, page in [("green-zh", "我想逃开蕨", 4), ("cuddle-zh", "霸王蕨", 2),
                                ("closeness", "海子", 7), ("mimi", "Love Coo Coo", 19),
                                ("liquid-zh", "等待一个枯萎的时刻", 12)]:
            with self.subTest(doc=doc):
                hit = find("--lang", "en", "--doc", doc, term)
                self.assertIn(f"texts/{doc}.md · p. {page} · Writing transcript", hit)
                self.assertNotIn("Editorial summary", hit)
        self.assertIn("引诗署名海子", find("--doc", "closeness", "--page", "7"))
        self.assertIn("摘要", find("--doc", "liquid-pages", "--page", "12"))

    def test_collection_spread_and_translation_credits(self):
        page = find("--doc", "theway", "--page", "33")
        self.assertIn("跨页合读", page)
        self.assertNotIn("~~~", page)
        self.assertIn("p. 33", find("--doc", "theway", "最后的语言"))
        for page, term in [(53, "A single thin sheet"), (96, "once plumped")]:
            with self.subTest(page=page):
                hit = find("--lang", "en", "--doc", "theway", term)
                self.assertIn(f"p. {page} · Writing transcript", hit)
                self.assertIn("English translation by ghost cascade", hit)
                self.assertNotIn("~~~", hit)
                original = find("--doc", "theway", "--page", str(page + 1))
                self.assertNotIn("ghost cascade", original.splitlines()[1])

    def test_invalid_queries(self):
        for args in [("--id", "31"), ("--page", "1"), ("--limit", "0"),
                     ("--doc", "liquid-pages", "--page", "24"),
                     ("--doc", "portfolio-2026", "--page", "0"),
                     ("--doc", "interviews", "--page", "1"),
                     ("--id", "1", "text"), ("--id", "1", "--doc", "writing"),
                     ("--doc", "../../private/file"), ("…",)]:
            with self.subTest(args=args):
                find(*args, status=2)


class LanguageTests(unittest.TestCase):
    def test_help_errors_and_no_hits(self):
        self.assertIn("Keywords", find("--help", "--lang", "en"))
        self.assertIn("Choose a Chinese PDF page",
                      find("--lang", "en", "--doc", "liquid-pages", "--page", "24", status=2))
        self.assertIn("Unknown entry", find("--lang=en", "--id", "31", status=2))
        self.assertIn("No matches", find("--lang", "en", "not-a-catalogue-token-081"))
        self.assertEqual(find("--lang", "zh-CN"), find())

    def test_catalogue_and_homonyms(self):
        data = SCRIPT.parents[1] / "references"
        catalogue = json.loads((data / "catalogue.json").read_text(encoding="utf-8"))
        english = json.loads((data / "catalogue.en.json").read_text(encoding="utf-8"))
        self.assertEqual(set(english), {row["id"] for row in catalogue})
        listing = find("--lang", "en").splitlines()
        self.assertEqual(len(listing), len(catalogue))
        for record, line in zip(catalogue, listing):
            entry = english[record["id"]]
            self.assertIn(entry["title"], line)
            self.assertIn(record["path"], line)
        results = find("--lang", "en", "春天过敏", "--limit", "2")
        self.assertIn("01.md", results)
        self.assertIn("14.md", results)
        self.assertIn("Draft question", find("--id", "28", "--lang", "en"))
        self.assertIn("Chinese search label (editorial)", find("--lang", "en", "--id", "03"))
        self.assertIn("23.md", find("--lang", "en", "aaajiao", "视觉", "--limit", "1"))

    def test_language_of_guides_and_fixed_editions(self):
        english = find("--lang", "en", "--doc", "modes", "counter-read")
        self.assertIn("modes.en.md", english)
        self.assertNotIn("modes.md", english)
        self.assertIn("modes.md", find("--lang", "en", "--doc", "modes.zh", "counter-read"))
        self.assertIn("modes.en.md", find("--doc", "modes.en", "counter-read"))
        page = find("--doc", "liquid-pages", "--lang", "en", "--page", "12")
        for marker in ("Chinese PDF 12", "English PDF 12–13", "Editorial summary", "ghost cascade", "dry"):
            self.assertIn(marker, page)
        self.assertIn("No corresponding English page",
                      find("--doc", "liquid-pages", "--lang", "en", "--page", "23"))

    def test_search_aids_and_unchanged_sources(self):
        hit = find("--lang", "en", "--doc", "portfolio-2026", "亲密", "--limit", "1")
        self.assertIn("editorial search aids", hit)
        self.assertIn("P39", hit)
        self.assertIn("intimacy", hit)
        self.assertIn("No matches", find("--lang", "en", "--doc", "portfolio-2026", "亲密", "--exact"))
        interview = find("--doc", "interviews", "--lang", "en", "猪头蛇")
        self.assertIn("verify quotations at source", interview)
        self.assertIn("猪吞蛇", interview)


class LocalLayoutTests(unittest.TestCase):
    """Use synthetic local files only. No user library is needed or modified."""

    def setUp(self):
        workspace = tempfile.TemporaryDirectory()
        self.addCleanup(workspace.cleanup)
        root = Path(workspace.name)
        self.cli = root / "scripts" / "find.py"
        self.cli.parent.mkdir()
        shutil.copyfile(SCRIPT, self.cli)
        self.ref = root / "references"
        (self.ref / "texts").mkdir(parents=True)
        record = dict(id="01", title="Title", year="2020", medium="paper", terms="",
                      group="work", summary="Note", question="?", images=[{}], path="item.md")
        (root / "item.md").write_text("# Title\n## 图像文件\nimage-file", encoding="utf-8")
        (self.ref / "catalogue.json").write_text(json.dumps([record]), encoding="utf-8")
        (self.ref / "interviews.md").write_text("# Talk\n\n亲密", encoding="utf-8")

    def test_title_lookup_across_editions(self):
        pair = {"01": {"title": "Snow Globe", "title_zh": "雪景球"}}
        (self.ref / "catalogue.en.json").write_text(json.dumps(pair), encoding="utf-8")
        (self.ref / "modes.md").write_text("# 雪景球", encoding="utf-8")
        (self.ref / "modes.en.md").write_text("# Snow Globe", encoding="utf-8")
        en = find("--lang", "en", "--doc", "modes", "雪景球", script=self.cli)
        self.assertIn("雪景球 → Snow Globe", en)
        self.assertIn("modes.en.md", en)
        zh = find("--doc", "modes", "Snow Globe", script=self.cli)
        self.assertIn("Snow Globe → 雪景球", zh)
        self.assertIn("modes.md", zh)
        self.assertNotIn("雪景球", find("--doc", "modes", "Snow Globe", "--exact", script=self.cli))

    def test_private_labels_follow_the_interface(self):
        manifest = {"test": {"label": "引文", "label_en": "Attributed text", "rank": 7}}
        (self.ref / "local-sources.json").write_text(json.dumps(manifest), encoding="utf-8")
        (self.ref / "texts" / "test.md").write_text("# Story\n\n## p. 1\n\n这段文字", encoding="utf-8")
        args = ("--doc", "test", "--page", "1")
        result = find("--lang", "en", *args, script=self.cli)
        self.assertIn("Local research only · Attributed text", result)
        self.assertIn("这段文字", result)
        self.assertIn("仅供本地研究 · 引文", find(*args, script=self.cli))
        find("--lang", "en", "--doc", "../test.en", script=self.cli, status=2)

    def test_bundled_transcripts_and_optional_local_manifest(self):
        for key in ("wx-03", "wx-05", "draft"):
            (self.ref / "texts" / f"{key}.md").write_text("# Talk\n\nxindi：开门", encoding="utf-8")
        args = ("--doc", "wx-03", "开门")
        initial = find(*args, script=self.cli)
        self.assertIn("最近的发言标记 xindi", initial)
        manifest = {key: {"label": "旧标签", "rank": 4} for key in ("wx-03", "draft")}
        (self.ref / "local-sources.json").write_text(json.dumps(manifest), encoding="utf-8")
        self.assertEqual(find(*args, script=self.cli), initial)
        hits = find("开门", script=self.cli)
        self.assertEqual(hits.count("wx-03.md"), 1)
        self.assertIn("仅供本地研究 · 旧标签", hits)
        self.assertNotIn("wx-05.md", hits)
        find("--doc", "wx-05", script=self.cli, status=2)

    def test_printed_speaker_is_carried_across_pages(self):
        manifest = {"trial": {"label": "对话", "rank": 6, "turn_labels": ["讲者", "听众"]}}
        (self.ref / "local-sources.json").write_text(json.dumps(manifest), encoding="utf-8")
        data = "# Conversation\n\n## p. 1\n\n讲者：这是\n\n## p. 2\n\n第一声。\n\n听众：第二声。"
        (self.ref / "texts/trial.md").write_text(data, encoding="utf-8")
        result = find("--doc", "trial", "声", script=self.cli)
        self.assertIn("最近的发言标记 讲者", result)
        self.assertIn("最近的发言标记 听众", result)
        self.assertEqual(result.count("p. 2"), 2)
        result = find("--lang", "en", "--doc", "trial", "第二声", script=self.cli)
        self.assertIn("Latest speaker label 听众", result)

    def test_coexisting_notes_texts_and_private_exclusions(self):
        for path in ["private/corrections.md", "references/corrections.md",
                     "references/texts/corrections.md"]:
            target = self.ref.parent / path
            target.parent.mkdir(exist_ok=True)
            target.write_text("hidden-test-value", encoding="utf-8")
        self.assertIn("公开书目", find("--doc", "theway", script=self.cli, status=2))
        manifest = {"private-book": {"label": "sample", "rank": 7}}
        (self.ref / "local-sources.json").write_text(json.dumps(manifest), encoding="utf-8")
        text = "# Book\n\n## p. 33\n\nFirst\nsecond\n\n> 跨页合读\n\n## p. 34\n\nNext"
        (self.ref / "texts" / "private-book.md").write_text(text, encoding="utf-8")
        output = find("--doc", "private-book", "--page", "33", script=self.cli)
        self.assertIn("跨页合读", output)
        self.assertNotIn("Next", output)
        self.assertIn("仅供本地", output)
        self.assertIn("p. 33", find("First", "second", script=self.cli))
        self.assertIn("亲密", find("--doc", "interviews", "intimacy", script=self.cli))
        self.assertNotIn("hidden-test-value", find("hidden", script=self.cli))
        self.assertNotIn("image-file", find("--id", "1", script=self.cli))


if __name__ == "__main__":
    unittest.main()
