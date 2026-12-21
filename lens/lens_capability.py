"""Lens 4: one capability's risks and controls, seen three ways.

The other lenses look at the book's test list. This one looks at yours: a
risk register and a control list for one capability, kept as two plain CSV
files. It answers three questions:

    CAAT view      For each CSF outcome I'll score: what's the target, set
                   from risk? What does the weakest control score? Which
                   book tests say what evidence to look for? Which CAF
                   v3.1 IDs are related, by way of 05-138?
    Supplier view  For each control the supplier delivers: which Def Stan
                   05-138 controls at their contracted level point at the
                   same outcome, so their existing evidence can be reused?
    SRO view       For each risk: which controls are short of what's due by
                   entry to service, and which are on track but still have
                   to climb to their target in service?

Before entry to service, nothing can honestly score above 2: level 3 needs
records from two review cycles (Chapter 8). So each control has a target,
set from risk, and a level due now, which is the target or 2, whichever is
lower. Short now means fix before service. On track means the rest comes from
step 7.

What it needs: Python 3. Nothing else.

From the book's folder, type (the level is the supplier's contracted
05-138 level; it's optional and defaults to L1):
    python lens/lens_capability.py spanner L2

It reads data/examples/spanner-risks.csv and data/examples/spanner-controls.csv
and writes three lists into lens/output, ready for Excel. It touches nothing
else. To use it on your own capability, copy those two files, rename them
(say, mything-risks.csv and mything-controls.csv), fill them in, and run:
    python lens/lens_capability.py mything L2
"""

import os
import sys

from sbd_data import (CSF_2_0, DATA, LEVELS, by_id, caf_by_outcome,
                      control_links, load, read_csv, split, tests_by_outcome, write_csv)

EXAMPLES = os.path.join(DATA, "examples")
WHO = ("MOD", "Supplier", "Shared")
DUE_BY_SERVICE = 2  # the most step 6 can prove; 3 and 4 come from step 7


def target_for(impact, adapting):
    """Chapter 8's table: the minimum target, from the worst impact treated."""
    if impact >= 5:
        return 4 if adapting else 3
    if impact == 4:
        return 3
    if impact == 3:
        return 2
    return impact  # 1 or 2: proportionate, don't gold-plate


def read_capability(name):
    risks = read_csv(os.path.join(EXAMPLES, name + "-risks.csv"))
    controls = read_csv(os.path.join(EXAMPLES, name + "-controls.csv"))
    return risks, controls


def check(risks, controls):
    """Return a list of plain-English problems with the two files, if any."""
    problems = []
    risk_ids = {r["risk"] for r in risks}
    treated = set()
    for r in risks:
        if not r["impact"].strip().isdigit() or not 1 <= int(r["impact"]) <= 5:
            problems.append("%s: impact '%s' isn't 1 to 5" % (r["risk"], r["impact"]))
        if r["capable_adapting_threat"].strip().lower() not in ("yes", "no"):
            problems.append("%s: capable_adapting_threat should be yes or no" % r["risk"])
    for c in controls:
        mine = split(c["risks"])
        if not mine:
            problems.append("%s treats no risk. No risk, no control: "
                            "trace it to one, or take it out" % c["control"])
        for r in mine:
            if r not in risk_ids:
                problems.append("%s: risk %s isn't in the risk file" % (c["control"], r))
        treated |= set(mine)
        if c["delivered_by"] not in WHO:
            problems.append("%s: delivered_by should be MOD, Supplier or Shared" % c["control"])
        if not c["score"].strip().isdigit() or not 0 <= int(c["score"]) <= 4:
            problems.append("%s: score '%s' isn't 0 to 4" % (c["control"], c["score"]))
        if not split(c["csf_2_0"]):
            problems.append("%s: no CSF 2.0 ID" % c["control"])
        for i in split(c["csf_2_0"]):
            if i not in CSF_2_0:
                problems.append("%s: %s is not a CSF 2.0 ID" % (c["control"], i))
    for r in sorted(risk_ids - treated, key=by_id):
        problems.append("%s has no control. Treat it, or record that the SRO "
                        "has accepted it" % r)
    return problems


def _targets(risks, controls):
    """Give each control its target, and the risk that set it."""
    risk = {r["risk"]: r for r in risks}
    for c in controls:
        best = (-1, "")
        for r in split(c["risks"]):
            t = target_for(int(risk[r]["impact"]),
                           risk[r]["capable_adapting_threat"].strip().lower() == "yes")
            best = max(best, (t, r))
        c["target"], c["set_by"] = best
        c["due_now"] = min(c["target"], DUE_BY_SERVICE)
        c["score"] = int(c["score"])
        c["status"] = status(c["score"], c["due_now"], c["target"])


