# Fleet overview

This table lists each bot, its one job, and how often it wakes.

| Bot | One job | Routines | Status |
| --- | --- | --- | --- |
| [Grook](../fleet/grook.md) | Routes each ask to its owner, checks the work, and gives one stream. | daily brief four times a day, daily archive, hourly nudge (paused 2026-11-23), Sunday cleanup, Sunday weekend review (paused 2026-11-22) | Active |
| [Mail Man](../fleet/mail-man.md) | Reads the mail copies and flags what needs action, to Grook only. | hourly mail copy, mail triage three times a day | Active |
| [Dr Egghead](../fleet/dr-egghead.md) | Designs and reviews bots. | daily bot review (paused until the user turns it on), weekly routine check on Mondays, skill health every 3 days, daily records sync | Active |
| [Schedule](../fleet/schedule.md) | Keeps the calendar and coaches the user on using their day well. | a daily screens-off nudge, a nightly fresh chat | Active |
| [Career](../fleet/career.md) | Handles applications, documents, and upskilling. | weekday job-mail checks, Sunday metrics, daily flashcard sync | Active |
| [Sales](../fleet/sales.md) | Paused. The lead-to-paid job now sits on Agency. Not deleted. | Monday lead scan, Saturday lesson, nightly fresh chat (all paused 2026-11-23; not copied) | Paused |
| [Agency](../fleet/agency.md) | Merged into Grook; directive retained as migration history. | paused folder task, fresh chat and daily 08:00 Manila Upwork nudge registered on Cadence | Retired |
| [Parenting](../fleet/parenting.md) | Handles household logistics. | weekday digest, noon mail save, nightly email, Sunday week-ahead, Friday check-in, monthly note, weekly cleanup, fresh chat | Active |
| [Engineering Lead](../fleet/engineering-lead.md) | Writes plans and checks repos, and does not write or review code. | nightly fresh chat at 01:00 | Active |
| [Cable](../fleet/cable.md) | Watches finance from mail and does not track expenses. | weekly quiet digest on Sunday | Active |
| [Yotikbook](../fleet/yotikbook.md) | Merged into Grook; directive retained as migration history. | on demand through Grook | Retired |
| [Nookbud SM](../fleet/nookbud-sm.md) | Merged into Grook; directive retained as migration history. | on demand through Grook | Retired |
| [Mulat SM](../fleet/mulat-sm.md) | Merged into Grook; directive retained as migration history. | nightly run on Cadence | Retired |

Registered routines are the ones that exist on the platform. They stay at least 15 minutes apart. The hourly mail copy is exempt.

Every live bot runs Claude (2026-12-01, user): Mail Man, Schedule, Parenting, Cable and Career on Haiku 5.5 at high effort, all others on Sonnet 5.5 at medium effort. Retired bots are unchanged. T3 and pstack were not moved.
