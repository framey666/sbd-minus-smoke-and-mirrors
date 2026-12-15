"""Lens 3: gaps, both ways.

Answers two questions:
    Which CSF outcomes have no test? (Left out on purpose, or missed?)
    Which tests have no Def Stan 05-138 equivalent?

Writes two lists into lens/output, ready for Excel:
    csf-2.0-outcomes-without-a-test.csv
    tests-without-a-05-138-link.csv
"""

from sbd_data import (CSF_2_0, FUNCTIONS, by_id, control_links, split,
                      tests_by_outcome, write_csv)

# Outcomes that are usually set once for the whole organisation and inherited
# by each capability, rather than tested capability by capability.
NOTES = {
    "GV": "Usually organisational: inherit it, with evidence (Chapter 4)",
}


def run(tests, controls):
    index = tests_by_outcome(tests)
    untested = sorted(CSF_2_0 - set(index), key=by_id)

    linked_outcomes = set()
    for c in controls:
        full, partial = control_links(c)
        linked_outcomes |= full | partial
    lonely = [t for t in tests if not set(split(t["csf_2_0"])) & linked_outcomes]

    files = [
        write_csv("csf-2.0-outcomes-without-a-test.csv",
                  ["function", "outcome", "note"],
                  [[FUNCTIONS[o[:2]], o, NOTES.get(o[:2], "")] for o in untested]),
        write_csv("tests-without-a-05-138-link.csv",
                  ["test", "step", "csf_2_0", "test_text"],
                  [[t["id"], t["step"], "; ".join(split(t["csf_2_0"])), t["test"]] for t in lonely]),
    ]

    md = []
    add = md.append
    add("## Lens 3: gaps, both ways")
    add("")
    add("This one keeps the book honest. A test set that claims to cover everything "
        "is either enormous or fibbing.")
    add("")
    add("### CSF 2.0 outcomes with no test")
    add("")
    add("%d of %d outcomes have no test of their own. That's deliberate for most of "
        "them, but you should be able to say why for each one that matters to your "
        "capability." % (len(untested), len(CSF_2_0)))
    add("")
    add("| Function | Outcomes with no test | Usual reason |")
    add("|---|---|---|")
    reasons = {
        "Govern": "Set once for the organisation and inherited (Chapter 4)",
        "Identify": "Covered by a broader test, or not applicable at capability level",
        "Protect": "Detail beneath a broader test; add a test if your threat model needs it",
        "Detect": "Detail beneath the monitoring tests (T4.07, T7.02)",
        "Respond": "Detail of the incident response plan (T6.10) and its exercise (T6.05)",
        "Recover": "Detail of BC/DR (T6.07) and the incident response plan (T6.10)",
    }
    for code, name in FUNCTIONS.items():
        mine = [o for o in untested if o.startswith(code)]
        if mine:
            add("| %s | %s | %s |" % (name, ", ".join(mine), reasons[name]))
    add("")
    add("If any of these is a real gap for your capability, add a test to "
        "`data/evidence-tests.csv`. That's the point of keeping it as a plain list.")
    add("")
    add("### Tests with no Def Stan 05-138 link")
    add("")
    if lonely:
        add("These tests point at CSF outcomes that MOD's 05-138 mapping doesn't reach. "
            "A supplier working only to 05-138 won't have evidence for them ready-made, "
            "so they're worth agreeing early in the contract (Chapter 5). Some are the "
            "delivery team's own jobs, such as registering the capability, so no supplier "
            "evidence is expected. Others are covered by 05-138 controls that MOD's mapping "
            "doesn't link to any CSF outcome (network segmentation is one), so check "
            "Lens 2's unlinked list too.")
        add("")
        add("| Test | Step | What it asks |")
        add("|---|---|---|")
        for t in lonely:
            add("| %s | %s | %s |" % (t["id"], t["step"], t["test"]))
    else:
        add("None. Every test touches at least one CSF outcome that 05-138 also maps to.")
    add("")
    return files, "\n".join(md)
