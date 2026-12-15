// Turns every Mermaid diagram in docs/ into a static SVG file.
//
// Why: the website must work on locked-down networks that block outside
// scripts. Rather than ask the reader's browser to draw diagrams with a
// JavaScript library from the internet, we draw them once, here, at build time.
//
// How it works:
//   1. Find each ```mermaid block in the Markdown under docs/.
//   2. Name it by a short fingerprint (SHA-256) of its text.
//   3. Draw it to docs/assets/diagrams/<fingerprint>.svg, unless that file
//      already exists.
// The MkDocs hook in hooks/static_diagrams.py then swaps each block for the
// matching picture. Edit the Mermaid text in the Markdown as usual; the
// fingerprint changes and a fresh picture is drawn next time.
//
// Run with:  npm ci && npm run diagrams

import { createHash } from "node:crypto";
import { mkdir, readdir, readFile, writeFile, access } from "node:fs/promises";
import path from "node:path";
import puppeteer from "puppeteer";
import { renderMermaid } from "@mermaid-js/mermaid-cli";

const DOCS = "docs";
const OUT = path.join(DOCS, "assets", "diagrams");

// Plain SVG text labels (not HTML inside the SVG), so the pictures display
// the same as an <img>, in any browser, and in print.
const mermaidConfig = {
  theme: "neutral",
  securityLevel: "strict",
  htmlLabels: false,
  flowchart: { htmlLabels: false },
};

// Must match fingerprint() in hooks/static_diagrams.py.
export function fingerprint(source) {
  const text = source.replace(/\r\n/g, "\n").trim();
  return createHash("sha256").update(text, "utf8").digest("hex").slice(0, 16);
}

// Same rule as the hook: a fence line of ```mermaid, the diagram, then ```.
const FENCE = /^```mermaid[ \t]*\n([\s\S]*?)\n```[ \t]*$/gm;

async function markdownFiles(dir) {
  const found = [];
  for (const entry of await readdir(dir, { withFileTypes: true })) {
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) found.push(...(await markdownFiles(full)));
    else if (entry.name.endsWith(".md")) found.push(full);
  }
  return found.sort();
}

async function exists(file) {
  try {
    await access(file);
    return true;
  } catch {
    return false;
  }
}

const diagrams = new Map(); // fingerprint -> { source, where }
for (const file of await markdownFiles(DOCS)) {
  const text = (await readFile(file, "utf8")).replace(/\r\n/g, "\n");
  for (const match of text.matchAll(FENCE)) {
    const id = fingerprint(match[1]);
    if (!diagrams.has(id)) diagrams.set(id, { source: match[1], where: file });
  }
}

await mkdir(OUT, { recursive: true });
const todo = [];
for (const [id, d] of diagrams) {
  if (!(await exists(path.join(OUT, `${id}.svg`)))) todo.push([id, d]);
}
console.log(`${diagrams.size} diagrams found, ${todo.length} to draw.`);

if (todo.length > 0) {
  // --no-sandbox: some CI runners block Chrome's sandbox. We only ever load
  // our own diagram text from this repository, never a web page.
  const browser = await puppeteer.launch({
    headless: true,
    args: ["--no-sandbox", "--disable-setuid-sandbox"],
  });
  try {
    for (const [id, d] of todo) {
      const { data } = await renderMermaid(browser, d.source, "svg", {
        mermaidConfig,
        backgroundColor: "white",
        svgId: `d-${id}`,
      });
      await writeFile(path.join(OUT, `${id}.svg`), data);
      console.log(`  drew ${id}.svg  (from ${d.where})`);
    }
  } finally {
    await browser.close();
  }
}