def status(score, due_now, target):
    if score >= target:
        return "At target"
    if score >= due_now:
        return "On track"
    return "Short now"


def caat_view(controls, tests, ds138):
    """One row per CSF outcome: target from risk, weakest-link score, tests."""
    index = tests_by_outcome(tests)
    caf = caf_by_outcome(ds138)
    outcomes = {}
    for c in controls:
        for o in split(c["csf_2_0"]):
            outcomes.setdefault(o, []).append(c)
    rows = []
    for o in sorted(outcomes, key=by_id):
        mine = outcomes[o]
        top = max(mine, key=lambda c: c["target"])
        low = min(mine, key=lambda c: c["score"])
        due = max(c["due_now"] for c in mine)
        risks = sorted({r for c in mine for r in split(c["risks"])}, key=by_id)
        rows.append({
            "outcome": o,
            "target": top["target"],
            "set_by": top["set_by"],
            "due_now": due,
            "score": low["score"],
            "status": status(low["score"], due, top["target"]),
            "weakest": low["control"],
            "risks": risks,
            "controls": [c["control"] for c in mine],
            "tests": index.get(o, []),
            "caf": caf.get(o, []),
        })
    return rows


def supplier_view(controls, ds138, level):
    """For each supplier or shared control, the 05-138 controls at the level."""
    at_level = [d for d in ds138 if level in d["levels"].split()]
    rows = []
    for c in controls:
        if c["delivered_by"] == "MOD":
            continue
        mine = set(split(c["csf_2_0"]))
        full, partial = [], []
        for d in at_level:
            f, p = control_links(d)
            if f & mine:
                full.append(d)
            elif p & mine:
                partial.append(d)
        if full:
            link = "Linked: start from their 05-138 evidence"
        elif partial:
            link = "Partly linked"
        else:
            link = "No link at this level: specify it in the contract"
        rows.append({
            "control": c,
            "status": link,
            "full": sorted(full, key=lambda d: by_id(d["control_id"])),
            "partial": sorted(partial, key=lambda d: by_id(d["control_id"])),
        })
    return rows


def sro_view(risks, controls):
    """For each risk: its controls, sorted into short now, on track, at target."""
    rows = []
    for r in risks:
        mine = [c for c in controls if r["risk"] in split(c["risks"])]
        rows.append({"risk": r, "controls": mine,
                     "short": [c for c in mine if c["status"] == "Short now"],
                     "on_track": [c for c in mine if c["status"] == "On track"],
                     "at_target": [c for c in mine if c["status"] == "At target"]})
    return rows


def _ds(ds_list):
    return ", ".join("%s %s" % (d["control_id"], d["short_name"]) for d in ds_list)


