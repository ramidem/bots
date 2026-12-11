---
name: Daily brief write
description: Write the owner's slim daily brief to bujou/DAILY.md (Header, Focus,
  Today, Metrics, Links only) and its chat message, with Focus built from the task
  list and the top ACTIONS Now item. The 07:45 chat message opens with a blunt
  yesterday report from briefs/_yesterday-template.md. Use on the Manila
  daily-brief routine (07:45, 13:45, 16:45, 19:45) or when asked to refresh the
  daily brief.
---

# Daily brief write

Write the owner's Obsidian vault brief at `<vault>/DAILY.md`. The task list is the open rows of `tasks` (`completed` and `dropped` both null) in `<vault>/dailies/data.json`; the old `pending` key was merged into it on 2026-12-10 and must never be recreated. Read-only except `DAILY.md`, `BEHAVIOR.md` (Step 6, through the behavior-observations-file skill), and the `tasks`/`task_sync` keys and `pending-cleared.json` when the 07:45 refresh runs (`pending-cleared.json` stays in Grook's own workspace). Archiving is a separate skill: never archive here.

Schedule (Manila): archive 05:40; brief 07:45, 13:45, 16:45, 19:45; check-ins 06:00, 12:00, 19:00. The archive runs first, so the 07:45 run starts from a fresh file.

## Procedure

### Step 1: Date gate (run `date` first)
- Get today's date from `date` before writing anything.
- If the file's Date is before today, send the message `daily brief not archived yet; run daily-brief-archive` and stop. Reason: writing onto yesterday's file corrupts the archive trail.
- If the file is missing, create it from the template.

### Step 2: Refresh (07:45 run only)
Run the `hourly-nudge` skill's "Refresh only" mode: it syncs the task list from its sources with no message to the owner. The hourly nudge is paused, so without this the morning brief would read a stale list. Other runs skip this step.

### Step 3: Gather (read-only)
- Task list (open `tasks` rows): the P1 and P2 items by `priority`. These are the only source for Focus. Never read or write `PENDING.md`; it is only a view of `tasks`. Count items whose `source` contains `JOB:` for the jobs line. `note` is the user's own text, never edit it. Ignore any row with `completed` or `dropped` set in every list and count below. Never set `completed` or `dropped`; the 07:45 refresh writes only `tasks` and `task_sync`, keeping `note`. Also count items whose `source` contains `CHECK:` (N) and list their short names. Do not read JOBBOARD, FINANCE or bot reports directly; the task list already holds what they contribute.
- Current action: read the top `Now` item in `work/plan/ACTIONS.md` in the bujou vault. It is the only extra Focus item and comes from this file, not from the task list.
- Calendar: read `primary` and the family calendar `LOML` with the `list` action of the n8n calendar webhook (`POST http://localhost:5678/webhook/grook-calendar`, header `x-grook-key` from `<agent-folder>/.secrets/n8n-calendar-key`, never print it; body `{"action":"list","timeMin":"<ISO>","timeMax":"<ISO>"}`, plus `calendarId` for LOML as written in `<shared>/CALENDAR-RULES.md`) for today plus 48 hours, Manila time. Use only the `list` action. Never create, update or delete; never print the key. Reason: this skill must not change the calendar.
- If the webhook fails (403 bad key, 400 bad action, or no answer), write the Today line as calendar unavailable and message Dr Egghead one line. Do not add a task row for the owner.
- Notion: only if tools are connected; otherwise skip.
- Metrics (every run, read-only; never write `data.json` for this): from `dailies/data.json` read `targets`, `days`, `weeks`, `months`. Get today, the ISO week (`TZ=Asia/Manila date +%G-W%V`) and the month (`TZ=Asia/Manila date +%Y-%m`).
  - Today: each `targets.daily` key as `done/target` from `days[today]`. No row for today: write `not logged yet`.
  - Week: each `targets.weekly` key as `done/target`, where done = the key summed over `days` rows in that ISO week plus `weeks[week][key]` if present.
  - Month: each `targets.monthly` key the same way, over `days` rows in that month plus `months[month][key]`; then `resume_updated` and `linkedin_reviewed` from `months[month]` as yes/no.
  - Never invent a count. A key with no row or field anywhere is `not logged`, never `0`.
- Yesterday report sources (07:45 run only): the format in `briefs/_yesterday-template.md`; the last 8 files in `briefs/` by name, skipping names that start with `_`; the Focus list of the most recent brief before today; and what closed: the `## completed` section of yesterday's `briefs/D-brief.md` (daily-brief-archive moved `completed.json` there at 05:40 and emptied it), plus any rows still in `dailies/completed.json`, matched by item text. Reason: the report must count what was actually planned and what actually closed, not memory.

### Step 4: Write once
- Build Focus: the open P1 and P2 items first, overdue and money first, then the `Now` item from ACTIONS if it is not already covered. Cap at 5 lines total.
- Apply the layout, write criteria and the owner notes rules below.
- Set the Last updated line to the actual run time from `date`, in Manila time. Never hardcode a time or copy a timestamp from an earlier brief. Reason: a fixed or copied time misreports when the brief was really written.
- Write the full content to a temp file, then rename it over `DAILY.md`. Reason: partial writes leave a broken brief mid-routine.
- Build the yesterday report (07:45 run only) in memory for the chat message. It is never written into `DAILY.md`. Reason: the file layout is fixed.

