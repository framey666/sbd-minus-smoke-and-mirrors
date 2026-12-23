// Makes the PDF edition of the book from the website that MkDocs just built.
//
// Why: some readers can't reach GitHub, some can't reach this website from
// where they work, and some just want to read on a train. One PDF covers all
// three. It's made from the same pages as the website, so it never drifts.
//
// How it works:
//   1. Open the built site/index.html and read the page order from its menu.
//   2. Open each book page from site/ and lift out the main text. Headings get
//      a per-chapter prefix on their ids, so links between chapters still
//      jump to the right place inside the PDF.
//   3. Put the cover, a notice page, a contents list and the chapters into
//      one print page, styled by tools/pdf/print.css in the site's colours.
//   4. Print it to site/files/sbd-minus-smoke-and-mirrors.pdf.
//
// Everything is read from files on disk. The browser is told to refuse any
// request that isn't a local file, and the build fails if a page asks for one.
//
// Run after `mkdocs build`:  npm run pdf

import { mkdir, writeFile } from "node:fs/promises";
import path from "node:path";
import { pathToFileURL } from "node:url";
import puppeteer from "puppeteer";

const ROOT = process.cwd();
const SITE = path.join(ROOT, "site");
const SITE_URL = "https://framey666.github.io/sbd-minus-smoke-and-mirrors/";
const REPO_URL = "https://github.com/framey666/sbd-minus-smoke-and-mirrors";
const OUT_DIR = path.join(SITE, "files");
const OUT_NAME = "sbd-minus-smoke-and-mirrors.pdf";
const WORK_DIR = path.join(ROOT, "build", "pdf"); // build/ is git-ignored

// Website pages that aren't part of the book itself.
const SKIP = new Set(["", "get-the-files/"]);

const siteRoot = pathToFileURL(SITE + path.sep).href;

// Site-relative page key ("manual/01-context/") for a file URL, or null.
function pageKey(url) {
  const u = new URL(url);
  if (u.protocol !== "file:" || !u.href.startsWith(siteRoot)) return null;
  return u.pathname.slice(new URL(siteRoot).pathname.length).replace(/index\.html$/, "");
}

// Turns a page key into something safe for an HTML id.
const anchor = (key) => "p-" + (key.replace(/\/$/, "").replace(/[^a-z0-9]+/gi, "-") || "home");

function escapeHtml(s) {
  return s.replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);
}

const blocked = [];
function guard(page) {
  page.setRequestInterception(true);
  page.on("request", (req) => {
    const url = req.url();
    if (url.startsWith("file:") || url.startsWith("data:")) req.continue();
    else {
      blocked.push(url);
      req.abort();
    }
  });
}

// --no-sandbox: some CI runners block Chrome's sandbox. We only ever load
// this repository's own built pages from disk, never a web page.
const browser = await puppeteer.launch({
  headless: true,
  args: ["--no-sandbox", "--disable-setuid-sandbox"],
});

