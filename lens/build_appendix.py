"""Build Appendix A (the evidence test set) from the data files.

You don't need to run this to use the book. The appendix it builds is
already in the repository. It's only for rebuilding the page after the
list of tests has changed.

What it needs: Python 3. Nothing else. No extra packages, no internet
connection, no administrator rights. It reads two lists and writes one
page, and touches nothing else.

Reads:
    data/evidence-tests.csv      the book's own evidence tests (the master)
    data/def-stan-05-138-csf.csv Def Stan 05-138 controls and their CSF and CAF
                                 IDs, taken from MOD's published Issue 4 mapping

Writes:
    docs/manual/appendix-a-evidence-tests.md

Run from the repository root:
    python lens/build_appendix.py

It stops with a clear message if a test uses a CSF ID that doesn't exist,
and it lists any IDs in the 05-138 mapping that it couldn't recognise.
"""

import os
import sys

from sbd_data import (BANNER, CAF_3_1_IDS, CSF_1_1, CSF_2_0, MANUAL, ROOT, STEPS, by_id,
                      check_tests, load, split)

OUT = os.path.join(MANUAL, "appendix-a-evidence-tests.md")


def index_05_138(controls):
    """Map each CSF 2.0 ID to the 05-138 controls that MOD maps to it.

    MOD marks some mappings as partial; the data file shows those with a ~.
    """
    full, partial, unknown = {}, {}, []
    for c in controls:
        for raw in split(c["csf_2_0"]):
            is_partial = raw.startswith("~")
            i = raw.lstrip("~")
            if i not in CSF_2_0:
                unknown.append("%s (2.0): %s" % (c["control_id"], i))
                continue
            (partial if is_partial else full).setdefault(i, set()).add(c["control_id"])
        for raw in split(c["csf_1_1"]):
            i = raw.lstrip("~")
            if i not in CSF_1_1:
                unknown.append("%s (1.1): %s" % (c["control_id"], i))
        for i in split(c["caf_3_1"]):
            if i not in CAF_3_1_IDS:
                unknown.append("%s (CAF 3.1): %s" % (c["control_id"], i))
    return full, partial, unknown


def related(test, full, partial):
    f, p = set(), set()
    for i in split(test["csf_2_0"]):
        f |= full.get(i, set())
        p |= partial.get(i, set())
    p -= f
    text = ", ".join(sorted(f, key=by_id))
    if p:
        extra = ", ".join("(%s)" % x for x in sorted(p, key=by_id))
        text = (text + ", " + extra) if text else extra
    return text or "None mapped"


def cell(text):
    return text.replace("|", "/")


def listed(text, sep=", "):
    return sep.join(split(cell(text)))


