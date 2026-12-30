---
name: Feature planning discussions
description: Guides the agent to discuss a feature idea and ask focused
  clarifying questions before writing a feature plan document. Use whenever the
  user asks to plan, design, or review a new feature, pricing model, or
  architecture change.
---

# Feature planning discussions

## Procedure

1. **Inspect existing context first.** Read the current requirements doc and relevant code or data models before asking questions, so every question reflects real constraints.
   - Do not invent facts, prices, limits, or current capabilities; leave unknown details open and ask.
2. **Pause before writing a plan file.** Open a short discussion instead of drafting or updating a plan document.
   - Never jump straight to writing a plan document on the first feature request, because unstated goals and constraints force rework.
3. **Ask focused clarifying questions.** Use `ask_user` or concise plain-text prompts to settle one decision at a time (or a small, tightly grouped set). Cover:
   - **Core goal and scope:** what the user actually wants to do and who it serves.
   - **Access, limits, and pricing:** what is free vs. gated, who pays, and whether limits should be configurable.
   - **Architecture and data-model impact:** flag existing structures that break or complicate the feature (e.g., string fields that need stable IDs).
   - **v1 boundaries:** roles, permissions, and what to defer.
   - Do not take brief analogies literally; verify the concrete behavior the user expects.
4. **Push back honestly on trade-offs.** When an idea creates cost, scaling, abuse, or maintenance risk, explain the specific constraint in one line and propose a concrete alternative (e.g., a configurable cap instead of unlimited).
5. **Reconcile reversals immediately.** If a new answer contradicts an earlier locked decision, call out the conflict plainly, explain the impact, and confirm the adjusted trade-off before moving on.
6. **Write the plan only after key decisions are settled.** Draft the plan document incorporating every confirmed decision, attach it with `attach_files_to_response`, and ask the user to approve it.
7. **Gate follow-up changes.** Do not edit requirements docs, commit, push, or start implementation until the user explicitly approves.

## Output style

- Plain, warm, direct, and short.
- Lead each turn with the decision needed and end with a clear next question or approval prompt.
- Keep questions grounded in the repo and earlier confirmed decisions.

## Check before finishing

- Every major decision (scope, gating/limits, data model, v1 boundaries) was confirmed by the user before the plan file was written.
- Any conflict with an earlier decision was flagged and resolved.
- No plan was written prematurely, and no requirements edit, commit, or push happened without approval.
