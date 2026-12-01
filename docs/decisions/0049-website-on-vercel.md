# ADR-049 — The website moves to Vercel, for the custom domain

- **Status:** Accepted (Adam, 2026-12-01)
- **Date:** 2026-12-01

## Context
The website (ADR-047) is on GitHub Pages at `adamzvulun.github.io/Dubber/`. Adam wants it on his own domain and chose
to host it on Vercel.

## Options considered
1. **GitHub Pages with a custom domain:** free and already set up; needs only a `site/CNAME` file and DNS records.
2. **Vercel (Hobby plan):** free. Its terms limit Hobby to "personal or non-commercial use"; Dubber is free and
   non-commercial. It gives a preview address for every branch (the staging site for `dev`) and simple domain setup.
3. **Cloudflare Pages:** free, similar to Vercel.

## Decision
**Vercel**, Adam's choice. `vercel.json` at the repository root makes the build reproducible from git: preset Other
(`framework: null`), no install, the build writes the version from `dubber/__init__.py` into `site/` (the same step as
`pages.yml`), and `site/` is what Vercel serves. The production branch is `main` (Project Settings → Environments →
Production → Branch Tracking); every other branch gets a preview deployment.

## Consequences
- Adam does the Vercel steps only he can: sign in with GitHub, import the repo, add the domain and set its DNS records.
- The domain is **ledubber.com** (live 2026-12-01); Vercel serves it at **www.ledubber.com** and redirects the bare domain there, so the pages name the www address. The canonical, hreflang and `og:` URLs, `sitemap.xml`,
  `robots.txt` and `tests/test_site.py` use it. `dev` is served at **dev.ledubber.com** (a branch domain in Vercel,
  behind Vercel's login as a preview).
- `.github/workflows/pages.yml` now only publishes a redirect page to the old `adamzvulun.github.io/Dubber/` address
  (run by hand), so old links land on the same page at ledubber.com.
- `vercel.json` is left out of `Dubber.zip` and the self-update download (`.gitattributes`).
- Lock-in is small: the site is plain static files; moving back to GitHub Pages is a `CNAME` file and DNS change.
