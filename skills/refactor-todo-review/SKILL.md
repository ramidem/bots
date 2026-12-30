---
name: Refactor todo review
description: Review a project's todo list of deferred refactors by making the
  code changes in the repo, verifying them with tests, lint and typecheck,
  reporting what was not checked in a browser, and trimming the todo to open
  work. Use when asked to review or apply a todo list of refactors; changes stay
  uncommitted until the user approves.
---

## Procedure

1. **Find the todo and the repo.** Search the workspace for the project's `todo.md`, excluding `node_modules`. Read the whole file before changing anything.
2. **Read the repo's agent docs.** Read `CLAUDE.md`, `AGENTS.md` and any `.agents/*.md` (workflow, web, git). They set the test, lint and commit rules. Follow them over this skill where they conflict.
3. **Check git state.** Run `git status --short` in the repo. If the todo file is untracked, git cannot diff it, so copy it first (`cp todo.md /tmp/todo.bak`) to keep a before-state.
4. **Sort each item.** A refactor keeps behavior and changes structure, for example by replacing custom code with a native platform feature. A feature adds new behavior or UI. Change code only for refactors. Leave features in the todo as open items, and move their reasons to `requirements.md` (step 11).
5. **Pull current guidance before each refactor.** Run the guidance CLI from a scratch directory outside the repo: `npx -y modern-web-guidance@latest search <topic words>`, then `npx -y modern-web-guidance@latest retrieve <guide-id>`. Use the guide's recipe, and record the guide ids in your notes. Why: the guides are updated over time, so do not rely on memory.
6. **Read before deleting.** Read the source files and specs the item touches. Grep for every importer of a component before removing or replacing it. Why: sibling specs and call sites break silently otherwise.
7. **Make the change in the repo.** Edit the files. Prefer deleting custom code over adding code. Keep the diff limited to the refactor items. Do not add polyfills unless the item asks for one.
8. **Run the tests.** From the app directory, run the touched specs first (`npx vitest run <spec files>`), then the full suite (`npx vitest run`). Wrap long runs in `timeout`. Why: targeted runs find failures fast, and the full run catches regressions elsewhere.
9. **Run lint.** From the repo root, run `npx nx lint <project>`.
10. **Run typecheck.** From the app directory, run `npx tsc -p tsconfig.json --noEmit`, then `npx tsc -p tsconfig.spec.json --noEmit` if the spec config exists.
11. **Trim the todo to open work.** Keep in `todo.md` only open items: open features and browser behaviors not yet checked. Drop finished refactors, optional ideas and stale lines that the repo already resolves. Move each kept item's notes (reasons, checks, findings) to the project's `requirements.md`. Leave no status markers, commit names or other records in `todo.md`. Why: the todo is a working list, and history there goes stale and buries the open work.
12. **Report and stop.** Do not commit, push or deploy, including the todo cleanup.

## Pitfalls by step

- **Step 6, test environments:** jsdom has no `HTMLDialogElement.showModal` and no Popover API, so components that use them fail under test. Add a test-only stub file in the specs stubs folder and import it from the test setup. Why: the app calls these APIs, and jsdom does not implement them.
- **Step 6, stubbed popovers:** give the stub's display rule `!important`, or open-state assertions on popover visibility fail. Why: the stub's default rule loses to the built-in hidden style.
- **Step 6, native dialogs:** a native modal dialog already traps focus and blocks page scroll, so remove the manual focus trap and scroll lock. Use `overscroll-behavior: contain` on the dialog and its backdrop instead. Why: the duplicate logic fights the native behavior.
- **Step 7, anchored menus:** CSS anchor positioning is missing in some browsers. Gate it with `@supports`, and state the fallback in the report. Why: an ungated feature breaks menus silently in those browsers.
- **Step 7, file edits:** when a write fails with a "modified since read" error, re-read the file and reapply the edit. Use exact-string replacements that match once, and check the count before writing. Why: another process may have changed the file, and a blind write can overwrite its changes.
- **Step 8, flaky checks:** if a test fails only in the full run, rerun that spec alone before changing code. Why: this separates environment noise from a real regression.

## How the user wants the result

- Refactors are applied as real code changes, not only as notes in the todo.
- Nothing is committed until the user approves, and that includes the todo cleanup.
- Features stay open in the todo and are not implemented.
- The todo reads as a list of open work that still needs doing.

## Report format

- Refactors applied, with the files changed.
- Test counts, and lint and typecheck results. Say which passed and which were not run.
- Behaviors not checked in a browser: animation, keyboard dismissal, tap outside, focus return, and placement near screen edges. Name each one.
- Browsers that lack a needed feature, and what they show instead.
- Skipped items, each with a reason.
- The question: commit these changes?

## How to check

- The diff touches only refactor items.
- Every test, lint and typecheck command in the report was actually run, and its real result is quoted.
- No browser behavior is marked verified unless it was run in a browser.
- The open items in `todo.md` match the open items in the report, and `todo.md` holds no finished items, notes or records.
