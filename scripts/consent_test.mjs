#!/usr/bin/env node
/**
 * Legal-gate consent test (coursegauge.com).
 * Fresh contexts; US + EEA-like locales; before / reject / withdraw / accept / GPC.
 * Real geo-IP cannot be simulated — noted in output.
 */
import { chromium } from 'playwright';
import fs from 'fs';

const TRACK = /googletagmanager|google-analytics|gtag\/js|pagead2|adsbygoogle|doubleclick|fundingchoices|googlesyndication|static\.cloudflareinsights\.com\/beacon/i;
const targets = [
  { name: 'live', base: 'https://coursegauge.com' },
  { name: 'local', base: process.env.LOCAL_BASE || 'http://127.0.0.1:8765' },
];
const locales = [
  { name: 'US', locale: 'en-US', timezoneId: 'America/New_York', extraHTTPHeaders: {} },
  { name: 'EEA-like', locale: 'de-DE', timezoneId: 'Europe/Berlin', extraHTTPHeaders: {} },
];

function classify(url) {
  try { return TRACK.test(url) ? url : null; } catch { return null; }
}

async function snapshot(page, label, bag) {
  const cookies = await page.context().cookies();
  const ls = await page.evaluate(() => {
    const o = {};
    try { for (let i = 0; i < localStorage.length; i++) { const k = localStorage.key(i); o[k] = localStorage.getItem(k); } } catch (e) { o._error = String(e); }
    return o;
  });
  bag.push({
    label,
    third_party_tracking_or_ad_requests: [...new Set(bag._reqs || [])],
    cookies: cookies.map(c => ({ name: c.name, domain: c.domain })),
    localStorage: ls,
  });
  bag._reqs = [];
}

async function runScenario(browser, base, loc, gpcHeader = false) {
  const out = { base, locale: loc.name, gpcHeader, note: 'Real geo-IP cannot be simulated; locale/timezone/headers only.', steps: [] };
  const context = await browser.newContext({
    locale: loc.locale,
    timezoneId: loc.timezoneId,
    extraHTTPHeaders: gpcHeader ? { ...loc.extraHTTPHeaders, 'Sec-GPC': '1' } : { ...loc.extraHTTPHeaders },
  });
  if (gpcHeader) {
    await context.addInitScript(() => {
      try { Object.defineProperty(Navigator.prototype, 'globalPrivacyControl', { get: () => true }); } catch (e) {}
    });
  }
  const page = await context.newPage();
  const bag = { _reqs: [] };
  page.on('request', req => {
    const hit = classify(req.url());
    if (hit) bag._reqs.push(hit.split('?')[0]);
  });
  const url = base.replace(/\/$/, '') + '/';
  try {
    await page.goto(url, { waitUntil: 'networkidle', timeout: 60000 });
  } catch (e) {
    out.error = String(e);
    await context.close();
    return out;
  }
  await page.waitForTimeout(1500);
  await snapshot(page, '1_first_load_before_interaction', bag);

  const reject = page.locator('#cc-r');
  const accept = page.locator('#cc-a');
  const banner = page.locator('#cc');
  const open = page.locator('#cc-open');
  out.ui = {
    accept_visible_when_banner: await accept.count(),
    reject_visible_when_banner: await reject.count(),
    cookie_settings_present: await open.count(),
  };

  if (!gpcHeader && await banner.isVisible().catch(() => false)) {
    await reject.click();
    await page.waitForTimeout(1500);
    await snapshot(page, '2_after_reject', bag);

    await open.click();
    await page.waitForTimeout(300);
    // withdraw path: reject again if needed, then accept then withdraw via reject+reload path
    if (await accept.isVisible().catch(() => false)) {
      await accept.click();
      await page.waitForTimeout(2500);
      await snapshot(page, '4_after_accept', bag);
      await open.click();
      await page.waitForTimeout(300);
      await reject.click();
      await page.waitForTimeout(2500);
      await snapshot(page, '3_after_withdraw_via_reject', bag);
    }
  } else if (gpcHeader) {
    await snapshot(page, '2_gpc_treated_as_reject_no_accept', bag);
  } else {
    // already denied stored? clear and retest accept path on fresh context only
    out.note2 = 'Banner not visible (prior storage or GPC)';
  }

  // Fresh accept-only context summary fields
  out.steps = bag.filter ? undefined : undefined;
  out.results = bag.filter ? null : Object.assign([], bag).filter?.(x => x.label) || bag.slice?.() ;
  // bag is array-like with _reqs — collect labeled objects
  const labeled = [];
  for (const k of Object.keys(bag)) {
    if (k === '_reqs') continue;
    if (typeof bag[k] === 'object' && bag[k]?.label) labeled.push(bag[k]);
  }
  // snapshot pushed into bag as array elements when we used bag.push
  out.results = Array.isArray(bag) ? [...bag].filter(x => x && x.label) : labeled;
  // Fix: bag was used as array via push
  const results = [];
  for (const item of bag) {
    if (item && item.label) results.push(item);
  }
  out.results = results;
  await context.close();
  return out;
}

