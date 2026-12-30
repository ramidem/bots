---
name: App task UI edits
description: "Edit task, goal, review and empty-state UI in the <app> web app
  (apps/web): make the change, verify it in the app on localhost:5550 or, when
  that app cannot be checked, in a static preview, run lint and typecheck, and
  report without committing until the user approves. Use for task list rows, filter
  bars, tabs, scroll controls, goal or progress score views, review screens and
  empty states."
---

## Scope
Use for UI changes to tasks, goals and reviews in the <app> repo, under apps/web. Do not commit, push or deploy without the user's yes.

## Procedure
1. Read first. Run `git status --short` in the repo root to see existing uncommitted work, then find the component with `git ls-files | grep` and read it. Search for its class names and usages across `apps` and `packages`, excluding node_modules and .next. Why: the same label or class is often reused elsewhere, and unrelated edits must not be mixed in.
2. Edit with a small, exact-match script. Replace a block only after asserting its match count is exactly 1. Why: a silent multi-match or missed match corrupts the file. Before adding any style, read the background of the surrounding surface and the task sheet, and use white or no background for new fills. Why: the user rejects gray fills in this UI.
3. Remove a field by deleting its JSX line, then grep to confirm the property is gone. Why: a leftover reference fails silently at runtime.
4. Verify the running app on localhost:5550 only. Do not use :3000, which is another app. Why: the wrong port shows a different product and gives false results.
   If the live app cannot be checked (not running, or the listener on 5550 belongs to another project), build a static preview instead:
   a. Create a temp folder with `mktemp -d` and put the page entry and bundle there, never in the repo. Why: the repo stays clean.
   b. Bundle the page entry from the repo root with `NODE_PATH="$root/apps/web/node_modules:$root/node_modules:$root/node_modules/.pnpm/node_modules" npx -y esbuild <entry> --bundle --jsx=automatic --outfile=<tmp>/page.js`. Why: NODE_PATH lets the bundle resolve the app's and pnpm's packages.
   c. Load the bundled page in the browser and continue with step 5 on it.
   d. When finished, stop the preview server by its PID and delete the temp folder with `rm -rf`. Why: no leftover processes or files.
   e. Report that the check was a static preview, not the live app.
5. Check the layout in the browser: measure positions, sizes and computed background colors, not only look. Why: a visual check alone misses off-center, clipped or gray elements.
6. For a goal score, progress meter or weekly trend view, seed sample data in the local app so the view has real range. Use rows across many weeks with varied percentages (from 0% to 100%, never one repeated week), and cover every unit the view supports (days, weeks and years). Why: a single repeated week hides scale, rounding and unit bugs.
7. Run `pnpm exec eslint <file>` and `pnpm --filter ./apps/web typecheck` after each change. Why: both must pass before reporting.
8. Report: say what changed, that lint and typecheck passed, which port was checked or that a static preview was used, which rows are samples and whether they were removed, and that it is not committed. Ask the user for a yes before committing.

## Look and content
- Match the task sheet. Goal forms, goal cards and review screens use the same bordered rows and spacing as the task sheet. Why: the user wants one consistent design.
- Use white or no background on boxes, forms, review items and cards. Keep borders for structure. Why: gray fills read as clutter.
- Add only the text, labels and hints the user asked for. Remove hint text, helper lines and required-field marks they have not asked for. Why: they remove unrequested extras on sight.
- Keep status colors meaningful and documented in the view, such as green, amber, red and gray for ring scores. Why: colors must carry the same meaning across screens.
- For a goal score tip, write a short generic sentence about how the percentage is calculated. Do not name a fixed period unless the data has one. Why: an invented period misleads the user.

## Empty states
- Render every empty state with the shared `EmptyState` component from packages/ui, never inline text. Why: one component keeps empty states consistent across screens.
- Center the empty state. Show a short status line and the next relevant date, such as 'Not started yet' followed by the start date. Why: the user needs to know what happens next, and a bare message does not say when.
- Place an inset divider above the empty state that stops short of the card edges, not full width. Why: a full-bleed line reads as a card border rather than a section break.
- Check the empty state in the app on localhost:5550 before reporting, with the same measurements as step 5. Why: the component's spacing depends on its parent card.

## Pitfalls
- Do not run the app from a different project directory; confirm the listener on 5550 belongs to <app>/apps/web. Why: another repo may be serving on that port.
- Do not rely on a grep for `>@{tag}<` alone; also search template strings. Why: prefix text can be built in several forms.
- Do not reuse a scroll or arrow component without checking its layout rules. Why: an absolute overlay can cover the content it should sit beside.
- Label every sample row with a clear `Sample:` title prefix. Why: unlabeled samples look like the user's real data.
- Do not leave sample rows in the user's live task list without their yes. Remove them before reporting, or name them and ask. Why: they change their scores and task view.
- Do not add a popup, tip or hint that appears automatically unless the user asks for it. Why: unrequested prompts interrupt them.
- Do not restart the local app after a build without confirming the new process serves 5550. Why: a broken build can leave the page stale or dead, and the check then tests nothing.

## Tag and filter rules
- Order filter chips as `all`, then `flagged`, then the people filters (`@`), then the tag filters (`#`). Why: this is the order the user wants to scan.
- Use `#` for tags and `@` for people only. Why: the prefix tells the type of filter.

## Tabs and filter layout
- Give the tabs all the width; put a filter icon button beside them with a superscript count of enabled filters. No divider dot.
- The button opens a floating card next to it with the filter chips word-wrapped. Filters are multi-select; `all` clears them.
- Show left and right arrows inside each container, only when scrolling that way is possible. Why: arrows that show when there is nothing to scroll are misleading.
- Do not fade the tabs: stop them short of the arrow so labels never run under it. Center each arrow exactly horizontally and vertically in its circle, and verify by measuring. Why: the user asked for a precise center.

## Task row
- Show `@owner` only when it differs from the default user. Why: the owner is the user by default.
- Order the second row as info/edit, due, stuck/moved, @owner, #tags, bell, repeat, link, branch+count. Why: urgency scans first.
- Let the inline title input take the full width with no border or focus ring when the user asks for that. Why: this is the requested look.

## Done means
- Lint passes and typecheck passes.
- Checked on localhost:5550, or on a static preview when the live app cannot be checked, with measurements for alignment and computed backgrounds of the edited elements, with no gray fill.
- Any empty state uses the shared EmptyState, is centered, has the inset divider and a status line with the next date, and is checked in the app.
- Any temp preview server is stopped and its temp folder is deleted.
- No hint text or label that the user did not ask for is present.
- Any sample rows are removed, or named in the report with the user's yes to keep them.
- Reported as not committed, waiting for the user's yes.
