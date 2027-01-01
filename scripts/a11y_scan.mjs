import { chromium } from 'playwright';
import AxeBuilder from '@axe-core/playwright';
import fs from 'fs';

const base = process.env.LOCAL_BASE || 'http://127.0.0.1:8765';
const pages = ['/', '/reviews/coursera.html', '/disclosure.html'];
const browser = await chromium.launch({ headless: true });
const out = [];
for (const path of pages) {
  const context = await browser.newContext({ locale: 'en-US' });
  const page = await context.newPage();
  await page.goto(base.replace(/\/$/,'') + path, { waitUntil: 'domcontentloaded', timeout: 60000 });
  const results = await new AxeBuilder({ page }).withTags(['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']).analyze();
  out.push({
    url: base.replace(/\/$/,'') + path,
    violations: results.violations.map(v => ({
      id: v.id, impact: v.impact, description: v.description, helpUrl: v.helpUrl,
      nodes: v.nodes.slice(0,5).map(n => ({ target: n.target, failureSummary: n.failureSummary })),
    })),
    passes_count: results.passes.length,
    incomplete_count: results.incomplete.length,
  });
  await context.close();
}
await browser.close();
fs.writeFileSync('reports/a11y-axe-2027-01-01.json', JSON.stringify(out, null, 2));
for (const r of out) {
  console.log(r.url, 'violations', r.violations.length, r.violations.map(v => v.id+':'+v.impact).join(', ') || 'none');
}
