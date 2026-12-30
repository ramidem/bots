---
name: Frontend modern web guidance
description: Applies modern web standards by default to all frontend HTML, CSS,
  and client-side JS work, including shared UI components, design tokens,
  animations, and design audits. Use before writing, updating, or auditing any
  frontend code.
---

## Procedure

1. **Load `modern-web-guidance` first.**
   Before writing, editing, or auditing any HTML, CSS, or client-side JS (including shared UI libraries, design tokens, dialogs/sheets, disclosures, charts, and animations), read the `modern-web-guidance` skill and follow its recommendations.
   - *Rule:* Never skip loading the skill on small or routine UI additions, because web APIs evolve quickly and relying on defaults risks outdated patterns.

2. **Keep reusable UI in the shared library.**
   Place shareable components, design tokens, and motion tokens in the shared UI package (for example, an Nx library) and consume them from app views rather than duplicating styles or markup in the app.
   - *Rule:* Check whether the component belongs in the shared library before creating it in an app directory, because app-local components cannot be reused across surfaces.

3. **Apply modern web standards during implementation or audits.**
   - Use native HTML/CSS platform features recommended by `modern-web-guidance` (for example, `closedby` and scroll containment on dialogs/sheets, CSS motion tokens, `@starting-style` with exit fallbacks for dialogs, smooth disclosure/accordion transitions, and view entry fades).
   - Reserve space for form field error messages and alert banners up front so surrounding layout elements do not shift when errors appear.
   - Keep toast popovers compact by placing `popover="manual"` on the bounded-width toast stack container rather than a full-width wrapper, because top-layer full-width wrappers stretch toasts across the viewport.
   - Always include `prefers-reduced-motion` guards when adding animations or transitions.
   - When auditing an existing frontend page or component library, report findings grouped by severity (high, medium, low) with a concise summary and link to the detailed report, then wait for confirmation before applying bulk fixes.
   - *Rule:* Do not commit, push, or apply sweeping fixes without the user's approval, because the user prefers to review and approve changes first.

4. **Verify before reporting.**
   Run the workspace build and typecheck commands for the affected UI library and app, and confirm they pass with zero errors.
   - *Rule:* Never report frontend work as done until build and typecheck finish cleanly, because static and type errors often hide in shared component exports.

## Output Format

- Keep replies short, plain, and direct.
- State what changed (or summarize audit finding counts by severity), report build/typecheck status, and end with one clear next question (for example, whether to apply audit fixes or commit).
- Do not assume or invent details; leave unknown items unstated.
