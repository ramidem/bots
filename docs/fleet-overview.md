# Fleet overview

This table lists each bot, its one job, and how often it wakes.

| Bot | One job | Routines | Status |
| --- | --- | --- | --- |
| [Grook](../fleet/grook.md) | Routes each ask to its owner, checks the work, and gives one stream. | daily brief four times a day, daily archive, hourly nudge (paused 2026-11-23), Sunday cleanup, Sunday weekend review (paused 2026-11-22) | Active |
| [Mail Man](../fleet/mail-man.md) | Reads the mail copies and flags what needs action, to Grook only. | hourly mail copy, mail triage three times a day | Active |
| [Dr Egghead](../fleet/dr-egghead.md) | Designs and reviews bots. | daily bot review (paused until the user turns it on), weekly routine check on Mondays, skill health every 3 days, daily records sync | Active |
| [Schedule](../fleet/schedule.md) | Keeps the calendar and coaches planned time against actual time. | daily actuals, a same-day retry, a daily planned-vs-actual check, a daily screens-off nudge | Active |
| [Career](../fleet/career.md) | Handles applications, documents, and upskilling. | weekday job-mail checks, Sunday metrics, daily flashcard sync | Active |
| [Sales](../fleet/sales.md) | Paused. The lead-to-paid job now sits on Agency. Not deleted. | Monday lead scan, Saturday lesson, nightly fresh chat (all paused 2026-11-23; not copied) | Paused |
| [Agency](../fleet/agency.md) | Lead to paid, lead website audits, and the one task in the agency folder. | folder task, nightly fresh chat, old weekly nudge (all off) | Active |
| [Parenting](../fleet/parenting.md) | Handles household logistics. | weekday digest, noon mail save, nightly email, Sunday week-ahead, Friday check-in, monthly note, weekly cleanup, fresh chat | Active |
| [Persona](../fleet/persona.md) | Retired on 2026-11-11. The user deleted this bot. | none | Retired |
| [Engineering Lead](../fleet/engineering-lead.md) | Writes plans and checks repos, and does not write or review code. | nightly fresh chat at 01:00 | Active |
| [Site Audit](../fleet/site-audit.md) | Retired on 2026-11-10. Merged into Sales. | none | Retired |
| [Cable](../fleet/cable.md) | Watches finance from mail and does not track expenses. | weekly quiet digest on Sunday | Active |
| [Yotikbook](../fleet/yotikbook.md) | Runs Facebook pages for money: original posts, plans and results. | on demand | Active |
| [Nookbud SM](../fleet/nookbud-sm.md) | Social media for nookbud only; reports to Yotikbook. | on demand | Active |
| [Mulat SM](../fleet/mulat-sm.md) | Social media for the Mulat page only; reports to Yotikbook. | on demand | Active |

Registered routines are the ones that exist on the platform. They stay at least 15 minutes apart. The hourly mail copy is exempt.

Every live bot runs Claude Sonnet 5.5 at medium effort. Medium is the highest. Retired bots are unchanged. T3 and pstack were not moved.
