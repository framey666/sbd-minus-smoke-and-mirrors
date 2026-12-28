"""Makes the Kindle (EPUB) edition from the website that MkDocs just built.

Same words as the website, set for a small screen:
- wide tables become entries, one per row, because a seven-column table on a
  six-inch screen is a punishment
- wide left-to-right diagrams are redrawn top to bottom
- the big seven-steps figure is also shown a few steps at a time

Run from the repository root, after `npm run diagrams` and `mkdocs build`:
    python tools/epub/build-epub.py
Needs requirements-docs.txt and the site's Node tools (npm ci).
"""

import copy
import hashlib
import html
import json
import os
import posixpath
import re
import shutil
import subprocess
import uuid
import zipfile
from datetime import datetime, timezone
from urllib.parse import unquote
from xml.etree import ElementTree

import yaml
from bs4 import BeautifulSoup, Comment
from PIL import Image

REPO_URL = "https://github.com/framey666/sbd-minus-smoke-and-mirrors"
SITE_URL = "https://framey666.github.io/sbd-minus-smoke-and-mirrors/"
TITLE = "Secure by Design, Minus the Smoke and Mirrors"
BANNER = "Unofficial. Not MOD or NCSC endorsed."
SKIP = {"index.md", "get-the-files.md"}
HERE = os.path.dirname(os.path.abspath(__file__))
WORK = "build/epub"
OUT = "site/files/sbd-minus-smoke-and-mirrors.epub"
FENCE = re.compile(r"^```mermaid[ \t]*\n(.*?)\n```[ \t]*$", re.M | re.S)

# The seven-steps figure in readable slices: (name, caption, x from, x to).
SLICES = [
    ("steps-a", "Steps 1 and 2, with the training and CAAT lanes underneath", 20, 706),
    ("steps-b", "Step 3", 706, 1016),
    ("steps-c", "Step 4", 1016, 1706),
    ("steps-d", "Step 5", 1706, 1994),
    ("steps-e", "Steps 6 and 7", 1994, 2690),
]

esc = html.escape


# ---------------------------------------------------------------- page order

def slug(src):
    return re.sub(r"[^a-z0-9]+", "-", src.removesuffix(".md").lower())


class Loader(yaml.SafeLoader):
    pass


Loader.add_multi_constructor("", lambda loader, suffix, node: None)  # ignore !!python tags
with open("mkdocs.yml", encoding="utf-8") as handle:
    nav = yaml.load(handle, Loader)["nav"]

parts = []  # (part title or None, [page sources])
for item in nav:
    (name, value), = item.items()
    pages = [value] if isinstance(value, str) else [next(iter(p.values())) for p in value]
    pages = [p for p in pages if p not in SKIP]
    if pages:
        parts.append((None if isinstance(value, str) else name, pages))
order = [p for _, pages in parts for p in pages]


def built(src):
    return f"site/{src.removesuffix('.md')}/index.html"


# ------------------------------------------------------------------ pictures

shutil.rmtree(WORK, ignore_errors=True)
os.makedirs(WORK + "/images")
jobs = []
for src in order:
    with open("docs/" + src, encoding="utf-8") as handle:
        text = handle.read()
    for match in FENCE.finditer(text):
        source = match.group(1)
        name = hashlib.sha256(source.strip().encode()).hexdigest()[:16]
        with open(f"docs/assets/diagrams/{name}.svg", encoding="utf-8") as handle:
            box = re.search(r'viewBox="([^"]*)"', handle.read()).group(1).split()
        if float(box[2]) / float(box[3]) > 2 and "flowchart LR" in source:
            source = source.replace("flowchart LR", "flowchart TB", 1)
        jobs.append({"name": name, "mermaid": source})
for name in ("sbd-ten-principles", "sbd-seven-steps"):
    jobs.append({"name": name, "svg": f"docs/assets/figures/{name}.svg"})
for name, _, x0, x1 in SLICES:
    jobs.append({"name": name, "svg": "docs/assets/figures/sbd-seven-steps.svg",
                 "crop": [x0, 125, x1 - x0, 730], "drop": ["Assurance loop:"]})
