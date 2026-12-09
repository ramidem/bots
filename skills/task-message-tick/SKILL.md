---
name: task-message-tick
description: Tick a daily item when the owner sends a message that starts with "task:" (for example "task: improved resume"). Finds the item in dailies/data.json, completed.json and DAILY.md, sets it done in all three at once, and reports one line. Use whenever a chat message begins with "task:". Not for "done X" on a pending item (hourly-nudge) or the agency task (agency-daily-task).
---

# task-message-tick

`task: <words>` means the owner finished that item. The owner only chats; never ask them to confirm.

Files in the notes vault: `dailies/data.json` (`tasks` list), `dailies/completed.json` (`items` list, append only), `DAILY.md` (Focus and Today checkboxes). Get today from `date +%F`.

## Steps
1. Read all three files. Match `<words>` to a task title, an id, or a DAILY.md checkbox line by shared words; "improved resume" matches "Improve the resume". If two items fit equally, take the open one created earliest.
2. If the task is in `data.json` and open: set `completed` to today, move the row to `completed.json` `items` (write `completed.json` first, then remove it from `data.json`; temp file then rename, read back, confirm valid JSON and other keys unchanged).
3. If it is already in `completed.json`, change nothing there.
4. In `DAILY.md`, change the matching `- [ ]` to `- [x] ✓`; leave Weekly review untouched. Write to a temp file, rename, read back.
5. If it is on none of the three, add it to `completed.json` with today's date, `section: focus`, and tick any matching DAILY.md line.
6. Reply in one line: done, then where it was found and ticked (`data.json`, `completed.json`, `DAILY.md`), and anything missing.

## Never
Ask for confirmation. Edit other `data.json` keys. Delete DAILY.md lines or notes. Tick more than the one matched item.
