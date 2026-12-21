"""Set chapter titles like a book: a small label, the title, and the "or..." line.

"Chapter 1: Context, or what on earth are we building?" becomes
"CHAPTER 1" over "Context" over "or what on earth are we building?".
The joining words stay in the page, hidden from sight, so the title still
reads and copies as one sentence, and the PDF contents list is unchanged.

Plain standard-library Python: no network, nothing run, nothing installed.
"""

import re

H1 = re.compile(r'<h1 id="([^"]*)">(.*?)(<a class="headerlink".*?</a>)?</h1>', re.DOTALL)
LABEL = re.compile(r"^(Chapter \d+|Worked example \d+|Appendix [A-Z]|Introduction): (.*)$", re.DOTALL)


def on_page_content(html, page, config, files):
    match = H1.search(html)
    if not match:
        return html
    anchor, text, link = match.group(1), match.group(2).strip(), match.group(3) or ""

    label = None
    found = LABEL.match(text)
    if found:
        label, text = found.group(1), found.group(2)
    main, sep, sub = text.partition(", or ")
    if not label and not sep:
        return html

    parts = []
    if label:
        parts.append(f'<span class="sbd-title-label">{label}</span><span class="sbd-sr">: </span>')
    parts.append(f'<span class="sbd-title-main">{main[:1].upper()}{main[1:]}</span>')
    if sep:
        parts.append(f'<span class="sbd-title-sub"><span class="sbd-sr">, </span>or {sub}</span>')
    title = f'<h1 class="sbd-title" id="{anchor}">{"".join(parts)}{link}</h1>'
    return html[: match.start()] + title + html[match.end():]
