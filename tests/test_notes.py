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

    def run_note(self, action, kind, key="demo", data=None, success=True):
        args = [sys.executable, str(SCRIPT), action, kind]
        if action != "template":
            args.extend(["--key", key])
        result = subprocess.run(args, text=True, capture_output=True,
                                input=json.dumps(data), env={**os.environ, "HOME": str(self.home),
                                                             "USERPROFILE": str(self.home)})
        self.assertEqual(result.returncode == 0, success, result.stderr)
        return result.stdout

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


if __name__ == "__main__":
    unittest.main()
