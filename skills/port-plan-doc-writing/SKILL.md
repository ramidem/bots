---
name: Port plan doc writing
description: Writes or revises a porting plan doc (such as docs/port.md) that
  orders screens and settings by prerequisites, with one action per step so each
  item can be approved or changed alone. Use when the user asks for a plan,
  checklist or sequence of UIs to port between apps.
---

## Procedure

1. **Read the source before listing anything.** Open the web or API code that implements each UI and note what exists. Before you say a feature is missing, search for it (for example `git grep -n -i <term>` across the app directories). Why: a wrong 'not present' claim makes the plan wrong.

2. **Read the current plan and the docs it links to.** Keep existing headings, numbers and anchors intact. Why: other docs link to them.

3. **Order by prerequisites.** Put shared pieces first: storage, theme, navigation shell. Then the screens that use them. Keep blocked items in the list and mark them as blocked; do not drop them. Why: the order must match what can actually be built next.

4. **Write one action per step.** Each step is one screen or setting, one verb, one line. Never bundle a navigation line with later additions, and split any line that lists several items. Why: the user approves or changes each step on its own.

5. **Group with numbered headings** when the user asks for grouping, for example `0. Tasks`, with its items nested under it. Put the start screen first. Why: the group shows the order of entry.

6. **Track status with checkboxes:** `- [ ] **Name:** what it does.` Tick a box only after the platform checks pass. Why: status stays scannable and honest.

7. **Leave unknowns unknown.** Do not invent sizes, dates, priorities or deadlines. Ask the user instead. Why: invented facts become decisions.

8. **Verify before reporting.** Re-read the file. Check that every link resolves, every step holds one action, and no step joins two separate screens. Run the repo's markdown or doc lint if one exists. Why: the user reviews the file itself.

## Commits

- Commit only when the user says to. Do not push without the user's yes. Why: the user controls what leaves the machine.
- Follow the repo's agent or contributor rules for commit style, such as one platform and one change per commit. Why: each commit stays reviewable.

## Reporting to the user

- Keep each update short: what is done, what is uncommitted, and one 'Next:' question.
- When asked to re-check status, run the check again and report the result. Do not repeat an earlier status from memory. Why: state changes between turns.

## Sketches

When the user asks to see a layout, give one small self-contained HTML/CSS mockup with sample content. Caption each frame with its step number. Show only the screens asked for. Why: the user reads a sketch faster than prose.
