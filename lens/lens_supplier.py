"""Lens 2: Def Stan 05-138 controls, level by level.

Answers: "My contract says Level 1 (or 2, or 3). Which of my 05-138
controls line up with the book's tests, and which don't?"

A control and a test are linked when MOD's published mapping ties the
control to a CSF 2.0 outcome that the test is indexed to. That's a pointer,
not a proof: a link says "look here", not "this test satisfies that control".

Writes one list into lens/output, ready for Excel (filter on 'levels'):
    05-138-controls-and-tests.csv
"""

from sbd_data import LEVELS, by_id, control_links, split, tests_by_outcome, write_csv

FULL = "Linked"
PARTIAL = "Partly linked"
NONE = "No linked test"
NO_CSF = "No CSF link in MOD's mapping"


def classify(control, index):
    full, partial = control_links(control)
    if not full and not partial:
        return NO_CSF, []
    linked = sorted({t for i in full for t in index.get(i, [])}, key=by_id)
    if linked:
        return FULL, linked
    linked = sorted({t for i in partial for t in index.get(i, [])}, key=by_id)
    if linked:
        return PARTIAL, linked
    return NONE, []


def run(tests, controls):
    index = tests_by_outcome(tests)
    results = []
    for c in controls:
        status, linked = classify(c, index)
        results.append((c, status, linked))

    rows = [[c["control_id"], c["short_name"], c["levels"], "; ".join(split(c["csf_2_0"])),
             "; ".join(split(c["caf_3_1"])), status, "; ".join(linked)] for c, status, linked in results]
    files = [write_csv("05-138-controls-and-tests.csv",
                       ["control_id", "short_name", "levels", "csf_2_0",
                        "caf_3_1", "status", "linked_tests"], rows)]

    md = []
    add = md.append
    add("## Lens 2: Def Stan 05-138, level by level")
    add("")
    add("Use this if you're a supplier. Find your contracted level, and see how far the "
        "book's tests line up with the controls you're already working to. Where they "
        "line up, the same evidence can serve both your 05-138 obligations and your "
        "customer's Secure by Design questions. Answer once, reuse often.")
    add("")
    add("| Level | Controls at this level | %s | %s | %s | %s |" % (FULL, PARTIAL, NONE, NO_CSF))
    add("|---|---|---|---|---|---|")
    for level in LEVELS:
        at = [(c, s) for c, s, _ in results if level in c["levels"].split()]
        counts = [sum(1 for _, s in at if s == k) for k in (FULL, PARTIAL, NONE, NO_CSF)]
        add("| %s | %d | %d | %d | %d | %d |" % ((level, len(at)) + tuple(counts)))
    add("")
    add("Two things to bear in mind. First, *linked* means \"look here\", not "
        "\"this test satisfies that control\". The link comes from both pointing at the "
        "same CSF outcome. Second, 05-138 covers your whole organisation, and the tests "
        "cover one capability. Many controls with no linked test are organisational: "
        "they're exactly the kind of evidence Chapter 5 says to inherit rather than "
        "redo for each contract.")
    add("")
    add("### Level 1 controls with no linked test")
    add("")
    add("Level 1 is shown here as the example. The full list for every level is in "
        "`lens/output/05-138-controls-and-tests.csv`; filter the levels column for yours.")
    add("")
    add("Most of these have no link simply because MOD's mapping doesn't tie them to any "
        "CSF outcome, so no lens can link them automatically. That doesn't make them "
        "unimportant (patch management is one of them). Check those by hand against "
        "the tests in Appendix A.")
    add("")
    add("| Control | Name | Why |")
    add("|---|---|---|")
    for c, status, _ in sorted(results, key=lambda r: by_id(r[0]["control_id"])):
        if "L1" in c["levels"].split() and status in (NONE, NO_CSF):
            add("| %s | %s | %s |" % (c["control_id"], c["short_name"], status))
    add("")
    return files, "\n".join(md)
