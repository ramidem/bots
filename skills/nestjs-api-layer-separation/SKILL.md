---
name: NestJS API layer separation
description: Separate NestJS API layers by keeping controllers strictly for HTTP
  routing, moving business rules, validation, and database calls into
  [app].service.ts, and moving authentication checks into @UseGuards guards. Use
  when creating, refactoring, or reviewing NestJS endpoints, MCP endpoints, or
  API unit tests.
---

## Procedure

1. **Inspect the module's controller, service, and tests.** Identify any business logic, validation, database/ORM calls, or authentication checks (such as Bearer-token validation) currently living inside controller methods.
   - Rule: Do not put business logic, validation, or data access in controllers, because REST endpoints, MCP tools, and unit tests must be able to reuse them through `[app].service.ts`.

2. **Move business rules, validation, and DB calls to `[app].service.ts`.** Extract reusable logic from the controller into focused methods on the matching service, keeping parameter/return types explicit and shared across callers.
   - Rule: Keep controller methods as thin HTTP adapters that only parse route/body/query inputs, call a service method, and return the response, because thin controllers stay readable and easy to wire across transports.

3. **Move authentication checks into a NestJS guard.** Create or reuse a `CanActivate` guard (for example, `McpAuthGuard` for Bearer-token validation) and attach it with `@UseGuards(...)` at the controller or route level instead of checking headers inline in controller methods.
   - Rule: Do not duplicate token or auth checks inside controller handlers, because guards centralize access control and let you unit-test auth behavior independently from routing.

4. **Update and add Jest unit tests.** Add or update spec files for the guard, service, and controller inside the API app (`*.spec.ts`) so each layer is tested for its own responsibility (auth rejection/acceptance in the guard spec, business/validation/DB rules in the service spec, and thin wiring in the controller spec).
   - Rule: Test auth and business logic directly in their own specs rather than only through controller tests, because isolated tests catch regressions faster and mirror the layer boundaries.

5. **Run verification checks.** Run Jest tests, typecheck, and build for the API package before reporting back (do not commit, push, or deploy without the user's explicit approval).
   - Example: run the package's test, typecheck, and build scripts (e.g., `pnpm --filter <api-pkg> test`, `typecheck`, `build` or the repo's equivalent).

6. **Stage only the intended layer-separation files when asked.** Group changes cleanly (guard, controller, service, and their spec files) and leave unrelated modified files unstaged.

## How the user wants the result

- Report concisely what moved (e.g., logic to `[app].service.ts`, auth to `@UseGuards`), which spec files were added or updated, and the test/typecheck/build pass counts.
- Note any unstaged unrelated files or pre-commit check warnings instead of bypassing them.
- Wait for explicit user confirmation before committing, pushing, or deploying.

## How to check it

- Confirm every controller method only handles HTTP routing, input/output wiring, and decorator metadata.
- Confirm all business rules, validation, and database calls live in `[app].service.ts` and are reused by any other entry points (such as MCP tools).
- Confirm authentication checks (including Bearer-token validation) live in a guard applied via `@UseGuards(...)`.
- Confirm Jest tests, typecheck, and build all pass with zero errors.
