# Landing page: what to add, and how not to look "vibecoded"

Research for the website redesign (ADR-047 site, Adam 2026-11-30: "looks extremely vibecoded and bare").
Sources are linked; items marked *unverified* are reasoning, not sourced.

## 1. What reads as AI-generated

Sources: [Fountain Institute](https://www.thefountaininstitute.com/blog/signs-vibe-coded-ui),
[MindStudio](https://www.mindstudio.ai/blog/avoid-vibecoded-landing-pages), an
[HN thread](https://news.ycombinator.com/item?id=49290499) (snippet). No single tell is proof; the cluster is.

- The formula hero: big headline, a subhead that restates it, one button, a fake product box with a glow.
- A 3–4 item "title + one sentence" grid, every block in its own card, the same rhythm in every section.
- Purple/indigo or blue gradients and aurora/glow backgrounds; one safe sans everywhere; emoji as icons.
- Mockups instead of the real product; vague value props; no specific numbers or names.

**Fixes the sources give:** real screenshots and specific claims; one dominant color + one accent + neutrals; depth from
type and contrast, not glow; whitespace instead of cards; copy in the audience's own words; vary the section layouts.

## 2. Our site against that list (desktop screenshot, 2026-11-30)

| Tell | Our site |
|------|----------|
| Fake product box | Hero "player" is a dark gradient box with placeholder lines: nothing real is shown or playable. |
| Formula hero | Headline left, mockup right, one blue button. |
| Uniform card grid | "What you get" = 4 equal boxes of title + sentence + file-type pill. |
| One-note palette | One blue on grey; blue gradient on the desktop-icon replica. |
| Same rhythm | Every section: H2, grey line, content, grey rule. |
| Weight in the wrong place | The install guide is ~half the page; the reason to download is one sentence. |
| Flat lists | 12 languages as a dotted line of text. |

The fonts (Onest + Unbounded) are not the generic tell; keep or replace for character, not because they are "AI".

## 3. How comparable download pages are built (fetched pages)

- **OBS** ([obsproject.com](https://obsproject.com/)): OS download in the hero, "Supports Windows 10 and 11" under it,
  then six feature blocks each with a **real screenshot**; open source, contributors.
- **HandBrake** ([handbrake.fr](https://handbrake.fr/)): one-line hero, three reasons, big versioned download, 3 real
  screenshots. Very short and still credible.
- **Obsidian** ([obsidian.md](https://obsidian.md/)): real product shot with **themed sample content**, a privacy
  claim with teeth ("not even us"), no fake testimonials.
- **Raycast** ([raycast.com](https://www.raycast.com/)): download + requirement note, specific proof ("99.8%
  crash-free"), the CTA repeated at the end.
- **HeyGen Translate** / **ElevenLabs Dubbing** ([1](https://www.heygen.com/translate),
  [2](https://elevenlabs.io/dubbing)): upload box, logos, 3 steps, FAQ, pricing. **Neither lets you hear a
  before/after on the page** — a playable one is where Dubber can stand out.

## 4. What the page needs

**Must have:**
1. **A playable before/after**: the same clip, original vs Russian dub (and a language toggle), with the real
   subtitles. This is the product's proof; nothing else replaces it.
2. **Real screenshots of the real app** (home, progress, the watch page with the transcript), taken from
   `tools/stub_server.py` with the demo clip, in the visitor's language.
3. How it works in 3 steps (paste link → wait → watch), each with a real screenshot.
4. Supported sites and the 12 languages, shown as something visual (e.g. each language as a short audio sample).
5. Privacy/local claim, specific: videos and dubs stay on your PC; no account; no tracking.
6. Download with version + Windows 10/11 under it, repeated at the end; system requirements; FAQ.
7. Install guide kept, but moved below the pitch or to its own page (`/install`), linked from the button area.

**Nice to have:** "What's new" from `dubber/changelog.json`; GitHub link (repo is public); a fair comparison with paid
tools (price, privacy, local). **Never:** fake testimonials, invented user counts, logos of sites we don't partner with.

## 5. Craft that makes it look made by a person

- [Practical Typography](https://practicaltypography.com/summary-of-key-rules.html): body 15–25 px, 45–90 characters
  per line, line spacing 120–145%, a professional typeface over system defaults. Hebrew needs a matched face too
  (today it falls back to system fonts).
- *Unverified craft rules:* one idea per section with its own layout; a visual motif tied to the product (sound
  waves, subtitle lines, two-track timeline); real imagery over illustration; precise hover/focus states and motion
  that respects `prefers-reduced-motion`; copy with a voice ("Watch it in Russian tonight", not "Seamless AI dubbing").

## 6. Demo material we may legally show

- Third-party YouTube videos are all-rights-reserved by default ([YouTube licenses](https://support.google.com/youtube/answer/2797468));
  a dub is a derivative work. Don't use them.
- **Tears of Steel** (Blender Foundation, 2012, 12 min, English dialogue): **CC BY 3.0**, checked on Wikimedia
  Commons ([file](https://commons.wikimedia.org/wiki/File:Tears_of_Steel_1080p.webm),
  [license](https://creativecommons.org/licenses/by/3.0/)). Attribution: "Tears of Steel © Blender Foundation |
  mango.blender.org, CC BY 3.0, dubbed by Dubber" with a note that it was changed. Recommended source.
- Also usable: Sintel (CC BY 3.0, checked on Commons, little dialogue); NASA media (credit NASA, no endorsement);
  Adam's own recordings.

## Recommendations

1. Build the hero around a real, playable before/after of a Tears of Steel clip.
2. Replace every mockup with real screenshots of the app.
3. Pick one art direction with a product motif; vary section layouts; drop the card grid and gradients.
4. Move the install guide below the pitch (or to `/install`); keep its content.
5. Add a Hebrew webfont, "What's new", a GitHub link and a closing download block. (The closing block was removed 2026-12-01, see the end of this file.)

## Adam's decisions (2026-11-30)

- No live demo/player on the site. Dark mode only.
- Previews A Cinema, B Editorial, C Studio (real dub + screenshots) were all rejected.
- Reference picked: **raycast.com**. Its recipe, measured on the live page: near-black `#07080A`, white text, Inter
  600 at 64 px headline; one bold abstract color graphic in the hero with a centered short headline, a white pill
  "Download" button and a tiny mono note under it; a small floating header bar; sections open with a white bold line +
  a grey line; the product shown as real dark app windows with the hero color reflecting on them; bento panels with
  hairline borders. Dubber follows the recipe in its own identity (logo blue + coral, its own hero art), with the
  app's dark-theme screenshots.

## Adam's changes (2026-12-01)

- The closing download block ("Watch it in your language tonight") is removed: it repeated the hero. The header keeps
  a Download button on every scroll position.
- One section rhythm: 120 px between every section (88 px on phones), the hero included.
- Supported sites are shown under the hero as a "Works with" strip: **the names as text, no logos**. Checked
  2026-12-01: YouTube asks that every use of its logo be approved through its brand form, and allows "works with
  YouTube" in plain text ([branding guidelines](https://developers.google.com/youtube/branding),
  [brand resources](https://www.youtube.com/howyoutubeworks/resources/brand-resources/)); Instagram's logo needs a
  request with a mockup ([Instagram brand](https://www.meta.com/en-gb/brand/resources/instagram/instagram-brand/));
  TikTok's policy bars third-party brand use without authorization
  ([TikTok for Developers](https://developers.tiktok.com/doc/getting-started-design-guidelines)); Meta approves only
  logos from its own brand site and asks partners to get permission
  ([Facebook logo](https://www.meta.com/he-il/brand/resources/facebook/logo/)). Download tools keep their site lists as
  text: cobalt as a table in its README ([cobalt](https://github.com/imputnet/cobalt)), Downie in the app
  ([Downie blog](https://blog.charliemonroe.net/downie-and-supported-sites/)). Real logos would need those approvals
  (Adam's call).

### Logos in "Works with" (2026-12-01)

Adam chose real logos over names alone. The glyphs come from [Simple Icons](https://simpleicons.org) 16.39.0 (CC0), drawn in one color and inlined as SVG symbols, so the page still makes no third-party requests. Each brand's guidelines (linked in Simple Icons' data) allow its plain one-color icon. The footer says the names and logos are their owners' trademarks and that Dubber is not affiliated. The brand names stay as text next to each glyph, for screen readers and recognition.