for title, pages in parts:
    if title:
        jobs.append({"name": "part-" + slug(pages[0]), "page": os.path.abspath(built(pages[0]))})
with open(WORK + "/jobs.json", "w", encoding="utf-8") as handle:
    json.dump(jobs, handle)
subprocess.run(["node", HERE + "/render-images.mjs", WORK + "/jobs.json", WORK + "/images"], check=True)
with open(WORK + "/images/sizes.json", encoding="utf-8") as handle:
    sizes = json.load(handle)
for name in sizes:  # flat, small, no transparency
    path = f"{WORK}/images/{name}.png"
    with Image.open(path) as im:
        im = im.convert("RGB").quantize(128)
    im.save(path)
Image.open("assets/cover/cover.png").convert("RGB").save(WORK + "/images/cover.jpg", quality=88)


def picture(name, alt, caption=""):
    w, h = sizes[name]
    # Never taller than the screen; never blown up past comfortable text size.
    width = round(min(100, 118 * w / h, max(45, w / 6)))
    cap = f'<p class="caption">{esc(caption)}</p>' if caption else ""
    return (f'<div class="picture"><img src="images/{name}.png" alt="{esc(alt)}" '
            f'style="width:{width}%"/>{cap}</div>')


def principles_as_text():
    """The ten-principles figure's own words, as a list."""
    with open("docs/assets/figures/sbd-ten-principles.svg", encoding="utf-8") as handle:
        words = [html.unescape(t) for t in re.findall(r"<text[^>]*>([^<]*)</text>", handle.read())]
    found = {}
    for i, word in enumerate(words):
        if word.isdigit():
            points = []
            for later in words[i + 2:]:
                if not later.startswith("• "):
                    break
                points.append(later[2:])
            found[int(word)] = (words[i + 1], points)
    assert sorted(found) == list(range(1, 11)), "ten-principles figure has changed shape"
    items = []
    for n in sorted(found):
        head, points = found[n]
        if not points:
            head, _, rest = head.partition(": ")
            points = [rest]
        items.append(f"<li><b>{esc(head)}</b>: {esc('; '.join(points))}</li>")
    return "<p>The same ten in words, for smaller screens:</p><ol>" + "".join(items) + "</ol>"


# -------------------------------------------------------------------- tables

def inner(cell):
    """A cell's contents on one line: line breaks become semicolons."""
    cell = copy.copy(cell)
    for br in cell.find_all("br"):
        br.replace_with("; ")
    return cell.decode_contents().strip()


def read_table(table):
    rows = [r.find_all(["th", "td"]) for r in table.find_all("tr")]
    return rows[0], rows[1:]


def heads_of(table):
    return tuple(h.get_text(strip=True) for h in read_table(table)[0])


def too_wide(table):
    head, rows = read_table(table)
    total = sum(max(len(r[i].get_text()) for r in [head] + rows) for i in range(len(head)))
    if len(head) >= 5:
        return total > 95
    return total > {4: 60, 3: 260}.get(len(head), 10**6)


def as_entries(table):
    head, rows = read_table(table)
    names = [h.get_text(strip=True) for h in head]
    if len(names) > 3 and all(re.fullmatch(r"R\d+", n) for n in names[1:]):
        # Risks across the top: turn it round, one entry per risk.
        entries = [(names[c], [(r[0].get_text(strip=True), inner(r[c])) for r in rows])
                   for c in range(1, len(names))]
    else:
        entries = []
        for r in rows:
            first = inner(r[0])
            start = 1
            if names[0] in ("ID", "#", "Level") and names[1] != "Flow" and len(r[1].get_text()) < 200:
                name, start = f"{first}. {inner(r[1])}", 2
            elif names[0].startswith(("If ", "Minutes")) or (names[0] != "Term" and re.fullmatch(r"[A-Z]{0,3}[-.]?[A-Z0-9.-]*\d", r[0].get_text())):
                name = f"{esc(names[0])}: {first}"  # a bare code needs its heading
            else:
                name = first
            entries.append((name, [(names[i], inner(r[i])) for i in range(start, len(r))]))
    out = []
    for name, fields in entries:
        lines = "".join(
            f'<p class="field"><span class="fieldname">{esc(k)}:</span> {v}</p>' if k else f'<p class="field">{v}</p>'
            for k, v in fields if v)
        out.append(f'<div class="entry"><p class="name">{name}</p>{lines}</div>')
    return '<div class="entries">' + "".join(out) + "</div>"


