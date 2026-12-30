---
name: teach-zettel-atomic
description: Structure and split notes in <learning-vault>/notes/ so each note captures one atomic idea with clean frontmatter, official doc links, and wikilinks.
---

When creating or refactoring notes in `<learning-vault>/notes/`:

1. **One Idea Per Note:** Every note in `<learning-vault>/notes/` must carry strictly one idea. If a note covers multiple concepts, split it into separate atomic notes.
2. **No Indexes, MOCs, or Courses in `notes/`:** Do not create `INDEX.md` or `moc-*.md` in `<learning-vault>/notes/`. Courses, learning paths, and roadmaps belong in `<learning-vault>/paths/`.
3. **Frontmatter:** Include `api_ready`, `deck` (or `decks`), `topic`, `type`, `created`, and `tags: [zettel]`.
4. **Official Docs & Wikilinks:** Link official documentation (exact page or `#section`) under `## resources` when possible, connect neighboring notes using plain `[[slug]]` or `[[slug|Label]]` (never wrapped in backticks) both inline where referenced and under `## links`, and add `- alternative` under `## links` with GitHub links for popular open-source alternatives when covering a paid/cloud tool.
