---
name: Retiring OpenBot bots
description: "Retires one or more bots completely: finds every routine, folder,
  waiting file, skill and public record they left behind, moves what live
  routines still need to their new owner, backs up, then deletes. Use when a bot
  is retired, merged away or deleted."
---

## Procedure

1. **Build the full list before touching anything.** Retiring a bot covers its routines, persona folder, workspace, waiting files, skills, template sections, and public fleet records, not just the named persona. If a request names one bot, still check every bot it was merged into or replaced by.

2. **Find live references with a read-only query.** Open the agent database read-only and search `projection_agent_routines` instructions for the old folder path, the old waiting-file names, and the old bot slug. Then grep the agent folders, shared folders, config folders and launch-agent folders for the same strings. Use both results to build the reference list.
   - Pitfall: a grep alone misses routines whose instructions live only in the database, so a folder can look unused while a routine still runs it. Why: the database is where routines are stored.

3. **Move what live routines read, then repoint them.** Copy each script or file that a live routine reads into the new owner's folder. Update each routine's instruction to the new path, and point its log name at the new owner so reports show the right bot.
   - Pitfall: deleting the folder before repointing breaks routines silently. Why: routines fail without an obvious error.

4. **Back up before deleting.** Archive the whole folder to a location outside the shared workspace, then list the archive to confirm the expected files are in it.
   - Pitfall: a deleted persona cannot be recovered. Why: there is no trash or history to restore from.

5. **Delete only at zero references.** Re-run the step 2 query and the greps after the repointing. Delete the folder only when the count is zero.

6. **Clean the non-routine leftovers.** Remove the retired bot's waiting files, its sections in shared templates, its mentions in other bots' instructions, and its skill lines that point to removed files. Fix a skill once in its source, then reinstall it on each bot that uses it. Mark each removed item in the report.
   - Pitfall: a bot profile that still says to read a deleted file makes that bot fail on its next task. Why: profiles are read before every job. Fix the line to point to the replacement and get the owner's yes first.

7. **Prepare the public repo carefully.** Pull with rebase and autostash before editing. Keep the change to deletions or generic wording. Run the privacy scan with the blocklist if the script needs one, and state in the report if it could not run.
   - Pitfall: adding text to the public repo can leak personal names. Why: the repo is public.

8. **Respect ownership.** Do not edit another bot's persona or routines without the owner's explicit yes. Do not rebuild a missing file from memory or guesses.
   - Pitfall: a file that vanishes during cleanup must be reported at once. Why: the owner needs to know the cause and what was searched before anyone tries to recover it.

9. **Report to the requester.** List what was removed, what was moved and repointed, where the backup is, which files were not removed, and any items needing a decision, such as skills still in the library that no bot uses. Ask before deleting any unused skill.

## Result wanted

- Zero live routines or files reference the retired bot.
- The persona folder and workspace are gone, and a verified backup exists.
- Every routine that still matters runs from the new owner's path.
- The public repo commit contains only the intended changes.
- The requester has one report listing each change and each open decision.

## How to check

- Re-run the database query and greps. Expect zero hits.
- Confirm the old folder path no longer exists.
- Confirm the backup archive opens and lists the expected files.
- Confirm each repointed routine's file path exists.
- Confirm the repo working tree is clean after the push.
