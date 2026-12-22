"""Give each kind of quote box its own class, so the site can style it.

The Markdown stays plain: a box is a blockquote whose first words, in bold,
say what it is ("Notional example.", "Already in service?" and so on). This
hook reads those words and adds a class. Anything it doesn't recognise is
left as a plain, quiet quote.

Plain standard-library Python: no network, nothing run, nothing installed.
"""

import re

# Opening bold words -> class. First match wins.
KINDS = [
    ("Unofficial.", "sbd-banner"),
    ("Notional", "sbd-notional"),
    ("Myth", "sbd-myth"),
    ("Already in service?", "sbd-orient"),
    ("For the SRO.", "sbd-orient"),
    ("Automate, or fall behind.", "sbd-view"),
    ("The author's view.", "sbd-view"),
    ("The short version", "sbd-line"),
]

OPENING = re.compile(r"<blockquote>(\s*<p><strong>)(.*?)</strong>", re.DOTALL)


def on_page_content(html, page, config, files):
    def classify(match):
        lead = match.group(2).strip()
        for start, cls in KINDS:
            if lead.startswith(start):
                return f'<blockquote class="{cls}">{match.group(1)}{match.group(2)}</strong>'
        return match.group(0)

    return OPENING.sub(classify, html)
