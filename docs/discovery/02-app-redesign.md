# Discovery 02 — The app in the website's look

Adam, 2026-12-01: "Rework the dubber app to look more like the website." The website (ADR-047, redesigned 2026-11-30
after Adam picked raycast.com as the reference) is dark only: near-black, Inter Tight + JetBrains Mono, a floating
header bar, white pill buttons, hairline-bordered panels, blue + coral ribbon art. The app (`dubber/web/`) still has
the look of the first site: navy dark or light by system setting, Onest + Unbounded from Google Fonts, filled blue
buttons, soft shadows.

## What the app has today (baseline screenshots of every view, stub server, dark, EN)

| View | Parts to restyle |
|------|------------------|
| Shell | top bar (wordmark, nav New video / Library / Settings, RU/EN switch), skip link, footer version, "What's new" card, phone bar |
| Home | hero (h1 + lead), dub form card (link field, Dub video button, file link, dub language select, Male/Female segmented control, two switches, translation line), job cards (running with 6-stage stepper + progress bar, done, error, cancelled, queued playlist), recent videos |
| Library | heading + count, search, video cards (thumbnail, duration, title, meta) |
| Watch | back link, player, subtitle switches, title + meta, delete, download buttons, transcript panel (time, line, original) |
| Settings | panels with badge (Claude key, glossary, site logins with 4 site tiles and a help disclosure, Original voice install with GPU line, phone, disk space tiles + clear cache), notes, inputs, selects, textarea |
| Other | confirm dialog, toasts/errors, empty and "Video not found" states, playlist question |

## Gap to the website

| | Website | App now | Change |
|---|---|---|---|
| Ground | `#07080A`, panels `#0E1014`, hairlines `#ffffff14` | `#0B111C`, surfaces `#121A28`, `#233047` lines, shadows | site tokens; borders instead of shadows |
| Theme | dark only | light or dark by system | dark only (as the site, Adam: "the site needs to be dark mode") |
| Type | Inter Tight 600 tight headings, JetBrains Mono for small technical text | Onest + Unbounded from Google | self-hosted Inter Tight + JetBrains Mono (timecodes, durations, sizes, version) |
| Buttons | white pill primary, ghost pill secondary | filled blue rounded rectangle | white pill primary, hairline pill secondary, blue only for links and state |
| Header | floating rounded bar, sticky | full-width bar with a bottom line | floating bar |
| Colour | blue + coral, mostly in the art | blue everywhere | blue for selection/progress, coral for "live" (the red dot) |
| Art | ribbon hero | none | a quiet static ribbon glow behind the home hero only (no animation: it's a tool) |

## Constraints found in the code

- **Labels stay.** Every UI string is in `i18n.js` and quoted by the README guides (RU/HE) and `docs/README.ru.md`:
  restyle only, no wording changes, so the guides stay true.
- **Fonts must be local and relative** (`dubber/web/fonts/`): the phone app is built from the same folder
  (`cloud/build.py` copies `dubber/web/`), and the page must work offline on the PC. Removing the Google Fonts link
  also stops sending the user's address to Google on every start.
- `styles.css` is cache-busted by `?v=__ASSETS__` (`tests/test_app.py` checks it); `@font-face` URLs need no buster
  (font files don't change).
- `app.js` builds job cards, library cards and dialogs in code (`el(...)` with class names): the restyle keeps those
  class names, or changes them in both places.
- The app UI is RU/EN only (no Hebrew), so no RTL work.
- Headless Chromium can't play H.264: screenshots of the watch page show the poster frame (fine).

## Pre-mortem (it failed — why?)

- A restyle broke a state nobody looked at (error card, cancelled job, playlist question, Claude key error, GPU
  "broken" state). → The QA task walks every state the stub server can produce (`tools/stub_server.py` env switches).
- Contrast dropped on the near-black (greys, disabled controls). → measure with axe + a contrast script, not by eye.
- Adam's father on Windows 11 sees a different font. → the fonts are self-hosted; Windows has Segoe UI as fallback.
- Phone mode looks wrong. → check `/p/<token>/` with `tools/phone_dev.mjs` at 390 px.

## Recommendation

One phase, 5 build items + QA, each its own PR into `dev` (ADR-048, PLAN Phase 3). Release (version bump, changelog
RU + EN) is a separate PR that waits for Adam.
