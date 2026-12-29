---
name: react-next-best-practices
description: Use when writing, changing or reviewing React or Next.js code (components, state, Effects, forms, Server Components, data fetching, caching, Server Actions, performance, Next.js 16 upgrades). A short checklist.
---

# React and Next.js best practices

For Next.js 16 (App Router) and React 19. Researched 2026-12-17.

## Components and rendering

- Keep components and Hooks pure: no side effects during render.
- Never mutate props, state, or values already passed to a Hook or JSX.
- Render with JSX; never call a component as a function.
- Never define a component inside another component.
- Call Hooks only at the top level of a component or custom Hook, before any early return.
- Give list items stable keys, not the array index when the list can change.
- Use a ternary when `&&` could render `0` or `NaN`.
- Keep Strict Mode and `eslint-plugin-react-hooks` on; fix findings instead of disabling rules.
- One job per file. Past 300 lines, look for a second job and split it out.

## State

- Keep state as close to its use as possible; lift it only when shared.
- Derive values during render; do not store what you can compute.
- Store an id, not a copy of the selected object.
- Use `setX((previous) => ...)` when the next value depends on the previous one.
- Use `useState(() => ...)` for costly initial values.
- Reset state for a new record with `key={id}`, not an Effect.
- Put shareable view state (filter, tab, page) in the URL.

## Effects

- Use an Effect only to sync with something outside React.
- Put user-triggered logic in event handlers.
- Do not chain Effects that set state; compute it all in one handler.
- Do not use Effects to pass data up to a parent.
- Clean up subscriptions, timers, and requests.
- Guard manual fetches against races, or use the framework or query library.
- Read external stores with `useSyncExternalStore`.
- Use `useEffectEvent` for Effect logic that reads fresh values without re-running the Effect.
- Run one-time app setup at module level or behind a guard.

## Forms and React 19

- Use `useActionState` for a form's result and pending state.
- Use `useFormStatus` in a child of the form for its submit button.
- Use `useOptimistic` to show a change before the server confirms it.
- Pass `ref` as a normal prop; new code does not need `forwardRef`.
- Use `useTransition` or `useDeferredValue` to keep input responsive.
- Use `<Activity>` to hide UI while keeping its state.

## Server and Client Components

- Default to Server Components.
- Put `'use client'` as low in the tree as possible.
- Pass client components only the fields they use; all of it reaches the browser.
- Pass Server Components into client ones as `children`.
- Add `import 'server-only'` to modules that hold secrets or data access.
- Keep per-request data out of module-level variables on the server.

## Data fetching

- Fetch on the server where you can.
- Run independent requests with `Promise.all()`.
- Start requests early and `await` late.
- Do not call your own Route Handlers from Server Components; call the function.
- Dedupe per-request lookups with React `cache()`.
- Stream slow parts with `<Suspense>` or `loading.js`.
- Run non-blocking follow-up work, such as logging, in `after()`.

## Caching

- Decide for each read: cached, or fresh per request.
- Never cache one person's data under a key another person can hit.
- After a write, use `updateTag()` in a Server Action to show it at once.
- Use `revalidateTag(tag, 'max')` to refresh in the background; the one-argument form is deprecated.
- With `cacheComponents: true` only: cache with `'use cache'` plus `cacheLife()` and `cacheTag()`, and wrap per-request reads in `<Suspense>`.

## Security

- Treat every Server Action and Route Handler as a public endpoint.
- Check sign-in and record ownership inside each one; a page check does not cover them.
- Validate form data, `params`, `searchParams`, and headers on the server.
- Never trust a role or flag sent by the client.
- Return only what the UI needs, not raw database rows.
- Do not set cookies or change data during render.
- Rate-limit costly actions such as email and writes.
- Keep secrets out of `NEXT_PUBLIC_` variables and `.env*` files out of git.
- Set a Content Security Policy.
- Self-hosting on several servers: set `NEXT_SERVER_ACTIONS_ENCRYPTION_KEY`.

## Performance

- Measure on `next build` and `next start`, not the dev server.
- Import from the source file; avoid large barrel files.
- Load heavy, rarely seen parts with `next/dynamic`.
- Use `next/image`, `next/font`, `next/script`, and `<Link>`.
- Load third-party scripts after hydration.
- Use `Set` or `Map` for repeated lookups.
- Add `useMemo` or `useCallback` only for a measured cost or a stable dependency.
- React Compiler (`reactCompiler: true`, off by default) memoizes for you; test before removing manual memoization.
- Analyze the bundle and track Core Web Vitals.

## Errors and metadata

- Add `error.tsx` where a section can fail alone, plus `app/global-error.tsx`.
- Add `not-found.tsx` for missing records.
- Set titles and descriptions with the Metadata API; add sitemap and robots files.

## Next.js 16 changes

- `middleware.ts` is now `proxy.ts`, and runs on Node.js only.
- `await` `cookies()`, `headers()`, `draftMode()`, `params`, and `searchParams`.
- Run `next typegen` for `PageProps`, `LayoutProps`, and `RouteContext`.
- `next lint` is gone and `next build` no longer lints; run ESLint yourself.
- Turbopack is the default; a custom webpack config needs `--webpack`.
- Each parallel route slot needs a `default.js`.
- Use `images.remotePatterns`, not `images.domains`.

## Sources

- [Next.js production checklist](https://nextjs.org/docs/app/guides/production-checklist)
- [Next.js data security](https://nextjs.org/docs/app/guides/data-security)
- [Next.js caching](https://nextjs.org/docs/app/getting-started/caching)
- [Upgrading to Next.js 16](https://nextjs.org/docs/app/guides/upgrading/version-16)
- [You might not need an Effect](https://react.dev/learn/you-might-not-need-an-effect)
- [Rules of React](https://react.dev/reference/rules)
- [React Compiler](https://react.dev/learn/react-compiler/introduction)
- [React 19](https://react.dev/blog/2024/12/05/react-19) and [React 19.2](https://react.dev/blog/2025/10/01/react-19-2)
- [Vercel React best practices](https://github.com/vercel-labs/agent-skills/tree/main/skills/react-best-practices)
