"""Build the six Markdown pages into a deployable, self-contained _site directory."""

from html import escape
from pathlib import Path
from urllib.parse import urlsplit
import shutil

from bs4 import BeautifulSoup
import markdown


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "_site"
PAGES = (
    ("index", "home", "Home"),
    ("director", "director", "Director"),
    ("members", "members", "Members"),
    ("publication", "publications", "Publication"),
    ("research", "research", "Research"),
    ("lecturenotes", "lectures", "Teaching&Learning"),
)


def render_content(source):
    """Use Markdown rules to separate content sections; arrange standalone images beside text."""
    soup = BeautifulSoup(
        markdown.markdown(source, extensions=["extra", "sane_lists"]), "html.parser"
    )
    for paragraph in list(soup.select("p")):
        previous = paragraph.find_previous_sibling()
        if paragraph.get_text() == "{: .section-divider}" and previous and previous.name == "hr":
            previous["class"] = ["section-divider"]
            paragraph.decompose()
    headings = soup.select("h1")
    if len(headings) != 1:
        raise ValueError("Each content file must have exactly one # page title.")
    title = headings[0].get_text()
    headings[0].extract()

    # Images resolve both in GitHub's Markdown editor and in the published root pages.
    for element in soup.select("[src], [href]"):
        for attr in ("src", "href"):
            value = element.get(attr, "")
            if value.startswith("../assets/"):
                element[attr] = value[3:]
    for image in soup.select("img"):
        image["loading"] = "lazy"
        image["decoding"] = "async"
    for paragraph in soup.select("p"):
        if paragraph.get_text().startswith("Dark red:") and paragraph.select_one(".domain"):
            paragraph["class"] = "publication-key"

    groups = [[]]
    for child in list(soup.contents):
        if getattr(child, "name", None) == "hr":
            groups.append([])
            if "section-divider" in child.get("class", []):
                groups[-1].append(child)
        else:
            groups[-1].append(child)

    sections = []
    for group in groups:
        section = BeautifulSoup("", "html.parser")
        for child in group:
            section.append(child)
        images = []
        # An image on its own line is a layout image. Inline linked images remain inline.
        for paragraph in list(section.select("p")):
            if paragraph.find("img") and not paragraph.get_text(strip=True):
                for image in list(paragraph.select("img")):
                    images.append(image.extract())
                paragraph.decompose()
        has_text = bool(section.get_text(strip=True))
        if not has_text and not images:
            continue
        if images and all("banner" in image.get("class", []) for image in images):
            sections.append('<figure class="director-banner">' + "".join(map(str, images)) + "</figure>")
            continue
        classes = "content-card"
        if has_text and images:
            classes += " with-images"
        elif images:
            classes += " image-section"
        text = f'<div class="section-copy">{section}</div>' if has_text else ""
        media = '<div class="source-images">' + "".join(map(str, images)) + "</div>" if images else ""
        sections.append(f'<section class="{classes}">{text}{media}</section>')
    return title, "\n".join(sections)


def render_page(route, label, title, content):
    navigation = "".join(
        f'<a href="{page}.html"' + (' aria-current="page"' if page == route else "")
        + f'>{escape(name)}</a>' for page, _, name in PAGES
    )
    return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="Computational Imaging &amp; Perception Lab at Gachon University — {escape(label)}">
  <title>{escape(label)} — Computational Imaging &amp; Perception Lab</title>
  <link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
  <script src="assets/theme.js"></script>
  <link rel="stylesheet" href="assets/style.css">
</head>
<body class="page-{route}">
  <a class="skip-link" href="#main">Skip to content</a>
  <header class="site-header"><div class="header-inner wrap">
    <a class="wordmark" href="index.html">Computational Imaging &amp; Perception Lab</a>
    <div class="header-tools">
      <nav aria-label="Main navigation">{navigation}</nav>
      <button id="theme-toggle" type="button" aria-label="Dark mode" aria-pressed="false" title="Switch to dark mode">
        <svg class="theme-moon" aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7"><path d="M20.5 13a8.5 8.5 0 0 1-9.5-9.5A8.5 8.5 0 1 0 20.5 13Z"/></svg>
        <svg class="theme-sun" aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7"><circle cx="12" cy="12" r="4"/><path d="M12 2v2m0 16v2M2 12h2m16 0h2M5 5l1.5 1.5m11 11L19 19M5 19l1.5-1.5m11-11L19 5"/></svg>
      </button>
    </div>
  </div></header>
  <main class="wrap" id="main" tabindex="-1">
    <div class="page-heading"><h1>{escape(title)}</h1></div>
    <div class="content-grid">{content}</div>
  </main>
  <footer class="site-footer wrap"><span>Computational Imaging &amp; Perception Lab · Gachon University</span></footer>
</body>
</html>
'''


def validate_page(html):
    """Fail deployment if a local image, stylesheet or page link is broken."""
    soup = BeautifulSoup(html, "html.parser")
    pages = {route + ".html" for route, _, _ in PAGES}
    for element in soup.select("[src], [href]"):
        value = element.get("src") or element.get("href")
        url = urlsplit(value)
        if url.scheme or url.netloc or value.startswith("#"):
            continue
        path = url.path
        if path not in pages and not (ROOT / path).is_file():
            raise ValueError(f"Missing local file: {value}")
    if not soup.select_one('nav a[aria-current="page"]'):
        raise ValueError("Page navigation has no active item.")


def build():
    # Render and validate before replacing the previous successful build.
    rendered = {}
    for route, filename, label in PAGES:
        title, content = render_content((ROOT / "content" / f"{filename}.md").read_text())
        html = render_page(route, label, title, content)
        validate_page(html)
        rendered[route] = html
    if OUTPUT.exists():
        shutil.rmtree(OUTPUT)
    OUTPUT.mkdir()
    shutil.copytree(ROOT / "assets", OUTPUT / "assets")
    (OUTPUT / ".nojekyll").touch()
    for route, html in rendered.items():
        (OUTPUT / f"{route}.html").write_text(html)
    print(f"Built {len(rendered)} Markdown pages in {OUTPUT}")


if __name__ == "__main__":
    build()
