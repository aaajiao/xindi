"""Check cross-language references against the installed versions, entirely offline."""
import json
from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]
REF = ROOT / "references"


def read(path):
    return path.read_text(encoding="utf-8")


class BilingualTests(unittest.TestCase):
    def test_one_skill_and_two_linked_guides(self):
        version = read(ROOT / "VERSION").strip()
        self.assertIn(f'version: "{version}"', read(ROOT / "SKILL.md"))
        self.assertIn(version, read(ROOT / "SKILL.zh-CN.md"))
        self.assertIn("(SKILL.zh-CN.md)", read(ROOT / "SKILL.md"))
        self.assertIn("(SKILL.md)", read(ROOT / "SKILL.zh-CN.md"))
        for key in ["index", "worldview", "voice", "liquid-pages", "languages", "editions",
                    "modes", "listening", "practice"]:
            with self.subTest(key=key):
                self.assertIn(f"({key}.en.md)", read(REF / f"{key}.md"))
                self.assertIn(f"({key}.md)", read(REF / f"{key}.en.md"))

    def test_navigation_and_prompts_match(self):
        tasks = set()
        for name in ("modes.md", "modes.en.md"):
            examples = re.findall(r"^> \$xindi ([a-z-]+) ", read(REF / name), re.M)
            self.assertEqual(len(set(examples)), 9)
            if tasks:
                self.assertEqual(tasks, set(examples))
            tasks = set(examples)
        for name in ("SKILL.md", "SKILL.zh-CN.md"):
            cues = set(re.findall(r"^\| `([a-z-]+)`", read(ROOT / name), re.M))
            self.assertEqual(cues, tasks)

    def test_page_correspondence_preserved(self):
        def rows(path):
            return re.findall(r"^\| (\d+) \| (.*?) \|", read(path), re.M)
        zh, en = rows(REF / "liquid-pages.md"), rows(REF / "liquid-pages.en.md")
        self.assertEqual(zh, en)
        self.assertEqual([int(k) for k, _ in en], list(range(1, 24)))

    def test_english_catalogue_matches_source_and_labels(self):
        source = json.loads(read(REF / "catalogue.json"))
        translated = json.loads(read(REF / "catalogue.en.json"))
        guide = read(REF / "index.en.md")
        for record in source:
            ident = record["id"]
            with self.subTest(ident=ident):
                entry = translated[ident]
                section = guide.split(f"### [{ident} · ", 1)[1].split("\n##", 1)[0]
                self.assertIn(record["url"], section)
                self.assertIn(f"(projects/{ident}.md)", section)
                for key in ["title", "title_zh", "terms", "summary", "question"]:
                    self.assertIn(entry[key], section)
                self.assertEqual("**Editorial label**" in section, entry["zh_editorial"])


if __name__ == "__main__":
    unittest.main()
