---
name: task-message-tick
description: Edit the owner's dailies when they send a message that starts with "task:". It can add, drop, keep or tick an item (for example "task: improved resume" or "task: drop gym"). Matches it in dailies/data.json, completed.json and DAILY.md, updates all three at once, and reports one line. Use whenever a chat message begins with "task:". Not for "done X" on a pending item (hourly-nudge) or the agency task (agency-daily-task).
---

# task-message-tick

`task: <words>` edits the dailies. The owner only chats; never ask them to confirm.

Files in the notes vault: `dailies/data.json` (`tasks` list), `dailies/completed.json` (`items` list, append only), `DAILY.md` (Focus and Today checkboxes). Get today from `TZ=Asia/Manila date +%F`.

## Pick the action
- `task: add <words>` → **add**.
- `task: drop <words>` → **drop**.
- `task: keep <words>` → **keep**.
- `task: done <words>`, or plain `task: <words>` that matches an open item → **done**.
- Plain `task: <words>` that matches no item at all → **add**.

## Steps
1. Read all three files. Match `<words>` to a task title, an id, or a DAILY.md checkbox line by shared words; "improved resume" matches "Improve the resume". If two items fit equally, take the open one created earliest.
2. **Done.** If the task is in `data.json` and open: set `completed` to today, move the row to `completed.json` `items` (write `completed.json` first, then remove it from `data.json`). If it is already in `completed.json`, change nothing there. In `DAILY.md`, change the matching `- [ ]` to `- [x] ✓`; leave Weekly review untouched.
3. **Add.** Append a row to `data.json` `tasks`: `id` (short lowercase slug of the words, unique), `title` (the owner's words), `section: focus`, `hiring` (true only for job-search work), `created` today, `completed`, `dropped` and `migrated` null, `moved: 0`. Add `- [ ] <title>` under Today in `DAILY.md`. If an open row already matches, do not add a duplicate; report it instead.
4. **Drop.** On the matched open row, set `dropped` to today and leave it in `data.json`. Remove its unticked line from DAILY.md Today and Focus.
5. **Keep.** Leave the row open. If it was dropped, set `dropped` back to null and add it back under Today in `DAILY.md`.
6. Every write: temp file, then rename, then read back. For JSON, confirm it is valid and other keys are unchanged.
7. Reply in one line: the action, the item, where it changed (`data.json`, `completed.json`, `DAILY.md`), and anything missing.

## Never
Ask for confirmation. Edit other `data.json` keys. Delete notes, or any DAILY.md line other than the dropped item's. Change more than the one matched item.
