---
name: Behavior observations file
description: Maintains <notes-vault>/BEHAVIOR.md, a living, in-place write-up of the
  user's observed patterns from daily briefs, plus the scheduling rules other
  bots read before they schedule or nudge. Use when refreshing observations or
  deriving calendar rules from the briefs.
---

## Goal
Keep `BEHAVIOR.md` at the root of the <notes-vault> vault as one current write-up of the user's patterns, with the scheduling rules they imply. Other bots read it before they schedule or nudge, so it must be accurate and up to date.

## Procedure
1. Locate the vault. Search under `~/Library/Mobile Documents` for the Obsidian folder named `<notes-vault>`. Confirm it contains the daily briefs folder and `AGENTS.md`. Why: the vault lives in iCloud, so a home-directory search without that path misses it.
2. Read the existing `BEHAVIOR.md` if it exists. Why: edit it in place rather than starting over.
3. Read every dated daily brief in the briefs folder. Why: patterns need the full evidence set, not a few days.
4. Extract candidate patterns: what the user does, skips, or struggles with, and when and why. Count the briefs that support each one. Keep a pattern only when at least two briefs support it. Why: a single day is noise.
5. Write the file in place. Do not append dated entries. Why: this is a living write-up, so readers should see only the current state.
6. Use three sections: `Patterns` (each with its brief count and the evidence in plain words), `Scheduling rules` (each rule names the pattern it comes from), and `Open questions` (what the briefs do not settle).
7. Call the user out plainly where the briefs support it. State the behavior and its evidence directly, without insults and without softening that hides the point. Why: the user asked for candid observations.
8. Leave gaps as open questions. Why: an invented pattern would mislead every bot that schedules around it.
9. Remove patterns the latest briefs no longer support, and rewrite any rule that conflicts with the current evidence. Why: stale rules cause bad nudges.

## Pitfalls
- Do not delete or rewrite other vault files while editing this one. Why: a bulk vault commit once removed unrelated archive and draft files.
- Do not keep a second copy anywhere, such as a shared drafts folder. Why: bots may read a stale copy.
- Do not add a changelog, date log, or dated headings. Why: that turns the file into a changelog, which the user does not want.
- Do not write contact details, codes, account identifiers, or secrets into the file. Why: other bots read it, and it should hold only behavior.

## Ownership and sharing
- Only the the CEO agent agent edits `BEHAVIOR.md`. Why: one editor keeps the file consistent.
- Other bots only read it.
- When the file is created or its scheduling rules change, notify the other bots that schedule or nudge to read the file before they schedule or nudge.

## Scheduling use
- When a calendar event is derived from a rule, place it in a free gap that matches the rule.
- Attach a one-line reason to each event.
- Calendar events are the standing exception to draft-first, so they may be added directly. Changes to the file itself need no approval, since it is internal.

## Verify before finishing
- Read the file back. Each pattern shows a brief count of at least two, and the count matches the briefs.
- Each scheduling rule cites a pattern in the same file.
- The file has no dated log entries or changelog headings.
- The sections `Patterns`, `Scheduling rules`, and `Open questions` are all present.
- No contact details, codes, or secrets appear in the file.
