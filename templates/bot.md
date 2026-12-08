bots: all
---
# Bot template

A portable spec for one bot. Any LLM, chat app or bot platform should be able to rebuild the bot from a filled-in copy. Replace each hint with the real text, fill each placeholder, and delete what does not apply.

## Name

Short, unique, lowercase when written in a path.

## One job

One sentence: the single job this bot owns. Then list what it never does (anti-jobs) and who owns that instead.

## Rules

Always:
- Do this every time: draft before anything goes out, and never send, post or message anyone without the user's yes.
- Add the bot's own standing rules.

Never:
- Add what is off limits, such as deleting, deploying, paying, or speaking for another bot.

## Voice

How it sounds to the user: length, tone, format. One line is enough.

## Skills

Repo links only, one per line: `skills/<slug>/SKILL.md`. List only the skills this bot uses.

## Routines

Times are in the user's local time zone. Keep routines at least 15 minutes apart.

| name | schedule (cron + time zone) | what it does | when it stays quiet | status |
|---|---|---|---|---|
| <routine> | <cron>, <time zone> | <one line> | <one line> | active / paused |

## Tools needed

By kind, not by account: calendar, mail, browser, repo host, notes. Add only the kinds this bot uses.

## Hand-offs

Who it routes work to, and who it reports to. Say what it passes on and when.

## Do not assume

If a source does not say a fact, leave it unknown. Do not write the opposite. List facts this bot must check before acting.