# ------------------------------------------------------------------ chapters

def fragment(markup):
    return BeautifulSoup(markup, "lxml").body


def swap(node, markup):
    for new in list(fragment(markup).contents):
        node.insert_before(new)
    node.decompose()


def xhtml(title, body, kind="", cls=""):
    kind = f' epub:type="{kind}"' if kind else ""
    cls = f' class="{cls}"' if cls else ""
    return f"""<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="en-GB" xml:lang="en-GB">
<head><meta charset="utf-8"/><title>{esc(title)}</title><link rel="stylesheet" type="text/css" href="epub.css"/></head>
<body><section{kind}{cls}>
{body}
</section></body>
</html>
"""


def chapter(src):
    with open(built(src), encoding="utf-8") as handle:
        article = BeautifulSoup(handle, "lxml").select_one("article.md-content__inner")
    for junk in article.select(".headerlink, .md-content__button, .md-source-file, .sbd-part-opener, blockquote.sbd-banner"):
        junk.decompose()
    for comment in article.find_all(string=lambda s: isinstance(s, Comment)):
        comment.extract()

    h1 = article.find("h1")
    label = h1.select_one(".sbd-title-label")
    main = h1.select_one(".sbd-title-main")
    sub = h1.select_one(".sbd-title-sub")
    title = main.get_text(strip=True) if main else h1.get_text(strip=True)
    markup = esc(title)
    if label:
        markup = f'<span class="label">{esc(label.get_text(strip=True))}</span> ' + markup
        title = f"{label.get_text(strip=True)}: {title}"
    if sub:
        for sr in sub.select(".sbd-sr"):
            sr.decompose()
        markup += f' <span class="sub">{esc(sub.get_text(strip=True))}</span>'
    swap(h1, f'<h1 id="{h1["id"]}">{markup}</h1>')

    # Links. Pictures linked to their own full-size file lose the link.
    here = posixpath.dirname(built(src).removeprefix("site/")) + "/"
    for a in article.find_all("a", href=True):
        href = a["href"]
        if re.match(r"[a-z]+:", href) or href.startswith("#"):
            continue
        target, _, anchor = href.partition("#")
        target = posixpath.normpath(posixpath.join(here, target))
        source = target.removesuffix("/index.html") + ".md"
        if source in order:
            a["href"] = slug(source) + ".xhtml" + ("#" + anchor if anchor else "")
        elif target.startswith("assets/"):
            a.unwrap()
        else:
            slash = "/" if os.path.isdir("site/" + target) and target != "." else ""
            a["href"] = SITE_URL + ("" if target == "." else target) + slash + ("#" + anchor if anchor else "")

    # Website-only instructions under pictures.
    for em in article.find_all("em"):
        if em.string and em.string.startswith("Tap or click the picture"):
            em.string = em.string.split(". ", 1)[1]

    for img in article.find_all("img"):
        name = posixpath.basename(img["src"]).removesuffix(".svg")
        alt = img.get("alt") or "Diagram"
        if alt == "Diagram":
            alt = "Diagram: " + img.find_previous(["h1", "h2", "h3"]).get_text(" ", strip=True)
        block = picture(name, alt)
        if name == "sbd-ten-principles":
            block += principles_as_text()
        if name == "sbd-seven-steps":
            block += "<p>The same picture a few steps at a time, for smaller screens:</p>"
            block += "".join(picture(n, f"The seven steps as one flow, close up: {c}", c) for n, c, _, _ in SLICES)
        holder = img.parent
        assert holder.name == "p" and not holder.get_text(strip=True), f"{src}: picture inside text"
        swap(holder, block)

    tables = article.find_all("table")
    wide = {heads_of(t) for t in tables if too_wide(t)}  # same headings, same treatment
    for table in tables:
        if heads_of(table) in wide:
            swap(table, as_entries(table))

    for pre in article.find_all("pre"):
        pre.string = pre.get_text()
    for tag in article.find_all(True):
        for attr in ("loading", "align", "data-md-component", "markdown"):
            tag.attrs.pop(attr, None)
        if any(c.startswith("sbd-") for c in tag.get("class", [])):
            del tag["class"]
    banner = f'<p class="banner">{BANNER} All examples are notional.</p>'
    # formatter "minimal" writes &, < and > only, which is what XHTML wants.
    return title, banner + article.decode_contents(formatter="minimal")


