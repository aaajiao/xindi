#!/usr/bin/env python3
"""Save one explicitly requested local edit or listening observation. No global index."""
import argparse
from datetime import date, datetime, timezone
import json
import os
from pathlib import Path
import re
import sys


DIRECTORY = Path.home() / ".local" / "share" / "xindi" / "notes"
FIELDS = {
    "edit": ("稿次与读者", "原文", "处理", "反馈出处", "确认", "范围", "改后", "本人理由", "编辑推测"),
    "listening": ("版本", "出处", "听辨日期", "起", "止", "可听事件", "声音归属与依据", "疑点", "解释"),
}
CHOICES = {"处理": ("保留", "改写", "删除", "暂缓", "撤回"), "确认": ("本人确认", "待核")}


def check_record(kind, data):
    if not isinstance(data, dict) or set(data) != set(FIELDS[kind]):
        raise ValueError(f"请按 template {kind} 填写所有字段，可选字段可留空")
    if any(not isinstance(value, str) for value in data.values()):
        raise ValueError("记录各项须为文本")
    for field in FIELDS[kind][:6]:
        if not data[field].strip():
            raise ValueError(f"缺少{field}")
    if kind == "edit":
        for field, choices in CHOICES.items():
            if data[field] not in choices:
                raise ValueError(field + "可选 " + " / ".join(choices))
        if data["处理"] == "改写" and not data["改后"].strip():
            raise ValueError("请填写改后的内容")
        if data["处理"] == "删除" and data["改后"].strip():
            raise ValueError("删除时请把改后栏留空")
        if data["确认"] != "本人确认" and data["本人理由"].strip():
            raise ValueError("待核记录不能把解释归给本人")
    else:
        date.fromisoformat(data["听辨日期"])
        if not all(re.fullmatch(r"[0-9]{2}:[0-5][0-9]:[0-5][0-9]", data[k]) for k in ("起", "止")):
            raise ValueError("起止均用 HH:MM:SS")
        if data["起"] >= data["止"]:
            raise ValueError("终点必须晚于起点")


def main():
    parser = argparse.ArgumentParser(description="仅在本机按编号保存和读取改稿、听辨记录。add 通过标准输入接收 JSON。")
    parser.add_argument("action", choices=("template", "add", "show"))
    parser.add_argument("kind", choices=tuple(FIELDS))
    parser.add_argument("--key", help="稿件或录音编号，使用英文字母、数字、短横线或下划线")
    args = parser.parse_args()
    if args.action == "template":
        data = dict.fromkeys(FIELDS[args.kind], "")
        if args.kind == "edit":
            data.update(确认="待核", 范围="仅本稿", 处理="暂缓")
        print(json.dumps(data, ensure_ascii=False, indent=2))
        return
    if not args.key or not re.fullmatch(r"[A-Za-z0-9_-]{1,64}", args.key):
        parser.error("请提供有效的 --key 编号")
    path = DIRECTORY / f"{args.kind}-{args.key}.jsonl"
    if args.action == "show":
        if not path.exists():
            print("本机没有该编号的记录。")
            return
        with path.open(encoding="utf-8") as file:
            for line in file:
                print(json.dumps(json.loads(line), indent=2, ensure_ascii=False))
        return
    data = json.load(sys.stdin)
    check_record(args.kind, data)
    DIRECTORY.mkdir(mode=0o700, parents=True, exist_ok=True)
    record = {"写入": datetime.now(timezone.utc).isoformat(timespec="seconds"), "仅供本地": data}
    flags = os.O_APPEND | os.O_CREAT | os.O_WRONLY | getattr(os, "O_NOFOLLOW", 0)
    with os.fdopen(os.open(path, flags, 0o600), "a", encoding="utf-8") as file:
        file.write(json.dumps(record, ensure_ascii=False) + "\n")
    print("已追加本地记录", path.name)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as exc:
        sys.exit(f"无法处理记录。{exc}")
