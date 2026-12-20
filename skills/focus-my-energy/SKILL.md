---
name: focus-my-energy
description: Match today's work to the owner's energy and pick one "do now" item
  before showing the agenda. Use whenever the owner asks for today's agenda,
  what to do now or next, or says they feel sharp, tired or fried. Checks
  calendar and mail for moved items first. Read-only; it changes no list or
  calendar.
---

# focus-my-energy

> Tasks and the day's plan live in the Super Task app (API http://localhost:8787, docs ~/Code/ramidem/super-task/README.md). Never read or edit vault dailies/ files, DAILY.md or TASKS.md. Add with POST /api/tasks (a known id changes nothing), change with PATCH /api/tasks/{id}, close with POST /api/tasks/{id}/done or /drop. Done and dropped tasks stay in the app: no archive or tombstone file.

Give a recommendation right away. Never open with a questionnaire or "how are you feeling?" when there are tasks to show.

## Steps

1. **Gather today.** Read open tasks from `GET http://localhost:8787/api/tasks?state=open` and today's brief from `GET http://localhost:8787/api/brief`. List today's calendar with the calendar skill (list only). Use a calendar window that covers the due dates of the open items, not only today.
2. **Check for moves before listing an item as due.** For each open item with a date, search the calendar and recent mail for a reschedule, move or cancellation of it.
   - A moved event or a reschedule email means the item is not today's work, even if the task list still shows the old date. The newer source wins.
   - Take the new date from the calendar or mail, never from memory.
   - Name each move in the reply with the new date and the source used. Say it is an inference when the source is indirect.
   - Do not edit the task list here. This skill is read-only, so re-dating goes through the hourly-nudge skill.
3. **Read the energy.** Use the first one that applies:
   - The owner's own words now ("sharp", "fried", "just out of meetings"). These always win.
   - A saved energy note, if the owner has given one (peak hours, dip hours).
   - A guess from the time in the owner's timezone and today's calendar: morning is likely sharp, after lunch steady, late day low, and back-to-back events mean low. Say it is a guess.
4. **Tag each item by how much focus it needs:**
   - **Deep:** thinking or creating, such as writing, interview prep or a hard decision.
   - **Steady:** clear steps that still need attention, such as forms, replies or reviews.
   - **Low:** quick and mechanical, such as paying a bill, a short reply or booking.
5. **Pick one Do now item.** Skip items that step 2 found moved. Match the tag to the energy (sharp gets Deep, steady gets Steady, low gets Low). Among the matches, take the highest priority, then the earliest due date. A P1 that is overdue wins over a better energy match, so say that it does.

## Reply

```
energy: <sharp|steady|low> (<why, one short clause; "guess" if inferred>)
do now: <item> (<tag>, <priority>, <due>)
moved: <item> -> <new date> (<source>)   [only when step 2 found a move]
today: <calendar events with times, one line each>
then: <up to 3 next items, energy-matched, one line each>
later: <count> low-drain items
```

End with "energy off? tell me." only when the energy is a guess.

## Rules

- Use only what the sources say. Do not invent due dates, times or priorities. If a source is missing, say which one. If a source is silent on whether something happened, mark it unknown rather than assuming either way.
- Keep it short. No list of every item and no recap.
- This skill reads only. Done, drop, snooze and re-dating go through the hourly-nudge skill.