docs = []  # (file name, title, xhtml)
toc = []   # (file name, title, [(file name, title)])
with open("site/index.html", encoding="utf-8") as handle:
    published = BeautifulSoup(handle, "lxml").select_one(".sbd-published")
line = " ".join(published.select_one(".sbd-published__line").get_text().split())
commit = published.get("data-commit")
changes = f"{REPO_URL}/compare/{commit}...main" if commit else f"{REPO_URL}/commits/main"
notice = f"""<h1>{TITLE}</h1>
<p>An unofficial, plain-English field manual for UK Secure by Design</p>
<p>Iain Frame</p>
<p><b>{BANNER}</b></p>
<p>This book is not written, endorsed or approved by the Ministry of Defence, the NCSC or any other part of government. All examples are notional. It is no substitute for your SRO, your contract or your security authorities.</p>
<p>Text and evidence tests: CC BY 4.0. Code: MIT. Def Stan 05-138 identifiers are Crown copyright and appear only for cross-reference.</p>
<p>In this edition, wide tables are set as entries, one per row. Where the text mentions a column, look for the label in italics.</p>
<p>{esc(line)}. <a href="{changes}">What's changed since</a></p>
<p>The website is the current version: <a href="{SITE_URL}">{SITE_URL}</a></p>"""
docs.append(("notice", "Notice", xhtml("Notice", notice, "frontmatter")))
for part, pages in parts:
    children = []
    if part:
        number, _, name = part.partition(": ")
        first = "part-" + slug(pages[0])
        body = (f'<h1><span class="label">{esc(number)}</span> {esc(name)}</h1>'
                f'<div class="picture"><img src="images/{first}.png" alt="Line drawing for {esc(part)}" style="width:80%"/></div>')
        docs.append((first, part, xhtml(part, body, "part", "part")))
    for src in pages:
        title, body = chapter(src)
        docs.append((slug(src), title, xhtml(title, body, "chapter")))
        children.append((slug(src), title))
    if part:
        toc.append((first, part, children))
    else:
        toc.extend((f, t, []) for f, t in children)

# ------------------------------------------------------------------- package

def nav_list(items):
    out = "<ol>"
    for f, t, *kids in items:
        out += f'<li><a href="{f}.xhtml">{esc(t)}</a>' + (nav_list(kids[0]) if kids and kids[0] else "") + "</li>"
    return out + "</ol>"


nav_body = f'<nav epub:type="toc" id="toc"><h1>Contents</h1>{nav_list(toc)}</nav>'
nav_doc = xhtml("Contents", nav_body, "", "contents")

counter = 0


def nav_points(items):
    global counter
    out = ""
    for f, t, *kids in items:
        counter += 1
        out += (f'<navPoint id="n{counter}" playOrder="{counter}"><navLabel><text>{esc(t)}</text></navLabel>'
                f'<content src="{f}.xhtml"/>' + (nav_points(kids[0]) if kids else "") + "</navPoint>")
    return out