def run(name, level, tests, ds138):
    """Build all three views. Returns (files written, markdown sections)."""
    risks, controls = read_capability(name)
    problems = check(risks, controls)
    if problems:
        return None, problems
    _targets(risks, controls)
    caat = caat_view(controls, tests, ds138)
    supp = supplier_view(controls, ds138, level)
    sro = sro_view(risks, controls)

    files = [
        write_csv(name + "-caat-view.csv",
                  ["outcome", "target", "target_set_by", "due_by_service",
                   "score_weakest_link", "weakest_control", "status", "risks",
                   "controls", "book_tests", "related_caf_3_1"],
                  [[x["outcome"], x["target"], x["set_by"], x["due_now"], x["score"],
                    x["weakest"], x["status"], "; ".join(x["risks"]), "; ".join(x["controls"]),
                    "; ".join(x["tests"]), "; ".join(x["caf"])] for x in caat]),
        write_csv(name + "-supplier-view.csv",
                  ["control", "delivered_by", "control_text", "csf_2_0", "level",
                   "status", "linked_05_138", "partly_linked_05_138"],
                  [[x["control"]["control"], x["control"]["delivered_by"],
                    x["control"]["control_text"], "; ".join(split(x["control"]["csf_2_0"])),
                    level, x["status"], _ds(x["full"]), _ds(x["partial"])] for x in supp]),
        write_csv(name + "-sro-view.csv",
                  ["risk", "short_name", "priority", "control", "control_text",
                   "delivered_by", "target", "due_by_service", "score", "status",
                   "evidence"],
                  [[x["risk"]["risk"], x["risk"]["short_name"], x["risk"]["priority"],
                    c["control"], c["control_text"], c["delivered_by"], c["target"],
                    c["due_now"], c["score"], c["status"], c["evidence"]]
                   for x in sro for c in x["controls"]]),
    ]

    md = {}

    lines = ["| Outcome | Target (set by) | Due by service | Score (weakest control) "
             "| Status | Risks | Book tests | Related CAF v3.1 |",
             "|---|---|---|---|---|---|---|---|"]
    for x in caat:
        lines.append("| %s | %d (%s) | %d | %d (%s) | %s | %s | %s | %s |" % (
            x["outcome"], x["target"], x["set_by"], x["due_now"], x["score"],
            x["weakest"], x["status"], ", ".join(x["risks"]),
            ", ".join(x["tests"]) or "**none**", ", ".join(x["caf"]) or "-"))
    lines.append("")
    short = [x for x in caat if x["status"] == "Short now"]
    track = [x for x in caat if x["status"] == "On track"]
    no_test = [x["outcome"] for x in caat if not x["tests"]]
    lines.append("%d outcomes to score: %d short now, %d on track, %d at target. %s" % (
        len(caat), len(short), len(track), len(caat) - len(short) - len(track),
        ("%d have no book test: %s." % (len(no_test), ", ".join(no_test)))
        if no_test else "Every one has at least one book test."))
    md["caat"] = "\n".join(lines)

    lines = ["| Control | Who | Outcomes | Status at %s | 05-138 controls to ask about |" % level,
             "|---|---|---|---|---|"]
    for x in supp:
        c = x["control"]
        ask = _ds(x["full"]) or (_ds(x["partial"]) + " (partly)" if x["partial"] else "-")
        lines.append("| %s %s | %s | %s | %s | %s |" % (
            c["control"], c["control_text"], c["delivered_by"],
            ", ".join(split(c["csf_2_0"])), x["status"], ask))
    lines.append("")
    linked = sum(1 for x in supp if x["status"].startswith("Linked"))
    lines.append("%d of %d supplier or shared controls link to at least one 05-138 "
                 "control at %s. %d don't." % (linked, len(supp), level, len(supp) - linked))
    md["supplier"] = "\n".join(lines)

    def ids(cs):
        return ", ".join(c["control"] for c in cs) or "-"

    lines = ["| Risk | Priority | Short now: fix before service (score / due) "
             "| On track: climb in service | At target |",
             "|---|---|---|---|---|"]
    for x in sro:
        r = x["risk"]
        short = "; ".join("%s %s (%d / %d)" % (c["control"], c["control_text"],
                                               c["score"], c["due_now"]) for c in x["short"])
        lines.append("| %s %s | %s | %s | %s | %s |" % (
            r["risk"], r["short_name"], r["priority"], short or "None",
            ids(x["on_track"]), ids(x["at_target"])))
    md["sro"] = "\n".join(lines)

    return files, md


def fill_page(path, md):
    """Swap each generated block on a page for a fresh copy.

    A block sits between <!-- begin: NAME --> and <!-- end: NAME -->. The
    words around the blocks are left exactly as they are.
    """
    with open(path, encoding="utf-8") as f:
        text = f.read()
    for key, body in md.items():
        start, end = "<!-- begin: %s -->" % key, "<!-- end: %s -->" % key
        if start not in text or end not in text:
            continue
        before, rest = text.split(start, 1)
        _, after = rest.split(end, 1)
        text = before + start + "\n" + body + "\n" + end + after
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main(argv):
    if len(argv) < 2:
        names = sorted(n[:-len("-risks.csv")] for n in os.listdir(EXAMPLES)
                       if n.endswith("-risks.csv"))
        print("Which capability? Try: python lens/lens_capability.py %s L2" % names[0])
        print("Available: " + ", ".join(names))
        return 1
    name = argv[1]
    level = argv[2] if len(argv) > 2 else "L1"
    if level not in LEVELS:
        print("Level should be one of %s, not '%s'." % (", ".join(LEVELS), level))
        return 1
    tests, ds138 = load()
    files, md = run(name, level, tests, ds138)
    if files is None:
        print("Found some problems, so nothing was written:")
        for p in md:
            print("  - " + p)
        return 1
    for key in ("sro", "caat", "supplier"):
        print()
        print(md[key])
    print()
    print("Lists written: " + ", ".join(files))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
