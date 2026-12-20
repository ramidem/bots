---
name: task-message-tick
description: "Edit the owner's tasks in the Super Task app when they send a message that starts with \"task:\". It can add, drop, keep or tick an item (for example \"task: improved resume\" or \"task: drop gym\"). Uses the Super Task API (http://localhost:8787) and reports one line. Use whenever a chat message begins with \"task:\". Bot and fallback rows (BOTFILE:, JOB:, FINANCE:, MAIL:) are in the same app; ticking one also runs hourly-nudge's done steps."
---

# task-message-tick

> Tasks and the day's plan live in the Super Task app (API http://localhost:8787, docs ~/Code/ramidem/super-task/README.md). Never read or edit vault dailies/ files, DAILY.md or TASKS.md. Add with POST /api/tasks (a known id changes nothing), change with PATCH /api/tasks/{id}, close with POST /api/tasks/{id}/done or /drop. Done and dropped tasks stay in the app: no archive or tombstone file.

`task: <words>` edits tasks in the Super Task app. The owner only chats; never ask them to confirm.

## Pick the action
- `task: add <words>` → **add**.
- `task: drop <words>` → **drop**.
- `task: keep <words>` → **keep**.
- `task: done <words>`, or plain `task: <words>` that matches an open item → **done**.
- Plain `task: <words>` that matches no item at all → **add**.

## Steps
1. Read `GET http://localhost:8787/api/tasks?state=all`. Match `<words>` to a task `title` or `id` by shared words; "improved resume" matches "Improve the resume". If two items fit equally, take the open one created earliest.
2. **Done.** Call `POST http://localhost:8787/api/tasks/{id}/done`. If the row has a `source` (job or finance row), also do hourly-nudge's owned-source step (job board or finance file).
3. **Add.** Call `POST http://localhost:8787/api/tasks` with `{"id": "<short-lowercase-slug>", "title": "<owner's words>"}` (a known id changes nothing). If an open row already matches, do not add a duplicate; report it instead.
4. **Drop.** Call `POST http://localhost:8787/api/tasks/{id}/drop`.
5. **Keep.** If the matched row was closed (`done` or `dropped`), call `POST http://localhost:8787/api/tasks/{id}/reopen`; otherwise leave it open.
6. Reply in one line: the action, the item, and the API result.

## Never
Ask for confirmation. Read or edit vault `dailies/` files, `DAILY.md`, or `TASKS.md`. Change more than the one matched item.
