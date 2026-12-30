---
name: page-quiz-post
description: Draft, rule-check, schedule and post a page's daily exam quiz posts (5 quiz plus 3 themed text a day), including live answer comments as the Page. Use when drafting a quiz batch, rule-checking one, scheduling it, or posting an answer comment.
---

# Page quiz post

Folder: `<notes-vault>/work/smm/<page>/` (vault). Source: `<exam-reviewer.pdf>` (question count and categories per the source; its answer key has explanation + citation). Plan and the user's decisions: `quiz-plan.md`. Read it if unsure.

## Roles
- the CEO agent: steps 1-6 (draft a batch and log it), rule-check it, and gets the user's approval for the batch.
- After approval (the CEO agent, or the nightly routine): schedule and render the day's images on post day (step 3), and post answer comments live (step 7, see "Posting an answer comment").
- Never boost. Never post before approval.
- Approval must be clear and specific to the posts being scheduled. An earlier general reply (for example "that's fine" about cards) is not approval of a post that was not clearly approved; ask first.

## Steps
1. Bank: `quiz-bank.json` in the folder. If missing, build it once with `pdftotext -layout` from the PDF into a new empty scratch directory outside the vault: per question `n, category, question, options A-D, answer, citation`. Questions/options stay as-is. Strip the answer-key headers and the page-footer text that leak into option text, because they corrupt options. If a field is unclear, mark `null`; do not guess. Check that all question numbers are present with four options and an answer.
2. Pick: `python3 scripts/pick.py --date YYYY-MM-DD` (seeded by date; 5 questions; balanced by category, weighted by category size; skips any Q# used in the last 21 days per posts.md). Use the output as is. Do not hand-pick, since a manual pick can repeat a question within the 21-day window.
3. Image 1080x1350: `make_quiz_card.py` pattern (emoji options 👍❤️🥰😆). Put one question on each image. Place the category name next to the page logo. Save `images/q<number>-<category-slug>.png`.
   - Render only the day's 5 cards, on the post day, and only after the user approves them. Do not pre-render a batch, because stale files pile up and are later deleted by hand.
   - Do not delete rendered cards in bulk; they are regenerated from the bank when needed.
   - Sign graphic only for sign questions: own vector drawing or a source whose license you checked; never a mismatched sign; else text-only. A white or unreadable sign is a failed render: redraw it.
4. Caption: 1-2 short lines in the page language, no answer, no CTA, one template per category.
5. Answer comment (rephrase, never copy): the answer, why it is right, why each wrong option is wrong, and the source. Cite the official text. For a law or legal figure (penalty, fine, age, distance, validity), fetch the statute page from the official statute site with `curl -sSL` into an empty scratch directory, strip HTML, and grep the exact section. Cite that section in the comment, since the reviewer PDF's section citations were wrong in several cases. For sign meanings, cite the official signs manual, and check it actually downloads. If no official text supports a legal figure, mark the question UNVERIFIED in posts.md and do not invent a section number; use the reviewer as the named source instead. End every comment with: a one-line study-only disclaimer that asks readers to confirm with the official source.
6. Log each post in `posts.md`: id | Q# | category | scheduled date/time | status (draft/approved/scheduled/posted) | image file | caption | answer comment posted? | times used | last posted | next eligible (last+21d) | reach | reactions | comments | notes | verification (official / UNVERIFIED). Keep the UNVERIFIED flag until an official source is found.
7. Schedule 8 posts per day: 5 quiz and 3 themed text. Start scheduling from today, not a later date, and add no extra verification buffer; the approved batch goes live on its own date.
   - Pick each post's time at random between 07:00 and 23:45 local time, with at least 45 minutes between any two posts, counting posts already scheduled on that day. Use a date-seeded random generator so the picks can be reproduced, then check the gaps before scheduling.
   - Log each post's exact time in `posts.md`, so a later check can match the schedule to the log.
   - If a new time clashes with an already-scheduled text post, move the text post; do not drop it.
   - Facebook cannot schedule comments, so after each post publishes, the approved answer comment is posted live, and nothing else.

## Posting an answer comment
1. Read only the approved section for that post's time from `comments-<date>.md` and copy its text exactly. Rephrasing at this step is not allowed.
2. Use the browser tool. Call list_tabs first and use a signed-in Facebook tab; if none exists, open the Page URL. Use only the browser actions that list_tabs and the tool itself report as available.
3. Switch to the Page identity before typing. The comment box often defaults to the personal profile, so typing first posts the comment as the wrong person.
4. Confirm the box shows "Comment as" with the Page name. Do not type until it does.
5. Find the post on the Page timeline by its card image and caption, matching the scheduled time. If it is not published yet, report that and stop.
6. If the Page already has a comment on that post, skip it; a second comment is a duplicate.
7. Type the text exactly and submit once.
8. Verify: wait until Facebook shows the comment as submitted and the post shows the comment count. A state that still reads "Posting..." is not confirmed; re-check it and report it as pending if it still hangs.
9. Only after step 8 is confirmed, set that post's `answer comment posted` to yes in posts.md. Edit only that row.
10. Do nothing else: no replies, likes, or other comments. Report one line: posted, skipped, or blocked (with the reason).

## Pitfalls
- Do not drop a question because its citation is weak; mark it UNVERIFIED and keep it in the batch, because the user confirmed the full set.
- Do not present a sign answer as checked when its manual did not download; say it rests on the PDF's citation.
- Do not call a question's law "confirmed" unless the official text was read.
- Do not add a verification or buffer day before the first post; it delays the schedule the user asked for.
- Do not schedule any post that lacks clear approval for that exact post.
- Do not post a comment before the identity check in "Posting an answer comment" step 4 passes; the wrong identity cannot be undone cleanly.
- Do not mark a comment as posted while it still shows "Posting..."; it may not have saved.
- Do not overwrite `posts.md` as a whole. Edit only the rows you own, because a full rewrite by another agent erases statuses.
- Do not run long background downloads or polling loops; they waste tokens and time out. Run one bounded command and read its result.

## Weekly
Fill reach/reactions/comments; compare quiz vs text reach and tell the CEO agent if quiz reach drops. Monday: check Page Quality warnings. Risks to repeat to the user when reach falls: react-bait demotion, as-is questions (originality/copyright).
