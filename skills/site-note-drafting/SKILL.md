---
name: Site note drafting
description: Draft and format notes for <site> in plain language, proper casing, folder frontmatter, and internal note links. Use when writing or polishing a post or project note intended for <site>.
example-prompt: Write a note for <site> about what's currently in place on the site, using plain language, proper casing, a folder, and links to other notes.
---

# Site note drafting

Create or refine a draft note for `<site>` in `<notes-vault>/writing/drafts/<slug>-draft.md` that reads cleanly for everyday visitors and fits the site's folder and linking structure.

## Workflow

1. **Assign the next ID and frontmatter**
   - Keep `id: MA-n` as the first frontmatter line (check `^id: MA-` across `<notes-vault>/writing/` and use the highest `n + 1`; never reuse IDs).
   - Include `type: draft`, `status: seed`, `title`, `date`, `slug`, and `description`.
   - Add `category: <folder>` when a folder fits (`category` maps to `/folders/<category>/` on `<site>`).

2. **Write in plain language with proper casing**
   - Use standard sentence and title casing.
   - Explain what is in place and how it works in plain, non-technical words; skip internal filenames, scripts, and setup jargon.
   - Focus on the current state of the project or topic (`## What's in place` or a natural heading) rather than dated changelogs or "next steps" lists, unless the user asks for them.

3. **Link other live notes**
   - Check live notes in `<notes-vault>/writing/` (or ask the site agent for current slugs) and link relevant ones naturally using Markdown links such as `[Start here](/start-here/)`, `[Work History](/work-history/)`, and `[Hello, notes](/hello-notes/)`.

4. **Re-index and hand off**
   - Run `qmd update && qmd embed` after creating or updating the draft.
   - Do not move files to `<notes-vault>/writing/` or publish directly; when the user asks to post, hand the draft off to the site agent to move, set `draft: false`, and sync.

## Verification

- Confirm the draft sits in `<notes-vault>/writing/drafts/` with `id: MA-n` first, proper casing, `category` set if applicable, and valid internal note links.
- Confirm `qmd update && qmd embed` completed without errors.