// Rewrite more carefully as proper array bag
async function runScenario2(browser, base, loc, mode) {
  const out = {
    base, locale: loc.name, mode,
    note: 'Real geo-IP cannot be simulated; locale/timezone (+ optional Sec-GPC / navigator.globalPrivacyControl) only.',
    results: [],
  };
  const contextOpts = {
    locale: loc.locale,
    timezoneId: loc.timezoneId,
    extraHTTPHeaders: mode === 'gpc' ? { 'Sec-GPC': '1' } : {},
  };
  const context = await browser.newContext(contextOpts);
  if (mode === 'gpc') {
    await context.addInitScript(() => {
      try { Object.defineProperty(Navigator.prototype, 'globalPrivacyControl', { get: () => true }); } catch (e) {}
    });
  }
  const page = await context.newPage();
  let reqs = [];
  page.on('request', req => { const h = classify(req.url()); if (h) reqs.push(h.split('?')[0]); });

  async function snap(label) {
    await page.waitForTimeout(800);
    const cookies = await page.context().cookies();
    const ls = await page.evaluate(() => {
      const o = {};
      try { for (let i = 0; i < localStorage.length; i++) { const k = localStorage.key(i); o[k] = localStorage.getItem(k); } } catch (e) { o._error = String(e); }
      return o;
    });
    out.results.push({
      label,
      third_party_tracking_or_ad_requests: [...new Set(reqs)],
      cookies: cookies.map(c => ({ name: c.name, domain: c.domain })),
      localStorage: ls,
    });
    reqs = [];
  }

  const url = base.replace(/\/$/, '') + '/';
  try {
    await page.goto(url + '?utm_test=consent&email=demo@example.com', { waitUntil: 'domcontentloaded', timeout: 60000 });
  } catch (e) {
    out.error = String(e);
    await context.close();
    return out;
  }
  await snap('1_first_load_before_interaction');

  out.ui = {
    accept: await page.locator('#cc-a').count(),
    reject: await page.locator('#cc-r').count(),
    cookie_settings: await page.locator('#cc-open').count(),
    banner_visible: await page.locator('#cc').isVisible().catch(() => false),
  };

  if (mode === 'gpc') {
    await snap('2_after_gpc_no_interaction');
    await context.close();
    return out;
  }

  if (out.ui.banner_visible) {
    await page.locator('#cc-r').click();
    await snap('2_after_reject');
    await page.locator('#cc-open').click();
    await page.locator('#cc-a').click();
    await page.waitForTimeout(2000);
    await snap('4_after_accept');
    await page.locator('#cc-open').click();
    await page.locator('#cc-r').click();
    await page.waitForTimeout(2000);
    await snap('3_after_withdraw');
  }
  await context.close();
  return out;
}

const browser = await chromium.launch({ headless: true });
const report = { generated: new Date().toISOString(), scenarios: [] };
for (const t of targets) {
  for (const loc of locales) {
    report.scenarios.push(await runScenario2(browser, t.base, loc, 'default'));
    report.scenarios.push(await runScenario2(browser, t.base, loc, 'gpc'));
  }
}
await browser.close();
fs.writeFileSync('reports/consent-test-2027-01-01.json', JSON.stringify(report, null, 2));
// summary verdicts
const summary = [];
for (const s of report.scenarios) {
  const first = s.results.find(r => r.label.startsWith('1_'));
  const reject = s.results.find(r => r.label.includes('reject') || r.label.includes('gpc'));
  const accept = s.results.find(r => r.label.includes('accept'));
  summary.push({
    base: s.base, locale: s.locale, mode: s.mode, error: s.error || null,
    before_nonessential_count: first ? first.third_party_tracking_or_ad_requests.length : null,
    before_urls: first?.third_party_tracking_or_ad_requests || [],
    after_reject_or_gpc_count: reject ? reject.third_party_tracking_or_ad_requests.length : null,
    after_accept_count: accept ? accept.third_party_tracking_or_ad_requests.length : null,
    ui: s.ui,
  });
}
fs.writeFileSync('reports/consent-test-summary-2027-01-01.json', JSON.stringify(summary, null, 2));
console.log(JSON.stringify(summary, null, 2));