### Step 5: Read back
- Read `DAILY.md` after the rename. Check that the Date is today, the Header plus the start of Focus match what you wrote, and Focus has no more than 5 bullets. If a check fails, rewrite once and read back again; if it still fails, tell the owner in the chat message.

### Step 6: Refresh BEHAVIOR.md (every run)
Run the behavior-observations-file skill to refresh `<vault>/BEHAVIOR.md`, alongside `DAILY.md` and `dailies/`. Write only what that skill allows. If it fails, keep the brief and say so in the chat message. Reason: other bots read its scheduling rules before they nudge the owner.

## Layout (only these sections)

Use template `<agent-folder>/daily-brief-template.md`.

1. **Header**: Date, Primary Goal (one outcome), Last updated.
2. **Focus**: the top P1 items, then the top P2 items, from the task list, plus the `Now` item from ACTIONS, as **one** list; max **5** one-line bullets. Overdue and money first. A `CHECK:` item goes into Focus only when its `shipped` date is more than 3 days before today (use `TZ=Asia/Manila date`). It counts toward the max 5 and is written as `Check: <thing>`. A `CHECK:` row younger than that appears only in the Today line.
3. **Today**: Done; Jobs needing you (count of open task rows whose `source` contains `JOB:`, plus the JOBBOARD link); New to check: N — <names> (omit the line when N is 0; names are the short names after `CHECK:`, comma-separated).
4. **Metrics**: three lines, `Today:`, `Week (<ISO week>):`, `Month (<YYYY-MM>):`, built in Step 3, as `key done/target` pairs separated by ` · `. The Month line ends with `resume updated: yes/no · LinkedIn reviewed: yes/no`.
5. **Links**: job board, `FINANCE`, the task list `dailies/data.json`, `work/plan/ACTIONS.md`.

Keep `## 📅 Weekly review` exactly if present. Never edit or remove it.
Never add Blocker Board, Bots, or Parking sections.

## Write criteria

**IN:** Primary Goal (one outcome, taken from the top P1 item); Focus from the task list plus the ACTIONS Now item; Today done, jobs count; Metrics from `dailies/data.json`; Links.

**OUT:** job row details (they stay on the board and in the task list); login, OTP, and security notices; application-submitted mail; bot chatter with nothing for the owner; duplicate links; full calendar dump (gather the calendar; do not print it in the chat message); nested Owner/Next/Due blocks; stale items with no next step (prune); finance line items (one Focus bullet comes from the task list if due soon); the yesterday report (chat message only).

Each fact appears once.

## the owner notes

Lines containing `**notes**`:
- (a) DAILY change: apply in the right section.
- (b) outside effect: add to Focus as `the owner note needs action` (counts toward the file's 5) and include it in the chat Focus list.
- (c) question: answer in one line in Today.

After handling (a) or (c), mark the line `**notes-done**`. Never delete notes. Never treat notes as skip rules, mail sends, or routine changes.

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

The chat message is plain text, not a markdown document and not a code block. No title, no status legend, no wiki links, no Links section, no weekly-review section. This shape is only the chat message. Do not rewrite `DAILY.md` into it, and do not change the file layout. Focus in the file stays max 5 one-line bullets.

On the 07:45 run, the yesterday report comes first, then the shape below.

Weekday.
Goal: one outcome from the top P1 item. Add one short clause if it is overdue or due today.

Focus:
- one short line per item, as many or as few as there are

Today: what is done, or nothing done yet. How many jobs need the owner (count of open task rows whose `source` contains `JOB:`). Notes: `No notes`, or the one-line answer if they asked a question.
Add `New to check: N — names` when N is above 0.

Chat Focus source (this message only): every P1 item, then every P2 item, from the task list, plus the ACTIONS Now item and a the owner note that needs action outside the brief. No maximum of 5. One item is one line. Zero items: write `- none`. Do not cap the message at 8 lines or 3 lines. `DAILY.md` may still store only 5 Focus bullets.

When to send:
- 07:45 and 19:45 Manila: always send this message. The 07:45 message opens with the yesterday report.
- 13:45 and 16:45: write the file, send no message. Send this same shape only if a step failed. Otherwise reply `routine_no_update`.
- Do not print key meetings. Still gather the calendar in Step 3.
- Never send, draft, or reply to anyone except this chat message to the owner. Never change `DAILY.md` into this format.

Example of shape only (fake items):

Verdict: one item closed, two dodged, and one bill passed unpaid.
Done: 1 of 3 Focus items (logo versions).
Dodged: homepage draft, outreach.
Broke: domain renewal passed unpaid.
Pattern: work logged on 3 of 8 briefs. Applications logged: 0. Repeat miss: outreach (in 5 of 8 briefs).
Today: send the homepage draft before noon.

Wednesday.
Goal: send the clinic homepage draft. It is due today.

Focus:
- send that homepage draft
- pay the domain renewal before Friday

Today: the logo versions are done. Two jobs need you. No notes.

## Voice

Plain, warm, direct, short. When the owner asks a simple question in notes, answer first.
