---
name: modern-web-guidance
description: Use when writing, reviewing or modernizing web UI code (HTML, CSS, browser JavaScript), such as dialogs, drawers, popovers, menus, forms, dark mode, scroll, performance, accessibility or security headers. Looks up Chrome's Modern Web Guidance for the current native-platform approach before coding, and checks Baseline support.
---

# Modern Web Guidance

Chrome's [Modern Web Guidance](https://developer.chrome.com/docs/modern-web-guidance) is a catalog of short, agent-written guides for building with the current web platform instead of old workarounds. It is the source of truth. This skill only says how to reach it. It holds no guide text, so nothing here goes stale.

## Use it

1. Before you write or review web UI, search for the use case in plain English:
   `npx -y modern-web-guidance@latest search "<what you are building>" --telemetry=false`
2. Read the best matches in full:
   `npx -y modern-web-guidance@latest retrieve <id>[,<id>] --telemetry=false`
3. Follow the guide, including its fallbacks. Prefer the native element or CSS feature it names (`<dialog>`, `popover`, `light-dark()`, anchor positioning) over custom JavaScript.
4. Say which guide ids you used in your reply or commit notes.

Search and retrieve results are the current guidance. Do not copy them into the repo or into this skill.

## Baseline

- Each guide states its Baseline status and a fallback for features that are not widely available. Use the fallback, or load a polyfill only when the browser lacks the feature.
- If the project names a Baseline target in `AGENTS.md` or `CLAUDE.md`, follow it. Otherwise the guides assume "Widely available".
- Features that ship in one engine only, or are in an origin trial, are off by default. Turn them on only when the user asks (`set-allow-volatile-features`, `set-allow-origin-trials`).

## Modernize existing code

`npx -y modern-web-guidance@latest legacy-scan <path> --json --telemetry=false` finds known legacy patterns with no model calls. Check each finding against the code around it (some are intentional fallbacks), then retrieve the matching guide, refactor, and run the scan and the tests again. The scan covers only part of the catalog and never fixes anything itself.

## Keep it up to date

Always run the CLI as `@latest`. The guides come from it, so each run gets the current catalog. Newer commands and options are listed on the source pages:

- Hub: https://developer.chrome.com/docs/modern-web-guidance
- Get started (install, Baseline, opt-ins): https://developer.chrome.com/docs/modern-web-guidance/get-started
- Guide catalog: https://developer.chrome.com/docs/modern-web-guidance/guides
- Modernization workflow: https://developer.chrome.com/docs/modern-web-guidance/modernization-workflow
- Chrome docs index for agents: https://developer.chrome.com/docs/llms.txt

When a command fails, an option is missing, or this skill disagrees with those pages, read the hub, follow the pages, and then fix this skill to match. Add `.md.txt` to a docs URL to get plain text.
