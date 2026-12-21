"""Put the line drawings into the pages.

The drawings in docs/assets/art/ are inlined rather than linked, so they
take their colours from the site's light or dark theme (see site.css).

- The home page's <!-- art:hero --> marker becomes the cover drawing.
- The first page of each part gets a part opener: its drawing and name,
  above the chapter title.

Plain standard-library Python: no network, nothing run, nothing installed.
"""

import os
import re

ART_DIR = os.path.join("assets", "art")  # inside docs/

# First page of each part -> (part number, part name, drawing). Keep the
# names in step with the nav sections in mkdocs.yml.
PARTS = {
    "manual/00-introduction.md": ("Part 1", "Before you start", "intro"),
    "manual/01-context.md": ("Part 2", "The seven steps", "steps"),
    "manual/08-measuring-it.md": ("Part 3", "Measuring and mapping", "beyond"),
    "manual/worked-example-threat-model.md": ("Part 4", "Worked examples", "examples"),
    "manual/appendix-a-evidence-tests.md": ("Part 5", "Reference", "appendices"),
}

MARKER = re.compile(r"<!--\s*art:([a-z-]+)\s*-->")
BANNER_END = re.compile(r'^\s*<blockquote class="sbd-banner">.*?</blockquote>', re.DOTALL)


def _drawing(config, name):
    path = os.path.join(config["docs_dir"], ART_DIR, name + ".svg")
    with open(path, encoding="utf-8") as handle:
        return handle.read().strip()


def on_page_content(html, page, config, files):
    html = MARKER.sub(
        lambda m: f'<div class="sbd-hero sbd-art">{_drawing(config, m.group(1))}</div>', html
    )

    part = PARTS.get(page.file.src_uri)
    if part:
        number, name, art = part
        opener = (
            f'<div class="sbd-part-opener"><span class="sbd-art">{_drawing(config, art)}</span>'
            f'<p class="sbd-part-name"><span class="sbd-part-number">{number}</span>'
            f'<span class="sbd-sr">: </span>{name}</p></div>'
        )
        banner = BANNER_END.match(html)
        cut = banner.end() if banner else 0
        html = html[:cut] + opener + html[cut:]
    return html
