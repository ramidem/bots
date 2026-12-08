---
name: trace-feature
description: Use when asked to trace a feature across every layer it crosses (UI, server, API, database), or when a change touches auth, payments, permissions or someone else's data and needs verifying end-to-end rather than by unit test alone. Walks the real call path, then proves it against a throwaway copy of the backend.
---

# Trace a feature

Two phases. Do the first always; do the second whenever the feature touches auth, money, permissions, or another person's data.

## 1. Trace

Read the real code path, hop by hop, instead of assuming it. For each hop, name what runs and who is responsible for what: UI component → the call it makes → the server/API layer that receives it → the service or rule that decides → the database or provider underneath, and back. Write the chain down (a short numbered list is enough) before changing anything. This is also how you find where a rule is duplicated across layers, or missing from one of them.

## 2. Harden

Once the chain is clear, prove it holds up against the real thing, not a mock.

### Build an isolated throwaway backend
- A fresh instance (new project id / database, offset ports from the developer's own), never the real dev or production stack.
- Before any write, confirm the address you're hitting is the throwaway one, not the developer's.
- Tear it down when done, in a `finally`, even if a check fails or the script errors.
- Never clear a real mailbox, delete real rows, or otherwise touch anything that isn't yours for this run.

### Drive the real artifact
Build it for real (the production build, not dev/watch mode) and drive it like a client would: a headless browser over CDP for anything a person clicks, or direct HTTP calls for an API. Mocking the layer under test defeats the point.

### Work through a checklist, adapted to the feature
These are the recurring failure shapes, not a fixed list — add or drop categories for what the feature actually does:
- **Races on any counter or limiter.** Fire several requests at once against the same thing a single limit is supposed to cover (one account, one key, one resource). A check-then-act limiter (read the count, then separately write it) lets a burst through that a sequence of single requests would have stopped. This is the most common bug this phase finds.
- **Enumeration and info leaks.** Compare timing and wording between two paths that should look identical to an outsider (e.g. "wrong password" vs. "no such account"). They must match.
- **Tampered or stale credentials.** Garbage or expired tokens, cookies, or signatures must fail closed — a clear refusal, never a crash, a 500 that leaks detail, or quiet success.
- **Redirects and paths taken from a visitor.** Try the parameter with a second leading slash, a backslash, encoded control characters, and anything else a browser might silently normalize into a different host.
- **A gate enforced in only one place.** When something is supposed to be blocked (an unfinished second factor, a permission, a subscription tier), check whether every path to the protected thing is actually gated, not just the one path you expect people to use.
- **Trust boundaries between your own services.** When one internal service tells another "trust this header, this is who's asking," check whether an outside caller can set that header directly and be believed.

### Record it
- The checklist itself — what to check and why — is durable: keep it in a short checked-in file next to the feature (e.g. `SECURITY.md`), so the next person re-runs it instead of re-deriving it.
- What you actually found this run is not durable: it goes stale the moment the code changes again. Write dated findings to a separate, gitignored file (e.g. `FINDINGS.md`) so they don't rot in version control as if they were current.
