"""Swap each ```mermaid block for its pre-drawn SVG picture.

The pictures are drawn at build time by tools/render-diagrams.mjs (run
"npm run diagrams" first). This keeps the website free of outside scripts,
so it works on locked-down networks, and the diagrams print properly.

The Markdown sources stay as Mermaid text, so they are still easy to edit.
Plain standard-library Python: no network, nothing run, nothing installed.
"""

import hashlib
import logging
import os
import posixpath
import re

log = logging.getLogger("mkdocs.hooks.static_diagrams")

DIAGRAM_DIR = "assets/diagrams"  # relative to docs/

# Same rule as the drawing script: a fence line of ```mermaid, the diagram, then ```.
FENCE = re.compile(r"^```mermaid[ \t]*\n(.*?)\n```[ \t]*$", re.MULTILINE | re.DOTALL)


def fingerprint(source):
    """Short SHA-256 of the diagram text. Must match render-diagrams.mjs."""
    text = source.replace("\r\n", "\n").strip()
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]


def on_page_markdown(markdown, page, config, files):
    page_dir = posixpath.dirname(page.file.src_uri)
    missing = []

    def swap(match):
        name = fingerprint(match.group(1)) + ".svg"
        on_disk = os.path.join(config["docs_dir"], DIAGRAM_DIR, name)
        if not os.path.isfile(on_disk):
            missing.append(name)
        link = posixpath.relpath(posixpath.join(DIAGRAM_DIR, name), page_dir or ".")
        return '![Diagram](' + link + '){ .sbd-diagram loading=lazy }'

    markdown = FENCE.sub(swap, markdown.replace("\r\n", "\n"))
    for name in missing:
        log.error(
            "%s: no picture for a diagram (%s). Run 'npm run diagrams' and build again.",
            page.file.src_uri,
            name,
        )
    return markdown
