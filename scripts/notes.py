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
# Keep the existing Chinese keys on disk. The first six fields in each template are required.
FIELDS = {
    "edit": {
        "稿次与读者": "draft_and_audience", "原文": "original", "处理": "action",
        "反馈出处": "feedback_source", "确认": "confirmation", "范围": "scope",
        "改后": "revision", "本人理由": "artist_reason", "编辑推测": "editorial_inference",
    },
    "listening": {
        "版本": "version", "出处": "source", "听辨日期": "listening_date",
        "起": "start", "止": "end", "可听事件": "audible_event",
        "声音归属与依据": "attribution_and_evidence", "疑点": "uncertainties", "解释": "interpretation",
    },
}
CHOICES = {
    "处理": {"保留": "keep", "改写": "revise", "删除": "delete", "暂缓": "defer", "撤回": "withdraw"},
    "确认": {"本人确认": "artist-confirmed", "待核": "pending"},
}


def english_fields(kind, data):
    """Translate only field names and the two controlled vocabularies, never free text."""
    return {FIELDS[kind].get(key, key): CHOICES.get(key, {}).get(value, value)
            for key, value in data.items()}


def checked_record(kind, data, en):
    """Accept a complete template in either language, regardless of UI language."""
    fields = FIELDS[kind]
    if not isinstance(data, dict) or set(data) not in (set(fields), set(fields.values())):
        raise ValueError(f"Use all fields from template {kind}. Optional fields can be empty."
                         if en else f"请按 template {kind} 填写所有字段，可选字段可留空")
    if any(not isinstance(value, str) for value in data.values()):
        raise ValueError("All fields must contain text." if en else "记录各项须为文本")
    if set(data) == set(fields.values()):
        data = {zh: data[english] for zh, english in fields.items()}
    for key in list(fields)[:6]:
        if not data[key].strip():
            raise ValueError(f"Missing field {fields[key]}." if en else f"缺少{key}")
    if kind == "edit":
        for key, choices in CHOICES.items():
            reverse = {value: label for label, value in choices.items()}
            data[key] = reverse.get(data[key], data[key])
            if data[key] not in choices:
                raise ValueError(f"Choose {fields[key]} from " + " / ".join(choices.values())
                                 if en else key + "可选 " + " / ".join(choices))
        if data["处理"] == "改写" and not data["改后"].strip():
            raise ValueError("Enter the revised text in revision." if en else "请填写改后的内容")
        if data["处理"] == "删除" and data["改后"].strip():
            raise ValueError("Leave revision empty for delete." if en else "删除时请把改后栏留空")
        if data["确认"] != "本人确认" and data["本人理由"].strip():
            raise ValueError("Leave artist_reason empty until the artist confirms it."
                             if en else "待核记录不能把解释归给本人")
    else:
        try:
            date.fromisoformat(data["听辨日期"])
        except ValueError:
            raise ValueError("Use a valid YYYY-MM-DD listening_date." if en else "听辨日期请用有效的 YYYY-MM-DD")
        if not all(re.fullmatch(r"[0-9]{2}:[0-5][0-9]:[0-5][0-9]", data[k]) for k in ("起", "止")):
            raise ValueError("Use HH:MM:SS for start and end." if en else "起止均用 HH:MM:SS")
        if data["起"] >= data["止"]:
            raise ValueError("The end must be later than the start." if en else "终点必须晚于起点")
    return data


def main(en):
    actions = CHOICES["处理"]
    confirmations = CHOICES["确认"]
    parser = argparse.ArgumentParser(
        allow_abbrev=False,
        description=("Store and read local revision and listening notes by key. The add command reads JSON from stdin."
                     if en else "仅在本机按编号保存和读取改稿、听辨记录。add 通过标准输入接收 JSON。"),
        epilog=("Choose an action from " + " / ".join(actions.values()) +
                ". Set confirmation to " + " or ".join(confirmations.values()) + "."
                if en else "处理可选 " + " / ".join(actions) + "。确认可选 " + " / ".join(confirmations) + "。"),
    )
    parser.add_argument("--lang", choices=("en", "zh", "zh-CN"), default="zh",
                        help="Set the interface language. Default is Chinese." if en else "选择界面语言，默认中文")
    parser.add_argument("action", choices=("template", "add", "show"),
                        help="Print a template, append a note or read a file." if en else "输出模板、追加或读取记录")
    parser.add_argument("kind", choices=tuple(FIELDS), help="Edit or listening note" if en else "改稿或听辨")
    parser.add_argument("--key", help="Use 1–64 ASCII letters, digits, hyphens or underscores."
                        if en else "稿件或录音编号，使用英文字母、数字、短横线或下划线")
    args = parser.parse_args()
    if args.action == "template":
        data = dict.fromkeys(FIELDS[args.kind], "")
        if args.kind == "edit":
            data.update(确认="待核", 范围="this draft only" if en else "仅本稿", 处理="暂缓")
        print(json.dumps(english_fields(args.kind, data) if en else data, ensure_ascii=False, indent=2))
        return
    if not args.key or not re.fullmatch(r"[A-Za-z0-9_-]{1,64}", args.key):
        parser.error("Provide a valid --key." if en else "请提供有效的 --key 编号")
    path = DIRECTORY / f"{args.kind}-{args.key}.jsonl"
    if args.action == "show":
        if not path.exists():
            print("No local notes for this key." if en else "本机没有该编号的记录。")
            return
        with path.open(encoding="utf-8") as file:
            for line in file:
                record = json.loads(line)
                if en:
                    if (not isinstance(record, dict) or "写入" not in record
                            or not isinstance(record.get("仅供本地"), dict)
                            or any(not isinstance(v, str) for v in record["仅供本地"].values())):
                        raise ValueError("Unrecognized local record format.")
                    record["saved_at"] = record.pop("写入")
                    record["local_only"] = english_fields(args.kind, record.pop("仅供本地"))
                print(json.dumps(record, indent=2, ensure_ascii=False))
        return
    data = checked_record(args.kind, json.load(sys.stdin), en)
    DIRECTORY.mkdir(mode=0o700, parents=True, exist_ok=True)
    record = {"写入": datetime.now(timezone.utc).isoformat(timespec="seconds"), "仅供本地": data}
    flags = os.O_APPEND | os.O_CREAT | os.O_WRONLY | getattr(os, "O_NOFOLLOW", 0)
    with os.fdopen(os.open(path, flags, 0o600), "a", encoding="utf-8") as file:
        file.write(json.dumps(record, ensure_ascii=False) + "\n")
    print("Appended local note" if en else "已追加本地记录", path.name)


if __name__ == "__main__":
    # Parse the language first so --help also works with a trailing language flag.
    language = argparse.ArgumentParser(add_help=False, allow_abbrev=False)
    language.add_argument("--lang", default="zh")
    english = language.parse_known_args()[0].lang == "en"
    try:
        main(english)
    except json.JSONDecodeError as exc:
        sys.exit(f"Invalid JSON at line {exc.lineno}, column {exc.colno}." if english
                 else f"JSON 格式错误，第 {exc.lineno} 行第 {exc.colno} 列。")
    except (ValueError, OSError) as exc:
        sys.exit(f"Could not process note. {exc}" if english else f"无法处理记录。{exc}")
