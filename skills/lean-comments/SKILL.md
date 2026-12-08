---
name: lean-comments
description: Use when writing, editing or reviewing code. Keeps comments rare and short, and removes the ones the code already says.
---

# Lean comments

Code explains itself. A comment is the exception.

## Write a comment only for

1. **An important block** whose reason the code cannot show: a security or privacy rule, data that could be lost, money or time math, or a quirk of something we do not control.
2. **Code that needs refactoring** and is not being refactored now. Say what is wrong and, if it is queued, its requirement or issue ID: `// Refactor: ... (R110)`

## Keep it short

- One line. Two at most.
- Say why, not what.
- No history, no justification essays, no banners.

## Remove

- Comments that repeat the name, type or next line.
- Commented-out code.
- Stale or wrong comments.
- A comment that a better name, type or test can replace: make that change instead, if it is small and within the task.

## Leave alone

- License headers.
- Issue or RFC links that explain a constraint.
- Lint and compiler directives (`eslint-disable`, `@ts-expect-error`, `prettier-ignore`) and directives such as `'use client'`. If a suppression hides a real bug, report it.
- Documentation files.

## When cleaning up

- Stay in the files or diff you were given.
- Change comments only. No behavior changes.
- If unsure whether a comment holds a fact found nowhere else, keep it, shortened, and list it in the report.
- Run format, lint, typecheck and tests.

## Report

For a cleanup, say how many comments were removed, shortened or added, and which ones you were unsure about.
