---
name: Native iOS and Android coding
description: Implements native iOS (Swift and SwiftUI) and Android (Kotlin and
  Jetpack Compose) work in the app monorepo, each in its platform's own
  idiom with short, shared-value files. Verifies with lint, typecheck, tests and
  builds, checks UI changes and speed fixes on the existing simulator, emulator
  or a connected device (never a throwaway one), then commits in
  platform-grouped commits. Use for any change under apps/ios or apps/android.
---

## Procedure

1. **Read the rules first.** Read the repo root AGENTS.md, the platform AGENTS.md, and docs/requirements.md. Follow them over habit. Why: they hold the project's agreed conventions and task list.

2. **Inspect before editing.** List the platform folder and find existing colors, resources, shared components and the API client with `git grep` or `rg`. Reuse them. Why: duplicates drift apart.

3. **Write each platform in its own idiom. Never port TypeScript shapes.**
   - iOS: Swift, SwiftUI views, `@Observable` or `ObservableObject` view models, `async/await` for networking, `Codable` models, protocols for dependencies.
   - Android: Kotlin (never Java), Jetpack Compose, `ViewModel` with `StateFlow`, coroutines and `Flow`, `data class` models, kotlinx.serialization or Moshi.
   - Why: platform tooling, reviewers and future agents expect native patterns.

4. **Start from each platform's default look and behavior.**
   - Use the built-in components first: system tabs, default badge and switch colors, and standard navigation.
   - On Android 12+, use Material You dynamic color (wallpaper-based) as the default color scheme.
   - Add a custom accent, color or pill styling only when the user asks for it.
   - When a custom style is requested, say which platform default it replaces. Do not argue for the custom style; let the user push back.
   - Animate state changes where they fit (tab switches, filtered lists, expanding groups), and respect the system reduced-motion setting. Why: motion makes state changes readable, and ignoring reduced motion harms users who need it.
   - Why: native feel is the goal, and custom styling that the user has not chosen makes each app less native.

5. **Split by responsibility.**
   - Views and composables only draw. Logic goes in the view model.
   - API access sits behind a protocol (Swift) or interface (Kotlin), so tests use a fake.
   - One main type per file.
   - Extract a subview or composable when a file nears about 150 lines. Refactor any file past 200 lines.
   - Why: short files keep diffs reviewable and tests focused.

6. **Keep one source of truth for shared values.** Put colors, spacing, strings and brand values in the platform's design or resources location once. Never repeat a hex value or literal across files. Why: one change then updates every screen.

7. **Handle image assets per platform.** Generate every required size for each platform from one source file. Set splash logo size in the launch configuration once. Remove a background only when asked. Why: each platform needs its own icon and splash sizes, and cached splash screens can show old sizes until the app restarts on device.
   - For a tab icon set, draw every icon on one shared grid and give all of them the same stroke width and the same bounding box in both apps.
   - Render each PNG, then measure its width, height and stroke width with PIL, run as `python3 -I` from a script directory outside the asset folder, before reporting.
   - If one icon must differ in proportion, name it in the report. Why: the owner checks size and weight across the whole set, and an icon a few pixels off reads as a different style.

8. **Find the real task names before running checks.** Read package.json scripts, the Gradle task list (`./gradlew tasks`) and the Xcode schemes (`xcodebuild -list`). Why: task names differ between repos.

