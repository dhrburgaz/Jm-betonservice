"""Independent preflight and optional public parity check for the static release."""
import argparse
from collections import Counter, deque
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
import json
from pathlib import Path
import re
from time import sleep, time
from urllib.parse import urljoin, urlsplit
from urllib.request import Request, urlopen
from urllib.robotparser import RobotFileParser
from xml.etree import ElementTree as ET

ORIGIN = "https://www.jmbetonservice.nl"
HOST = urlsplit(ORIGIN).netloc

class Page(HTMLParser):
    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.ids = Counter()
        self.canonical = []
        self.description = []
        self.robots = []
        self.title = ""
        self.headings = []
        self.main = False
        self.heading = False
        self.in_title = False
        self.script = False
        self.ld_text = None
        self.structured = []
        self.edges = []
        self.body_text = []
        self.feed(source)
        self.close()

    def handle_starttag(self, tag, args):
        a = dict(args)
        if a.get("id"):
            self.ids[a["id"]] += 1
        if tag == "main":
            self.main = True
        if tag in {"script", "style"}:
            self.script = True
        if tag == "script" and a.get("type") == "application/ld+json":
            self.ld_text = []
        if tag == "h1":
            self.heading = True
            self.headings.append("")
        if tag == "title":
            self.in_title = True
        if tag == "link" and "canonical" in a.get("rel", "").lower().split():
            self.canonical.append(a.get("href"))
        if tag == "meta":
            key = a.get("name", "").lower()
            if key == "description":
                self.description.append(a.get("content"))
            if key in {"robots", "googlebot"}:
                self.robots.append(a.get("content", ""))
        if self.main and tag == "a" and a.get("href"):
            self.edges.append(a["href"])

    def handle_endtag(self, tag):
        if tag == "main":
            self.main = False
        if tag == "script" and self.ld_text is not None:
            self.structured.append(json.loads("".join(self.ld_text)))
            self.ld_text = None
        if tag in {"script", "style"}:
            self.script = False
        if tag == "h1":
            self.heading = False
        if tag == "title":
            self.in_title = False

    def handle_data(self, data):
        if self.ld_text is not None:
            self.ld_text.append(data)
        if self.in_title:
            self.title += data
        if self.heading:
            self.headings[-1] += data
        if self.main and not self.script and data.strip():
            self.body_text.append(data)

    def signature(self):
        return self.title, self.description, self.canonical, self.headings, self.edges, self.body_text, self.structured

def sitemap(xml):
    parsed = ET.fromstring(xml)
    locs, images = {}, set()
    for entry in parsed.findall("{*}url"):
        loc = entry.findtext("{*}loc")
        assert loc and loc.startswith(ORIGIN + "/"), loc
        normalized = urlsplit(loc)
        assert not normalized.query and not normalized.fragment and loc.endswith("/"), loc
        assert normalized.path not in locs, loc
        locs[normalized.path] = loc
        images.update(x.findtext("{*}loc") for x in entry.findall("{*}image"))
    assert "/" in locs and "/voor-vve/" in locs, "Sitemap is missing the homepage or VvE page"
    assert len(images) >= 4, "Expected at least four sitemap images"
    return locs, images

def localfile(root, path):
    f = (root / path.lstrip("/")).resolve()
    assert f.is_relative_to(root), path
    return f / "index.html" if path.endswith("/") else f

