// node pdf.js eingabe.html ausgabe.pdf "Fusszeile"
const { chromium } = require('playwright');
(async () => {
  const [ein, aus, fuss] = process.argv.slice(2);
  const b = await chromium.launch();
  const s = await b.newPage();
  await s.goto('file://' + ein);
  await s.pdf({
    path: aus, format: 'A4', printBackground: true,
    margin: { top: '18mm', bottom: '20mm', left: '19mm', right: '19mm' },
    displayHeaderFooter: true, headerTemplate: '<span></span>',
    footerTemplate: `<div style="width:100%;text-align:center;font:italic 8px sans-serif;color:#777">${fuss} · S. <span class="pageNumber"></span></div>`,
  });
  await b.close();
})();
