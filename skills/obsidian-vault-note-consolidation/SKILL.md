---
name: Obsidian vault note consolidation
description: Consolidates, fact-checks and upgrades Obsidian vault notes in
  small batches, ordering work by roadmap topic overlap and setting decks from
  roadmaps. Use for recurring or manual clean-up of notes in a vault folder.
---

# Obsidian vault note consolidation

## Procedure
1. **Read the vault rules first.** Open the vault's AGENTS.md, README.md and template/NOTE.md. Follow them over these steps if they conflict. Why: the user's rules define what a note is and what counts as ready.
2. **Pick a small batch.** Take about 5 notes per run in this order:
   - notes the user flagged for revision;
   - notes with personal or project mentions;
   - all other notes, ranked by how many deck roadmap files list the note's topic, most first.
   Count each topic across all deck roadmaps. Skip vague topics such as `Introduction` or `Overview`, because they name no real subject. Break ties with the user's starred topics. Skip notes already handled in this run series. Track progress in a file outside the vault. Why: shared topics serve the most decks, and vague topics waste runs.
3. **Decide each note's verdict.**
   - **Keep:** the idea is usable at work (architecture, trade-offs, security, cloud patterns, failure modes). Rewrite it to the template.
   - **Merge:** the note duplicates or is a small variant of a bigger note. Move its useful lines into the bigger note, repoint links, then archive the small one.
   - **Archive:** off-goal, trivia or empty stub. Move it to `<learning-vault>/archives/`. Why: the user reviews before anything is removed.
   - Commands, flags and small variants become one line inside a bigger idea, not their own note.
   - **Missing note:** when a roadmap topic has no note, create one in the template from the official docs. Why: a roadmap topic with no note leaves a gap in the deck.
4. **Set decks from roadmaps.** Set the note's deck list to every deck roadmap that lists its topic. A note shared by several roadmaps sits in all of them. Why: each deck must show every note its roadmap covers, and shared notes must appear in each.
5. **Make the note generic.** Replace project, company, client and personal names with everyday examples. Remove job, interview and personal remarks. Why: the vault must hold reusable knowledge, not personal history.
6. **Fact-check against official docs found independently.** Search for the official documentation yourself. Never use the note's own links as the source. Confirm each technical claim; remove any claim you cannot confirm. Why: the note's links may be wrong, and the user needs confirmed facts.
7. **Keep one idea per note.** If a note holds several ideas, split it into atomic notes and link the parts. Why: atomic notes are the vault's unit.
8. **Link real neighbours only.** Mention related notes in the text where they naturally fit, or add a `## links` line `[[target]]: short reason`. Choose targets by meaning from the content. Never link by matching names alone, and never force a link. Why: shared words often name unrelated subjects.
9. **Mark ready only after all checks pass.** Set `api_ready: true` only if the template check passes and every technical claim is confirmed. Otherwise leave it unready and record why. Then stamp `checked: <date>`. Why: ready notes feed the user's review app.
10. **Verify** (see below), then write the summary.

## Safety rules
- Never delete a note. Move merged and off-goal notes to `<learning-vault>/archives/` for the user to review.
- Do not make backups. Why: the user has chosen to rely on the archive and version history instead.
- Never change a note already marked `api_ready: true` unless its revision flag is set. Check the flag before and after editing, including deck changes. Why: the user's review queue depends on it.
- Never rename existing topic labels. Keep them exactly as written. Why: starred topics and the app's topic list match labels exactly, so a rename breaks them.
- Touch only the vault and the helper files the task requires. Never create index or map-of-content notes.

## Summary and reporting
- Write the batch report to `SUMMARY.md` at the vault root, newest run first, with the count of notes left at the top.
- Put only failures and items needing a decision in the chat, in one short line each.
- Report drop candidates with a short reason. Do not delete them until the user says yes.

## Verification
- Every `[[link]]` resolves to an existing note file.
- No existing content is lost except blank lines and intended merges.
- Every topic label is unchanged from before the run.
- Each note's decks match exactly the deck roadmaps that list its topic, and shared notes appear in all of them.
- Ready-flagged notes are unchanged unless flagged for revision.
- The app or review tool reloads and shows the expected ready count. If the app is not running, note that in the summary.
- Count remaining notes to check and report the number.
