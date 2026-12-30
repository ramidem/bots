---
name: Skill-health proposal messages
description: Runs a periodic, read-only skill-health audit across bots and sends
  the owner one proposal at a time, with the full list kept in a note file. Use
  when checking skills for delete, merge, revise, or reuse, or when reporting
  those proposals.
---

# Skill-health proposal messages

Use for a periodic skill-health audit of the bots, and for reporting its proposals to the owner. The audit is read-only until the owner picks.

## Procedure
1. Load the state file in your folder. Note the last run and each past proposal with its answer. Do not raise a declined proposal again, because the owner already decided.
2. For each bot, read its profile, routines, and installed skills. For each skill, check: is it used by the profile or a routine, does it match the bot's job, does it overlap another skill, is its text stale, is any reuse intentional, is it unused or uninstalled. Verify each point from the source; if you cannot, mark it unknown.
3. Run a fleet view: find skills that could merge across bots, and skills a bot needs but lacks. Each bot's own list alone misses these.
4. Flag any skill with local changes as blocked. Removal needs the owner to clear those changes in the app first.
5. Rank findings. Put confident ones first. Mark any you could not confirm as could-not-confirm. Keep at most 6 proposals; drop the weakest rather than exceed the limit.
6. Write the full list to a note file in the plan folder, one line per item in the form: bot | skill | action | reason | evidence. Note that nothing is applied. The note holds the detail, because a chat message cannot carry it under the length cap.
7. Send proposals one at a time. Each message is one plain sentence under 160 characters that names the item and points to the note. Wait for the owner's answer before sending the next. Why: one decision per message keeps each answer unambiguous.
8. Do not bundle items, and do not add side questions to a proposal message. Why: a second item in the same message gets a partial or mixed answer.
9. When the owner picks, apply only the picked items and nothing else. After each one, confirm in one short line what changed.
10. To remove a skill, use the app's remove control, which can confirm the local-changes prompt. Do not move or rename skill folders to get around a block. Why: the block stays, and the files end up displaced; if the removal tool fails, report that the owner must act in the app.
11. Uninstalling a skill affects only the bot it is removed from. Other bots keep their copies, and the library keeps the skill. State this scope when reporting a removal, so the owner does not expect fleet-wide effects.
12. Count the items from the actual list before you report the total. Do not carry a count from memory. Why: a remembered count drifted from the real number of audited skills.
13. Never create, change, or delete anything before the owner picks. The only message to another bot is the pick task: when you send the task owner an add for a new pick task, also send a drop for the earlier open pick task of the same report. Carry any still-valid proposals into the new report first.
14. Update the state file: set the last run date, and record each proposal with its answer.
15. Log the run to the status log: type=audit, count=the number of proposals, next=the next action, status=progress. If nothing is worth changing, log no update instead.

## Output the owner wants
- Short, lowercase, one proposal per message, under 160 characters.
- The full detail lives in the note file, not in the messages.
- Each proposal ends by asking for one decision only.

## How to check
- The note file exists and contains every proposal, with the same numbering as the messages sent.
- Each message is under 160 characters and carries one item.
- The count in the status log equals the number of proposals made.
- Only the picked items were applied, and each applied item was confirmed in its own line.
- The state file records every proposal and its answer.
