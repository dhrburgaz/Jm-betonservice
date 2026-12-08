"""Cross-check parity against the built release and known bad responses without HTTP."""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import sys
from unittest.mock import patch
from urllib.parse import urlsplit

spec = spec_from_file_location("verify_release", Path(__file__).with_name("check-release-positioning.py"))
module = module_from_spec(spec)
spec.loader.exec_module(module)
root = Path(sys.argv[1]).resolve()
pages, images = module.sitemap((root / "sitemap.xml").read_bytes())
expected = module.check_site(root, pages, images)
def fake_public(url, defect=None):
    path = urlsplit(url).path
    body = module.localfile(root, path).read_bytes()
    if defect == "text" and path == "/voor-vve/":
        body = body.replace(b"Balkonrenovatie en betonherstel voor VvE", b"Verouderde titel voor VvE")
    if defect == "robots" and path == "/robots.txt":
        body = b"User-agent: *\nDisallow: /voor-vve/\n"
    if defect == "photo" and path in {urlsplit(image).path for image in images}:
        body = b"Not a JPEG"
    if defect == "download" and path == "/voor-vve/opnamekaart.txt":
        body = b"Stale version"
    return body

with patch.object(module, "get", fake_public):
    module.verify_public(root, expected, pages, images)
for defect in ("text", "robots", "photo", "download"):
    with patch.object(module, "get", lambda url: fake_public(url, defect)):
        try:
            module.verify_public(root, expected, pages, images)
        except AssertionError:
            print(f"Negative control PASS: rejected {defect}")
        else:
            raise AssertionError(f"Missed defect: {defect}")
