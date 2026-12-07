from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from bs4 import BeautifulSoup

from scripts import build_site


class MarkdownBuildTests(unittest.TestCase):
    def test_explicit_divider_is_visible_before_the_next_heading(self):
        _, html = build_site.render_content("# Members\n\nCurrent\n\n---\n{: .section-divider}\n\n## Former Members")
        soup = BeautifulSoup(html, "html.parser")
        self.assertEqual(soup.select_one("h2").find_previous_sibling().name, "hr")
        self.assertEqual(len(soup.select("hr.section-divider")), 1)
        self.assertNotIn("{: .section-divider}", soup.get_text())

    def test_markdown_rule_inside_code_does_not_split_a_section(self):
        title, html = build_site.render_content("# Notes\n\n```text\n---\n```\n\n---\n\nNext section")
        soup = BeautifulSoup(html, "html.parser")
        self.assertEqual(title, "Notes")
        self.assertEqual(len(soup.select("section")), 2)
        self.assertEqual(soup.select_one("code").get_text().strip(), "---")

    def test_markdown_images_work_in_github_and_beside_text_on_the_site(self):
        _, html = build_site.render_content(
            "# Members\n\n## 구자경\n\n[Profile](https://example.com/?a=1&b=2)\n\n"
            "![Portrait](../assets/images/portrait.png)"
        )
        soup = BeautifulSoup(html, "html.parser")
        self.assertEqual(soup.select_one(".with-images img")["src"], "assets/images/portrait.png")
        self.assertEqual(soup.select_one("a")["href"], "https://example.com/?a=1&b=2")
        self.assertIn("구자경", soup.get_text())

    def test_each_markdown_page_requires_exactly_one_title(self):
        for text in ("No title", "# First\n\n# Second"):
            with self.subTest(text=text), self.assertRaises(ValueError):
                build_site.render_content(text)

    def test_color_legend_does_not_change_publication_text_size(self):
        _, html = build_site.render_content(
            '# Publications\n\n<span class="method">Dark red: methods</span> '
            '<span class="domain">Blue: domains</span>\n\n'
            '- A paper with <span class="method">a method</span> and <span class="domain">a domain</span>.'
        )
        soup = BeautifulSoup(html, "html.parser")
        self.assertEqual(len(soup.select(".publication-key")), 1)
        self.assertFalse(soup.select("li .publication-key"))

    def test_broken_image_does_not_replace_the_last_successful_build(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "content").mkdir()
            (root / "content/home.md").write_text("# Home\n\n![Missing](../assets/missing.png)")
            output = root / "_site"
            output.mkdir()
            (output / "index.html").write_text("Previous successful build")
            with patch.object(build_site, "ROOT", root), patch.object(build_site, "OUTPUT", output), patch.object(
                build_site, "PAGES", (("index", "home", "Home"),)
            ):
                with self.assertRaisesRegex(ValueError, "Missing local file"):
                    build_site.build()
            self.assertEqual((output / "index.html").read_text(), "Previous successful build")


if __name__ == "__main__":
    unittest.main()
