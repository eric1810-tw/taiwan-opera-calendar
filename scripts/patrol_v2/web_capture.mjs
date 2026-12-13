#!/usr/bin/env node
// 官網與售票網站讀取器：開清單頁 → 收節目連結 → 讀各節目頁內文。
// 用和社群讀取器相同的本機 Edge（headless），只讀公開頁面，不登入、不送出任何表單。
import { readFileSync, writeFileSync } from 'node:fs';
import { launchEdge, resolveProfile } from './social_capture.mjs';

const sleep = ms => new Promise(r => setTimeout(r, ms));
const arg = name => { const i = process.argv.indexOf(name); return i >= 0 ? process.argv[i + 1] : null; };

async function open(cdp, url, waitMs) {
  await cdp.send('Page.navigate', { url });
  await sleep(1000);
  for (let i = 0; i < 20; i++) {
    if (await cdp.evaluate('document.readyState === "complete"')) break;
    await sleep(500);
  }
  await sleep(waitMs);
  const page = await cdp.evaluate(`JSON.stringify({
    url: location.href,
    title: document.title,
    html: document.documentElement.outerHTML,
    text: ((document.querySelector('main') || {}).innerText || '').length > 200
      ? document.querySelector('main').innerText : document.body.innerText
  })`);
  return JSON.parse(page);
}

const config = JSON.parse(readFileSync(arg('--config'), 'utf-8'));
const skip = new Set(config.skip || []);
const out = [];
const deadline = Date.now() + (config.budgetMs || 20 * 60 * 1000);
let pagesLeft = config.maxPages || 80;
const save = () => writeFileSync(arg('--out'), JSON.stringify(out));
const cdp = await launchEdge(resolveProfile(arg('--test-profile')));
try {
  for (const site of config.sites) {
    const result = { name: site.name, links: [], pages: [], errors: [] };
    const links = new Set();
    for (const listUrl of site.lists) {
      try {
        const url = listUrl.replace('{now}', String(Date.now()));
        const page = await open(cdp, url, site.waitMs || 5000);
        if (!site.link) { result.pages.push({ url: listUrl, title: page.title, text: page.text }); links.add(listUrl); continue; }
        const html = page.html.replace(/&amp;/g, '&');
        for (const m of html.matchAll(new RegExp(`(?:href|data-href)=["']([^"']*(?:${site.link})[^"']*)["']`, 'g'))) {
          links.add(new URL(m[1], page.url).href);
        }
        // 清單只有一筆時有些網站直接轉到內容頁
        if (new RegExp(site.link).test(page.url)) links.add(page.url);
      } catch (error) {
        result.errors.push(`${listUrl}：${error.message}`);
      }
    }
    result.links = [...links].slice(0, site.max || 60);
    for (const url of result.links) {
      if (!site.link || skip.has(url)) continue;
      if (Date.now() > deadline || pagesLeft <= 0) { result.errors.push('本輪時間或頁數已用完，其餘下一輪接著讀'); break; }
      pagesLeft--;
      try {
        const page = await open(cdp, url, site.detailWaitMs || site.waitMs || 4000);
        result.pages.push({ url, title: page.title, text: page.text });
      } catch (error) {
        result.errors.push(`${url}：${error.message}`);
      }
    }
    out.push(result);
    save();  // 每站讀完就存，被中斷也保留已讀的部分
    process.stderr.write(`${site.name}：連結 ${result.links.length}、讀取 ${result.pages.length}、錯誤 ${result.errors.length}\n`);
  }
} finally {
  await cdp.close();
}
save();
process.exit(0);
