"""Validate final static export SEO without external services or dependencies."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
from urllib.robotparser import RobotFileParser
import re
from xml.etree import ElementTree as ET
import sys

ORIGIN = "https://www.jmbetonservice.nl"
NS = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}

class SEO(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.titles = []
        self.descriptions = []
        self.canonicals = []
        self.robots = []
        self.h1 = 0
        self.in_title = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "title":
            self.in_title = True
            self.titles.append("")
        elif tag == "h1":
            self.h1 += 1
        elif tag == "link" and "canonical" in a.get("rel", "").lower().split():
            self.canonicals.append(a.get("href", ""))
        elif tag == "meta":
            name = a.get("name", "").lower()
            if name == "description":
                self.descriptions.append(a.get("content", ""))
            elif name in ("robots", "googlebot"):
                self.robots.append(a.get("content", "").lower())

    def handle_data(self, data):
        if self.in_title:
            self.titles[-1] += data

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False

def verify(root):
    root = root.resolve()
    urls = [e.text for e in ET.parse(root / "sitemap.xml").findall("s:url/s:loc", NS)]
    assert urls and len(urls) == len(set(urls)), "Empty sitemap or duplicate URLs"
    assert ORIGIN + "/" in urls, "Homepage absent from sitemap"
    assert ORIGIN + "/projecten/" in urls, "Project gallery absent from sitemap"
    robots = (root / "robots.txt").read_text(encoding="utf-8")
    assert "Sitemap: " + ORIGIN + "/sitemap.xml" in robots, "Wrong sitemap reference"
    crawler = RobotFileParser()
    crawler.parse(robots.splitlines())
    titles, descriptions = set(), set()
    for url in urls:
        assert url and url.startswith(ORIGIN + "/"), f"Noncanonical origin: {url}"
        assert crawler.can_fetch("Googlebot", url), f"Googlebot blocked by robots.txt: {url}"
        u = urlsplit(url)
        assert not u.query and not u.fragment and u.path.endswith("/"), url
        page = (root / u.path.lstrip("/") / "index.html").resolve()
        assert page.is_relative_to(root) and page.is_file(), f"Missing page: {url}"
        assert u.path != "/bedankt/", "Thank-you page should not be indexed"
        p = SEO()
        p.feed(page.read_text(encoding="utf-8"))
        assert p.canonicals == [url], f"Wrong canonical: {url}"
        assert p.h1 == 1, f"Expected one H1: {url}"
        assert len(p.titles) == 1 and p.titles[0].strip(), f"Missing/duplicate title: {url}"
        assert len(p.descriptions) == 1 and len(p.descriptions[0].strip()) >= 40, f"Missing/short description: {url}"
        assert not any({"noindex", "none"} & set(re.split(r"[,\s]+", value.strip())) for value in p.robots), f"Noindex: {url}"
        title, desc = p.titles[0].strip(), p.descriptions[0].strip()
        assert title not in titles, f"Duplicate title: {url}"
        assert desc not in descriptions, f"Duplicate description: {url}"
        titles.add(title)
        descriptions.add(desc)
    print(f"SEO PASS: {len(urls)} sitemap pages, unique metadata, canonicals and headings")

if __name__ == "__main__":
    verify(Path(sys.argv[1] if len(sys.argv) > 1 else "_site"))
