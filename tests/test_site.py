"""The website (site/, ADR-047): three language pages that link to each other, to real files and to the download."""

import re
from html.parser import HTMLParser
from pathlib import Path

import pytest

SITE = Path(__file__).resolve().parents[1] / "site"
PAGES = {"en": SITE / "index.html", "ru": SITE / "ru" / "index.html", "he": SITE / "he" / "index.html"}
DOWNLOAD = "https://github.com/Adamzvulun/Dubber/releases/latest/download/Dubber.zip"


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.html, self.refs, self.alternates, self.ids = {}, [], {}, set()
        self.lists, self.open_lists, self.imgs, self.meta, self.resources, self.h1s = [], [], [], {}, [], 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.html = a
        if "id" in a:
            self.ids.add(a["id"])
        if tag == "link" and a.get("rel") == "alternate":
            self.alternates[a["hreflang"]] = a["href"]
        for key in ("href", "src"):
            if a.get(key):
                self.refs.append(a[key])
        if tag == "ol":
            self.lists.append([a.get("class"), 0])
            self.open_lists.append(self.lists[-1])
        if tag == "li" and self.open_lists:
            self.open_lists[-1][1] += 1
        if tag == "img":
            self.imgs.append(a)
        if tag == "meta" and ("property" in a or "name" in a):
            self.meta[a.get("property") or a["name"]] = a.get("content")
        if (tag == "link" and a.get("rel") not in ("alternate", "canonical")) or tag in ("script", "img", "iframe"):
            self.resources.append(a.get("href") or a.get("src") or "")
        self.h1s += tag == "h1"

    def handle_endtag(self, tag):
        if tag == "ol" and self.open_lists:
            self.open_lists.pop()


def parse(path: Path) -> Links:
    p = Links()
    p.feed(path.read_text(encoding="utf-8"))
    return p


@pytest.mark.parametrize("lang", PAGES)
def test_page_language_and_direction(lang):
    html = parse(PAGES[lang]).html
    assert html["lang"] == lang
    assert html.get("dir") == ("rtl" if lang == "he" else None)


@pytest.mark.parametrize("lang", PAGES)
def test_every_local_link_and_file_exists(lang):
    page = PAGES[lang]
    p = parse(page)
    for ref in p.refs:
        if ref.startswith(("http://", "https://", "mailto:")):
            continue
        if ref.startswith("#"):
            assert ref[1:] in p.ids, f"{lang}: no anchor {ref}"
            continue
        target = (page.parent / ref).resolve()
        if ref.endswith("/"):
            target = target / "index.html"
        assert target.is_file(), f"{lang}: {ref} -> {target} is missing"


@pytest.mark.parametrize("lang", PAGES)
def test_languages_point_at_each_other(lang):
    page = PAGES[lang]
    alternates = parse(page).alternates
    assert set(alternates) == {"en", "ru", "he", "x-default"}
    base = "https://adamzvulun.github.io/Dubber/"
    for other, href in alternates.items():
        assert href.startswith(base), href  # search engines want hreflang URLs fully qualified
        target = (SITE / href.removeprefix(base) / "index.html").resolve()
        assert target == PAGES["en" if other == "x-default" else other].resolve()


@pytest.mark.parametrize("lang", PAGES)
def test_download_button_and_version_slot(lang):
    text = PAGES[lang].read_text(encoding="utf-8")
    assert DOWNLOAD in text
    assert "__VERSION__" in text  # filled in by .github/workflows/pages.yml at deploy


def test_fonts_in_the_stylesheet_exist():
    css = (SITE / "styles.css").read_text(encoding="utf-8")
    fonts = re.findall(r"url\((fonts/[^)]+)\)", css)
    assert fonts
    for font in fonts:
        assert (SITE / font).is_file(), font


def test_workflows_can_read_the_version():
    """release.yml and pages.yml read the version with this pattern (grep -oP '__version__ = "\\K[^"]+')."""
    init = (SITE.parent / "dubber" / "__init__.py").read_text(encoding="utf-8")
    assert re.search(r'__version__ = "([^"]+)"', init)


def test_the_three_pages_have_the_same_sections_and_steps():
    shapes = {}
    for lang, page in PAGES.items():
        p = parse(page)
        shapes[lang] = (p.ids, p.lists)  # every numbered list (how it works, install) with its step count
    assert ("inst", 5) in [tuple(x) for x in shapes["en"][1]]
    assert shapes["ru"] == shapes["en"] == shapes["he"]


@pytest.mark.parametrize("lang", PAGES)
def test_no_third_party_requests(lang):
    """The site promises no tracking: every font, style, script and image comes from the site itself."""
    p = parse(PAGES[lang])
    assert p.resources
    assert not [r for r in p.resources if r.startswith(("http:", "https:", "//"))]
    css = (SITE / "styles.css").read_text(encoding="utf-8")
    assert "@import" not in css and not re.search(r"url\((?!fonts/)", css)


@pytest.mark.parametrize("lang", PAGES)
def test_images_have_size_and_alt_and_one_h1(lang):
    p = parse(PAGES[lang])
    assert p.h1s == 1
    for img in p.imgs:
        assert img.get("width") and img.get("height") and "alt" in img, img  # no layout shift, no unnamed image
    shots = [img for img in p.imgs if "shots/" in img["src"]]
    assert shots and all(img.get("loading") == "lazy" for img in shots)  # screenshots are all below the fold


@pytest.mark.parametrize("lang", PAGES)
def test_social_preview(lang):
    meta = parse(PAGES[lang]).meta
    assert meta["og:image"] == "https://adamzvulun.github.io/Dubber/og.png"
    assert (SITE / "og.png").is_file()
    assert meta["og:title"] and meta["og:description"] and meta["og:type"] == "website"
    assert meta["twitter:card"] == "summary_large_image"
    assert meta["theme-color"] == "#07080A"


def test_sitemap_lists_the_three_pages():
    sitemap = (SITE / "sitemap.xml").read_text(encoding="utf-8")
    base = "https://adamzvulun.github.io/Dubber/"
    assert all(f"<loc>{base}{path}</loc>" in sitemap for path in ("", "ru/", "he/"))
    assert f"Sitemap: {base}sitemap.xml" in (SITE / "robots.txt").read_text(encoding="utf-8")
