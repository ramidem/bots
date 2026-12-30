---
name: Agency service file layout
description: Creates or restructures a service file in an agency services/
  folder using a fixed section skeleton (status, what, who, why, price, how,
  where, terms, open, sources), with prices kept in one index. Use when adding a
  new agency service or normalizing existing service files.
---

## Goal
Every agency service lives in its own file with the same sections in the same order, so any service can be read and compared the same way.

## Steps
1. Locate the service folder under `services/` and check its existing file. Use `ls` on `services/` and `services/<service>/` first, so you don't overwrite a file that has content.
2. Read the index (`services/README.md`) for the price and demand order. Prices live only there. Keep a price out of the service file except as a link to the index, because a copied price goes stale when the index changes.
3. Before writing, find every link that points at the file or folder you're touching (`grep -rn` across the vault and agent config). Update links after the move, not before, because a link broken mid-task is hard to trace.
4. Write the file with this skeleton, in order:
   - `# <service>`
   - `Status: menu #n | proposal | dropped. Price source: services/README.md.`
   - `## What` (one line, then deliverables and not-included lists)
   - `## Who` (fitting leads and the signal on their site that shows it)
   - `## Why` (problem solved, proof or source, what the client would buy instead)
   - `## Price` (opening price, higher target, monthly fee, extra-request fee; link to index for the canonical figure)
   - `## How` (numbered: find lead, build free thing if any, pitch, close, onboard, deliver, care, next offer)
   - `## Where` (channel, tools, hosting, payment)
   - `## Terms` (revision rounds, deposit, edits per month, exit)
   - `## Open` (unknowns and anything waiting on the owner)
   - `## Sources` (at the bottom)
5. Mark any fact you cannot source as `unknown` in the section where it belongs. Never fill a gap with a guess, because a guessed price or tool becomes a commitment later.
6. If an existing file has content that fits no section, move it into the closest section and keep the wording. Do not delete user text to make the skeleton fit.
7. If a new proposal conflicts with the existing plan (channel, pricing, hosting), list each conflict under `## Open` rather than resolving it, because the owner decides.
8. Do not delete a source file that other notes depend on. Move its content into the service file first, update the links, then remove it only after the owner approves.

## Pitfalls
- Do not repeat outreach or privacy rules in each service file; link to the single place that holds them, because duplicated rules drift apart.
- Do not use step numbers copied from another document; number steps within the file, because external numbering becomes meaningless after a move.
- Do not mark a service as on the menu unless the index lists it, because a proposal treated as live gets sold before it is approved.
- Do not put names of courses, brands, or third-party communities in the file when the source material is private or licensed; keep generic tool names only.

## Checks
- Sections appear in the exact order above, each once: `grep -c '^## ' <file>` should return 9 (What through Open plus Sources).
- The status line is present and names a valid state.
- No price appears outside the index except as a link.
- Every `unknown` has a matching entry under `## Open`.
- No broken links to moved files remain: grep the old path and confirm zero hits.
- Log the change in the work done log with the date and the reason, and note what was moved.

## Owner preferences
- Sources and the single price index are the source of truth; ask before editing them.
- Ask for approval before deleting any file or changing a price.
- Keep summaries short and plain; list changes as short bullets.
