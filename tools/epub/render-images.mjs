// Draws the EPUB's pictures as PNGs. Called by build-epub.py with a job list.
// Kindle handles SVG unreliably, so every drawing becomes a plain white PNG.
import { readFile, writeFile } from "node:fs/promises";
import path from "node:path";
import { pathToFileURL } from "node:url";
import puppeteer from "puppeteer";
import { renderMermaid } from "@mermaid-js/mermaid-cli";

const [jobFile, outDir] = process.argv.slice(2);
const jobs = JSON.parse(await readFile(jobFile, "utf8"));
const mermaidConfig = { theme: "neutral", securityLevel: "strict", htmlLabels: false, flowchart: { htmlLabels: false, wrappingWidth: 280 } };
const browser = await puppeteer.launch({ headless: true, args: ["--no-sandbox", "--disable-setuid-sandbox"] });
const sizes = {};
const blocked = [];
try {
  const page = await browser.newPage();
  // Local files only, the same rule as the PDF build.
  await page.setRequestInterception(true);
  page.on("request", (req) => {
    if (/^(file|data|about):/.test(req.url())) req.continue();
    else {
      blocked.push(req.url());
      req.abort();
    }
  });
  for (const job of jobs) {
    let w, h, target;
    if (job.page) {
      // A line drawing, photographed from the built site in its light colours.
      await page.setViewport({ width: 1100, height: 900, deviceScaleFactor: 2 });
      await page.emulateMediaFeatures([{ name: "prefers-color-scheme", value: "light" }]);
      await page.goto(pathToFileURL(job.page).href, { waitUntil: "load" });
      await page.addStyleTag({ content: "body,.md-main,.sbd-part-opener,.sbd-art{background:#fff!important} :root,[data-md-color-scheme]{--sbd-art-paper:#fff!important}" });
      target = await page.$(".sbd-part-opener svg");
      ({ width: w, height: h } = await target.boundingBox());
    } else {
      let svg;
      if (job.mermaid) {
        const { data } = await renderMermaid(browser, job.mermaid, "svg", { mermaidConfig, backgroundColor: "white", svgId: "d-" + job.name });
        svg = Buffer.from(data).toString("utf8");
      } else svg = await readFile(job.svg, "utf8");
      for (const t of job.drop ?? []) svg = svg.replace(new RegExp(`<text[^>]*>${t}[^<]*</text>`), "");
      if (job.crop) svg = svg.replace(/width="\d+" height="\d+" viewBox="[^"]*"/, `viewBox="${job.crop.join(" ")}"`);
      const box = svg.match(/viewBox="([^"]*)"/)[1].split(/[\s,]+/).map(Number);
      [w, h] = [box[2], box[3]];
      const scale = Math.min(3, 1800 / w, 2400 / h);
      await page.setViewport({ width: Math.ceil(w), height: Math.ceil(h), deviceScaleFactor: scale });
      const src = "data:image/svg+xml;base64," + Buffer.from(svg).toString("base64");
      await page.setContent(`<style>body{margin:0;background:#fff}img{display:block;width:${w}px;height:${h}px}</style><img src="${src}">`, { waitUntil: "load" });
      target = await page.$("img");
    }
    await target.screenshot({ path: path.join(outDir, job.name + ".png") });
    sizes[job.name] = [w, h];
  }
} finally {
  await browser.close();
}
if (blocked.length) throw new Error("Pages asked for outside addresses: " + blocked.join(", "));
await writeFile(path.join(outDir, "sizes.json"), JSON.stringify(sizes));
