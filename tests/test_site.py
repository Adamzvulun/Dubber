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
    for other, href in alternates.items():
        target = (page.parent / href / "index.html").resolve()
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
        text = page.read_text(encoding="utf-8")
        steps = text[text.index('<ol class="steps">'):text.index("</ol>", text.index('<ol class="steps">'))]
        shapes[lang] = (parse(page).ids, steps.count('<div class="step">'))
    assert shapes["ru"] == shapes["en"] == shapes["he"]


def test_sitemap_lists_the_three_pages():
    sitemap = (SITE / "sitemap.xml").read_text(encoding="utf-8")
    base = "https://adamzvulun.github.io/Dubber/"
    assert all(f"<loc>{base}{path}</loc>" in sitemap for path in ("", "ru/", "he/"))
    assert f"Sitemap: {base}sitemap.xml" in (SITE / "robots.txt").read_text(encoding="utf-8")
