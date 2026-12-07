/* Test local generated pages only; no external navigation or form submission. */
const assert = require("node:assert/strict");
const { chromium } = require("playwright");

(async () => {
  const cases = [
    ["/bedrijven/", "#jm-bedrijfsvloer-planning", true],
    ["/diensten/injectiewerk-vochtproblemen/", "#jm-scheuronderzoek", true],
    ["/contact/", "p.contact-meta", false],
  ];
  const browser = await chromium.launch({
    executablePath: process.env.CHROME_PATH,
    args: ["--no-sandbox"],
  });
  const origin = "http://127.0.0.1:18744";
  try {
    for (const width of [320, 390, 1440]) {
      const page = await browser.newPage({ viewport: { width, height: 900 } });
      await page.route("**/*", route => new URL(route.request().url()).origin === origin
        ? route.continue()
        : route.abort());
      for (const [path, selector, hasContact] of cases) {
        const response = await page.goto(origin + path, { waitUntil: "domcontentloaded" });
        assert.equal(response.status(), 200);
        let section = page.locator(selector);
        section = hasContact ? section.locator("..") : section.filter({ hasText: "geen bezoekadres" });
        assert.equal(await section.count(), 1, path);
        assert.equal(await section.isVisible(), true, path);
        const box = await section.boundingBox();
        assert(box && box.x >= -1 && box.x + box.width <= width + 1, path + " visible within " + width);
        assert(await section.evaluate(e => e.scrollWidth <= Math.ceil(e.getBoundingClientRect().width) + 1), path);
        if (hasContact) assert.equal(await section.locator('a[href="/contact/"]').count(), 1, path);
        console.log(width, path, "OK");
      }
      await page.close();
    }
  } finally { await browser.close(); }
})().catch(err => { console.error(err); process.exitCode = 1; });
