// Screenshots of every page language at 1280 and 375 px, light and dark. Reports overflow, content that stays
// hidden with reduced motion or without JavaScript, mirrored physics and a flowchart against the reading direction.
// Usage: python -m http.server 8767 --directory docs, then node site/screenshots.mjs http://localhost:8767/ <out-dir>
// Needs global playwright-core and an installed Chrome (as docs/assets/hero/render.mjs).
import { execSync } from "node:child_process";
import { createRequire } from "node:module";
import { mkdirSync } from "node:fs";
import { join } from "node:path";

const { chromium } = await import("playwright-core").catch(() =>
  createRequire(join(execSync("npm root -g", { encoding: "utf8" }).trim(), "_"))("playwright-core"));
const [base, out] = process.argv.slice(2);
mkdirSync(out, { recursive: true });
const browser = await chromium.launch({ channel: "chrome" });
const problems = [];
for (const lang of ["de", "en", "tr", "fr", "ar", "fa"]) {
  for (const width of [1280, 1024, 375]) {
    for (const scheme of ["light", "dark"]) {
      const page = await browser.newPage({ viewport: { width, height: 900 }, colorScheme: scheme, reducedMotion: "reduce" });
      await page.goto(base + (lang === "de" ? "" : lang + "/"));
      await page.evaluate(() => document.fonts.ready);
      const bad = await page.evaluate(() => {
        const vw = document.documentElement.clientWidth, hits = [];
        if (document.documentElement.scrollWidth > vw) hits.push(`page scrollWidth ${document.documentElement.scrollWidth} > ${vw}`);
        for (const el of document.querySelectorAll("body *")) {
          if (el.closest("nav, .flow, math, dialog, .skip, [hidden]")) continue;
          const r = el.getBoundingClientRect();
          if (r.width && (r.right > vw + 1 || r.left < -1)) hits.push(`${el.tagName.toLowerCase()}.${el.className} ${Math.round(r.left)}..${Math.round(r.right)}`);
          if (el.scrollWidth > el.clientWidth + 1 && getComputedStyle(el).overflowX === "hidden") hits.push(`clipped ${el.tagName.toLowerCase()}.${el.className}`);
        }
        // Reduced motion shows everything at once, without scrolling
        for (const el of document.querySelectorAll(".sketch [data-from], .sketch [data-from] *, .flow svg :not(.dot), .answer.on *")) {
          const s = getComputedStyle(el);
          if ((s.opacity === "0" && !el.matches(".leave")) || parseFloat(s.strokeDashoffset)) hits.push(`hidden ${el.tagName.toLowerCase()} in ${el.closest("section").id}`);
        }
        if (getComputedStyle(document.querySelector(".sketch .leave")).opacity !== "0") hits.push("free-body diagram still shows the ground");
        for (const svg of document.querySelectorAll(".throw, .sketch svg, math")) if (getComputedStyle(svg).scale !== "none") hits.push("mirrored physics");
        // The flowchart runs in reading direction: photo of the task first, kurz last
        const nodes = [...document.querySelectorAll(".flow .node")].map(n => n.getBoundingClientRect()).filter(r => r.width);
        if ((nodes[0].left < nodes.at(-1).left) === (document.dir === "rtl")) hits.push("flowchart against reading direction");
        return hits.slice(0, 5);
      });
      if (bad.length) problems.push(`${lang} ${width} ${scheme}: ${bad.join("; ")}`);
      if (width !== 1024) await page.screenshot({ path: join(out, `${lang}-${width}-${scheme}.png`), fullPage: true });
      if (width === 375 && scheme === "light") {
        await page.click(".top .lang-btn");
        await page.screenshot({ path: join(out, `${lang}-375-dialog.png`) });
      }
      await page.close();
    }
  }
}
// Without JavaScript every answer, detail and finished sketch is there
for (const lang of ["de", "ar"]) {
  const context = await browser.newContext({ javaScriptEnabled: false, viewport: { width: 375, height: 900 } });
  const page = await context.newPage();
  await page.goto(base + (lang === "de" ? "" : lang + "/"));
  for (const part of [".answer", ".fold", ".sketch svg", ".sketch li"])
    for (const el of await page.locator(part).all()) if (!await el.isVisible()) problems.push(`${lang} without script: ${part} hidden`);
  if (await page.locator(".sketch .leave").evaluate(el => getComputedStyle(el).opacity) !== "0") problems.push(`${lang} without script: ground still shown`);
  await context.close();
}
await browser.close();
console.log(problems.length ? problems.join("\n") : "no problems");
