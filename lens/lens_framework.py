"""Lens 1: the tests seen as NIST CSF outcomes, and as NCSC CAF outcomes.

Answers: "I'm scoring CAAT against a CSF outcome. Which of the book's tests
tell me what evidence to look for?"

And: "I report against CAF. Which tests are a good place to start?"

The CSF links are the book's own. The CAF ones are worked out through MOD's
published 05-138 mapping (CAF ID -> 05-138 control -> CSF outcome -> test),
so they're looser: a place to start looking, not a match.

Writes three lists into lens/output, ready for Excel:
    tests-by-csf-2.0.csv   every CSF 2.0 outcome, with the tests indexed to it
    tests-by-csf-1.1.csv   the same for CSF 1.1
    tests-by-caf-3.1.csv   the same for CAF v3.1, by way of 05-138
"""

from sbd_data import (CAF_3_1, CAF_3_1_OUTCOMES, CSF_1_1, CSF_2_0, FUNCTIONS,
                      by_id, control_links, split, tests_by_outcome, write_csv)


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


def _caf_rows(controls, index):
    """One row per CAF principle and outcome, in CAF order."""
    rows = []
    for caf in sorted(list(CAF_3_1) + CAF_3_1_OUTCOMES):
        mine = [c for c in controls if caf in split(c["caf_3_1"])]
        outcomes = set()
        for c in mine:
            outcomes |= control_links(c)[0]  # full links only
        found = {t for o in outcomes for t in index.get(o, [])}
        rows.append({
            "id": caf,
            "level": "Outcome" if "." in caf else "Principle",
            "controls": sorted((c["control_id"] for c in mine), key=by_id),
            "outcomes": sorted(outcomes, key=by_id),
            "tests": sorted(found, key=by_id),
        })
    return rows


def _caf_section(caf):
    mapped = [r for r in caf if r["controls"]]
    missing = [r["id"] for r in caf if r["level"] == "Outcome" and not r["controls"]]
    no_csf = [r["id"] for r in mapped if not r["outcomes"]]
    no_test = [r["id"] for r in mapped if r["outcomes"] and not r["tests"]]
    md = []
    add = md.append
    add("### CAF v3.1, by way of 05-138")
    add("")
    add("Use this if your organisation also reports against NCSC's Cyber Assessment "
        "Framework. IDs only; read the CAF itself for what each one asks.")
    add("")
    add("These links are looser than the CSF ones, so handle with care. The book's tests "
        "aren't mapped to CAF directly. MOD's published mapping ties 05-138 controls to "
        "both CAF and CSF, so the lens follows the chain: CAF ID, to 05-138 control, to "
        "CSF 2.0 outcome, to test. Every link in a chain adds slack. Treat a row as "
        "\"start looking here\", never as \"CAF outcome achieved\".")
    add("")
    add("| CAF v3.1 | 05-138 controls | Tests to start from |")
    add("|---|---|---|")
    for r in mapped:
        add("| %s | %s | %s |" % (r["id"], ", ".join(r["controls"]),
                                  ", ".join(r["tests"]) or "None"))
    add("")
    add("Three things to know before you rely on it:")
    add("")
    add("- **It's CAF v3.1, not the current v4.0.** That's the version MOD mapped. NCSC "
        "added and moved outcomes in v4.0 (August 2025), and some IDs now mean something "
        "else: v3.1's A2.b is v4.0's A2.c, and C2.a was replaced. Don't paste these IDs "
        "into a v4.0 return without checking each one.")
    add("- **MOD's caveat applies.** 05-138 is about a supplier's whole organisation, and "
        "MOD says not to assume that meeting a mapped standard fully satisfies a 05-138 "
        "control. The same caution applies in the other direction.")
    add("- **It has holes.** A row without a letter (B4, say) is one MOD mapped to the "
        "whole principle. %d of the %d outcomes have no 05-138 control of their own: %s. "
        "Look at the principle's row for those. Where the last column says None, the "
        "chain breaks in one of two places: MOD's mapping gives the control no valid CSF "
        "2.0 outcome (%s), or it does but the book has no test for that outcome (%s)." % (
            len(missing), len(CAF_3_1_OUTCOMES), ", ".join(missing),
            ", ".join(no_csf), ", ".join(no_test)))
    add("")
    add("The full list, with the CSF outcomes in the middle of each chain, is in "
        "`lens/output/tests-by-caf-3.1.csv`.")
    add("")
    return md


def run(tests, controls):
    idx20 = tests_by_outcome(tests)
    idx11 = _index_1_1(tests)
    caf = _caf_rows(controls, idx20)
    header = ["function", "category", "outcome", "number_of_tests", "tests"]
    files = [
        write_csv("tests-by-csf-2.0.csv", header, _rows(CSF_2_0, idx20)),
        write_csv("tests-by-csf-1.1.csv", header, _rows(CSF_1_1, idx11)),
        write_csv("tests-by-caf-3.1.csv",
                  ["caf_3_1", "level", "via_05_138_controls", "via_csf_2_0",
                   "number_of_tests", "tests"],
                  [[r["id"], r["level"], "; ".join(r["controls"]), "; ".join(r["outcomes"]),
                    len(r["tests"]), "; ".join(r["tests"])] for r in caf]),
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
    md += _caf_section(caf)
    return files, "\n".join(md)
