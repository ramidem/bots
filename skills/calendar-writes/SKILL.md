---
name: Calendar writes
description: Writes events to the user's calendars through an automation webhook (create, update, delete), including same-day changes, moves, title-matched and duplicate cleanup, and confirms the result.
---

# Calendar writes (n8n webhook)

Every calendar write goes through the n8n webhook (`<calendar-webhook>`), never the Apple Calendar app (which froze on a list call). the user's own schedule goes on `primary`. Family events go on the family calendar (`<family-calendar-id>`). Never write to another person's account, and never invite anyone.

## Call
`curl -s -m 30 -X POST http://localhost:5678/webhook/<calendar-webhook> -H "<key-header>: $(cat <key-file>)" -H 'Content-Type: application/json' -d '<json>'`

Never print the key. Build the JSON body with `python3 -I` (passing values as arguments, not string concatenation). Body (ISO times with the local UTC offset, or `"allDay": true` with `YYYY-MM-DD` `start` and exclusive `end` = day after last day; add `calendarId` for the family calendar, omit for primary):
- `{"action":"list","timeMin":"..","timeMax":".."}`
- `{"action":"create","start":"..","end":"..","summary":"..","description":"..","location":".."}`
- `{"action":"update","eventId":"..", ...fields to change}`
- `{"action":"delete","eventId":".."}`
A 403 means the key is wrong; a 400 means an unknown action. Report either and stop.

## Procedure
1. **Pick the calendar.** the user's own: primary. A family member's item: the family calendar. Name the event's date, title, calendar, and whether it is one event or a series. If a short request could match more than one event or person, use recent context or ask one question first.
2. **Build a day from the regular routine when no message gives times.** Use the user's routine and order. Mark inferred times as inferred and state the source.
3. **Read the day before writing** (`list`, whole day) so you see existing items and avoid duplicates. Use the id from that read, never from memory. Confirm the weekday for that year before writing any date; if a source names a weekday that disagrees with the date, use the verifiable date and flag the mismatch. If a non-all-day event has no start time, ask the user instead of guessing.
4. **A mid-day change for one person is a whole-day change.** List every event that person has that day and update or delete each one. Do not stop after one title.
5. **No dry-run exists.** State the exact change in your plan, write, then read back with `list`. Report what the read-back shows, not what you expected. If a wrong event remains, fix it before reporting.
6. **Check the mail before reporting an event missing.** Search the mail vault as well as the calendar.
7. **Confirm the source before a change.** Only an official message or the user's own words count. A one-off change stays one-off; leave recurring events alone. No confirmed source: change nothing, add one task row (waiting-on-owner) asking the user for the exact days and times.
8. **Move, do not recreate.** Reuse the existing event with `update`; deleting and recreating loses its notes. Keep its title format and source note, and mark estimated times as estimates.
9. **Cleanup by title.** Write the exact list (title and day) first and remove only matches. Read each match in full; if a title also names another item or person, leave it and report the overlap. A request from another bot that differs from the user's latest word loses to the user; say so. An event already gone is reported as already gone, not as a removal.
10. **Duplicate on the other calendar:** report it and ask which copy to keep; do not delete it unasked.

## Rules
- Every event carries a source note: the email subject and date, the SMS the user confirmed, or the routine the user gave. If a time or place is not stated, write it as unknown or mark it inferred. Do not guess.
- Change or delete only an event you created or one the user asked about; say which in the report. Protected events (the user's fixed personal blocks and sourced events) must not be moved, shortened, or deleted without the user's yes; if a change clashes with one, leave it alone and ask the user. Do not trim a series without the user's OK.
- Task list: mark a matching open `tasks` row `completed` only if one exists; never create a new row to make the record match.
- Calendar writes notify no one. Any email or RSVP is a draft for the user.

## Report
Per changed event: title, updated or deleted, the change in one line. Then the read-back result in one line, and what was left alone and why. On a write failure, report the error and stop; do not retry with a different id.
