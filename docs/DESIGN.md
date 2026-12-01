# Design — Dubber website

_Last updated: 2026-12-01 (the app in the website's look, ADR-048)_

## Brief
A modern, professional personal tool. The user is a Russian speaker who learns from foreign videos
(any spoken language; the dub defaults to Russian, 12 dub languages). The interface is Russian or English (RU/EN switch).
They are not a beginner with computers; the site should feel like a current, well-made product, not a simplified kiosk.
Primary jobs: (1) paste a link and get a dub, (2) watch and study dubbed videos, (3) download the files.

## Concept: a dubbing studio for learning
The memorable element is the **watch page**: the dubbed video next to a live, bilingual transcript.
The current line is highlighted as the video plays, every line shows the translation with the original under it
(right-to-left languages are right-aligned, original included),
and clicking a line jumps the video there. Everything else stays quiet and disciplined around it.

The one deliberate motion moment: a red "live" light (like a studio's on-air lamp) pulses while a dub is in progress.

## Tokens
Dark only, the website's palette (ADR-048, `dubber/web/styles.css`). Contrast measured on `#07080A` / `#0E1014` /
`#121419` (WCAG AA 4.5:1 for text).

| Token | Value | Use |
|---|---|---|
| `--bg` | `#07080A` | page, input fill |
| `--surface` | `#0E1014` | cards, panels (hairline border, no shadow) |
| `--surface-2` | `#121419` | tiles, hover |
| `--ink` | `#F4F5F7` | text |
| `--ink-2` | `#9A9FA8` | secondary text (≥ 6.9:1) |
| `--line` / `--line-2` | `#ffffff14` / `#ffffff22` | hairlines: panels / controls |
| `--accent` | `#6C8CFF` | links, focus, switches and segmented "on", progress (≥ 6.0:1) |
| `--accent-ink` | `#07080A` | text on `--accent` |
| `--accent-soft` | `#2F5BFF26` | current transcript line |
| `--live` | `#FF5A4E` | "dubbing now" lamp only |
| `--ok` / `--danger` / `--warn` | `#3DD68C` / `#FF6B6B` / `#F5B84A` | finished, errors and delete, warnings (≥ 6.6:1) |

Type: **Inter Tight** (UI, body, headings at 600 with tight tracking) and **JetBrains Mono** (`--mono`: durations,
timecodes, upload percent, the version), self-hosted in `dubber/web/fonts/` (SIL OFL), nothing from Google. Scale 12
(mono) / 13 / 14 / 15 / 16 / 17 (body) / 20 / 24 (watch title) / 28 / 30–46 (fluid hero) px. Buttons: primary a white
pill with near-black text, secondary a hairline pill, danger red text and hairline. Radius: controls 12 px, cards 16
px, pills 999 px.

## Components (as the website, `site/`)
- **Header:** a floating rounded bar (16 px radius, hairline, blurred near-black), sticky 12 px from the top, as wide
  as the content.
- **Home hero:** a quiet, static copy of the website's blue + coral ribbons behind the headline (one data-URI SVG in
  `--ribbons`, under a scrim, dimmed on phones). Decoration only: no animation, no other page has art.
- **Panels and cards:** `--surface` with a 1 px `--line` hairline, no shadows. Pictures (library thumbnails, the
  player) get an inset hairline edge; thumbnails brighten it on hover.
- **Badges** (Settings status): mono 12 px pills with a hairline; green tint and ring when on.
- **Notices** (warnings in Settings): a `--surface-2` panel with a hairline and a 2 px amber left edge.
- **Settings index** (wide screens, ≥ 1040 px): a sticky list of the panel headings right of the panels, on a hairline;
  a click scrolls to the panel and focuses its heading; the panel in view (or the one clicked) is marked.
- **Empty states:** a solid hairline panel with one line (and a link when there is a next step).
- **Mono** (`--mono`): timecodes, durations, stepper numbers, badges, the version in the footer.

## Layout
```
Header:  Дубляж (wordmark)                  Новое видео   Библиотека   [RU|EN]
Home:    H1 «Любое видео — на вашем языке» + one sentence
         [ link field ...................................... ][ Озвучить ]
         Язык озвучки [select: 12 languages, "Иврит — עברית"]   Голос [ Мужской | Женский ]
         (switch) Оригинальный звук фоном
         Job cards: running first, then the queue (compact, "Отменить" only), then finished.
           Running: status + lamp, elapsed time, bar, 6-step stepper, note, «Отменить».
           Error: red status with "!" badge, message in ink, «Попробовать снова» / «Скрыть».
         Library grid: 16:9 thumbnails, duration badge, title, dub language · date
Watch:   ‹ Назад в библиотеку
         [ video (2/3) ............ ][ transcript panel (1/3), "Показывать оригинал" ]
         title ................................ Удалить (quiet)
         meta: duration · language · voice · date
         Скачать: [Видео (.mp4)] [Субтитры (.srt)] [Текст перевода (.txt)] [Текст с оригиналом (.txt)]
Mobile:  single column; transcript below the video; header shows the logo mark only; selects full width.
```
Left-aligned text throughout; content max width 1120 px.

## Rules
- Sentence case everywhere; no all-caps labels, no decorative eyebrows, no arrows appended to buttons.
- Buttons say what happens: «Озвучить», «Отменить», «Удалить»; downloads are grouped under a «Скачать» label and
  named by what you get (format in brackets).
- Every UI string lives in `dubber/web/i18n.js` (RU + EN); server messages come as {ru, en}.
- Job cards are patched in place while polling (focus never jumps); stage changes are announced via a polite live
  region; the transcript is one tab stop (arrow keys move between lines).
- Errors say what went wrong and what to do, in the interface's voice.
- Visible keyboard focus, `prefers-reduced-motion` respected, always dark (ADR-048), works at 360 px width.
