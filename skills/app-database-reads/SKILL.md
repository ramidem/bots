---
name: App database reads
description: Read the app's SQLite database (app.db) safely when a direct
  read-only open fails with 'unable to open database file'. Use it for any query
  of app data outside the vault and code folders.
---

## Goal
Run read-only queries against the app's `data/app.db` without writing to the live database or leaving copies in the vault or code folder.

## Procedure
1. Try a read-only open first: `sqlite3 -readonly <path>/data/app.db "<sql>"` from the app project root. Use the plain path, not a `file:...?mode=ro` URI, because the URI form also failed to open.
2. If it fails with `unable to open database file`, do not retry the same open. Go to step 3.
3. Make a scratch copy: create an empty directory in your agent workspace `tmp/`, then `cp <app-repo>/data/app.db* <scratch>/`. The `app.db*` glob must include the `-wal` and `-shm` files, because the WAL holds recent writes that the main file lacks.
4. Run `sqlite3 <scratch>/app.db "<sql>"` on the copy. Pass SQL in a single quoted argument and escape `$` in `json_extract` paths.
5. Delete the scratch directory when the answer is given.

## Pitfalls
- Do not query the live file through a failed open path repeatedly; it wastes calls and the error does not change. Copy once and reuse the copy.
- Copy the `-wal` and `-shm` files with the database; the main file alone can miss committed rows and show stale state.
- Never place the copy in the vault or the code folder; the vault syncs and the code folder is under version control, so a copy there leaks data or gets committed.
- Treat the copy as a snapshot; re-copy before each new question if the data may have changed.
- Never write to the copy or the live database from this procedure; the task is reading only.

## Output
- Report the query result and state that it came from a snapshot copied at a given time.
- Keep personal data out of notes you write. Summarize rather than dump raw rows.

## Check
- Confirm the row count from the copy matches a second query on the same copy.
- If results look stale relative to the live app, say so and offer to re-copy.
