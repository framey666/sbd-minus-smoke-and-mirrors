"""Crosswalk: the 10 Cabinet Office principles against the 7 MOD steps.

Writes docs/manual/appendix-c-crosswalk.md. Edit the table below, not the page.
Plain standard-library Python: no network, nothing run, nothing installed.
"""

STEPS = ['1 Context', '2 Plan', '3 Risk management', '4 Define controls', '5 Supply chain', '6 Assure, verify, test', '7 Through-life']

# One row per principle:
# (number, name, lane, primary step, then one list of activities per step)
ROWS = [
    ('1', 'Create responsibility for cyber security risk', 'Governance', 1,
        ['Assign SRO / risk owner; RACI', 'Stakeholder map'],
        ['Security plan / SMP', 'Define policies', 'Frameworks agreed'],
        ['GRC oversight', 'Risk owner sets risk appetite'],
        [],
        [],
        ['SRO sign-off'],
        ['Risk ownership through life', 'Quarterly CAAT review']),
    ('2', 'Source secure technology products', 'Both', 5,
        [],
        ['Security requirements in procurement'],
        ['Supplier risk taken from risk assessment (3 feeds 2)'],
        ['COTS compliance'],
        ['Use trusted vendors', 'SAL / requirements flow-down', 'Supplier security', 'DCC / Def Stan 05-138 flow-down'],
        ['Verify product security'],
        ['Supplier vulnerability disclosure', 'Obsolescence monitoring']),
    ('3', 'Adopt a risk-driven approach', 'Governance', 3,
        ['Asset sensitivity / value (CIA)', 'Initial risk assessment'],
        ['Delivery risks', 'Threat assessment planned'],
        ['Threat model / intel / assessment', 'Security risk assessment', 'Risk register', 'Security requirements'],
        ['Baseline control set, traced to risks'],
        ['Supplier requirements derived from risks'],
        ['Threat-led ITHC scope from risk register'],
        ['Register refreshed from findings (9 feeds 3)']),
    ('4', 'Design usable security controls', 'Technology', 4,
        ['User and stakeholder needs'],
        ['Training needs analysis'],
        [],
        ['Design for usability', 'Ensure accessibility', 'Minimise user error'],
        [],
        ['User acceptance of security processes'],
        ['Training and user feedback']),
    ('5', 'Build in detect and respond security', 'Technology', 4,
        [],
        ['SOC onboarding planned'],
        ['Threat model drives use cases'],
        ['SIEM use cases', 'Logging and alerting design'],
        ['Supplier logging and incident obligations'],
        ['Detection use-case testing'],
        ['SOC monitoring', 'Analyse alerts / events', 'Respond to incidents']),
    ('6', 'Design flexible architectures', 'Technology', 4,
        [],
        ['Architecture approach agreed'],
        [],
        ['HLD / LLD', 'Scale as needed', 'Integration activities'],
        ['Interoperability', 'Product lifecycle'],
        ['Design review evidence'],
        ['Adapt to changes']),
    ('7', 'Minimise the attack surface', 'Technology', 4,
        [],
        [],
        ['Attack surface from threat model'],
        ['Reduce entry points', 'Hardening'],
        ['Only necessary components'],
        ['ITHC: VA and configuration assessment'],
        ['Apply patches', 'Remove unused services']),
    ('8', 'Defend in depth', 'Technology', 4,
        [],
        [],
        ['Attack paths (ATT&CK) inform layers'],
        ['HLD / LLD', 'Multiple layers, redundancy', 'Protection of data, encryption', 'Zero trust architecture, identity'],
        [],
        ['Pen test against layered controls'],
        []),
    ('9', 'Embed continuous assurance', 'Governance', 6,
        [],
        ['Assurance plan; capability registered on CAAT'],
        ['CAAT gaps scored'],
        ['Control effectiveness measures defined'],
        [],
        ['IT Health Check / pen test', 'Acceptance testing', 'CAAT (in-service)'],
        ['Regular testing', 'Ongoing reviews', 'KPIs and metrics', 'Findings feed back to 3']),
    ('10', 'Make changes securely', 'Technology', 7,
        [],
        ['Change process defined'],
        ['Impact review against risk register'],
        ['Secure build and deploy pipeline'],
        [],
        ['Acceptance testing', 'IT Health Check / pen test'],
        ['Controlled updates', 'Change requests', 'Patching', 'Minimise disruptions']),
]

INTRO = """\
> **Unofficial. Not MOD or NCSC endorsed.** All examples are notional. Any resemblance to a real programme would be deeply alarming.

# Appendix C: Principles and steps crosswalk

The ten Cabinet Office principles say *what good looks like*. The seven MOD steps say *when*. This table joins them: for each principle, what you'd typically do or produce at each step. It's the book's view, not an official mapping, so treat it as a prompt, not a checklist.

How to read it:

- **Lane** says whether the principle is mostly about governance (who decides, on what risk basis) or technology (what you build), or both.
- **Primary step** is where most of the principle's work lands.
- A dash means nothing much happens for that principle at that step. Not never; just not much.

Three loops tie it together. Principle 9 feeds 3: assurance findings update the threat model and risk register. Principle 3 feeds 2: supplier requirements come from your risks, not from a generic list. Principle 10 feeds the impact review that sends every change back in at step 2.

You'll find the same picture as diagrams in the [Introduction](00-introduction.md#secure-by-design-in-one-breath).

This page is produced by `tools/figures/crosswalk.py`. To change it, edit the table in that script and run `python tools/figures/build_figures.py`.
"""


def cell(items):
    return "<br>".join(items) or "–"


def page():
    lines = [INTRO]
    lines.append("| # | Principle | Lane | Primary step | " + " | ".join(STEPS) + " |")
    lines.append("|" + "---|" * (4 + len(STEPS)))
    for num, name, lane, primary, *steps in ROWS:
        lines.append(f"| {num} | {name} | {lane} | {primary} | " + " | ".join(cell(s) for s in steps) + " |")
    lines.append("")
    return "\n".join(lines)