9. **Verify each platform.**
   - iOS: run the repo's Swift lint or format check if configured, then `xcodebuild -scheme <scheme> -destination 'platform=iOS Simulator,name=<device>' build test` for unit tests.
     - If a test fails on main-actor isolation while reading a shared setting, mark that setting `nonisolated` in its declaration, then re-run the tests and see them pass before reporting. Keep this to immutable `Sendable` values and do not use `nonisolated(unsafe)`, which only silences the check.
   - Android: run `./gradlew ktlintCheck` (or the repo's lint task), `./gradlew test`, then `./gradlew assembleDebug`.
   - Repo-wide, run the lint, typecheck and test scripts, and a Prettier check on changed non-native files. Why: the whole monorepo must stay green, not just the platform you changed.
   - Unit tests are not UI checks. Never use them as proof that a screen works.

10. **Check UI changes on the existing simulator, emulator or a connected device, never a throwaway one.**
   - Find the device first. iOS: `xcrun simctl list devices booted` and `xcrun devicectl list devices`. Android: `adb devices -l`. Use the simulators and emulators that already exist. Why: they hold the app's usual data and setup, while a freshly created one does not.
   - Never create a new simulator or emulator for a check. If none exists or boots, report the check as blocked and leave the item open in docs/requirements.md.
   - Android: define a shell function `adbe` that runs adb with the connected device's serial, and call only `adbe`. Why: an empty serial variable makes adb fail with "-s requires an argument".
   - Use a temp directory outside the repo for recordings and images, and clear old files first with `rm -f`. Why: stale frames from earlier runs mix into new results, and the repo's git status stays clean.
   - Record the screen on the device before the taps, and let the recording start before any change is made. Android: `adbe shell screenrecord --time-limit 8 /sdcard/run.mp4` in the background, then `adbe pull` the file after it ends. Why: a recording started late misses the change.
   - Drive the taps with `adbe shell input tap X Y`, or by hand on the device, with `sleep` between steps so each state stays on screen long enough to capture.
   - Wait a moment after the recording ends before reading the file. Why: reading early gives a truncated or missing file.
   - Find the time range with `ffprobe -v error -show_entries format=duration -of csv=p=0 run.mp4`. Why: timestamps let you target one moment.
   - Make a contact sheet of changes only: `ffmpeg -v error -y -i run.mp4 -vf "mpdecimate,scale=216:-1,tile=8x4" -fps_mode vfr -frames:v 1 sheet.png`. Why: mpdecimate drops duplicate idle frames, so the sheet shows only what changed.
   - Sample evenly with `fps=1.5,scale=270:-1,tile=6x6`. Target a moment with `select='between(t,a,b)'` plus `-fps_mode vfr`. Zoom on a small element with `crop=iw:ih*0.09:0:ih*0.12` and scale the crop up before reading it. Why: zoomed crops show small UI such as pills and edges that a full frame hides.
   - Quote every glob: `ffmpeg -pattern_type glob -i 'frame*.png' ...`. Why: zsh aborts the whole command when an unquoted pattern matches nothing.
   - Open the resulting PNG and confirm it shows the change. Why: a command can exit cleanly and still produce a wrong or empty image.
   - Haptics and vibration are only checked on a real device, and only if it is in the test. Mark them untested otherwise. Why: a capture proves the visuals, not the feedback.

11. **Measure speed fixes on the simulator.** Use this for any change that claims faster launch, screen opens or scrolling.
   - Launch the app with the flag that skips the welcome screen, for example `xcrun simctl launch $U <bundle-id> -hasSeenWelcome YES`, so the screen under test opens right away. Why: the welcome screen adds time that is not part of the measurement.
   - Terminate the app before each run, then launch it fresh. Why: a warm process hides launch cost and cached state skews results.
   - Repeat each measurement at least five times and report the worst and typical values. Why: one run is noise.
   - Record three numbers per run: launch time, time until the screen under test is open, and scroll freezes (main-thread stalls above 100 ms). Why: these show whether the user feels the fix, and passing tests do not.
   - Capture the baseline before the fix, then the same numbers after, on the same device and data, with the same scroll steps. Why: an after-number alone has nothing to compare against.
   - Any timing instrument you add is temporary. Remove it, then rebuild the clean app before the final run. Why: instruments in the code change the timings and leak into the repo.
   - If you seed test data, restore the app's original data afterward. Why: the owner's usual setup must survive the check.

12. **Use scripted edits carefully.** When a Python or shell script edits files, assert the expected match count before writing, then re-read the file to confirm. Why: a replace that matches nothing looks like success and leaves the work undone.

13. **Check the wording in docs.** After removing or renaming text in docs, run a whole-word search across all docs and AGENTS files for the old wording. Why: stale phrases survive in other files.

14. **Handle local servers with care.** Before starting or stopping a server, find which process holds the port. Stop only processes you started. Then start the server and confirm with a request. Why: stopping an unknown process can kill the owner's running work.

15. **Commit only when the user says so.** Group commits in two levels only: platform first (apps/ios, apps/android, apps/web, apps/api and so on), then one logical change per commit inside it. Follow the repo's commitlint config (read the config file first). Never push without the user's yes. Why: reviewable history and the repo's commit lint.

16. **Record the commit rule for future agents.** When commit grouping is set or changed, write it into AGENTS.md. Why: later agents must follow the same rule.

## Decision points

- **Missing inputs** (Firebase config files, bundle or app IDs, signing details): do not invent them. Record each as a blocker in docs/requirements.md and ask the user once.
- **No existing simulator, emulator or device ready**: do not create one. Mark the UI check blocked, keep the item open, and say what is needed.
- **Behavior you cannot run** (real sign-in, device-only flows, haptics): mark it as untested in the report. Do not describe it as working.
- **Risky or hard-to-undo change** (deleting data, rewriting history, changing signing): stop and ask the user first.
- **Custom style request** (accent color, custom pills, non-default switches or badges): apply it as asked, state the platform default it replaces, and keep it limited to the parts the user named.

## How the user wants the result

- Implemented, not explained. the user asked for the work done, so do not walk through each Swift or Kotlin piece.
- Native platform defaults unless the user pushes back.
- Idiomatic Swift and Kotlin, following best practices, short files, no copy-paste.
- UI results come from a running app. Name the simulator, emulator or device used in the report.
- Speed claims come with before and after numbers from fresh launches (step 11), not from a single run.
- Plain, warm and short report: what changed, which checks passed, which did not run or are blocked, commit status, and one open question if any.
- Nothing committed or pushed until the user says so.

## Checks before reporting

- All relevant checks in step 9 pass, or the report names each one that did not run.
- Each UI change is confirmed by a captured frame from the running app (step 10), or is listed as blocked and its item stays open.
- Each speed fix shows baseline and after numbers from repeated fresh launches (step 11).
- No file is past 200 lines (`wc -l`), and no block is duplicated.
- `git status` shows only the intended files.
- Docs contain no leftover wording from the change.
- Each platform uses its default components and colors, except where the user asked for a custom style.
- Blockers and untested flows are listed, not hidden.
