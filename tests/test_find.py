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

    def test_invalid_queries(self):
        for args in [("--id", "31"), ("--page", "1"), ("--limit", "0"),
                     ("--doc", "liquid-pages", "--page", "24"),
                     ("--doc", "portfolio-2026", "--page", "0"),
                     ("--doc", "interviews", "--page", "1"),
                     ("--id", "1", "text"), ("--id", "1", "--doc", "writing"),
                     ("--doc", "../../private/file"), ("…",)]:
            with self.subTest(args=args):
                find(*args, status=2)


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

    def test_coexisting_notes_texts_and_private_exclusions(self):
        for path in ["private/corrections.md", "references/corrections.md",
                     "references/texts/corrections.md"]:
            target = self.ref.parent / path
            target.parent.mkdir(exist_ok=True)
            target.write_text("hidden-test-value", encoding="utf-8")
        self.assertIn("公开书目", find("--doc", "theway", script=self.cli, status=2))
        manifest = {"theway": {"label": "sample", "rank": 7}}
        (self.ref / "local-sources.json").write_text(json.dumps(manifest), encoding="utf-8")
        text = "# Book\n\n## p. 33\n\nFirst\nsecond\n\n> 跨页合读\n\n## p. 34\n\nNext"
        (self.ref / "texts" / "theway.md").write_text(text, encoding="utf-8")
        output = find("--doc", "theway", "--page", "33", script=self.cli)
        self.assertIn("跨页合读", output)
        self.assertNotIn("Next", output)
        self.assertIn("仅供本地", output)
        self.assertIn("p. 33", find("First", "second", script=self.cli))
        self.assertIn("亲密", find("--doc", "interviews", "intimacy", script=self.cli))
        self.assertNotIn("hidden-test-value", find("hidden", script=self.cli))
        self.assertNotIn("image-file", find("--id", "1", script=self.cli))


if __name__ == "__main__":
    unittest.main()
