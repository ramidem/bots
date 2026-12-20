---
name: Daily brief write
description: Write the owner's slim daily brief to the Super Task app (PUT /api/brief) and its chat message, with Focus built from the task list's P0, P1 and P2 items. The 07:45 chat message opens with a blunt yesterday report from briefs/_yesterday-template.md. Use on the local daily-brief routine (07:45, 13:45, 16:45, 19:45) or when asked to refresh the daily brief.
---

# Daily brief write

> Tasks and the day's plan live in the Super Task app (API http://localhost:8787, docs ~/Code/ramidem/super-task/README.md). Never read or edit vault dailies/ files, DAILY.md or TASKS.md. Add with POST /api/tasks (a known id changes nothing), change with PATCH /api/tasks/{id}, close with POST /api/tasks/{id}/done or /drop. Done and dropped tasks stay in the app: no archive or tombstone file.

Write the owner's daily brief to the Super Task app (`PUT http://localhost:8787/api/brief`; never send `checklists`). Read-only elsewhere except `BEHAVIOR.md` (Step 6, through the behavior-observations-file skill). Archiving is a separate skill: never archive here.

Schedule (local): archive 05:40; brief 07:45, 13:45, 16:45, 19:45; check-ins 06:00, 12:00, 19:00.

## Procedure

### Step 1: Date gate (run `date` first)
- Get today's local date (`TZ=Asia/local date +%F`) and read `GET http://localhost:8787/api/brief` before writing anything.
- If the brief's `date` is before today, send the message `daily brief not archived yet; run daily-brief-archive` and stop.

### Step 2: Refresh (07:45 run only)
Run the `hourly-nudge` skill's "Refresh only" mode: it syncs the task list with no message to the owner. Other runs skip this step.

### Step 3: Gather (read-only)
- Task list: `GET http://localhost:8787/api/tasks?state=open` — the P0, P1 and P2 items by `priority` (P0 above P1). These are the only source for Focus. Count items whose `id` starts with `JOB:` for the jobs line. `note` is the user's own text, never edit it. Also count items whose `source` contains `CHECK:` (N) and list their short names. Do not read JOBBOARD, FINANCE or bot reports directly; the task list already holds what they contribute.
- Calendar: read `primary` and the kids' calendar `LOML` with the `list` action of the n8n calendar webhook (`POST http://localhost:5678/webhook/grook-calendar`, header `x-grook-key` from `<grook-calendar-key>`, never print it; body `{"action":"list","timeMin":"<ISO>","timeMax":"<ISO>"}`, plus `calendarId` for LOML as written in `<shared>/CALENDAR-RULES.md`) for today plus 48 hours, local time. Use only the `list` action. Never create, update or delete; never print the key. Reason: this skill must not change the calendar.
- If the webhook fails (403 bad key, 400 bad action, or no answer), write the Today line as calendar unavailable and message Dr Egghead one line. Do not add a task row for the owner.
- Notion: only if tools are connected; otherwise skip.
- Yesterday report sources (07:45 run only): the format in `briefs/_yesterday-template.md`; the last 8 files in `briefs/` by name, skipping names that start with `_`; yesterday's brief (`GET /api/brief?on=<yesterday>`); and what closed (`GET /api/tasks?state=done` + `## completed` of yesterday's `briefs/D-brief.md`). Reason: the report must count what was actually planned and what actually closed, not memory.

### Step 4: Write once (`PUT /api/brief`)
- Build `focus`: array of up to **5** open task `id`s — P0 first, then P1, then P2 (overdue and money first within each tier). A `CHECK:` item goes into Focus only when its `shipped` date is more than 3 days before today (`TZ=Asia/local date`).
- Build `goal`: one outcome taken from the top P0 item (or top P1 item if no P0).
- Call `PUT http://localhost:8787/api/brief` sending only the keys you update (`date`, `goal`, `focus`, and `yesterday` on 07:45 if applicable). **Never send `checklists`** (the app manages checklist ticks).
- Build the yesterday report (07:45 run only) in memory for the chat message.

### Step 5: Read back
- Call `GET http://localhost:8787/api/brief` after `PUT`. Check that `date` is today, `goal` matches, and `focus` has no more than 5 ids. If a check fails, rewrite once and read back again; if it still fails, tell the owner in the chat message.

### Step 6: Refresh BEHAVIOR.md (every run)
Run the behavior-observations-file skill to refresh `BEHAVIOR.md` in the bujou vault. Write only what that skill allows. If it fails, keep the brief and say so in the chat message. Reason: other bots read its scheduling rules before they nudge the owner.

## Write criteria

**IN:** Primary Goal (one outcome, taken from the top P0 item, or top P1 item if no P0); Focus from the task list (P0, P1 and P2 only); done and jobs count.

**OUT:** job row details (they stay on the board and in the task list); login, OTP, and security notices; application-submitted mail; bot chatter with nothing for the owner; duplicate links; full calendar dump (gather the calendar; do not print it in the chat message); nested Owner/Next/Due blocks; stale items with no next step; finance line items (one Focus bullet comes from the task list if due soon).

Each fact appears once.

## the owner instructions

Check `GET http://localhost:8787/api/instructions` for un-replied owner notes on tasks and handle or reply via `POST /api/instructions/{note_id}/reply` when applicable.

## Yesterday report (07:45 chat message only)

The first block of the 07:45 chat message. It follows `briefs/_yesterday-template.md` and has these lines, in order:
1. **Verdict**: one blunt line, facts only.
2. **Done**: Focus items from the day before that closed, with the count as N of M.
3. **Dodged**: Focus items from the day before that did not close and have no step taken.
4. **Broke**: commitments missed, including bills or deadlines that passed unpaid.
5. **Pattern**: counts over the last 8 briefs. Work logged on N of M days; applications logged: N; each repeat miss named with its count, as `(in K of M briefs)`.
6. **Today**: exactly one action.

Rules for the report:
- Count only from the sources in Step 3. If a source is missing, write `unknown`, never `0`.
- If a day has no brief, say so in one clause and count only the briefs that exist. Never fill the gap.
- Work outside the Focus list does not cancel a missed Focus item. Reason: the list is what the owner committed to.
- A blocker with no next step is called a stall. Reason: a named stall is the honest label for it.
- No softening: never write `good effort`, `busy day`, or similar. Facts and counts only.
- Voice exception: this block is blunt. The rest of the message keeps the normal voice.

## Report to the owner

The chat message is plain text, not a markdown document and not a code block. No title, no status legend, no wiki links, no Links section, no weekly-review section.

On the 07:45 run, the yesterday report comes first, then the shape below.

Weekday.
Goal: one outcome from the top P0 item (or top P1 item if no P0). Add one short clause if it is overdue or due today.

Focus:
- one short line per item, as many or as few as there are

Today: what is done, or nothing done yet. How many jobs need the owner (count of open task rows whose `id` starts with `JOB:`).
Add `New to check: N — names` when N is above 0.

Chat Focus source (this message only): every P0 item, then every P1 item, then every P2 item, from the task list. No maximum of 5. One item is one line. Zero items: write `- none`. Do not cap the message at 8 lines or 3 lines.

When to send:
- 07:45 and 19:45 local: always send this message. The 07:45 message opens with the yesterday report.
- 13:45 and 16:45: update the brief, send no message. Send this same shape only if a step failed. Otherwise reply `routine_no_update`.
- Do not print key meetings. Still gather the calendar in Step 3.
- Never send, draft, or reply to anyone except this chat message to the owner.

## Voice

Plain, warm, direct, short. When the owner asks a simple question, answer first.
