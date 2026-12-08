---
name: lead-website-audit
description: >-
  Use this when you audit a prospect's or lead's website to build a sales
  research packet. It produces a scored, prioritized, evidence-backed audit
  mapped to offers.
---
# Lead website audit

This is a read-only audit of a prospect's public website. It's a draft for the owner to review. Don't contact the prospect, and don't submit any form unless the owner approves first.

## Inputs
- Lead name and website URL.
- The audit checklist and offer list. Use the user's offers tracker spreadsheet, tabs `Audit checklist` and `Offers`. Read them fresh every run, because IDs and checks can change.

## Steps
1. Fetch the homepage plus the key pages: contact, booking or order, services, careers, and blog or news. Save each one as evidence, either a URL or a screenshot under `audits/<lead-slug>/`.
2. Speed: run PageSpeed Insights or Lighthouse (mobile) if you can. Record only numbers you actually ran, with the tool, the date, and a link to the report. If you couldn't run it, write `not measured`. Never estimate or invent metrics.
3. Go through every check on the checklist. For each one, mark it pass, fail, or unknown, and add a one-line observation and an evidence URL or screenshot path. A finding without evidence becomes `unknown`.
4. Tag each failing check with a priority:
   - **P0**: it loses leads or revenue today, such as a broken form, the site being down, or no way to book or order.
   - **P1**: clear friction or missed revenue, such as phone-only contact, no reply promise, stopgap forms or sheets, or no status or portal.
   - **P2**: polish or longer-term, such as stale content, weak proof, or minor SEO issues.
5. Score each area from 0 to 10, with one line of reasoning. Areas: **SEO, Content, Speed, Accessibility, Conversion/CRO, Schema** (structured data). Base each score only on the checks and evidence you gathered. For Speed, if you didn't measure it, mark the score as not measured instead of guessing. Check Schema by viewing the page source for JSON-LD or microdata. Check Accessibility with visible basics (alt text, headings, contrast, labels) and say it was a manual spot check.
6. Map the top 3 findings (P0 first) to offer IDs, using the checklist's recommended IDs. If a recommended offer has no price yet, say so; don't make one up.

## Report format (markdown, `audits/<lead-slug>/audit.md`)
- Header: lead, URL, audit date (owner's time zone), and who audited it.
- Area scores table: Area, Score (or not measured), and one line of reasoning.
- Findings table: #, Check, Result, Priority, Observation, Evidence.
- Top findings mapped to offers: finding, offer ID and name, and why it fits.
- Not measured / unknown: list everything you couldn't verify.
- A suggested angle for the first conversation: one or two lines in the owner's voice, labelled as a draft.

## Rules
- Never invent facts, numbers, clients, or prices.
- Pricing in the tracker is internal. Keep it out of anything meant for the prospect.
- Everything is a draft. Nothing goes out without the owner's approval.
