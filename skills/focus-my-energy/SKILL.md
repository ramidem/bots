---
name: focus-my-energy
description: Match today's work to the owner's energy and pick one "do now" item before showing the agenda. Use whenever the owner asks for today's agenda, what to do now or next, or says they feel sharp, tired or fried. Read-only; it changes no list or calendar.
---

# focus-my-energy

Give a recommendation right away. Never open with a questionnaire or "how are you feeling?" when there are tasks to show.

## Steps

1. **Gather today.** Read the open items in the pending list (`pending.items` in `dailies/data.json` in the notes vault, where `done` is false) and the Today section of `DAILY.md`. List today's calendar with the calendar skill (list only).
2. **Read the energy.** Use the first one that applies:
   - The owner's own words now ("sharp", "fried", "just out of meetings"). These always win.
   - A saved energy note, if the owner has given one (peak hours, dip hours).
   - A guess from the time in the owner's timezone and today's calendar: morning is likely sharp, after lunch steady, late day low, and back-to-back events mean low. Say it is a guess.
3. **Tag each item by how much focus it needs:**
   - **Deep:** thinking or creating, such as writing, interview prep or a hard decision.
   - **Steady:** clear steps that still need attention, such as forms, replies or reviews.
   - **Low:** quick and mechanical, such as paying a bill, a short reply or booking.
4. **Pick one Do now item.** Match the tag to the energy (sharp gets Deep, steady gets Steady, low gets Low). Among the matches, take the highest priority, then the earliest due date. A P1 that is overdue wins over a better energy match, so say that it does.

## Reply

```
energy: <sharp|steady|low> (<why, one short clause; "guess" if inferred>)
do now: <item> (<tag>, <priority>, <due>)
today: <calendar events with times, one line each>
then: <up to 3 next items, energy-matched, one line each>
later: <count> low-drain items
```

End with "energy off? tell me." only when the energy is a guess.

## Rules

- Use only what the sources say. Do not invent due dates, times or priorities. If a source is missing, say which one.
- Keep it short. No list of every item and no recap.
- This skill reads only. Done, drop and snooze go through the hourly-nudge skill.