try {
  const page = await browser.newPage();
  await guard(page);

  // 1. Page order, from the site's own menu, and the "Published ..." line from
  // its footer (hooks/published.py), so the PDF and the website always agree.
  await page.goto(siteRoot + "index.html", { waitUntil: "load" });
  const published = await page.$eval(".sbd-published", (e) => ({
    line: e.querySelector(".sbd-published__line").textContent.trim(),
    commit: e.dataset.commit,
  }));
  const navUrls = await page.$$eval("nav.md-nav--primary a.md-nav__link[href]", (as) => as.map((a) => a.href));
  const order = [];
  for (const url of navUrls) {
    const key = pageKey(url.split("#")[0]);
    if (key !== null && !SKIP.has(key) && !order.includes(key)) order.push(key);
  }
  if (order.length === 0) throw new Error("No pages found in the site menu. Run mkdocs build first.");
  const inBook = new Set(order);

  // 2. Each page's main text, with ids and links rewritten for one document.
  const chapters = [];
  for (const key of order) {
    await page.goto(siteRoot + key + "index.html", { waitUntil: "load" });
    const chapter = await page.evaluate(
      ({ key, prefix, inBook, siteRoot, siteUrl }) => {
        const article = document.querySelector("article.md-content__inner").cloneNode(true);
        article.querySelectorAll(".headerlink, .md-content__button, .md-source-file").forEach((e) => e.remove());

        const toKey = (href) => {
          const u = new URL(href);
          if (u.protocol !== "file:" || !u.href.startsWith(siteRoot)) return null;
          return { path: u.pathname.slice(new URL(siteRoot).pathname.length), hash: u.hash.slice(1) };
        };

        article.querySelectorAll("[id]").forEach((e) => (e.id = prefix + "--" + e.id));

        article.querySelectorAll("img").forEach((img) => {
          img.removeAttribute("loading");
          img.setAttribute("src", img.src); // absolute file URL
        });

        article.querySelectorAll("a[href]").forEach((a) => {
          const raw = a.getAttribute("href");
          if (raw.startsWith("#")) {
            a.setAttribute("href", "#" + prefix + "--" + decodeURIComponent(raw.slice(1)));
            return;
          }
          const target = toKey(a.href);
          if (!target) return; // a web address: leave it alone
          const pageTarget = target.path.replace(/index\.html$/, "");
          if (inBook.includes(pageTarget)) {
            const p = "p-" + (pageTarget.replace(/\/$/, "").replace(/[^a-z0-9]+/gi, "-") || "home");
            a.setAttribute("href", "#" + (target.hash ? p + "--" + decodeURIComponent(target.hash) : p));
          } else if (/^assets\//.test(target.path)) {
            // A picture linked to its own full-size file: just show the picture.
            a.replaceWith(...a.childNodes);
          } else {
            // Downloads and site-only pages: point at the website.
            a.setAttribute("href", siteUrl + target.path + (target.hash ? "#" + target.hash : ""));
          }
        });

        // Website-only instructions under pictures make no sense on paper.
        article.querySelectorAll("em").forEach((em) => {
          const tap = /^Tap or click the picture to open it full size\.\s*/;
          if (em.childElementCount === 0 && tap.test(em.textContent)) em.textContent = em.textContent.replace(tap, "");
        });

        const h1 = article.querySelector("h1");
        return { title: h1 ? h1.textContent.trim() : document.title, html: article.innerHTML };
      },
      { key, prefix: anchor(key), inBook: [...inBook], siteRoot, siteUrl: SITE_URL },
    );
    chapters.push({ key, ...chapter });
    console.log(`  read ${key}`);
  }

  // 3. One print page.
  // A saved PDF gets old, so its link lists what has changed since this version.
  const changes = published.commit ? `${REPO_URL}/compare/${published.commit}...main` : `${REPO_URL}/commits/main`;
  const css = pathToFileURL(path.join(ROOT, "tools", "pdf", "print.css")).href;
  const cover = pathToFileURL(path.join(ROOT, "assets", "cover", "cover.svg")).href;

  const contents = chapters
    .map((c) => `<li><a href="#${anchor(c.key)}">${escapeHtml(c.title)}</a></li>`)
    .join("\n");
  const body = chapters
    .map((c) => `<section class="chapter" id="${anchor(c.key)}">\n${c.html}\n</section>`)
    .join("\n");

  const html = `<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<title>Secure by Design, Minus the Smoke and Mirrors</title>
<meta name="author" content="Iain Frame">
<meta name="description" content="Unofficial. Not MOD or NCSC endorsed.">
<link rel="stylesheet" href="${css}">
</head>
<body>
<section class="cover"><img src="${cover}" alt="Front cover: Secure by Design, Minus the Smoke and Mirrors. Unofficial, not MOD or NCSC endorsed."></section>
<section class="notice">
  <p class="notice-banner">Unofficial. Not MOD or NCSC endorsed.</p>
  <h1 class="notice-title">Secure by Design, Minus the Smoke and Mirrors</h1>
  <p class="notice-sub">An unofficial, plain-English field manual for UK Secure by Design</p>
  <p class="notice-author">Iain Frame</p>
  <div class="notice-small">
    <p>This book is not written, endorsed or approved by the Ministry of Defence, the NCSC or any other part of government. All examples are notional. It is no substitute for your SRO, your contract or your security authorities.</p>
    <p>Text and evidence tests: CC BY 4.0. Code: MIT. Def Stan 05-138 identifiers are Crown copyright and appear only for cross-reference.</p>
    <p>${escapeHtml(published.line)} · <a href="${changes}">What's changed since</a></p>
    <p>The website is the current version: <a href="${SITE_URL}">${SITE_URL}</a></p>
  </div>
</section>
<nav class="contents">
  <h1>Contents</h1>
  <ul>
${contents}
  </ul>
</nav>
${body}
</body>
</html>
`;
  await mkdir(WORK_DIR, { recursive: true });
  const printFile = path.join(WORK_DIR, "book.html");
  await writeFile(printFile, html);

  // 4. Print it.
  await page.goto(pathToFileURL(printFile).href, { waitUntil: "load" });
  await page.evaluate(async () => {
    await document.fonts.ready;
    const broken = [...document.images].filter((i) => !i.complete || i.naturalWidth === 0).map((i) => i.src);
    if (broken.length) throw new Error("Pictures that didn't load: " + broken.join(", "));
  });
  await mkdir(OUT_DIR, { recursive: true });
  const outFile = path.join(OUT_DIR, OUT_NAME);
  await page.pdf({
    path: outFile,
    format: "A4",
    preferCSSPageSize: true,
    printBackground: true,
    displayHeaderFooter: false,
    outline: true,
    tagged: true,
  });

  if (blocked.length) {
    throw new Error("Pages asked for outside addresses, which were refused:\n  " + blocked.join("\n  "));
  }
  console.log(`${chapters.length} chapters, written to ${path.relative(ROOT, outFile)}`);
} finally {
  await browser.close();
}