def check_site(root, pages, images):
    robots = RobotFileParser()
    robots.parse((root / "robots.txt").read_text(encoding="utf-8").splitlines())
    parsed, edges = {}, {}
    for route, canonical in pages.items():
        page = parsed[route] = Page(localfile(root, route).read_text(encoding="utf-8"))
        assert robots.can_fetch("Googlebot", canonical), route
        assert len(page.headings) == len(page.description) == 1, route
        assert page.canonical == [canonical], route
        assert not any(re.search(r"\b(?:noindex|none)\b", rule, re.I) for rule in page.robots), route
        assert page.body_text, route
        edges[route] = {urlsplit(urljoin(canonical, e)).path for e in page.edges
                        if urlsplit(urljoin(canonical,e)).netloc == HOST} & pages.keys()
    # Navigation/footer are not proof that the lead journeys are discoverable.
    for source, target in [
        ("/", "/voor-vve/"), ("/", "/diensten/betonreparatie/"),
        ("/diensten/", "/diensten/epoxyvloeren/"), ("/diensten/", "/diensten/balkoncoatings/"),
        ("/diensten/", "/voor-vve/"), ("/voor-vve/", "/diensten/betonreparatie/"),
        ("/diensten/betonreparatie/", "/projecten/"), ("/projecten/", "/diensten/betonreparatie/"),
        ("/tips-advies/gietvloer-of-epoxyvloer/", "/diensten/epoxyvloeren/"),
    ]:
        assert target in edges[source], (source, target)
    reached, queue = {"/"}, deque(["/"])
    while queue:
        for path in edges[queue.popleft()] - reached:
            reached.add(path)
            queue.append(path)
    for route in ("/voor-vve/", "/diensten/", "/projecten/", "/diensten/betonreparatie/",
                  "/diensten/balkoncoatings/", "/diensten/epoxyvloeren/"):
        assert route in reached, route
    checked_anchors = 0
    for route, page in parsed.items():
        for href in page.edges:
            u = urlsplit(urljoin(pages[route], href))
            if u.netloc == HOST and u.path in pages and u.fragment:
                assert parsed[u.path].ids[u.fragment] == 1, (route, href)
                checked_anchors += 1
    for image in images:
        assert image and image.startswith(ORIGIN + "/"), image
        assert robots.can_fetch("Googlebot-Image", image), image
        assert localfile(root, urlsplit(image).path).read_bytes()[:3] == b"\xff\xd8\xff", image
    assert (root / "voor-vve/opnamekaart.txt").read_text(encoding="utf-8").startswith("JM Betonservice | Opnamekaart")
    print(f"Preflight passed: {len(parsed)} canonical pages, {checked_anchors} primary-content fragment links, "
          f"{len(images)} indexable JPEGs and VvE download.", flush=True)
    return parsed

def get(url):
    suffix = f"?release-check={int(time())}"
    req = Request(url + suffix, headers={"User-Agent": "JM-Betonservice-release-check/1.0", "Cache-Control": "no-cache"})
    with urlopen(req, timeout=10) as res:
        assert res.status == 200 and urlsplit(res.geturl())._replace(query="").geturl() == url, url
        assert not re.search(r"\b(?:noindex|none)\b", res.headers.get("X-Robots-Tag", ""), re.I), url
        return res.read()

def verify_public(root, expected, local_pages, image_urls):
    (remote_pages, remote_images) = sitemap(get(ORIGIN + "/sitemap.xml"))
    assert remote_pages == local_pages and remote_images == image_urls, "Live sitemap is not the expected version"
    robots = RobotFileParser()
    robots.parse(get(ORIGIN + "/robots.txt").decode().splitlines())
    def render(item):
        path, url = item
        live = Page(get(url).decode("utf-8"))
        assert robots.can_fetch("Googlebot", url), url
        assert not any(re.search(r"\b(?:noindex|none)\b", rule, re.I) for rule in live.robots), path
        assert live.signature() == expected[path].signature(), f"Public page differs from checked build: {path}"
    with ThreadPoolExecutor(max_workers=8) as pool:
        list(pool.map(render, local_pages.items()))
        for image in image_urls:
            assert robots.can_fetch("Googlebot-Image", image) and get(image)[:3] == b"\xff\xd8\xff", image
    assert get(ORIGIN + "/voor-vve/opnamekaart.txt") == (root / "voor-vve/opnamekaart.txt").read_bytes(), "Live VvE download differs"
    print(f"Public parity passed: all {len(local_pages)} pages, indexable images and download match the built release.")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("site", type=Path)
    parser.add_argument("--live", action="store_true")
    parser.add_argument("--attempts", type=int, default=13)
    parser.add_argument("--delay", type=int, default=20)
    args = parser.parse_args()
    root = args.site.resolve()
    pages, images = sitemap((root / "sitemap.xml").read_bytes())
    built = check_site(root, pages, images)
    if args.live:
        for attempt in range(1, args.attempts + 1):
            try:
                verify_public(root, built, pages, images)
                break
            except (OSError, ValueError, AssertionError, ET.ParseError) as error:
                print(f"Public verification {attempt}/{args.attempts}: {error}", flush=True)
                if attempt == args.attempts:
                    raise
                sleep(args.delay)

if __name__ == "__main__":
    main()
