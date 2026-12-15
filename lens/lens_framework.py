"""Lens 1: the tests seen as NIST CSF outcomes.

Answers: "I'm scoring CAAT against a CSF outcome. Which of the book's tests
tell me what evidence to look for?"

Writes two lists into lens/output, ready for Excel:
    tests-by-csf-2.0.csv   every CSF 2.0 outcome, with the tests indexed to it
    tests-by-csf-1.1.csv   the same for CSF 1.1
"""

from sbd_data import (CSF_1_1, CSF_2_0, FUNCTIONS, by_id, split,
                      tests_by_outcome, write_csv)


def _index_1_1(tests):
    index = {}
    for t in tests:
        for i in split(t["csf_1_1"]):
            index.setdefault(i, []).append(t["id"])
    return index


def _rows(all_ids, index):
    rows = []
    for outcome in sorted(all_ids, key=by_id):
        found = index.get(outcome, [])
        rows.append([FUNCTIONS[outcome[:2]], outcome.split("-")[0], outcome,
                     len(found), "; ".join(found)])
    return rows


def run(tests, controls):
    idx20 = tests_by_outcome(tests)
    idx11 = _index_1_1(tests)
    header = ["function", "category", "outcome", "number_of_tests", "tests"]
    files = [
        write_csv("tests-by-csf-2.0.csv", header, _rows(CSF_2_0, idx20)),
        write_csv("tests-by-csf-1.1.csv", header, _rows(CSF_1_1, idx11)),
    ]

    md = []
    add = md.append
    add("## Lens 1: the tests as CSF outcomes")
    add("")
    add("Use this when you're scoring CAAT. Find the outcome you're scoring, and the "
        "tests next to it tell you what evidence to look for. Then apply the Chapter 8 "
        "rubric.")
    add("")
    add("| Function | CSF 2.0 outcomes | With at least one test | CSF 1.1 outcomes | With at least one test |")
    add("|---|---|---|---|---|")
    for code, name in FUNCTIONS.items():
        o20 = [i for i in CSF_2_0 if i.startswith(code)]
        o11 = [i for i in CSF_1_1 if i.startswith(code)]
        if o11:
            old = "| %d | %d |" % (len(o11), sum(1 for i in o11 if i in idx11))
        else:
            old = "| - | - |"
        add("| %s | %d | %d %s" % (name, len(o20), sum(1 for i in o20 if i in idx20), old))
    add("| **Total** | **%d** | **%d** | **%d** | **%d** |" % (
        len(CSF_2_0), len(idx20), len(CSF_1_1), len(idx11)))
    add("")
    add("CSF 1.1 had no Govern function; its governance outcomes sat under Identify.")
    add("")
    add("Not every outcome needs a capability-level test. Some are organisational "
        "and inherited, and some won't apply to your capability at all. Lens 3 lists "
        "the ones with no test, so you can decide which is which.")
    add("")
    add("### CSF 2.0 outcomes and their tests")
    add("")
    add("| Outcome | Tests |")
    add("|---|---|")
    for outcome in sorted(idx20, key=by_id):
        add("| %s | %s |" % (outcome, ", ".join(idx20[outcome])))
    add("")
    add("The CSF 1.1 version is in `lens/output/tests-by-csf-1.1.csv`.")
    add("")
    return files, "\n".join(md)
