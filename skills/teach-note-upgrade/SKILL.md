---
name: teach-note-upgrade
description: Upgrade atomic notes in the learning vault with plain-word explanations, concise code examples for technical concepts, official doc links, wikilinks, and Quick recall prompts.
---

When upgrading or creating a note in `<learning-vault>/notes/` (reference example: `<learning-vault>/notes/express-error-middleware.md`):

1. **One Idea & Plain Words:** Keep strictly one idea per note in plain, everyday words (explain any technical term in a few words). Never keep `INDEX.md`, `moc-*.md`, or course/path dumps in `<learning-vault>/notes/` (courses and paths belong in `<learning-vault>/paths/`).
2. **Code Examples:** Add a short `## Example` code block whenever the note covers a code, framework, or CLI concept (e.g., Express middleware, SQL queries, Docker).
3. **Official Docs & Links:** Under `## resources`, link the official docs page (or exact `#section`) where that idea is documented whenever possible. Connect related notes with plain `[[wikilinks]]` (never wrapped in backticks) both inline when referencing sibling concepts in the body and under `## links`. When covering a paid/cloud/proprietary service or tool with popular open-source alternatives on GitHub, add `- alternative` under `## links` linking their GitHub repos.
4. **Scoped Quick Recall & Flag Notes:** Place `## Quick recall` at the very bottom of the note (after `## resources` and `## links`), with `Q :: A`, `[MCQ]` (with `*` on the right answer and `> Why: ...`), or `[Scenario]` prompts strictly about that note's single idea, and set `api_ready: true` in frontmatter. When revising a flagged note, check the user's saved `revision_notes` first and base the rewrite on them if present, or use the default upgrade template otherwise.
