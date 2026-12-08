---
name: mail-prune
description: Delete mail copies older than 3 days (user's time zone) from every mailbox folder under the notes vault's personal/mail/. Automatic, no approval: they are only copies of real mail. Use for the daily mail-prune routine or when asked to trim old vault mail copies. Vault copies only; never Gmail.
example-prompt: Prune old mail copies in the vault.
---

# Prune old vault mail copies

Outcome: every mailbox folder under `personal/mail/` keeps only files whose name date (`YYYY-MM-DD` prefix) is newer than today minus 3 days in the user's time zone. Older ones are deleted outright, with no backup and no approval step: the real mail stays in Gmail.

## Rules

- Vault copies only. Never open Gmail, calma, a browser, or anyone's mail account.
- Never touch `.status.json`, `.copied.json`, `.DS_Store`, any dot file, any file without a date prefix, or subfolders. The script already skips them.
- Never read, print or quote mail text or file names. Report counts only.
- Do not back up, move or copy the files first, and do not edit the copy job's script, config or manifests.

## Steps

1. Delete: `/usr/bin/python3 -I <this skill>/scripts/prune.py --vault "<notes-vault>" --tz <user time zone> --apply` (without `--apply` it only counts). Read the one JSON line: `deleted` per mailbox, `total`, `errors`.
2. If `ok` is false, report the error codes once to the owner bot and stop; do not retry with other arguments.

## Why the copies do not come back

The hourly copy job rewrites only its window (1 day, 3 days in the midnight hour), and a `.copied.json` entry outside that window is only a record, not a re-copy. A manual backfill (`--days N` or `--from`) would bring old days back; prune again after one.
