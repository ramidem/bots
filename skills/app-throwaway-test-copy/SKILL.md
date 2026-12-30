---
name: App throwaway test copy
description: Test changes to the the app on a throwaway copy so the user's
  real app data and vault stay untouched. Use when verifying UI or data behavior
  of the the app before or after a fix.
---

# App throwaway test copy

Use this to exercise the app changes without writing to the user's live data. Work only with text output and the tools the environment gives you; never run commands against the live vault.

## Procedure

1. **Create an empty temp directory** with `mktemp -d` under `/private/tmp`. Make subfolders `app`, `data`, `vault`, `bk`.
   - Why: a fresh empty directory keeps the copy isolated and makes cleanup a single `rm -rf`.

2. **Copy the source into `app/`**: `package.json`, the workspace file, the lockfile, `node_modules`, and `src`. Use `cp -Rc` (APFS clone).
   - Why: cloning avoids reinstalling dependencies and is fast on macOS.
   - Remove `src/web/.next` after copying so stale build output is not reused.

3. **Give the copy its own database and ports.** Set the database path to `$T/data/app.db`, pick free API and web ports (for example 8111 and 3111), and check them with `lsof -nP -iTCP:<port> -sTCP:LISTEN` first.
   - Why: a shared port silently talks to the live server and corrupts the test.

4. **Unset the live-vault variables** before starting anything: `APP_CORS_ORIGINS`, `APP_NOTES_DIR`, `APP_DB_PATH`, `APP_LOG_PATH`, `APP_BACKUP_DIR`, and `NEXT_PUBLIC_API_URL`. Then set `NEXT_PUBLIC_API_URL` to the copy's API port only on the web process.
   - Why: an inherited variable points the copy at the live vault, so writes land there.

5. **Start the copy's servers in the background**, redirecting logs into `$T`. Start the API first, then run `next dev --port <web port>` from the copy's `src/web` with the environment from step 4.
   - Wait a few seconds, then check each with `curl -s -o /dev/null -w '%{http_code}'` on the copy's ports.
   - Why: the web app bakes the API URL in at start, so a restart is needed after any change to it.

6. **Drive the UI on the copy** only. Before clicking, read the page to get element references. Use a specific reference rather than a broad CSS selector.
   - Why: broad selectors match several buttons, and the tool rejects ambiguous targets without sending input.
   - Keep browser wait timeouts under 120000 ms.

7. **Confirm results in the copy's database** with read-only access: `sqlite3.connect('file:<path>?mode=ro', uri=True)`, run through `python3 -I`.
   - Why: `-I` keeps the interpreter from loading planted modules, and read-only mode prevents accidental writes.

8. **Stop the copy's servers** by PID from `lsof -tiTCP:<port> -sTCP:LISTEN`, then `rm -rf` the temp directory when finished.

9. **Check the live database is unchanged** by reading it read-only before and after, comparing row counts and the latest row.
   - Why: this proves the test did not leak into the user's data.

## Pitfalls

- Do not reuse the live API port. A copy that connects to the live server tests nothing and writes to real data.
- A failed browser step with an ambiguous target sends no input; retry with a specific reference, not a wider selector.
- Log tail on failure: read the last lines of the API and web logs before retrying, since most failures show there.

## What to report

- State which tests or interactions ran on the copy, with the numbers read from its database.
- Say clearly whether the changes are committed or only live. State whether the test suite was run or only reported by another agent.
- Never state that a flow was clicked through unless it was.
- Do not include personal data, tokens, or paths beyond what is needed.

## Done when

- The copy's servers are stopped and the temp directory is removed.
- The live database row counts match before and after.