def build(tests, full, partial, unknown):
    out = []
    add = out.append
    add(BANNER)
    add("")
    add("# Appendix A: The evidence test set")
    add("")
    add("This is the book's single version of the truth. Each row is one test: a thing "
        "you can show, or can't. The tests hang on the seven MOD steps, because that's "
        "the order you'll meet them in. Each is indexed to NIST CSF 2.0, with CSF 1.1 "
        "alongside for anyone still on the older version, and the Def Stan 05-138 "
        "controls that cover the same ground.")
    add("")
    add("There are %d tests. That's deliberate. A test set you can read in one sitting "
        "gets used. A 4,000-row spreadsheet gets filled in." % len(tests))
    add("")
    add("**Download:** [evidence-tests.csv](../files/evidence-tests.csv) (opens in Excel), "
        "or [everything in one zip](../files/sbd-minus-smoke-and-mirrors-files.zip). "
        "More on what's what in [Get the files](../get-the-files.md).")
    add("")
    add("## How to use it")
    add("")
    add("- **Delivery teams:** work down your current step. Each test names the artefact "
        "that answers it, so you produce one thing that satisfies several questions.")
    add("- **Scoring CAAT:** find the CSF outcome you're scoring, find the tests indexed "
        "to it, and apply the Chapter 8 rubric. A test you can't evidence scores 1 at most.")
    add("- **Suppliers:** the 05-138 column shows which of your controls cover the same "
        "ground. Point your customer at that evidence rather than writing it again.")
    add("")
    add("MOD's public guidance says the in-service CAAT question set has 108 questions based "
        "on CSF. CSF 1.1 has exactly 108 outcomes, so the 1.1 column very likely lines up "
        "with today's CAAT questions. That's an inference from the numbers, not something "
        "MOD has said, so check it against your own CAAT record. [The Introduction explains]"
        "(00-introduction.md#why-csf-20-when-caat-looks-like-11) why the book uses 2.0 anyway.")
    add("")
    add("## How it's built")
    add("")
    add("The tests live in one plain list, `data/evidence-tests.csv`, which opens in Excel "
        "or any text editor. That list is the master copy. This page is just a tidier view "
        "of it, produced by a short script.")
    add("")
    add("You don't need to run anything to use these tests. If you want to adapt them, edit "
        "the list in Excel and use that. Rebuilding this page is optional, needs nothing "
        "more than Python 3, and is explained in the book's README. If you do rebuild it, "
        "make your changes in the list rather than on this page, because the page is "
        "rewritten from the list each time.")
    add("")
    add("The CSF 1.1 column is the nearest equivalent, not an exact match: some 2.0 outcomes "
        "are new and have no 1.1 equivalent, shown as a dash. The 05-138 column is worked "
        "out, not hand-picked: it lists every 05-138 control that MOD's published Issue 4 "
        "mapping links to the same CSF 2.0 outcome. Controls in brackets are ones MOD marks "
        "as a partial mapping. Remember MOD's own caveat: 05-138 is written for the whole "
        "supplier organisation, so a mapped control may not cover a single capability on "
        "its own, and the reverse is true too.")
    add("")
    for step, title in STEPS.items():
        rows = [t for t in tests if t["step"] == step]
        if not rows:
            continue
        add("## " + title)
        add("")
        add("| ID | Test | Source artefact | Good enough | CSF 2.0 | CSF 1.1 | Def Stan 05-138 |")
        add("|---|---|---|---|---|---|---|")
        for t in rows:
            add("| %s | %s | %s | %s | %s | %s | %s |" % (
                t["id"], cell(t["test"]), listed(t["source_artefact"]),
                cell(t["good_enough"]), listed(t["csf_2_0"], "<br>"),
                listed(t["csf_1_1"], "<br>") or "-", related(t, full, partial)))
        add("")
    add("## A note on the 05-138 mapping data")
    add("")
    add("`data/def-stan-05-138-csf.csv` holds each 05-138 control's ID, short name, "
        "profile levels, CSF IDs and CAF v3.1 IDs, taken from MOD's published Issue 4 "
        "mapping. It doesn't reproduce the requirement text: read that in the standard itself. A few "
        "IDs in the published mapping have obvious typing errors (for example `ID..AM-08`, "
        "`PA.AA-05`, `PT.AC-02`); those were corrected in the data file. The ones that "
        "couldn't be corrected with confidence are left as published and listed below, so "
        "nobody has to take our word for it.")
    add("")
    if unknown:
        for u in sorted(set(unknown)):
            add("- `%s`" % u)
    else:
        add("None.")
    add("")
    add("## Sources")
    add("")
    add("- NIST, *The NIST Cybersecurity Framework (CSF) 2.0*, CSWP 29, February 2024")
    add("- NIST, *Framework for Improving Critical Infrastructure Cybersecurity*, v1.1, April 2018")
    add("- MOD, *Def Stan 05-138 Issue 4 Mapping v1*, GOV.UK")
    add("- NCSC, *Cyber Assessment Framework*, v3.1, April 2022 (IDs only)")
    add("")
    return "\n".join(out)


def build_page():
    """Check the tests, then write Appendix A. Returns a short report."""
    tests, controls = load()
    problems = check_tests(tests)
    if problems:
        print("Fix these in data/evidence-tests.csv first:")
        for p in problems:
            print("  " + p)
        sys.exit(1)
    full, partial, unknown = index_05_138(controls)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(build(tests, full, partial, unknown))
    report = "Wrote %s: %d tests." % (os.path.relpath(OUT, ROOT), len(tests))
    if unknown:
        report += " %d unrecognised IDs in the 05-138 mapping (listed in the appendix)." % len(set(unknown))
    return report


if __name__ == "__main__":
    print(build_page())
