#!/usr/bin/env python3
"""Delete dated mail copies older than the keep window from the vault.

Usage: prune.py --vault <vault> --tz <IANA zone> [--keep-days 3] [--apply]
Every non-dot folder under <vault>/personal/mail is a mailbox.
Without --apply it only counts. Prints one JSON line.
"""
import argparse
import datetime
import json
import os
import re
import zoneinfo

DATED = re.compile(r"^(\d{4}-\d{2}-\d{2})")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--vault", required=True)
    parser.add_argument("--tz", required=True)
    parser.add_argument("--keep-days", type=int, default=3)
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()

    today = datetime.datetime.now(zoneinfo.ZoneInfo(args.tz)).date()
    cutoff = today - datetime.timedelta(days=args.keep_days)
    result = {"ok": True, "applied": args.apply, "cutoff": cutoff.isoformat(), "deleted": {}, "errors": []}

    root = os.path.join(args.vault, "personal", "mail")
    if not os.path.isdir(root):
        print(json.dumps({"ok": False, "errors": ["missing:personal/mail"]}))
        return
    boxes = sorted(n for n in os.listdir(root) if not n.startswith(".") and os.path.isdir(os.path.join(root, n)) and not os.path.islink(os.path.join(root, n)))
    for box in boxes:
        folder = os.path.join(root, box)
        count = 0
        for name in sorted(os.listdir(folder)):
            path = os.path.join(folder, name)
            match = DATED.match(name)
            if name.startswith(".") or not match or not os.path.isfile(path) or os.path.islink(path):
                continue
            try:
                day = datetime.date.fromisoformat(match.group(1))
            except ValueError:
                continue
            if day > cutoff:
                continue
            count += 1
            if args.apply:
                try:
                    os.remove(path)
                except OSError as error:
                    result["errors"].append(f"{box}:{error.__class__.__name__}")
                    count -= 1
        result["deleted"][box] = count

    result["total"] = sum(result["deleted"].values())
    result["ok"] = not result["errors"]
    print(json.dumps(result))


if __name__ == "__main__":
    main()
