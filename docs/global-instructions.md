# Always

- **Subtract before you add.** Before changing code, docs, config or process, remove what is dead or duplicated in the area you touch, then add the smallest thing that solves the problem. Follow the `subtract-before-you-add` skill.
- **Lean comments.** Comment only an important block or code that needs refactoring, in one or two lines. Follow the `lean-comments` skill, and run `/no-comments` only when the user types it.
- **Global skills live in the `bots` repo.** This file links into it. Create or edit a global skill in that repo's `skills/<name>/`, link it into `~/.claude/skills/`, and add it to `docs/setup.md` (the table and both loops). The repo is public: no names, local paths, ids or secrets, and ask first if a skill needs them. Do not commit without a yes.
