---
name: subtract-before-you-add
description: Use before any change to code, docs, config or process - adding a feature, refactoring, rewriting, fixing a bug, or writing a page. Remove dead and duplicated things first, then build on the simpler base.
---

# Subtract before you add

Remove what is not needed first, then build on what is left. Leave the system simpler than you found it, or no larger than the change requires.

## Before you write

1. Look at what is already where you are about to work: dead code, duplicates, unused options, stale docs, leftover references.
2. Check what depends on each thing, and whether it holds a fact that exists nowhere else. Move that fact to where it belongs.
3. Remove it. Verify nothing broke before you build.
4. Add the smallest thing that solves the problem.

## Rules

- Prefer changing or deleting over adding a file, layer, option or page.
- Build for use you have seen. No guards or options for cases nobody has hit.
- Cut before you polish.
- Delete, do not stub. No "moved" placeholders, compatibility shims or commented-out code.
- Say each thing once and link to it.

## Limits

- Subtract only within the task. Report other candidates instead of removing them.
- Look before you delete. If git cannot restore it (untracked or ignored), keep a copy and say so.
- Deleting data, shared history or anything outward-facing still needs a yes.

## Report

Say what you removed, or that there was nothing to remove.
