"""These tests redirect the notes store to an empty temporary home."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "notes.py"


class NotesTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name)
        self.notes = self.home / ".local/share/xindi/notes"

    def invoke(self, *args, content="", success=True):
        result = subprocess.run([sys.executable, str(SCRIPT), *args], text=True, capture_output=True,
                                input=content, env={**os.environ, "HOME": str(self.home),
                                                   "USERPROFILE": str(self.home)})
        self.assertEqual(result.returncode == 0, success, result.stderr)
        return result.stdout if success else result.stderr

    def run_note(self, action, kind, key="demo", data=None, success=True, lang=None):
        args = [action, kind]
        if action != "template":
            args.extend(["--key", key])
        if lang:
            args.extend(["--lang", lang])
        return self.invoke(*args, content=json.dumps(data, ensure_ascii=False), success=success)

    def test_scoped_edit(self):
        data = json.loads(self.run_note("template", "edit"))
        self.run_note("show", "edit")
        self.assertFalse(self.notes.exists())
        data.update(稿次与读者="D1", 原文="a\nb", 处理="删除", 反馈出处="D2", 本人理由="test")
        self.run_note("add", "edit", data=data, success=False)
        self.run_note("add", "edit", key="../tmp", data=data, success=False)
        self.assertFalse(self.notes.exists())
        data.update(确认="本人确认")
        self.run_note("add", "edit", data=data)
        self.assertEqual(json.loads(self.run_note("show", "edit"))["仅供本地"], data)
        data.update(处理="撤回")
        self.run_note("add", "edit", data=data)
        target = self.notes / "edit-demo.jsonl"
        self.assertEqual(len(target.read_text(encoding="utf-8").splitlines()), 2)
        self.assertNotIn("D1", self.run_note("show", "edit", key="other"))
        if os.name == "posix":
            self.assertEqual(target.stat().st_mode & 0o077, 0)

    def test_timecodes(self):
        data = json.loads(self.run_note("template", "listening"))
        data.update(版本="test", 出处="A", 听辨日期="2026-03-05", 起="00:02:01",
                    止="00:01:59", 可听事件="test")
        self.run_note("add", "listening", data=data, success=False)
        data.update(止="00:02:60")
        self.run_note("add", "listening", data=data, success=False)
        self.assertFalse(self.notes.exists())
        data.update(止="00:02:02")
        self.run_note("add", "listening", data=data)
        self.assertEqual(json.loads(self.run_note("show", "listening"))["仅供本地"], data)

    def test_language_flags_and_translated_errors(self):
        help_en = self.invoke("--help", "--lang", "en")
        self.assertIn("artist-confirmed", help_en)
        self.assertIn("withdraw", help_en)
        self.assertNotRegex(help_en, "[一-鿿]")
        self.assertIn("待核", self.invoke("--lang", "zh-CN", "--help"))
        self.assertIn("Invalid JSON", self.invoke("--lang=en", "add", "edit", "--key", "draft-1",
                                                content="not json", success=False))
        self.assertIn("valid --key", self.invoke("show", "edit", "--lang", "en", success=False))
        self.assertIn("No local notes", self.run_note("show", "edit", lang="en"))
        self.assertFalse(self.notes.exists())

    def test_english_edit_round_trip(self):
        data = json.loads(self.invoke("--lang", "en", "template", "edit"))
        self.assertEqual(data["action"], "defer")
        self.assertEqual(data["confirmation"], "pending")
        data.update(draft_and_audience="D1", original="  删除\nKeep this.\n", action="revise",
                    feedback_source="D2", revision="  保留\n", artist_reason="保留",
                    scope="only A", editorial_inference="撤回")
        error = self.run_note("add", "edit", data=data, lang="en", success=False)
        self.assertIn("artist_reason", error)
        data["confirmation"] = "artist-confirmed"
        self.run_note("add", "edit", data=data, lang="en")
        path = self.notes / "edit-demo.jsonl"
        before = path.read_bytes()
        zh = json.loads(self.run_note("show", "edit", lang="zh-CN"))
        self.assertEqual(zh, json.loads(before))
        self.assertEqual(zh["仅供本地"]["处理"], "改写")
        self.assertEqual(zh["仅供本地"]["确认"], "本人确认")
        self.assertEqual(zh["仅供本地"]["原文"], data["original"])
        self.assertEqual(zh["仅供本地"]["本人理由"], "保留")
        en = json.loads(self.run_note("show", "edit", lang="en"))
        self.assertEqual(en["local_only"], data)
        self.assertEqual(en["saved_at"], zh["写入"])
        self.assertEqual(before, path.read_bytes())

    def test_existing_edit_and_mixed_ui(self):
        original = json.loads(self.run_note("template", "edit"))
        original.update(稿次与读者="1", 原文="withdraw", 反馈出处="A")
        # A Chinese template can be submitted from the English UI.
        self.run_note("add", "edit", data=original, lang="en")
        en = json.loads(self.run_note("show", "edit", lang="en"))["local_only"]
        self.assertEqual(en["scope"], "仅本稿")
        self.assertEqual(en["original"], "withdraw")
        path = self.notes / "edit-demo.jsonl"
        before = path.read_bytes()
        en["action"] = "withdraw"
        self.run_note("add", "edit", data=en)
        self.assertTrue(path.read_bytes().startswith(before))
        edits = [json.loads(line)["仅供本地"] for line in path.read_text(encoding="utf-8").splitlines()]
        self.assertEqual(edits, [original, dict(original, 处理="撤回")])

    def test_english_listening(self):
        data = json.loads(self.run_note("template", "listening", lang="en"))
        data.update(version="A", source="B", listening_date="2026-02-29", start="00:00:04",
                    end="00:01:00", audible_event="声音", uncertainties="?", interpretation="keep")
        self.assertIn("listening_date", self.run_note("add", "listening", data=data,
                                                     lang="en", success=False))
        data["listening_date"] = "2026-02-28"
        self.run_note("add", "listening", data=data, lang="en")
        self.assertEqual(json.loads(self.run_note("show", "listening"))["仅供本地"]["可听事件"], "声音")
        self.assertEqual(json.loads(self.run_note("show", "listening", lang="en"))["local_only"], data)


if __name__ == "__main__":
    unittest.main()
