"""Work out the "Published ..." line at the foot of every page and in the PDF.

Why: a printed page or a saved PDF should say how old it is, so a reader can
tell whether they're holding the current version.

The time is when the site was built, in UK time (so it follows the clocks when
they change). The version is the commit being published, which GitHub Actions
provides. A build on your own computer has neither a publish date nor a
version worth quoting, so it calls itself a preview.

overrides/partials/copyright.html shows the line on the website, and
tools/pdf/build-pdf.mjs copies it from the finished home page into the PDF, so
the two always match.
Plain standard-library Python: no network, nothing run, nothing installed.
"""

import os
from datetime import datetime, timezone
from zoneinfo import ZoneInfo


def _uk_time(moment):
    uk = moment.astimezone(ZoneInfo("Europe/London"))
    return f"{uk.day} {uk:%B %Y, %H:%M} (UK time)"


def on_config(config):
    commit = os.environ.get("GITHUB_SHA", "")
    config.extra["published"] = {
        "label": "Published" if commit else "Preview, built",
        "when": _uk_time(datetime.now(timezone.utc)),
        "commit": commit,
        "version": commit[:7],
    }
    return config
