// Builds the cover, the README banner, the link-preview card and the
// home-screen icon from the line drawings in docs/assets/art/.
//
//   npm run art
//
// Writes assets/cover/{cover,banner}.{svg,png}, and
// docs/assets/art/{social-card,apple-touch-icon}.png. The outputs are
// committed, so this only needs running when a drawing changes. Uses the
// same pinned browser as the PDF edition; nothing is fetched.

import { readFile, writeFile } from "node:fs/promises";
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import puppeteer from "puppeteer";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..", "..");
const ART = path.join(ROOT, "docs", "assets", "art");
const COVER = path.join(ROOT, "assets", "cover");

const INK = "#101e36";
const PAPER = "#fbf9f4";
const AMBER = "#f2b544";
const CORAL = "#a63f26";
const SERIF = `'Iowan Old Style', Charter, 'Bitstream Charter', Georgia, 'DejaVu Serif', serif`;
const SANS = `system-ui, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, 'DejaVu Sans', sans-serif`;

// The inside of a drawing, ready to nest at any size.
async function drawing(name) {
  const svg = await readFile(path.join(ART, name + ".svg"), "utf8");
  const viewBox = svg.match(/viewBox="([^"]+)"/)[1];
  const inner = svg.replace(/^[\s\S]*?<svg[^>]*>/, "").replace(/<\/svg>\s*$/, "");
  return (x, y, width) => {
    const [, , w, h] = viewBox.split(" ").map(Number);
    return `<svg x="${x}" y="${y}" width="${width}" height="${(width * h) / w}" viewBox="${viewBox}">${inner}</svg>`;
  };
}

function stripe(width, height, size) {
  return `<rect width="${width}" height="${height}" fill="${AMBER}"/>
  <text x="${width / 2}" y="${height / 2 + size * 0.36}" text-anchor="middle" font-family="${SANS}" font-weight="700" font-size="${size}" letter-spacing="${size * 0.18}" fill="${INK}">UNOFFICIAL · NOT MOD OR NCSC ENDORSED</text>`;
}

const hero = await drawing("hero");

// Landscape: README banner (1280x640) and link preview (1200x630).
function landscape(W, H) {
  const k = W / 1280;
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}" width="${W}" height="${H}" role="img" aria-label="Secure by Design, Minus the Smoke and Mirrors. A plain-English field manual for UK Secure by Design. Unofficial, not MOD or NCSC endorsed.">
  <!-- Built by tools/art/build-art.mjs. CC BY 4.0. -->
  <rect width="${W}" height="${H}" fill="${PAPER}"/>
  ${stripe(W, 44 * k, 17 * k)}
  <text x="${70 * k}" y="${138 * k}" font-family="${SERIF}" font-weight="700" font-size="${66 * k}" fill="${INK}">Secure by Design,</text>
  <text x="${70 * k}" y="${214 * k}" font-family="${SERIF}" font-weight="700" font-size="${66 * k}" fill="${INK}">Minus the Smoke and Mirrors</text>
  <rect x="${70 * k}" y="${240 * k}" width="${60 * k}" height="${5 * k}" rx="${2 * k}" fill="${CORAL}"/>
  <text x="${70 * k}" y="${290 * k}" font-family="${SANS}" font-size="${26 * k}" fill="#444d5e">A plain-English field manual for UK Secure by Design · Iain Frame</text>
  ${hero(150 * k, 306 * k, 1060 * k)}
</svg>`;
}

// Portrait front cover for the PDF edition (1600x2400).
function portrait() {
  const W = 1600, H = 2400;
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}" width="${W}" height="${H}" role="img" aria-label="Front cover: Secure by Design, Minus the Smoke and Mirrors. A plain-English field manual for UK Secure by Design, by Iain Frame. Unofficial, not MOD or NCSC endorsed.">
  <!-- Built by tools/art/build-art.mjs. CC BY 4.0. -->
  <rect width="${W}" height="${H}" fill="${PAPER}"/>
  ${stripe(W, 90, 30)}
  <text x="130" y="430" font-family="${SERIF}" font-weight="700" font-size="150" fill="${INK}">Secure by</text>
  <text x="130" y="600" font-family="${SERIF}" font-weight="700" font-size="190" fill="${INK}">Design</text>
  <text x="134" y="740" font-family="${SERIF}" font-style="italic" font-size="96" fill="${CORAL}">minus the</text>
  <text x="130" y="880" font-family="${SERIF}" font-weight="700" font-size="124" fill="${INK}">Smoke and Mirrors</text>
  <rect x="134" y="940" width="140" height="10" rx="4" fill="${CORAL}"/>
  <text x="134" y="1030" font-family="${SANS}" font-size="50" fill="#444d5e">A plain-English field manual</text>
  <text x="134" y="1096" font-family="${SANS}" font-size="50" fill="#444d5e">for UK Secure by Design</text>
  ${hero(40, 1360, 1520)}
  <rect y="${H - 260}" width="${W}" height="260" fill="${INK}"/>
  <text x="134" y="${H - 112}" font-family="${SERIF}" font-weight="700" font-size="72" fill="${PAPER}">Iain Frame</text>
  <text x="${W - 134}" y="${H - 116}" text-anchor="end" font-family="${SANS}" font-size="34" fill="${AMBER}">Unofficial edition</text>
</svg>`;
}

const banner = landscape(1280, 640);
const card = landscape(1200, 630);
const cover = portrait();
await writeFile(path.join(COVER, "banner.svg"), banner + "\n");
await writeFile(path.join(COVER, "cover.svg"), cover + "\n");

const favicon = await readFile(path.join(ART, "favicon.svg"), "utf8");
const browser = await puppeteer.launch({ args: ["--no-sandbox"] });
try {
  const page = await browser.newPage();
  await page.setRequestInterception(true);
  page.on("request", (r) => (r.url().startsWith("data:") || r.url() === "about:blank" ? r.continue() : r.abort()));
  async function png(svg, width, height, out) {
    await page.setViewport({ width, height, deviceScaleFactor: 1 });
    await page.setContent(`<html><body style="margin:0">${svg.replace(/<svg /, `<svg style="display:block;width:${width}px;height:${height}px" `)}</body></html>`);
    await page.screenshot({ path: out, clip: { x: 0, y: 0, width, height } });
    console.log("  wrote " + path.relative(ROOT, out));
  }
  await png(banner, 1280, 640, path.join(COVER, "banner.png"));
  await png(cover, 1600, 2400, path.join(COVER, "cover.png"));
  await png(card, 1200, 630, path.join(ART, "social-card.png"));
  await png(favicon.replace(/ rx="14"/, ""), 180, 180, path.join(ART, "apple-touch-icon.png"));
} finally {
  await browser.close();
}
