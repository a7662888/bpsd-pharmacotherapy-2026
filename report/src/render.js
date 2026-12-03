const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const dir = process.argv[2];
  for (const [src, out, footer] of [['cover.html','cover.pdf',false],['body.html','body.pdf',true]]) {
    const p = await b.newPage();
    await p.goto('file://' + dir + '/' + src, { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(800);
    await p.pdf({ path: dir + '/' + out, format: 'A4', printBackground: true, preferCSSPageSize: true,
      displayHeaderFooter: footer,
      headerTemplate: footer ? '<div style="width:100%;font-size:7px;color:#8a96a3;padding:0 15mm;display:flex;justify-content:space-between;font-family:sans-serif"><span>Value Through REXULTI® in AAD｜Evidence Deep-Dive 2026</span><span>Brexpiprazole · Agitation · Alzheimer’s dementia</span></div>' : '<span></span>',
      footerTemplate: footer ? '<div style="width:100%;font-size:7.5px;color:#8a96a3;padding:0 15mm;display:flex;justify-content:space-between;font-family:sans-serif"><span>For healthcare professionals · Educational use only</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>' : '<span></span>' });
    await p.close();
  }
  await b.close();
})();
