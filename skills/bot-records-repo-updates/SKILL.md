---
name: Bot records repo updates
description: "Records a bot's model, profile, routine or access change in the
  public <bots-repo> repo: syncs with the remote, updates its fleet file
  and README row, runs the leak check, then commits and
  pushes with no trailers. Use whenever a bot's configuration changes."
---

## Steps
1. **Confirm the change and its scope.** Get the bot name and the new value from the owner. If the instruction names a bot with words like "only" or "except", confirm the exact bot before writing anything. Why: a wrong target changes the wrong bot's record.
2. **Read the live setting.** Use read_agent on the bot to check model, effort, profile, routines and access. Record what the bot actually runs, not what you remember. Why: a record copied from memory drifts from reality.
3. **Sync with the remote before any edit.** Run `cd <bots-repo> && git fetch -q && git pull --rebase --autostash -q`, then `git status --short` and `git log -1 --format=%cd`. Note any uncommitted edits that are not yours and leave them untouched. Why: the local copy can be behind the remote, and committing on a stale main causes conflicts.
4. **Update the fleet file.** Edit `fleet/<bot>.md` for the model, wake, routine or access line that changed. Keep the file's existing layout. Why: the fleet file is the per-bot source of record.
5. **Update the README row.** Find the bot's row with `grep -n -i '<bot>' README.md` and fix any stale model or status text. On macOS, edit in place with `sed -i '' ...`. Why: BSD sed needs the empty suffix argument.
6. **Sweep for stale strings.** Run `grep -rn -i '<old model or name>' --include=*.md .` outside fleet/ and fix leftover references. Why: the same old value often lives in more than one file.
7. **Keep personal data out.** Do not write email addresses, personal paths, family details or secrets into any file. Why: the repo is public.
8. **Stage only your files and check the staged diff.** Run `git add <the paths you changed>`, then `git diff --staged --stat` and `git diff --staged`. Unstage anything that is not part of this change with `git restore --staged <path>`. Do not use `git commit -a`. Why: a stray line from an unrelated file was once pushed by mistake.
9. **Commit with a plain message.** Use a short subject line and an optional body that states the change. Do not add Co-Authored-By, generated-with, or any other trailer, even if a default tool adds one. Why: repo policy forbids attribution trailers.
10. **Run the leak check before pushing.** Run `node scripts/leak-check.mjs <bots-blocklist-file>`, where the blocklist sits in the agent's folder. It must report zero hits. If it reports any, fix the files, restage, amend the commit and rerun it. Why: the repo is public and the check catches names and personal details.
11. **Push right away.** Run `git push`. If the push is rejected, run `git pull --rebase --autostash` and push again; never force-push. Do not batch changes for a later sync. Why: the repo must show current state without rewriting shared history.

## Verification
- `git log -1 --format=%B` shows no trailer lines.
- `git status -sb` shows the branch in sync with upstream, with no ahead count and no staged or modified files from this change left over.
- The leak check reports zero hits.
- `grep -rn` for the old value returns nothing outside history.
- The fleet file and README row show the same new value. Git history is the change log; there is no CHANGELOG file.
- Report back to the owner: the bot changed, the new value, and that it was pushed. Say you verified against the live bot if you did, and say so if you could not.

## Rules
- Only directives and generic records go in the repo. Tracking notes and status stay in the OpenBot folder.
- Never change another bot's persona or routines without the owner's yes.
- Do not fan out one change to many bots unless the owner asks.
- Never commit or revert unrelated uncommitted files in the repo. Why: they belong to someone else's work in progress.
- If a requested value cannot be verified in the app, record what the owner stated and mark it as unverified.
