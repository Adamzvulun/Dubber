# ADR-047 — A website to download Dubber: GitHub Pages, a release ZIP, English first

- **Status:** Accepted
- **Date:** 2026-11-30

## Context
People were sent to the GitHub repository to download Dubber. Adam asked for a real website instead. The research,
three designs and a pre-mortem are in [discovery 01](../discovery/01-landing-page.md).

## Options considered
1. Designs: A «Студия» (the app's look), B «Монтаж» (a dark editor timeline), C «Инструкция» (the install guide as the
   page).
2. Hosting: GitHub Pages, or Cloudflare Pages (both free).
3. The download: GitHub's source ZIP of `main`, or a GitHub Release asset with a stable "latest" address.

## Decision
- **Design A with C's install guide** (Adam); in 2026-11 replaced by a dark-only redesign Adam approved (near-black,
  blue and coral ribbons, real app screenshots of Tears of Steel, CC BY 3.0). The name on the page is **Dubber**. **English is the default page**
  (`site/index.html`); Russian (`site/ru/`) and Hebrew (`site/he/`, right to left) are one click away. There is no
  automatic redirect by browser language.
- **GitHub Pages**, deployed by `.github/workflows/pages.yml` from `main`'s `site/` after CI or a release finishes on
  `main` (`workflow_run`: Pages only lets the default branch `dev` deploy, and such a run counts as `dev`), with the version from
  `dubber/__init__.py` written into the pages. The address is `adamzvulun.github.io/Dubber/`; Adam will buy a domain
  later (the move needs a `site/CNAME` file and the absolute canonical, hreflang and og URLs updated).
- **Download:** `.github/workflows/release.yml` publishes GitHub Release `vX.Y.Z` with `Dubber.zip` (the repository at
  that commit minus `site/` and `docs/design/` (export-ignore), one top folder `Dubber/`) whenever `main` carries a version without a release. The button points at
  `…/releases/latest/download/Dubber.zip`. The PCs' self-update still reads `main` (ADR-024).
- Fonts are self-hosted (Inter Tight, JetBrains Mono, SIL OFL) so visitors' addresses don't go to Google; no cookies,
  no tracking (`tests/test_site.py` checks that no page loads anything from another site).
  The Hebrew page uses the system's Hebrew font (neither font has Hebrew letters).
- The install guide names both Windows prompts ("More info" → "Run anyway", or "Run") in five short steps, with a help
  box for Unblock and Smart App Control.

## Consequences
- Adam has to switch Pages on once (Settings → Pages → Source «GitHub Actions»); repo settings are closed to Claude.
- `site/sitemap.xml` and `site/robots.txt` hold the full address: change them with the domain (plus `site/CNAME`).
- The page must follow the app: `dubber-docs` has a line for it, and `tests/test_site.py` checks the links, languages,
  download address and version slot.
- Not verified: which of the two Windows prompts a `.cmd` from a ZIP gets; the Russian and Hebrew names of Smart App
  Control's settings. A signed installer (SignPath, free for open source) would remove the warnings; that is a separate
  decision.
- The hero is a drawing of the app's watch page, not a screenshot: it follows the theme and the language. A real
  screenshot can replace it once there's a video we may show.
