"""Offline regression fixtures for the final-export SEO checker."""
import importlib.util
import tempfile
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location("check_seo", Path(__file__).with_name("check-seo.py"))
seo = importlib.util.module_from_spec(spec)
spec.loader.exec_module(seo)


class SEOFixtures(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.urls = [seo.ORIGIN + "/", seo.ORIGIN + "/projecten/"]
        self.root.joinpath("sitemap.xml").write_text(
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
            + "".join(f"<url><loc>{url}</loc></url>" for url in self.urls)
            + "</urlset>", encoding="utf-8")
        self.root.joinpath("robots.txt").write_text(
            f"User-agent: *\nAllow: /\nSitemap: {seo.ORIGIN}/sitemap.xml\n", encoding="utf-8")
        self.page = self.root / "projecten" / "index.html"
        self.page.parent.mkdir()
        for i, path in enumerate([self.root / "index.html", self.page]):
            path.write_text(f'<html><head><title>Page {i}</title>'
                            f'<meta name="description" content="Unique description for fixture page {i}, long enough.">'
                            f'<link rel="canonical" href="{self.urls[i]}"></head>'
                            '<body><h1>Heading</h1></body></html>', encoding="utf-8")

    def mutate(self, old, new):
        self.page.write_text(self.page.read_text(encoding="utf-8").replace(old, new), encoding="utf-8")

    def test_valid(self):
        seo.verify(self.root)

    def test_wrong_canonical(self):
        self.mutate(self.urls[1], self.urls[0])
        with self.assertRaisesRegex(AssertionError, "canonical"):
            seo.verify(self.root)

    def test_duplicate_heading(self):
        self.mutate("</h1>", "</h1><h1>Duplicate</h1>")
        with self.assertRaisesRegex(AssertionError, "one H1"):
            seo.verify(self.root)

    def test_duplicate_title(self):
        self.mutate("Page 1", "Page 0")
        with self.assertRaisesRegex(AssertionError, "Duplicate title"):
            seo.verify(self.root)

    def test_missing_page(self):
        self.page.unlink()
        with self.assertRaisesRegex(AssertionError, "Missing page"):
            seo.verify(self.root)


if __name__ == "__main__":
    unittest.main()
