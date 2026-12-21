"""Rebuild everything the lens scripts produce, in one go.

You don't need to run this to use the book: everything it makes is already
in the repository. Run it only after changing the list of tests in
data/evidence-tests.csv.

What it needs: Python 3. Nothing else. No extra packages, no internet
connection, no administrator rights.

From the book's folder, type:
    python lens/build_all.py

It will:
    1. check the list of tests, and stop with a plain message if something's wrong
    2. rebuild Appendix A (the evidence test set)
    3. run the three lenses and write their lists into lens/output
    4. rebuild Appendix B (the lenses)
    5. run Lens 4 over each worked example's risks and controls, and refresh
       the generated tables on that example's page

It reads the files in data/ and writes only to lens/output/ and to pages in
docs/manual/. It touches nothing else.
"""

import os

import build_appendix
import lens_capability
import lens_framework
import lens_gaps
import lens_supplier
from sbd_data import BANNER, MANUAL, ROOT, load

PAGE = os.path.join(MANUAL, "appendix-b-lenses.md")

# Worked examples that Lens 4 runs over: (name in data/examples, the
# supplier's contracted 05-138 level, the page whose tables it refreshes).
WORKED_EXAMPLES = [
    ("spanner", "L2", "worked-example-lenses.md"),
    ("spanner-golive", "L2", "worked-example-remediation.md"),
    ("drone", "L1", "worked-example-medium-system.md"),
]

# The lists the website offers for download (see hooks/downloads.py).
DOWNLOADS = [
    "tests-by-csf-2.0.csv",
    "tests-by-csf-1.1.csv",
    "tests-by-caf-3.1.csv",
    "05-138-controls-and-tests.csv",
    "csf-2.0-outcomes-without-a-test.csv",
    "tests-without-a-05-138-link.csv",
]


def main():
    print(build_appendix.build_page())

    tests, controls = load()
    sections, files = [], []
    for lens in (lens_framework, lens_supplier, lens_gaps):
        written, text = lens.run(tests, controls)
        files += written
        sections.append(text)

    intro = [
        BANNER,
        "",
        "# Appendix B: Lenses",
        "",
        "One list of tests, looked at three ways. That's what *map once, comply many* "
        "means in practice: you keep a single version of the truth (Appendix A), and "
        "each framework is just a different way of looking at it.",
        "",
        "Each lens below also comes as a plain list you can open in Excel, in the "
        "`lens/output` folder. Filter it, sort it, paste it into your own tracker. "
        "You don't need to run anything to use them.",
        "",
        "**Download the lists:** "
        + ", ".join("[%s](../files/lens-output/%s)" % (n, n) for n in DOWNLOADS)
        + ". Or [everything in one zip](../files/sbd-minus-smoke-and-mirrors-files.zip). "
        "More on what's what in [Get the files](../get-the-files.md).",
        "",
        "| Lens | Question it answers | Most useful for |",
        "|---|---|---|",
        "| 1. CSF outcomes | Which tests tell me what evidence to look for when scoring CAAT? "
        "And if I report against CAF, where do I start? | DTSLs |",
        "| 2. 05-138 levels | Which of my contracted controls line up with the tests? | Suppliers |",
        "| 3. Gaps | What isn't covered, and is that on purpose? | Everyone |",
        "| 4. One capability | For my risks and controls: what's my CAAT target, what can "
        "my supplier reuse, and what does my SRO need to decide? | Everyone; see "
        "[worked example 2](worked-example-lenses.md) |",
        "",
    ]
    outro = [
        "## Where these come from",
        "",
        "Everything on this page is produced from two plain lists in the `data` folder: "
        "the book's tests, and the 05-138 control IDs with their CSF and CAF links from "
        "MOD's published Issue 4 mapping. If you change the tests, the lenses can be rebuilt to match. How to do "
        "that, and why you probably don't need to, is in the book's README.",
        "",
        "Lists written: " + ", ".join("`%s`" % f for f in files) + ".",
        "",
    ]
    with open(PAGE, "w", encoding="utf-8") as f:
        f.write("\n".join(intro + sections + outro))
    print("Wrote %s and %d lists in lens/output." % (os.path.relpath(PAGE, ROOT), len(files)))

    for name, level, page in WORKED_EXAMPLES:
        written, md = lens_capability.run(name, level, tests, controls)
        if written is None:
            print("Problems in the %s example, so its page was left alone:" % name)
            for p in md:
                print("  - " + p)
            continue
        lens_capability.fill_page(os.path.join(MANUAL, page), md)
        print("Ran Lens 4 over %s: refreshed docs/manual/%s and %d lists." % (
            name, page, len(written)))


if __name__ == "__main__":
    main()
