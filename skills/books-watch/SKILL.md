---
name: books-watch
description: "Keep the owner's money tracker bujou/FINANCE.md current from money mail
  and the owner's word, updating in place immediately when real money mail arrives. A
  running tracker, not a log: edit cells in place, no dated log lines, no new
  sections, unknown stays '?'. Text only, never PDF parse, bank login or OTP
  links. Not an expense ledger."
example-prompt: Scan money mail since the last scan and update FINANCE.md in place.
---

# Finance tracker (books-watch)

> Tasks and the day's plan live in the Super Task app (API http://localhost:8787, docs ~/Code/ramidem/super-task/README.md). Never read or edit vault dailies/ files, DAILY.md or TASKS.md. Add with POST /api/tasks (a known id changes nothing), change with PATCH /api/tasks/{id}, close with POST /api/tasks/{id}/done or /drop. Done and dropped tasks stay in the app: no archive or tombstone file.
>
> Only the lead bot uses Super Task: it uses the API below, and every other bot sends it the message in waiting-on-owner instead of calling the API or reading its data.

`FINANCE.md` is a running tracker of where the owner's money stands. Update numbers in place; Obsidian history keeps the past. Owner bot: **Grook**; `mail-received` triggers this skill immediately on real money mail, and Cadence runs the weekly digest.

## Path

| What | Where |
|---|---|
| FINANCE (only copy) | `<vault>/FINANCE.md` (vault root) |
| Money mail | `MAIL:me/…` rows in the Super Task app (`GET http://localhost:8787/api/tasks?state=open`); mail is no longer saved to the vault |

The old `finance/` folder is gone. Its log is archived at `archive/finance/FINANCE-2026-12-10-before-rework.md`; never write there.

## Rules (from the file's "Rules for bots")

1. **Edit cells in place.** No dated log lines, no new sections, no Meta/Log block.
2. **Every number needs a source**: statement, mail, or the owner. Unknown stays `?`. Never guess.
3. **Clear a paid item by updating §3** (balance, status), not by appending.
4. **Actionable only.** Skip OTP, login alerts, routine transfer/payment confirmations, promos.
5. **Patterns** table: change a row only when a cadence repeats or the owner confirms it.

## Sections

§1 Scorecard · §2 Assets · §3 Liabilities · §4 Next 30 days (gantt) · §5 Monthly cash flow · §6 Priority · §7 Trend (*8735 available credit) · §8 Month-end close · §9 Open decisions · Patterns · Rules for bots.

## Steps (scan / update)

1. Run immediately when real money mail arrives via `mail-received` (statements, payment due, credit-limit advisories, bills, disbursements) rather than waiting for the weekly digest, or when the owner/Cadence triggers a scan. Read the incoming mail or open `MAIL:me/…` task rows for bank and bill items added since the header's **As of** date (or the window Grook named), plus anything the owner said.
2. Keep only hits that change a cell: a balance, limit, min due, due date, status, or a new open decision.
3. Update the matching row's cells in §2 or §3. Add a row only for a new account or creditor. Last-4 only, never full numbers.
4. A new or moved due date: update the §4 gantt line. A new *8735 available-credit reading: add the point to §7.
5. Recompute §1 cells only when every input is known; otherwise leave `?`. Update **Accounts past due** with what it counts.
6. A paid or decided item: update its §3 status or remove it from §9. Close the matching task row (set `completed`, waiting-on-med).
7. On the 1st of a month, fill the §8 row for the month that ended, with `?` where unknown.
8. Set **As of** in the header to today (local).

## Never

- Bank login, OTP, confirmation links, or links inside mail
- Parse PDFs or other attachments
- Invent amounts, dates, or patterns
- Full account or card numbers
- Dated log lines, new sections, expense ledgers, categories or spend lists
- Paste mail bodies into chat or shared tables
- Message anyone but Grook (and the user when asked through Grook)

## Weekly quiet digest (to Grook only)

Nothing changed: send **no message**. Otherwise at most eight lines: due in the next 14 days, cells that changed, open decisions, path `bujou/FINANCE.md`. No mail bodies, no full account numbers.

## Verify

- [ ] Only cells changed; no log lines or new sections
- [ ] Every new number has a source; unknown stays `?`
- [ ] As of updated; quiet when nothing changed
