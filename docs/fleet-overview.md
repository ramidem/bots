# Fleet overview

This table lists each bot, its one job, and how often it wakes.

| Bot | One job | Routines | Status |
| --- | --- | --- | --- |
| [Grook](../fleet/grook.md) | Routes each ask to its owner, checks the work, and gives one stream. | daily brief four times a day, daily archive, hourly nudge (paused 2026-11-23), Sunday cleanup, Sunday weekend review (paused 2026-11-22) | Active |
| [Mail Man](../fleet/mail-man.md) | Merged into Grook; directive retained as migration history. | routines on Cadence | Retired |
| [Dr Egghead](../fleet/dr-egghead.md) | Designs and reviews bots. | daily bot review (paused until the user turns it on), weekly routine check on Mondays, skill health every 3 days, daily records sync | Active |
| [Cadence](../fleet/cadence.md) | Runs the scheduled routines and reports to Grook. | the routines moved from the merged bots (20 active, 8 paused on 2026-12-08) | Active |
| [Schedule](../fleet/schedule.md) | Merged into Grook; directive retained as migration history. | routines on Cadence | Retired |
| [Career](../fleet/career.md) | Merged into Grook; directive retained as migration history. | routines on Cadence | Retired |
| [Sales](../fleet/sales.md) | Paused. The lead-to-paid job now sits on Agency. Not deleted. | Monday lead scan, Saturday lesson, nightly fresh chat (all paused 2026-11-23; not copied) | Paused |
| [Agency](../fleet/agency.md) | Merged into Grook; directive retained as migration history. | paused folder task and daily 08:00 Manila Upwork nudge registered on Cadence | Retired |
| [Parenting](../fleet/parenting.md) | Merged into Grook; directive retained as migration history. | routines on Cadence | Retired |
| [Engineering Lead](../fleet/engineering-lead.md) | Merged into Grook; directive retained as migration history. | routines on Cadence | Retired |
| [Cable](../fleet/cable.md) | Merged into Grook; directive retained as migration history. | routines on Cadence | Retired |
| [Yotikbook](../fleet/yotikbook.md) | Merged into Grook; directive retained as migration history. | on demand through Grook | Retired |
| [Co-parent SM](../fleet/coparent-sm.md) | Merged into Grook; directive retained as migration history. | on demand through Grook | Retired |
| [Mulat SM](../fleet/mulat-sm.md) | Merged into Grook; directive retained as migration history. | nightly run on Cadence | Retired |

Registered routines are the ones that exist on the platform. They stay at least 15 minutes apart. The hourly mail copy is exempt.

Every live bot runs Claude (2026-12-01, user) on Sonnet 5.5 at medium effort. Retired bots are unchanged. T3 and pstack were not moved.
