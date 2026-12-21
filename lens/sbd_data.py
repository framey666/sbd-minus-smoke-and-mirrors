"""Shared bits for the lens scripts: where the data lives, and how to read it.

Nothing in here does anything on its own. The other scripts use it so that
they all read the data the same way. Standard library only.
"""

import csv
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
MANUAL = os.path.join(ROOT, "docs", "manual")
OUTPUT = os.path.join(ROOT, "lens", "output")

TESTS_FILE = os.path.join(DATA, "evidence-tests.csv")
DS138_FILE = os.path.join(DATA, "def-stan-05-138-csf.csv")

STEPS = {
    "1": "Step 1: Context",
    "2": "Step 2: Plan",
    "3": "Step 3: Risk management",
    "4": "Step 4: Define security controls",
    "5": "Step 5: Supply chain",
    "6": "Step 6: Assure, verify, test",
    "7": "Step 7: Through-life",
}

BANNER = ("> **Unofficial. Not MOD or NCSC endorsed.** All examples are notional. "
          "Any resemblance to a real programme would be deeply alarming.")


def _ids(prefix, numbers):
    return ["%s-%02d" % (prefix, n) for n in numbers]


def _span(first, last):
    return list(range(first, last + 1))


# Every subcategory ID in NIST CSF 2.0 (106 of them).
CSF_2_0 = set(
    _ids("GV.OC", _span(1, 5)) + _ids("GV.RM", _span(1, 7)) + _ids("GV.RR", _span(1, 4))
    + _ids("GV.PO", _span(1, 2)) + _ids("GV.OV", _span(1, 3)) + _ids("GV.SC", _span(1, 10))
    + _ids("ID.AM", [1, 2, 3, 4, 5, 7, 8]) + _ids("ID.RA", _span(1, 10)) + _ids("ID.IM", _span(1, 4))
    + _ids("PR.AA", _span(1, 6)) + _ids("PR.AT", _span(1, 2)) + _ids("PR.DS", [1, 2, 10, 11])
    + _ids("PR.PS", _span(1, 6)) + _ids("PR.IR", _span(1, 4))
    + _ids("DE.CM", [1, 2, 3, 6, 9]) + _ids("DE.AE", [2, 3, 4, 6, 7, 8])
    + _ids("RS.MA", _span(1, 5)) + _ids("RS.AN", [3, 6, 7, 8]) + _ids("RS.CO", [2, 3])
    + _ids("RS.MI", [1, 2]) + _ids("RC.RP", _span(1, 6)) + _ids("RC.CO", [3, 4])
)

# Every subcategory ID in NIST CSF 1.1 (108 of them).
CSF_1_1 = set(
    _ids("ID.AM", _span(1, 6)) + _ids("ID.BE", _span(1, 5)) + _ids("ID.GV", _span(1, 4))
    + _ids("ID.RA", _span(1, 6)) + _ids("ID.RM", _span(1, 3)) + _ids("ID.SC", _span(1, 5))
    + _ids("PR.AC", _span(1, 7)) + _ids("PR.AT", _span(1, 5)) + _ids("PR.DS", _span(1, 8))
    + _ids("PR.IP", _span(1, 12)) + _ids("PR.MA", _span(1, 2)) + _ids("PR.PT", _span(1, 5))
    + _ids("DE.AE", _span(1, 5)) + _ids("DE.CM", _span(1, 8)) + _ids("DE.DP", _span(1, 5))
    + _ids("RS.RP", [1]) + _ids("RS.CO", _span(1, 5)) + _ids("RS.AN", _span(1, 5))
    + _ids("RS.MI", _span(1, 3)) + _ids("RS.IM", _span(1, 2))
    + _ids("RC.RP", [1]) + _ids("RC.IM", _span(1, 2)) + _ids("RC.CO", _span(1, 3))
)

# Every contributing outcome ID in NCSC CAF v3.1 (39 of them), by principle.
# v3.1 because that's the version MOD's 05-138 mapping uses. Don't read these
# as v4.0 IDs: v4.0 moved some of them (v3.1's A2.b is v4.0's A2.c).
CAF_3_1 = {
    "A1": "abc", "A2": "ab", "A3": "a", "A4": "a",
    "B1": "ab", "B2": "abcd", "B3": "abcde", "B4": "abcd", "B5": "abc", "B6": "ab",
    "C1": "abcde", "C2": "ab",
    "D1": "abc", "D2": "ab",
}
CAF_3_1_OUTCOMES = ["%s.%s" % (p, x) for p in CAF_3_1 for x in CAF_3_1[p]]
CAF_3_1_IDS = set(CAF_3_1) | set(CAF_3_1_OUTCOMES)

FUNCTIONS = {
    "GV": "Govern", "ID": "Identify", "PR": "Protect",
    "DE": "Detect", "RS": "Respond", "RC": "Recover",
}

LEVELS = ["L0", "L1", "L2", "L3"]


def split(cell):
    """Turn "A; B; C" into ["A", "B", "C"]."""
    return [x.strip() for x in (cell or "").split(";") if x.strip()]


def read_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def write_csv(name, header, rows):
    """Write a CSV into lens/output, ready to open in Excel."""
    os.makedirs(OUTPUT, exist_ok=True)
    path = os.path.join(OUTPUT, name)
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)
    return os.path.relpath(path, ROOT)


def by_id(text):
    """Sort key that puts T1.02 before T1.10 and 1102 before 2100."""
    return [int(p) if p.isdigit() else p for p in text.replace("-", ".").split(".")]


def load():
    """Read both data files and return (tests, controls)."""
    return read_csv(TESTS_FILE), read_csv(DS138_FILE)


def check_tests(tests):
    """Return a list of plain-English problems with the test list, if any."""
    problems = []
    seen = set()
    for t in tests:
        if t["id"] in seen:
            problems.append("%s appears twice" % t["id"])
        seen.add(t["id"])
        if t["step"] not in STEPS:
            problems.append("%s: step '%s' isn't 1 to 7" % (t["id"], t["step"]))
        if not split(t["csf_2_0"]):
            problems.append("%s: no CSF 2.0 ID" % t["id"])
        for i in split(t["csf_2_0"]):
            if i not in CSF_2_0:
                problems.append("%s: %s is not a CSF 2.0 ID" % (t["id"], i))
        for i in split(t["csf_1_1"]):
            if i not in CSF_1_1:
                problems.append("%s: %s is not a CSF 1.1 ID" % (t["id"], i))
    return problems


def control_links(control):
    """Return (full, partial) sets of valid CSF 2.0 IDs for a 05-138 control.

    MOD marks some mappings as partial; the data file shows those with a ~.
    """
    full, partial = set(), set()
    for raw in split(control["csf_2_0"]):
        i = raw.lstrip("~")
        if i in CSF_2_0:
            (partial if raw.startswith("~") else full).add(i)
    return full, partial


def caf_by_outcome(controls):
    """Map each CSF 2.0 ID to the CAF v3.1 IDs that share a 05-138 control.

    Nobody publishes this link directly. It's worked out: MOD maps a 05-138
    control to a CSF outcome and to a CAF ID, so the two are related. Only
    MOD's full CSF links are followed, not the partial ones.
    """
    index = {}
    for c in controls:
        full, _ = control_links(c)
        for i in full:
            index.setdefault(i, set()).update(split(c["caf_3_1"]))
    return {i: sorted(ids) for i, ids in index.items() if ids}


def tests_by_outcome(tests):
    """Map each CSF 2.0 ID to the tests indexed to it."""
    index = {}
    for t in tests:
        for i in split(t["csf_2_0"]):
            index.setdefault(i, []).append(t["id"])
    return index