uid = "urn:uuid:" + str(uuid.uuid5(uuid.NAMESPACE_URL, SITE_URL + "epub"))
ncx = f"""<?xml version="1.0" encoding="utf-8"?>
<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1"><head><meta name="dtb:uid" content="{uid}"/><meta name="dtb:depth" content="2"/><meta name="dtb:totalPageCount" content="0"/><meta name="dtb:maxPageNumber" content="0"/></head>
<docTitle><text>{TITLE}</text></docTitle><navMap>{nav_points(toc)}</navMap></ncx>
"""
used = sorted(set(re.findall(r'images/([\w-]+\.png)', "".join(d[2] for d in docs))))
manifest = "".join(f'<item id="{f}" href="{f}.xhtml" media-type="application/xhtml+xml"/>\n' for f, _, _ in docs)
manifest += "".join(f'<item id="img-{n[:-4]}" href="images/{n}" media-type="image/png"/>\n' for n in used)
spine = "".join(f'<itemref idref="{f}"/>' for f, _, _ in docs[1:])
now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
opf = f"""<?xml version="1.0" encoding="utf-8"?>
<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="uid" xml:lang="en-GB">
<metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
<dc:identifier id="uid">{uid}</dc:identifier>
<dc:title>{TITLE}</dc:title>
<dc:creator>Iain Frame</dc:creator>
<dc:language>en-GB</dc:language>
<dc:description>An unofficial, plain-English field manual for UK Secure by Design. Not MOD or NCSC endorsed.</dc:description>
<dc:rights>Text CC BY 4.0, code MIT. Iain Frame, 2026.</dc:rights>
<meta property="dcterms:modified">{now}</meta>
<meta name="cover" content="cover"/>
</metadata>
<manifest>
<item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>
<item id="ncx" href="toc.ncx" media-type="application/x-dtbncx+xml"/>
<item id="css" href="epub.css" media-type="text/css"/>
<item id="cover" href="images/cover.jpg" media-type="image/jpeg" properties="cover-image"/>
{manifest}</manifest>
<spine toc="ncx"><itemref idref="notice"/><itemref idref="nav"/>{spine}</spine>
<guide><reference type="toc" title="Contents" href="nav.xhtml"/><reference type="text" title="Start" href="{docs[1][0]}.xhtml"/></guide>
</package>
"""
container = """<?xml version="1.0" encoding="utf-8"?>
<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container"><rootfiles><rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/></rootfiles></container>
"""

def check():
    """Every page must be well-formed, and every link inside the book must land."""
    pages = {f + ".xhtml": ElementTree.fromstring(text) for f, _, text in docs}
    pages["nav.xhtml"] = ElementTree.fromstring(nav_doc)
    ids = {f: {e.get("id") for e in root.iter()} for f, root in pages.items()}
    broken = []
    for f, root in pages.items():
        for link in root.iter("{http://www.w3.org/1999/xhtml}a"):
            href = link.get("href", "")
            if re.match(r"[a-z]+:", href):
                continue
            target, _, anchor = href.partition("#")
            target = target or f
            if target not in pages or (anchor and unquote(anchor) not in ids[target]):
                broken.append(f"{f} -> {href}")
    if broken:
        raise SystemExit("Links in the EPUB that go nowhere:\n  " + "\n  ".join(broken))


check()
os.makedirs(os.path.dirname(OUT), exist_ok=True)
with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr("mimetype", "application/epub+zip", zipfile.ZIP_STORED)
    z.writestr("META-INF/container.xml", container)
    z.writestr("OEBPS/content.opf", opf)
    z.writestr("OEBPS/toc.ncx", ncx)
    z.writestr("OEBPS/nav.xhtml", nav_doc)
    z.write(HERE + "/epub.css", "OEBPS/epub.css")
    for f, _, text in docs:
        z.writestr(f"OEBPS/{f}.xhtml", text)
    for n in ["cover.jpg"] + used:
        z.write(f"{WORK}/images/{n}", "OEBPS/images/" + n)
print(f"{len(order)} chapters, {len(used)} pictures, {os.path.getsize(OUT) / 1e6:.1f} MB: {OUT}")
