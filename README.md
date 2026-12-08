# Agent fleet records

Public, generic records of one OpenBot agent fleet. Each file says what that bot does, what it must not do, and how it is woken. The user is the person the bots serve. No personal data lives here.

| Bot | One job | Status |
| --- | --- | --- |
| [Grook](fleet/grook.md) | Routes each ask to its owner, checks the work, and gives one stream. | Active |
| [Mail Man](fleet/mail-man.md) | Merged into Grook; directive retained as migration history. | Retired |
| [Dr Egghead](fleet/dr-egghead.md) | Designs and reviews bots. | Active |
| [Schedule](fleet/schedule.md) | Merged into Grook; directive retained as migration history. | Retired |
| [Career](fleet/career.md) | Merged into Grook; directive retained as migration history. | Retired |
| [Sales](fleet/sales.md) | Deleted on 2026-11-25. The lead-to-paid job sits on Agency. | Retired |
| [Agency](fleet/agency.md) | Merged into Grook; directive retained as migration history. | Retired |
| [Parenting](fleet/parenting.md) | Merged into Grook; directive retained as migration history. | Retired |
| [Engineering Lead](fleet/engineering-lead.md) | Merged into Grook; directive retained as migration history. | Retired |
| [Cable](fleet/cable.md) | Merged into Grook; directive retained as migration history. | Retired |
| [Yotikbook](fleet/yotikbook.md) | Merged into Grook; directive retained as migration history. | Retired |
| [Co-parent SM](fleet/coparent-sm.md) | Merged into Grook; directive retained as migration history. | Retired |
| [Mulat SM](fleet/mulat-sm.md) | Merged into Grook; directive retained as migration history. | Retired |

## What is here

- `fleet/` holds one file per bot.
- `skills/` holds generic copies of the skills the fleet uses.
- `scripts/` holds the leak check and `sync-templates.mjs`.
- `templates/` holds the output templates (status-log line, routine report). Each bot keeps a copy in its own folder; the repo file is the source. Run `node scripts/sync-templates.mjs <agents-dir> <map-file>` to refresh the copies.
- `test/` holds the leak-check tests.
- `docs/` holds the standing rules, the design method, the leak check, the fleet overview, the usage and proposals file, and the global setup.

See [the standing rules](docs/standing-rules.md), [design and review](docs/design-and-review.md), [the leak check](docs/leak-check.md), [the fleet overview](docs/fleet-overview.md), [usage and proposals](docs/usage.md), [the global skills setup](docs/setup.md), [CONTRIBUTING.md](CONTRIBUTING.md), [CHANGELOG.md](CHANGELOG.md), and [LICENSE](LICENSE).
