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

    for (const [width,height] of [[320,740],[390,844],[430,932],[768,1024],[1366,768],[1920,1080]]) {
      const page = await browser.newPage({ viewport: { width,height }, isMobile:width<=430, hasTouch:width<=430 });
      await page.route("**/*",route=>new URL(route.request().url()).origin===origin?route.continue():route.abort());
      const homeRequests = [];
      const record = request => homeRequests.push(new URL(request.url()).pathname);
      page.on("request", record);
      const response=await page.goto(origin+"/",{waitUntil:"load"});
      page.off("request", record);
      assert(!homeRequests.some(path => /F22\.CUOoHBct_(?:Z10FSpH|ZikVEr|2oOVa8|1k4nmR|ZGswKe)\.avif$/.test(path)),
        "obsolete photo loaded before user scrolls: " + width);
      const heroSource = new URL(await page.locator(".hero__bg img").evaluate(e=>e.currentSrc)).pathname;
      assert(homeRequests.includes(heroSource) && heroSource.includes("/_astro/F44."));

      assert.equal(response.status(),200);
      assert.equal(await page.locator("h1").count(),1);
      assert.match(await page.locator("#hero-title").innerText(),/Vakmanschap/);
      assert.equal(await page.locator(".hero__bg[data-photo='F44']").count(),1);
      assert(await page.locator(".hero__bg img").evaluate(e=>e.complete&&e.naturalWidth>0));
      assert.equal(await page.locator(".jm-credentials li").count(),5);
      assert.match(await page.locator(".jm-credentials").innerText(),/VCA/);
      assert.equal(await page.locator(".jm-audience-grid article").count(),3);
      assert.equal(await page.locator(".hero__copy a[href='/contact/']").count(),1);
      assert.equal(await page.locator(".hero__copy a[href='/projecten/']").count(),1);
      for(const selector of ["#hero-title",".hero__copy",".jm-credentials",".jm-audience-grid",".duo__projects"]){
        const el=page.locator(selector);
        const box=await el.boundingBox();
        assert(box && box.x>=-1 && box.x+box.width<=width+1,selector+" overflow at "+width);
        assert(await el.evaluate(e=>e.scrollWidth<=Math.ceil(e.getBoundingClientRect().width)+1),selector+" inner overflow at "+width);
      }
      assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),"page overflow "+width);
      await page.locator(".duo__projects").scrollIntoViewIfNeeded();
      for(const img of await page.locator(".duo__projects img").all()){
        await img.scrollIntoViewIfNeeded();
        await img.evaluate(e=>e.decode());
        assert(await img.evaluate(e=>e.naturalWidth>0));
      }
      console.log("JM Architectural",width,height,"OK");
      await page.close();
    }

    for (const width of [320, 390, 1440]) {
      const page = await browser.newPage({ viewport: { width, height: 900 } });
      await page.route("**/*", route => new URL(route.request().url()).origin === origin
        ? route.continue()
        : route.abort());
      for (const [service, fragment] of [
        ["betonreparatie", "buitentrap-langs-bakstenen-muur"],
        ["balkoncoatings", "balkonvloer-met-hekwerk"],
        ["epoxyvloeren", "grijze-bedrijfsvloer"],
      ]) {
        const path = "/diensten/" + service + "/";
        const target = "/projecten/#" + fragment;
        await page.goto(origin + path);
        await page.getByRole("link", { name: /^Bekijk het werkvoorbeeld:/ }).click();
        await page.waitForURL(origin + target);
        const card = page.locator("#" + fragment);
        assert.equal(await card.count(), 1);
        assert.equal(await card.isVisible(), true);
        await card.locator("img").evaluate(img => img.decode());
        const box = await card.boundingBox();
        assert(box && box.x >= -1 && box.x + box.width <= width + 1);
        assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1));
        assert.equal(await card.locator('a[href="/contact/?dienst=' + service + '"]').count(), 1);
        await card.locator('a[href="' + path + '"]').click();
        await page.waitForURL(origin + path);
        console.log("Werkvoorbeelden", width, service, "OK");
      }
      await page.close();
    }

    for (const width of [320, 390, 1440]) {
      const page = await browser.newPage({ viewport: { width, height: 900 } });
      await page.route("**/*", route => new URL(route.request().url()).origin === origin
        ? route.continue()
        : route.abort());
      await page.goto(origin + "/");
      const archiveAdvice = page.locator("#jm-betonschade-werk");
      await archiveAdvice.locator('a[href="/projecten/#buitentrap-langs-bakstenen-muur"]').click();
      await page.waitForURL(origin + "/projecten/#buitentrap-langs-bakstenen-muur");
      assert(await page.locator("#buitentrap-langs-bakstenen-muur").isVisible());
      await page.goto(origin + "/");
      await archiveAdvice.locator('a[href="/diensten/betonreparatie/"]').click();
      await page.waitForURL(origin + "/diensten/betonreparatie/");
      const assessment = page.locator("#jm-betonschade-inspectie");
      assert(await assessment.isVisible());
      assert.match(await assessment.innerText(), /Is een bezoek nodig/);
      assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1));
      const ownerFaq = page.locator("details").filter({ has: page.getByText("Wanneer moet ik beton laten repareren door een specialist?", { exact: true }) });
      assert.equal(await ownerFaq.count(), 1);
      await ownerFaq.locator("summary").click();
      assert(await ownerFaq.getByRole("link", { name: "de herkenningspunten van betonrot", exact: true }).isVisible());
      assert.equal(await ownerFaq.getByRole("link", { name: "leg uw reparatievraag voor", exact: true }).getAttribute("href"), "/contact/?dienst=betonreparatie");
      await ownerFaq.getByRole("link", { name: "de herkenningspunten van betonrot", exact: true }).click();
      await page.waitForURL(origin + "/tips-advies/betonrot-herkennen/");
      assert.equal(await page.locator("main h1").innerText(), "Betonrot herkennen: schade aan balkon of trap");
      assert(await page.locator("#jm-betonrot-veiligheid").isVisible());
      const figures = page.locator("#jm-betonrot-illustraties figure");
      assert.equal(await figures.count(), 3);
      for (const figure of await figures.all()) {
        const image = await figure.locator("svg").boundingBox();
        assert(image && image.width >= 95 && image.height >= 60);
        assert(await figure.locator("figcaption").isVisible());
        const box = await figure.boundingBox();
        assert(box && box.x >= -1 && box.x + box.width <= width + 1);
      }

      assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1));
      await page.locator('main a[href="/contact/?dienst=betonreparatie"]').click();
      await page.waitForURL(origin + "/contact/?dienst=betonreparatie");
      await page.waitForFunction(() => document.querySelector("#f-dienst")?.value === "Betonreparatie");
      console.log("Betonrotadvies en gekozen offertedienst", width, "OK");
      await page.close();
    }

    for (const width of [320, 390, 1440]) {
      const page = await browser.newPage({ viewport: { width, height: 900 } });
      await page.route("**/*", route => new URL(route.request().url()).origin === origin
        ? route.continue()
        : route.abort());
      await page.goto(origin + "/tips-advies/vloer-voorbereiden/");
      await page.getByRole("link", { name: /Vergelijk een epoxy gietvloer met een coating/ }).click();
      await page.waitForURL(origin + "/tips-advies/gietvloer-of-epoxyvloer/");
      assert(await page.locator("#jm-epoxy-gietvloer-of-coating").isVisible());
      assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1));
      await page.getByRole("link", { name: "epoxyvloeren voor garages en werkplaatsen in Dordrecht" }).click();
      await page.waitForURL(origin + "/diensten/epoxyvloeren/");
      assert.match(await page.locator("main h1").innerText(), /werkplaats in Dordrecht/);
      console.log("Van vloervoorbereiding naar epoxyvergelijking en dienst", width, "OK");
      await page.goto(origin + "/diensten/");
      await page.getByRole("link", { name: /Bekijk vloercoatings op bestaand beton/ }).click();
      await page.waitForURL(origin + "/diensten/vloercoatings/");
      const section = page.locator('section[aria-labelledby="jm-garagevloer-opnieuw"]');
      assert(await section.isVisible());
      assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1));
      await section.getByRole("link", { name: "Bespreek uw garagevloer" }).click();
      await page.waitForURL(origin + "/contact/?dienst=vloercoatings");
      await page.waitForFunction(() => document.querySelector("#f-dienst")?.value === "Vloercoating");
      console.log("Diensten naar garagecoating en offerte", width, "OK");
      await page.close();
    }

    const archiveLinks = [
      ["betonreparatie", "buitentrap-langs-bakstenen-muur"],
      ["balkoncoatings", "balkonvloer-met-hekwerk"],
      ["epoxyvloeren", "grijze-bedrijfsvloer"],
    ];
    for (const width of [320, 390, 1440]) {
      const page = await browser.newPage({ viewport: { width, height: 900 } });
      await page.route("**/*", route => new URL(route.request().url()).origin === origin
        ? route.continue()
        : route.abort());
      for (const [slug, fragment] of archiveLinks) {
        const response = await page.goto(origin + "/diensten/" + slug + "/", {waitUntil:"domcontentloaded"});
        assert.equal(response.status(), 200);
        const label = page.locator(".page-hero figcaption");
        assert(await label.isVisible(), slug);
        const box = await label.boundingBox();
        assert(box && box.x >= -1 && box.x + box.width <= width + 1, slug + " caption width");
        assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1), slug);
        await label.locator('a[href="/projecten/#' + fragment + '"]').click();
        await page.waitForURL(origin + "/projecten/#" + fragment);
        assert(await page.locator("article#" + fragment).isVisible(), slug);
        console.log(width, slug, "source photograph link OK");
      }
      await page.close();
    }

    for (const width of [320, 390, 1440]) {
      const page = await browser.newPage({ viewport: { width, height: 900 }, acceptDownloads: true });
      await page.route("**/*", route => new URL(route.request().url()).origin === origin
        ? route.continue()
        : route.abort());
      await page.goto(origin + "/");
      await page.getByRole("link", { name: /Plan balkon- en betonwerk als VvE/ }).click();
      await page.waitForURL(origin + "/voor-vve/");
      assert.equal(await page.locator("main h1").innerText(), "Balkonrenovatie en betonherstel voor VvE’s");
      assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1));
      await page.getByRole("link", { name: "Gebruik de opnamekaart" }).click();
      await page.waitForURL(origin + "/voor-vve/#jm-vve-opname");
      const [download] = await Promise.all([
        page.waitForEvent("download"),
        page.getByRole("link", { name: /Download de lege opnamekaart/ }).click(),
      ]);
      assert.equal(download.suggestedFilename(), "opnamekaart.txt");
      assert.equal(await download.failure(), null);
      for (const [label, slug, choice] of [
        ["Leg uw balkonvraag voor", "balkoncoatings", "Balkonvloer"],
        ["Bespreek betonschade", "betonreparatie", "Betonreparatie"],
      ]) {
        await page.goto(origin + "/voor-vve/");
        await page.getByRole("link", { name: label, exact: true }).click();
        await page.waitForURL(origin + "/contact/?dienst=" + slug + "&doelgroep=bedrijf");
        await page.waitForFunction(option => document.querySelector("#f-dienst")?.value === option, choice);
        assert.equal(await page.locator('input[name="doelgroep"][value="Bedrijf"]').isChecked(), true);
      }
      console.log(width, "VvE route, file download and two prefilled quote paths OK");
      await page.close();
    }

    const archive = [
      ["buitentrap-langs-bakstenen-muur", "F34"],
      ["balkonvloer-met-hekwerk", "F02"],
      ["grijze-bedrijfsvloer", "F13"],
    ];
    for (const width of [320, 390, 1440]) {
      const page = await browser.newPage({ viewport: { width, height: 900 } });
      await page.route("**/*", route => new URL(route.request().url()).origin === origin
        ? route.continue()
        : route.abort());
      await page.goto(origin + "/projecten/");
      const navigation = page.getByRole("navigation", { name: "Kies een werkfoto" });
      assert.equal(await navigation.getByRole("link").count(), archive.length);
      for (const [fragment, photo] of archive) {
        await navigation.locator('a[href="#' + fragment + '"]').click();
        await page.waitForURL(origin + "/projecten/#" + fragment);
        const card = page.locator("article#" + fragment);
        const zoom = card.getByRole("link", { name: /Open de grotere foto/ });
        const href = await zoom.getAttribute("href");
        assert(href.startsWith("/_astro/" + photo + "."));
        const image = await page.request.get(origin + href);
        assert.equal(image.status(), 200);
        assert.equal((await image.body()).subarray(0, 3).toString("hex"), "ffd8ff");
        assert(await zoom.isVisible());
        assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1));
      }
      console.log(width, "Three original archive photos and navigation OK");
      await page.close();
    }

  } finally { await browser.close(); }
})().catch(err => { console.error(err); process.exitCode = 1; });
