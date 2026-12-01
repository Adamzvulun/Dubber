# ADR-048 — The app in the website's look

- **Status:** Accepted (Adam asked for it, 2026-12-01; details decided while Adam was away, see HANDOFF)
- **Date:** 2026-12-01

## Context

The website was redesigned dark, Raycast-style (ADR-047). The app's own pages (`dubber/web/`, also the phone app)
still use the old look: system light/dark, Onest + Unbounded loaded from Google Fonts, filled blue buttons. Adam asked
for the app to look like the website. Research: [discovery 02](../discovery/02-app-redesign.md).

## Options

1. Restyle `styles.css` to the website's tokens and components, keep the HTML structure, class names and every label.
2. Rebuild the front-end (new markup, new component set).
3. Share one stylesheet between `site/` and `dubber/web/`.

## Decision

Option 1. The app takes the website's design tokens (near-black `#07080A`, panels with hairline borders, Inter Tight
+ JetBrains Mono, white pill primary buttons, blue for selection and progress, coral for "live"), a floating header
bar, and a quiet static ribbon glow behind the home hero. Dark only. Fonts are self-hosted in `dubber/web/fonts/`
(SIL OFL), so the app no longer calls Google Fonts. Labels and structure stay, so the README guides stay true.
Option 2 is far more work and risk for the same look; option 3 couples two things that ship differently (the app
updates from `main` on the PCs, the site deploys from Pages) and the app has many more components.

## Consequences

- No light theme any more (reversible: the old light tokens are in git history, `styles.css` before Phase 3).
- No request to Google on app start; the page works fully offline on the PC.
- `docs/DESIGN.md` describes the new tokens and components.
- `tests/test_app.py` checks the page loads nothing from another site.
- The phone app (built from `dubber/web/`) gets the same look with no extra work.
