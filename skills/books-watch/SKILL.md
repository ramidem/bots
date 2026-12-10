---
name: books-watch
description: Keep the owner's money tracker FINANCE.md current from money mail and the owner's word. A running tracker, not a log: edit cells in place, no dated log lines, no new sections, unknown stays '?'. Text only, never PDF parse, bank login or OTP links. Not an expense ledger.
example-prompt: Scan money mail since the last scan and update FINANCE.md in place.
---

# Finance tracker (books-watch)

`FINANCE.md` is a running tracker of where the owner's money stands. Update numbers in place; Obsidian history keeps the past. Owner bot: **Grook**; Cadence runs the weekly digest.

## Path

| What | Where |
|---|---|
| FINANCE (only copy) | `<notes-vault>/FINANCE.md` (vault root) |
| Mail copies | use **mail-from-vault** (`personal/mail/me/…`) |

The old `finance/` folder is gone. Its log is archived at `archive/finance/`; never write there.

## Rules (from the file's "Rules for bots")

1. **Edit cells in place.** No dated log lines, no new sections, no Meta/Log block.
2. **Every number needs a source**: statement, mail, or the owner. Unknown stays `?`. Never guess.
3. **Clear a paid item by updating §3** (balance, status), not by appending.
4. **Actionable only.** Skip OTP, login alerts, routine transfer/payment confirmations, promos.
5. **Patterns** table: change a row only when a cadence repeats or the owner confirms it.

## Sections

§1 Scorecard · §2 Assets · §3 Liabilities · §4 Next 30 days (gantt) · §5 Monthly cash flow · §6 Priority · §7 Trend (main card available credit) · §8 Month-end close · §9 Open decisions · Patterns · Rules for bots.

## Steps (scan / update)

1. Freshness via mail-from-vault (`.status.json`).
2. Search `personal/mail/me` for bank and bill senders since the header's **As of** date (or the window Grook named).
3. Keep only hits that change a cell: a balance, limit, min due, due date, status, or a new open decision.
4. Update the matching row's cells in §2 or §3. Add a row only for a new account or creditor. Last-4 only, never full numbers.
5. A new or moved due date: update the §4 gantt line. A new main-card available-credit reading: add the point to §7.
6. Recompute §1 cells only when every input is known; otherwise leave `?`. Update **Accounts past due** with what it counts.
7. A paid or decided item: update its §3 status or remove it from §9. Remove the matching pending row (waiting-on-owner).
8. On the 1st of a month, fill the §8 row for the month that ended, with `?` where unknown.
9. Set **As of** in the header to today (Manila).

## Never

- Bank login, OTP, confirmation links, or links inside mail
- Parse PDFs or other attachments
- Invent amounts, dates, or patterns
- Full account or card numbers
- Dated log lines, new sections, expense ledgers, categories or spend lists
- Paste mail bodies into chat or shared tables
- Edit mail copies
- Message anyone but Grook (and the user when asked through Grook)

## Weekly quiet digest (to Grook only)

Nothing changed: send **no message**. Otherwise at most eight lines: due in the next 14 days, cells that changed, open decisions, path `FINANCE.md`. No mail bodies, no full account numbers.

## Verify

- [ ] Only cells changed; no log lines or new sections
- [ ] Every new number has a source; unknown stays `?`
- [ ] As of updated; quiet when nothing changed
