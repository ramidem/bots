---
name: Project milestone draft posts
description: Turn project milestone updates into a cohesive draft post in
  <notes-vault>/writing/drafts/ rather than a changelog tracker. Use when receiving
  milestone updates for a project from the user or another agent.
---

## Procedure

1. **Check for an existing draft**
   - Search `qmd` for an existing `<slug>-draft.md` in `<notes-vault>/writing/drafts/`.
   - Rule: Save project milestone posts in `<notes-vault>/writing/drafts/<slug>-draft.md`, not `<notes-vault>/inbox/` or a running-notes file, because these are publishable draft posts rather than inbox suggestions or changelogs.
   - Rule: If you do not have write access to `<notes-vault>/writing/drafts/`, save to `<notes-vault>/inbox/<slug>-draft.md` temporarily, ask the user to grant folder access, and move the file once granted.

2. **Create the draft if none exists**
   - Create `<notes-vault>/writing/drafts/<slug>-draft.md` with vault frontmatter (`id`, `type: draft`, `status: seed`, `title`, `created`).
   - Open with a short summary of what the project is and why it exists, followed by a `## milestones so far` section and a brief `next up:` closing line.

3. **Filter for important milestones**
   - Include only significant architectural, feature, UI, or setup milestones.
   - Rule: Skip commit-by-commit noise, minor tooling tweaks, or intermediate churn, because the user wants a readable story rather than a changelog tracker.

4. **Fold updates into the draft**
   - Merge new milestones into existing bullets or add new concise bullets under `## milestones so far`, and update `next up:` to reflect current next steps.
   - If the user asks to include origin context (such as an opening prompt), ask the coordinating agent for the exact text if you do not have it and place it before the milestones section.

5. **Match the user's voice**
   - Write in lowercase, short, direct sentences with no hype or AI-sounding filler.
   - Focus on concrete stack names and the architectural "why" behind each milestone.

6. **Re-index and report**
   - Run `qmd update && qmd embed` after creating or editing the draft.
   - Reply with the draft's file path and a 2–3 line summary of the update.

## Expected Result & Verification

- **Result:** A single evolving draft post at `<notes-vault>/writing/drafts/<slug>-draft.md` written in the user's casual, concise voice, containing only major milestones.
- **Check:** Confirm the file is in `<notes-vault>/writing/drafts/` (with no duplicate left in `<notes-vault>/inbox/`), reads as a cohesive post rather than a commit log, and `qmd update && qmd embed` completed without errors.
