---
name: n8n Google Sheets workflows
description: Builds n8n workflows that read from and write to Google Sheets,
  including Code nodes that parse URLs, and sets up Google Sheets and API-key
  HTTP credentials. Use when wiring a sheet-driven n8n workflow, adding a Google
  or API-key credential, or writing a Code node that handles URLs.
---

## Procedure

1. **Fix the sheet contract first.**
   - Name the input tab (for example `Leads`) and write its header row exactly, for example `name,city,url`.
   - Name the output tab (for example `Audits`). Put the full header in cell A1 as one comma-separated string, then use Data > Split text to columns.
   - Why: n8n maps columns by header name, so a mismatch silently writes blanks.

2. **Build the workflow in this order:** Google Sheets trigger, then dedupe, then checks, then Google Sheets write.
   - Give each node exactly one job (reading sheet rows, calling an API, computing a score, or writing a result) and name the node for that job.
   - If a node does two jobs, split it into two nodes before testing.
   - Why: a node with two jobs fails in ways you cannot isolate.
   - Set the trigger to poll on a schedule (hourly unless told otherwise) and to watch the input tab only.
   - Dedupe by `url` against rows already in the output tab, not only within the current batch.
   - Why: rows arriving in different runs would otherwise be duplicated.
   - Write to the output tab with the url as the match key, so a rerun updates the row instead of appending.
   - Keep a rule for missing values: write an explicit marker such as `no website`, do not skip the row.
   - Why: skipped rows hide leads that matter.
   - **Code nodes that parse URLs:** the n8n Code node sandbox has no `URL` global, so `new URL(...)` throws. At the top of the code, before any URL use, define a small `URL` shim. It must trim the input, strip any `#fragment`, resolve relative input against a base, and handle protocol-relative input (`//host/path`) by taking the base's protocol.
   - Why: the sandbox fails at runtime, not at save time, so the error appears only when the node runs on real rows.

3. **Connect Google credentials per node.**
   - Create a separate Google Sheets credential for the trigger and another for the write node, even with the same account.
   - Why: n8n stores the trigger and the write node as different credential types, so one credential cannot serve both.
   - Reuse the same OAuth Client ID and Client Secret from the Google Cloud project's Credentials page in each new credential.
   - Click Sign in with Google in each one. No new project or key is needed for this.

4. **Add an API key to an HTTP Request node.**
   - Set Generic Auth Type to Query Auth.
   - Create a new credential with the parameter name (for example `key`) and the key value.
   - Why: Query Auth sends the key as a query parameter with no custom template to maintain.
   - Enter the key only in n8n. Never paste it into chat, files, or the workflow JSON.

5. **Restrict the Google Cloud API key.**
   - Under API restrictions, select only the one API the node calls (for example PageSpeed Insights API). Enable it in the project first if it is not listed.
   - Under application restrictions, choose None.
   - Why: website or IP restrictions block calls from n8n's server, and an IP restriction breaks when the network IP changes.

6. **Check the data terms before writing third-party results to a sheet.**
   - Read the provider's storage terms. Many APIs allow lookups but forbid saving names, phones, or websites.
   - If storage is restricted, save only the identifiers the terms allow, such as a place id, and state the limit to the user.
   - Set a daily quota cap on paid APIs to bound cost.

7. **Test with fake data, then publish.**
   - Keep the workflow unpublished and as a draft until it is tested and the user approves.
   - Run each Code node on fake input before publishing. Include an absolute URL, a relative URL, a protocol-relative URL, a URL with a fragment, and an empty value.
   - Why: a Code node that passes on clean input can still fail on the malformed or relative values real sheets contain.
   - Add one test row to the input tab and confirm one matching output row appears with every column filled or marked.
   - Publish only after the user approves the result.

## Decision points

- If a credential is missing or shows not connected, stop and report it. Do not assume the step works.
- If the provider's storage terms forbid the planned save, propose an allowed alternative before building.
- If the user asks for a change to a rule they set earlier, confirm it before changing the workflow.

## How to report and check

- Confirm that each sheet header matches the workflow's column names exactly.
- Confirm that each node has one job and a name that describes that job.
- Confirm that each Google credential shows connected and that the API key credential is set.
- Confirm that each Code node ran on the fake inputs from step 7 without errors.
- Confirm that the test row produced one output row, with no duplicate on rerun.
- Check that no key, token, or secret appears in the workflow export or the reply.
- Report what is not yet done as unknown or pending, not as complete. Keep the summary short and plain.
