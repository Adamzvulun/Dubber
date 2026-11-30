# 01 — A landing page to download Dubber

_2026-11-30. Status: options for Adam's pick. Nothing is built yet._

**Ask (Adam):** a website that people download Dubber from, instead of sending them to the GitHub repo.
**Audience:** Russian speakers (and Hebrew/English readers), most of them not developers, e.g. Adam's father. They
need to understand what Dubber does in a few seconds, trust it enough to download it, and get through an install that
contains frightening Windows warnings.

## Research (checked 2026-11-30)

| Question | Finding | Source |
|---|---|---|
| Hosting | **GitHub Pages**: free for a public repo, 1 GB site, soft 100 GB/month. Banned only as hosting for a business/SaaS; a free open-source download page is fine. Publishing from a branch allows only `/` or `/docs`; a GitHub Actions workflow can publish any folder (e.g. `site/`). Cloudflare Pages is the free alternative. | [limits](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits), [sources](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site), [Cloudflare](https://developers.cloudflare.com/pages/platform/limits/) |
| The download | Today: `archive/refs/heads/main.zip` (0.7 MB, no version, includes tests and docs). Better: a **GitHub Release** asset built by a workflow on each version, served at the stable `…/releases/latest/download/Dubber.zip`. The version is written into the page when it is deployed. Calling the GitHub API from the browser instead would be limited to 60 calls/hour per visitor IP and would send visitor IPs to GitHub. | [API limits](https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api) |
| Windows warnings | Explorer's "Extract all" copies the downloaded-file mark onto `Start Dubber.cmd`. Double-clicking it then shows "Open File – Security Warning" and/or SmartScreen "Windows protected your PC". Which of the two appears for a `.cmd` is **not verified**: the page should show both. "Unblock" in the ZIP's Properties removes the mark. 7-Zip doesn't copy it. **Windows 11 Smart App Control, if the user turned it on, blocks downloaded `.cmd` files outright.** | [E. Lawrence](https://textslashplain.com/2016/04/04/downloads-and-the-mark-of-the-web/), [Microsoft](https://support.microsoft.com/en-us/help/883260) |
| Code signing | Only for an `.exe`. SignPath Foundation: free for qualifying open-source projects. Azure Artifact Signing: about $9.99/month (**paid**), individuals only in the USA/Canada. Not needed for this page. | [SignPath](https://signpath.org/), [Azure](https://azure.microsoft.com/en-us/pricing/details/artifact-signing/) |
| Comparable pages | HandBrake: one big button with the version in its label ("Download HandBrake 1.11.2"), three reasons, screenshots, no video. OBS: "Supports Windows 10 and Windows 11" right by the download, a static image hero, a language selector in the footer. Buzz (an unsigned Whisper app) puts "More info → Run anyway" right in its install steps. Subtitle Edit: not checked (its page didn't load for the tool). | [handbrake.fr](https://handbrake.fr/), [obsproject.com](https://obsproject.com/), [Buzz](https://github.com/chidiwilliams/buzz) |
| Languages | One static HTML file per language (`/ru/`, `/en/`, `/he/` with `dir="rtl"`), `hreflang` links between them, shared CSS with logical properties. JavaScript-only translation is invisible to search engines and flashes the wrong language. Google's hreflang docs weren't fetched. | — |
| Legal wording | yt-dlp's and Seal's READMEs have only license and trademark lines, no personal-use disclaimer, so there's nothing to copy. Our own short line: personal use, respect the sites' rules, not affiliated with YouTube/TikTok/Instagram/Facebook, the «Оригинал» voice model is non-commercial (CC-BY-NC), and Edge voices send the text to Microsoft. **Adam should read it.** | [yt-dlp](https://github.com/yt-dlp/yt-dlp), [Seal](https://github.com/JunkFood02/Seal) |

## Options (mockups in [`docs/design/landing/`](../design/landing/), RU only; EN and HE come with the build)

All three share one structure: download button with version and "Windows 10 and 11", what you get, install steps
with the Windows dialogs, 12 languages, requirements, questions, footer. They differ in the hero and the mood.

### A — «Студия» (Studio): the app's own look
![A](../design/landing/a-studio-desktop.png)
- The app's tokens, fonts and logo ([DESIGN.md](../DESIGN.md)), light and dark mode. The hero is a replica of the
  watch page (the app's signature screen): the video with the dub's subtitle, the bilingual transcript with the
  current line lit, and the red "dubbing now" lamp.
- **For:** the page and the program look like one product; shows the result, not a promise. **Against:** the most
  "conventional" of the three; the hero is a drawing until we put a real screenshot in it.

### B — «Монтаж» (Timeline): an editing room
![B](../design/landing/b-timeline-desktop.png)
- Dark only. A huge headline «Чужая речь — вашим голосом» and a dubbing timeline as the hero. Its tracks are
  Original (English, French), Dub (Russian) and Subtitles, aligned phrase by phrase, with a red playhead crossing them.
- **For:** the most distinctive; shows the thing Dubber does best (the dub keeps the speaker's timing). **Against:** a
  video editor's picture means little to a non-technical viewer; dark-only; phrases get cut at phone width.

### C — «Инструкция» (Guide): the install is the page
![C](../design/landing/c-guide-desktop.png)
- A pale-blue left column with what it is, the download and four ticks; on the right, five big numbered steps with
  replicas of exactly what Windows shows (the download, "Extract all…", the SmartScreen screen with the two clicks
  marked, the black install window, the desktop icon).
- **For:** built for Adam's father; it attacks the main risk (people give up at the Windows warning). **Against:** it
  shows nothing of the program itself; it looks like a help page more than a product.

Phone screenshots: `*-mobile.png`; full pages: `*-desktop-full.png`. Open the `.html` files for the real thing.

## Pre-mortem (`the-fool`, mode "find the failure modes": it's three months later and the page failed — why?)
1. **People gave up at the install** (most likely). The dialog they saw wasn't the one on the page, or Smart App
   Control blocked the `.cmd` silently. → Show both dialogs, add a "Windows says it can't run this" help line (Unblock
   in Properties; Smart App Control), and keep this as the strongest part of the page (C's steps). Longer term: a
   signed `.exe` installer via SignPath (free for open source; a separate decision).
2. **The download button broke.** The release workflow failed, so `latest` pointed at nothing or an old ZIP. → The
   workflow runs only on a version bump in `main` and fails loudly; the deploy checks the link; README keeps a direct
   link as a fallback.
3. **Visitors didn't believe it.** A and B show invented lines. → The hero gets a real screenshot of Dubber (or a
   short muted clip) made from a video we're allowed to show — never frames of third-party films.
4. **The page drifted from the app** (old version, old steps, labels that no longer match). → The version is baked in
   at deploy; the `dubber-docs` checklist gets a line for the site; the install steps quote the same labels as the
   README guides.
5. **Takedown or reputation trouble.** youtube-dl was taken down from GitHub in 2020 over how it described downloading
   (reinstated a month later). → Describe Dubber as dubbing videos you watch, never as a YouTube downloader. Add a
   personal-use line and that it isn't affiliated with the sites.

## Recommendation
**A as the page, with C's install section in it.** A's hero answers "what is this?" with the app's own look, and
C's step-by-step install with the real dialogs answers the failure most likely to lose users. B is the boldest, but
it speaks to video editors rather than to the audience.

## Proposed decisions (for ADR-047 once Adam picks)
- Hosting: GitHub Pages, deployed by a workflow from `site/` on merges to `main`. Address
  `adamzvulun.github.io/Dubber/` (free). A custom domain is optional and costs about $10–15/year — Adam's call.
- Download: a "Release vX.Y.Z" GitHub Release with a lean `Dubber.zip`, built by a workflow when the version in
  `main` goes up. The self-update keeps reading `main` (ADR-024), so it's unchanged.
- Languages: `site/ru/`, `site/en/`, `site/he/` (RTL); the root picks by the browser's language. Fonts
  self-hosted, not from Google, so visitors' IPs don't go to Google.
- README: the download links point to the site; the guides stay where they are.

## Open questions (for Adam)
1. Which option (or the A + C mix)?
2. The address: `adamzvulun.github.io/Dubber/` for free, or a domain of your own (paid, about $10–15/year)?
3. Is the page's name «Дубляж видео» (as the desktop icon) or "Dubber"?
