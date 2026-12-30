---
name: App grouped commits
description: Stages and commits a multi-part <app> change in feature groups,
  one commit per user yes, then pushes and checks CI only when told to push. Use
  when the user asks to stage, commit, or push <app> work.
---

## Procedure

1. Enter the repo and inspect state: `git status --short`, `git diff HEAD --stat`, `git log --oneline -6`, `git branch --show-current`. Confirm the branch is `main` before committing. If work sits on a feature branch, ask the user whether to merge it into `main` (fast-forward only: `git switch main && git merge --ff-only <branch>`). Do not commit on a feature branch by default.
2. Split the diff into feature groups by area, for example: goals card, task triage lists, 7-day chart, shared UI, docs. Map each group to explicit paths. Do not use `git add -A`; stage each group by its paths.
3. Verify each group before proposing its commit: run the typecheck and the relevant tests (`pnpm test`, or `pnpm --filter ./apps/api test -- <name>`). Read `package.json` scripts first to find the right command. A failing check blocks that group.
4. Stage only group 1 (`git add <paths>`). Show the staged file list and the proposed commit message. Wait for the user's yes.
5. On yes, commit with a conventional subject, a wrapped body, and the required co-author trailer:
   `git commit -q -m "<subject>" -m "<body paragraph line 1 and line 2>" -m "<co-author trailer>"`
   Before running it, hard-wrap every body line to 72 characters or fewer. Each `-m` paragraph is written as-is, so a long unbroken line is rejected by the commitlint hook (limit about 100 characters). Keep the subject short. Check the message first, for example with `awk 'length > 72'` on the text, so a hook failure does not waste an attempt.
   Then run `git log --oneline -1` and report the short hash.
6. Repeat steps 4-5 for the next group. Stage one group at a time, never two.
7. Docs changes that describe finished work go in the last commit, after the code they describe. Remove completed items from `docs/requirements.md` in the same change, not a later one.
8. Push only when the user says push. Run `git push origin main`, then `gh run list --branch main --limit 1`, then `gh run watch <id> --exit-status` with a timeout. Report the CI result. Wait a few seconds after the push before listing runs, so the new run appears.
9. After every commit, run `git status --short` and report the tree state (clean or what remains).

## Pitfalls

- Do not commit or push without the user's yes for each commit, since commits are hard to undo once pushed.
- Do not stage a group whose checks fail, because the commit would break the branch.
- Do not commit a body with lines over the commitlint limit, because the hook rejects the commit and forces a retry. Wrap at step 5 instead.
- Do not describe the UI as verified. Typecheck and tests do not prove the screen renders; say "not viewed in app" unless it was checked.
- Do not mix unrelated paths into a group, because a mixed commit cannot be reverted cleanly.
- Do not say a feature is built when it exists only in docs. Check the code path first.

## How the user wants results

- One short status line per step: what is staged, check result, the exact next action as a question.
- Commit subjects are short and conventional (`feat`, `fix`, `docs`), one purpose each.
- Plain, direct wording. State what is not yet verified.

## Checks before reporting done

- `git status -sb` shows the expected ahead/behind count.
- Each commit hash is reported.
- After a push, the CI conclusion is reported as passed or failed, with the run id.
