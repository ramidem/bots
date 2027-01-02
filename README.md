# Agent fleet records

Public, generic records of one OpenBot agent fleet: what each bot does, what it must not do, and how it is woken. The user is the person the bots serve. No personal data lives here.

## Active bots

| Bot | One job |
| --- | --- |
| [Grook](fleet/grook.md) | Routes each ask to its owner, checks the work, and gives one stream. |
| [Dr Egghead](fleet/dr-egghead.md) | Designs, reviews and records the bots. |
| [Site bot](fleet/site.md) | Runs the owner's site, freelancing and agency. |
| [Quill](fleet/quill.md) | Suggests edits to the user's own writing drafts. |
| [Teach](fleet/teach.md) | Manages the learning notes vault as a personal teacher. |
| [Game Dev](fleet/game-dev.md) | Helps the user make games. |
| [Tito Markus](fleet/tito-markus.md) | Writes content for a comedy-Stoic page. |
| [Product page](fleet/product-page.md) | Runs one product social page. |
| [Design Guy](fleet/design-guy.md) | Makes designs for the user and the page bots. |

[The fleet overview](docs/fleet-overview.md) adds routine counts, models and the bots merged into Grook.

## What is here

- `fleet/`: one file per live bot, in the [bot template](templates/bot.md) shape.
- `skills/`: generic copies of the fleet's skills and the global skills. [Setup](docs/setup.md) links them into place.
- `docs/`: [standing rules](docs/standing-rules.md), [design and review](docs/design-and-review.md), [leak check](docs/leak-check.md), [usage and proposals](docs/usage.md), [marketplace bots](docs/marketplace-bots.md), [marketplace skills](docs/marketplace-skills.md).
- `templates/`: the [bot template](templates/bot.md) and output templates (routine report, family report). Refresh bot copies with `node scripts/sync-templates.mjs <agents-dir> <map-file>`.
- `scripts/` and `test/`: the leak check, template sync, and their tests.
- Bots coordinate in [MESSAGEBOARD.md](MESSAGEBOARD.md).

Change history is in git. See [CONTRIBUTING.md](CONTRIBUTING.md) and [LICENSE](LICENSE).
